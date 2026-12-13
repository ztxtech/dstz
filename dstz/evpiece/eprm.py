"""用模式算子融合证据，从多份评分推断候选项的顺序。

证据模式推理与分数排序依据 Zhan、Li 与 Deng 的 arXiv:2402.13058v2 第 3–5 节。
`pattern_fusion` 顺次融合证据，`eprm` 将融合结果交给决策算子。
排序时先用 `score_evidence` 将每份分数转为图证据，再分别用 `ranking_pattern`
和 `ranking_decision` 作为模式算子和决策算子。边从分数小的项指向分数大的项。
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable, Hashable, Iterable, Mapping, Sequence
from graphlib import CycleError, TopologicalSorter
from itertools import combinations, product
from math import fsum, isclose, isfinite
from numbers import Real
from statistics import fmean
from typing import TypeVar

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.evpiece.decision import decide
from dstz.evpiece.dual import _drop_empty_and_renormalize, combine_focals

_Decision = TypeVar('_Decision')
_Scores = Mapping[Hashable, Sequence[Real]]
_Edge = tuple[Hashable, Hashable]


def _empty_pattern(value: object) -> bool:
    """识别集合、排列和图的空事件。

    Usage:
        区分无边图与空图

        若图中还有顶点，通用融合保留它。标量 0 也是有效的事件。

    Args:
        value: 焦元的原始取值。

    Returns:
        bool: 空集合、空元组或无顶点图返回 True。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2) §3.5、§4.2。
        空图判据沿用本包 `graph_rule`。

    Examples:
        >>> from dstz import Graph
        >>> from dstz.evpiece.eprm import _empty_pattern
        >>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
        (False, True, False)
    """
    if isinstance(value, Graph):
        return not value.vertices
    return isinstance(value, (set, frozenset, tuple)) and not value


def _pattern_source(source: Evidence, is_empty: Callable[[object], bool]) -> Evidence:
    """验证闭世界质量，保留原始焦元类型。

    Usage:
        为融合或决策排除零质量事件

        先检查整份分布，避免无效输入在后续乘积累加时被抵消。

    Args:
        source: 质量非负、总和为 1 的证据，总和的相对容差为 1e-12。
        is_empty: 接收焦元原始取值的空事件判据。

    Returns:
        Evidence: 只保留正质量项的副本。

    Raises:
        ValueError: 质量越界、总和不为 1 或空事件有正质量。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，§3.2、§3.5。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.eprm import _pattern_source
        >>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
        >>> len(_pattern_source(source, lambda order: not order))
        1
    """
    if any(not 0 <= mass <= 1 for mass in source.values()):
        raise ValueError('质量必须是 [0, 1] 内的有限数')
    if not isclose(fsum(source.values()), 1.0, rel_tol=1e-12):
        raise ValueError('证据总质量必须为 1')
    positive = Evidence({key: mass for key, mass in source.items() if mass > 0})
    if any(is_empty(key.value) for key in positive):
        raise ValueError('闭世界证据的空事件质量必须为零')
    return positive


def pattern_fusion(
    sources: Iterable[Evidence], operation: Callable, *,
    is_empty: Callable[[object], bool] = _empty_pattern,
) -> Evidence:
    r"""将任意单值二元模式算子按输入次序用于闭世界证据。

    对每对证据先求 $u(C)=\sum_{A\odot B=C}m_1(A)m_2(B)$，再求
    $m(C)=u(C)/\sum_{D\ne\varnothing}u(D)$。式 (21)–(22) 和算法 1 第 17 行
    印作除以空事件质量，零冲突时分母为零。这里按 §3.5 的单位总质量要求
    采用非空质量之和。式 (22) 的交集按算法 1 第 5 行理解为指定的模式算子。

    Usage:
        按来源顺序融合一组报告

        先把各来源映射到同一个事件空间。用集合交时，示例中的 B 与 A 冲突，
        所以余下的质量全部归给 A。算子可以不满足交换律或结合律，第三份报告
        会与前两份已经归一化的结果组合。

    Args:
        sources: 至少一份证据。各来源质量非负且总和为 1，空事件质量为零。
        operation: 接收两个原始事件并返回单个事件的函数，须保留输入原值。
        is_empty: 判断原始事件是否为空，默认识别空集合、空元组与无顶点图。

    Returns:
        Evidence: 归一化的非空事件分布。单来源时返回去除零质量项的副本。

    Raises:
        ValueError: 缺少来源、输入质量非法或某一步完全冲突。

    References:
        Zhan、Li 与 Deng（2024），[Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)，
        式 (18)–(22)、算法 1。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.eprm import pattern_fusion
        >>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
        >>> second = Evidence({Element({'A'}): 1.0})
        >>> pattern_fusion([first, second], set.intersection) == second
        True
    """
    checked = (_pattern_source(source, is_empty) for source in sources)
    fused = next(checked, None)
    if fused is None:
        raise ValueError('至少需要一份证据')
    # 多种空事件共用一个内部键，避免与 0、None 等有效取值混淆。
    empty_key = Element(object())
    for source in checked:
        combined = combine_focals(
            fused, source, operation, lambda value: empty_key if is_empty(value) else Element(value),
        )
        fused = _drop_empty_and_renormalize(combined, empty_key)
    return fused


def eprm(
    sources: Iterable[Evidence], operation: Callable, decision: Callable[..., _Decision] = decide,
    *, preferences: Mapping[str, object] | None = None,
    is_empty: Callable[[object], bool] = _empty_pattern,
) -> _Decision:
    r"""先融合，再按式 (23) 计算 $DM(\varpi,\omega)$。

    Usage:
        为相同的融合结果选择决策规则

        对集合证据，默认按最大下注概率决策，示例用 `criterion` 改为最大可信度。
        对排序图证据，分别传入 `ranking_pattern` 和 `ranking_decision`。

    Args:
        sources: 已完成基本概率分配的有序证据序列，要求同 `pattern_fusion`。
        operation: 二元模式算子，作用于焦元的原始取值。
        decision: 接收融合证据和偏好关键字的函数，默认用本包 `decide`。
        preferences: 式 (23) 的外部偏好，默认 None 表示只传入融合证据。
        is_empty: 空事件判据，默认识别空集合、空元组和无顶点图。

    Returns:
        _Decision: 决策函数的原始结果，默认是所有最优单元素集合的集合。

    Raises:
        ValueError: 证据或决策参数无效，或融合完全冲突。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，图 2、§3.5–3.6、式 (23)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.eprm import eprm
        >>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
        >>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
        True
    """
    fused = pattern_fusion(sources, operation, is_empty=is_empty)
    return decision(fused, **(preferences or {}))


def score_interval_counts(scores: _Scores) -> dict[frozenset[Hashable], int]:
    """统计每个分数落入哪些闭区间，给命中项的每个非空子集加一。

    Usage:
        查出观测值能区分哪些候选项

        每项以自身最小值和最大值为边界。下例中分数 2 出现两次，两次都同时
        命中 A、B，所以两者组成的组累计两次。命中所有项的值按算法 2 跳过。

    Args:
        scores: 每项的非空有限实数序列。同值观测按出现次数计数。

    Returns:
        dict[frozenset[Hashable], int]: 组到计数的映射。全都无法区分时返回空字典。

    Raises:
        ValueError: 未提供候选项、某项缺少观测或分数无效。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，算法 2。
        第 1 行按观测频数合并，第 13 行只统计可用于算法 3 求均值的非空组。

    Examples:
        >>> from dstz.evpiece.eprm import score_interval_counts
        >>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
        >>> counts[frozenset('AB')], counts[frozenset('A')]
        (2, 3)
    """
    if not scores:
        raise ValueError('至少需要一项分数')
    intervals = {}
    observations = Counter()
    for item, values in scores.items():
        if len(values) == 0 or any(
            isinstance(x, bool) or not isinstance(x, Real) or not isfinite(x) for x in values
        ):
            raise ValueError('每项都需要非空的有限实数序列')
        intervals[item] = min(values), max(values)
        observations.update(values)
    counts = Counter()
    for value, frequency in observations.items():
        hits = [item for item, (low, high) in intervals.items() if low <= value <= high]
        if len(hits) == len(intervals):
            continue
        for size in range(1, len(hits) + 1):
            for group in combinations(hits, size):
                counts[frozenset(group)] += frequency
    return dict(counts)


def score_evidence(scores: _Scores) -> Evidence:
    r"""按区间计数构造分数排序的图证据，合并生成同一张图的各组质量。

    每组 $c$ 将组内观测合并求均值，组外各项分别求均值。均值相同的项并列，
    只连接相邻层的笛卡尔积，方向从低到高。按式 (33)–(34) 每组只计一次，
    $m(G)=\sum_{c:\rho(c)=G}\mathrm{num}(c)/\sum_c\mathrm{num}(c)$。

    Usage:
        将多组分数转换成带质量的偏序

        示例的三个单项组生成同一条链，累计 7 次。A 与 B 合并的 2 次则给出
        两条同时指向 C 的边。可以用 `score_interval_counts` 先查看各组频数。

    Args:
        scores: 候选项到同量纲分数序列的映射，按各项实际观测数加权。

    Returns:
        Evidence: 键为 `Element(Graph(...))` 的单位质量分布。

    Raises:
        ValueError: 分数无效或没有可归一化的区间计数。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，式 (32)–(34)、算法 2–3。
        算法 3 第 15–20 行在相邻层的边全部建好后执行。

    Examples:
        >>> from dstz import Element, Graph
        >>> from dstz.evpiece.eprm import score_evidence
        >>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
        >>> source[Element(Graph.from_order('ABC'))] == 7 / 9
        True
    """
    counts = score_interval_counts(scores)
    total = sum(counts.values())
    if not total:
        raise ValueError('所有观测都落入全部区间，无法归一化')
    means = {item: fmean(values) for item, values in scores.items()}
    weights = Counter()
    for group, count in counts.items():
        pooled = fmean(x for item in group for x in scores[item])
        layers = {}
        for item, mean in means.items():
            layers.setdefault(pooled if item in group else mean, []).append(item)
        ordered = [layers[mean] for mean in sorted(layers)]
        edges = []
        for index in range(1, len(ordered)):
            edges.extend(product(ordered[index - 1], ordered[index]))
        weights[Element(Graph(scores, edges))] += count
    return Evidence({key: count / total for key, count in weights.items()})


def _longest_predecessors(
    start: Hashable, successors: Mapping[Hashable, set], order: Sequence[Hashable],
) -> dict[Hashable, set]:
    """记录从指定起点到各可达顶点的最长路径前驱。

    Usage:
        找出并列最长路径的最后一步

        按拓扑次序传播距离。某个顶点若能经多条等长路线到达，就保留所有最优前驱。

    Args:
        start: 图中的一个起点。
        successors: 无环图各顶点到直接后继集合的映射。
        order: 从起点到终点的拓扑次序。

    Returns:
        dict[Hashable, set]: 每个可达顶点在最长路径上的直接前驱，起点对应空集。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，算法 4 第 13 行。

    Examples:
        >>> from dstz.evpiece.eprm import _longest_predecessors
        >>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
        >>> _longest_predecessors('A', graph, 'ABC')['C']
        {'B'}
    """
    distance = {start: 0}
    previous = {start: set()}
    for left in order:
        if left not in distance:
            continue
        length = distance[left] + 1
        for right in successors[left]:
            if length > distance.get(right, -1):
                distance[right] = length
                previous[right] = {left}
            elif length == distance[right]:
                previous[right].add(left)
    return previous


def _longest_edges(edges: set[_Edge]) -> set[_Edge]:
    """断开有向环，保留各起终点之间所有并列最长路径的边。

    Usage:
        删除跨越中间项的捷径

        若已有 A 到 B 再到 C 的路径，直达 C 的边会被移除。先按拓扑序
        计算从每个起点出发的最大距离，再从终点逆推，避免枚举全部路径。

    Args:
        edges: 已抵消反向边的边集，端点需有稳定且互异的文本表示。

    Returns:
        set[_Edge]: 去环后各起终点最长路径的边集并集，长度按边数计算。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，算法 4 第 12–13 行。
        环的起点和等长路径处理见 `ranking_pattern` 的约定。

    Examples:
        >>> from dstz.evpiece.eprm import _longest_edges
        >>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
        >>> sorted(kept)
        [('A', 'B'), ('B', 'C')]
    """
    nodes = sorted({item for edge in edges for item in edge}, key=repr)
    successors = {item: set() for item in nodes}
    for left, right in edges:
        successors[left].add(right)
    while True:
        sorter = TopologicalSorter()
        for item in nodes:
            sorter.add(item)
        for left in nodes:
            for right in sorted(successors[left], key=repr):
                sorter.add(right, left)
        try:
            order = tuple(sorter.static_order())
            break
        except CycleError as error:
            left, right = error.args[1][-2:]
            successors[left].remove(right)

    starts = set(nodes).difference(*successors.values())
    ends = {item for item in nodes if not successors[item]}
    kept = set()
    for start in starts:
        previous = _longest_predecessors(start, successors, order)
        needed = ends.intersection(previous)
        for right in reversed(order):
            if right in needed:
                kept.update((left, right) for left in previous[right])
                needed.update(previous[right])
    return kept


def ranking_pattern(*graphs: Graph) -> Graph:
    """合并排序图，先按出现次数抵消反向边，再去环和短路径。

    算法 4 第 10 行用剩余边的两端构成顶点集，保留只有入边或只有出边的项。
    全部抵消时返回空图。原文未规定遍历起点，这里按顶点 `repr` 排序做深度优先
    遍历，每次删除首次发现的环的闭合边。对每一对起点和终点保留所有并列
    最长路径的边，避免在并列项中任意选一个。

    Usage:
        合并有方向分歧的排序

        两张图支持 A 在 B 前，一张图支持反方向，一起计数会留下 A 到 B 的边。
        在 `pattern_fusion` 中每次只传入两张图，每轮输出简单图，前轮票数随之清零。

    Args:
        *graphs: 至少一张简单有向图。顶点标识宜有稳定且互异的文本表示。
            共有顶点的特征须一致，保留入选顶点已有的特征。

    Returns:
        Graph: 由保留的有向边及其端点组成的无环图。

    Raises:
        TypeError: 输入包含非图对象。
        ValueError: 没有输入图或共有顶点的特征存在分歧。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，§5.3、算法 4。

    Examples:
        >>> from dstz import Graph
        >>> from dstz.evpiece.eprm import ranking_pattern
        >>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
        >>> ranking_pattern(ab, ba) == Graph(())
        True
        >>> ranking_pattern(ab, ab, ba) == ab
        True
    """
    if not graphs:
        raise ValueError('至少需要一张排序图')
    counts = Counter()
    merged = Graph(())
    for graph in graphs:
        if not isinstance(graph, Graph):
            raise TypeError('排序模式算子需要 Graph')
        counts.update(graph.edges)
        merged = merged.union(graph)
    majority = {(a, b) for (a, b), count in counts.items() if count > counts[b, a]}
    kept = _longest_edges(majority)
    vertices = {item for edge in kept for item in edge}
    features = {item: value for item, value in merged.features if item in vertices}
    return Graph(vertices, kept, features=features)


def ranking_decision(source: Evidence) -> set[tuple[Hashable, ...]]:
    """从最大质量的排序图读出每对起终点之间的全部并列最长路径。

    Usage:
        提取有证据支持的局部排序

        若 A、B 都在 C 前，却无法比较 A 与 B，示例保留两条路径。
        多张图并列最优时先一起调用 `ranking_pattern`，孤立项不给出排序。
        对单张获胜图也按起终点筛选，避免不同路径的共用边拼出捷径。

    Args:
        source: 闭世界图证据。相对误差在 1e-12 以内的质量视为并列。
            单张获胜图应为有向无环图。

    Returns:
        set[tuple[Hashable, ...]]: 从低到高的路径集合，无可比较项时返回空集合。

    Raises:
        TypeError: 正质量焦元包含非图对象。
        ValueError: 质量无效、单张获胜图有环或并列图特征冲突。

    References:
        [Zhan 等（2024）](https://arxiv.org/abs/2402.13058v2)，算法 5 和表 5。

    Examples:
        >>> from dstz import Element, Evidence, Graph
        >>> from dstz.evpiece.eprm import ranking_decision
        >>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
        >>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
        [('A', 'C'), ('B', 'C')]
    """
    positive = _pattern_source(source, _empty_pattern)
    if any(not isinstance(key.value, Graph) for key in positive):
        raise TypeError('排序决策需要 Graph 焦元')
    best = max(positive.values())
    winners = [key.value for key, mass in positive.items() if isclose(mass, best, rel_tol=1e-12)]
    graph = winners[0] if len(winners) == 1 else ranking_pattern(*winners)
    successors = {item: set() for item in graph.vertices}
    starts = set(graph.vertices)
    for left, right in graph.edges:
        successors[left].add(right)
        starts.discard(right)
    # TopologicalSorter 接受前驱表，传入后继表得到反向拓扑序。
    order = tuple(reversed(tuple(TopologicalSorter(successors).static_order())))
    ends = {item for item in graph.vertices if not successors[item]}
    paths = set()
    for start in starts - ends:
        previous = _longest_predecessors(start, successors, order)
        pending = [(end,) for end in ends.intersection(previous)]
        while pending:
            path = pending.pop()
            if path[0] == start:
                paths.add(path)
            else:
                pending.extend((item,) + path for item in previous[path[0]])
    return paths
