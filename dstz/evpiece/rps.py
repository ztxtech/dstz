"""随机排列集的信度、共性、似然、邻接矩阵组合与通用评分排序。

依据 Cheng 等（2026）《Adjacency matrix encoding for random permutation set》
（DOI 10.1016/j.cja.2026.104569）第 4–6 节，稀疏分布以元组型 `Element` 为键。
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from collections.abc import Mapping, Sequence

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.adjacency import (
    _labels,
    adjacency_intersection,
    decode_adjacency,
    encode_adjacency,
)
from dstz.element.permutation import left_intersection
from dstz.evpiece.dual import _drop_empty_and_renormalize, rps_left_rule


def _check_rps(ev: Evidence) -> None:
    """检查排列概率分布的焦元和质量约束。

    Usage:
        核实分布可用于概率计算

        将证据传入后，函数逐项核对排列、空事件质量与总质量。

    Args:
        ev: 以元组型 `Element` 为键的排列证据。

    Returns:
        None: 校验通过，原分布保持原值。

    Raises:
        TypeError: 焦元缺少有序元组或成员不可哈希。
        ValueError: 标签重复、质量越界、空事件有正质量或总质量偏离 1 超过 1e-12。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，第 2.3 节。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.rps import _check_rps
        >>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
        True
    """
    for event, mass in ev.items():
        if not isinstance(event, Element) or not isinstance(event.value, tuple):
            raise TypeError('排列焦元必须以 Element 包装元组')
        if not _labels(event) and mass != 0:
            raise ValueError('空排列的质量必须为零')
        if not 0 <= mass <= 1:
            raise ValueError('排列质量必须在 [0, 1] 内')
    if not math.isclose(math.fsum(ev.values()), 1.0, rel_tol=0.0, abs_tol=1e-12):
        raise ValueError('排列质量之和必须为 1')


def rps_support_mass(ev: Evidence) -> Evidence:
    """合并支持集相同的排列，得到经典集合证据。

    Usage:
        忽略次序后合计候选组的质量

        两份排名只交换了 A 和 B 的位置，合并后全部质量落在同一集合上。

    Args:
        ev: 非负、归一化的排列证据，空排列质量须为零。

    Returns:
        Evidence: 以集合型 `Element` 为键的基本概率分配。

    Raises:
        TypeError: 焦元类型错误。
        ValueError: 排列或质量非法。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (25)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.rps import rps_support_mass
        >>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
        >>> rps_support_mass(ev)[Element({'A', 'B'})]
        1.0
    """
    _check_rps(ev)
    result = Evidence()
    for event, mass in ev.items():
        if mass:
            support = Element(set(event.value))
            result[support] = result.get(support, 0.0) + mass
    return result


def rps_measures(event: Element | Sequence, ev: Evidence) -> dict[str, float]:
    """一次计算有序和无序信度、共性，以及支持相交和顺序一致两种似然。

    Usage:
        量化逆序对一份排名的影响

        B、A 和 A、B 共享所有成员，支持似然为 1。两份排名的相对顺序冲突，
        顺序一致似然为 0。只有共同成员非空且两侧投影一致时，质量才计入后者。

    Args:
        event: 查询排列，可传有序序列或排列焦元，允许为空。
        ev: 非负、归一化的排列证据，空排列质量须为零。

    Returns:
        dict[str, float]: `bel_o`、`bel_u` 分别为有序和无序信度，`q_o`、`q_u`
            为相应共性，`pl_sup` 为支持似然，`pl_oc` 为顺序一致似然。

    Raises:
        TypeError: 输入无序或焦元类型错误。
        ValueError: 排列或质量非法。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (26)–(33)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.rps import rps_measures
        >>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
        >>> scores['pl_sup'], scores['pl_oc']
        (1.0, 0.0)
    """
    query = _labels(event)
    _check_rps(ev)
    result = dict.fromkeys(('bel_o', 'bel_u', 'q_o', 'q_u', 'pl_sup', 'pl_oc'), 0.0)
    for focal, mass in ev.items():
        order = focal.value
        left = left_intersection(query, order)
        right = left_intersection(order, query)
        if len(left) == len(order):
            result['bel_u'] += mass
            if left == order:
                result['bel_o'] += mass
        if len(right) == len(query):
            result['q_u'] += mass
            if right == query:
                result['q_o'] += mass
        if left:
            result['pl_sup'] += mass
            if left == right:
                result['pl_oc'] += mass
    return result


def adjacency_rule(left: Evidence, right: Evidence, frame: Sequence, *,
                   side: str = 'left', normalize: bool = True) -> Evidence:
    """对两份排列分布逐对求邻接编码的左交或右交，再合并同一事件的质量。

    Usage:
        比较两侧顺序并检查冲突质量

        默认按左序组合并对非空事件归一化。传 `normalize=False` 可从空元组键读出冲突。

    Args:
        left: 左侧归一化排列证据。
        right: 右侧归一化排列证据。
        frame: 双方共用的非空有序框架。
        side: `'left'`（默认）用左交，`'right'` 用右交。
        normalize: 默认 `True` 移除冲突并归一化，`False` 保留空交质量。

    Returns:
        Evidence: 解码后的排列证据，其元组键可直接用于已有左右组合规则。

    Raises:
        TypeError: 传入的排列焦元或框架类型错误。
        ValueError: 输入分布、方向或框架非法，或要求归一化时完全冲突。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (36)–(39)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.rps import adjacency_rule
        >>> first = Evidence({Element(('A', 'B')): 1.0})
        >>> second = Evidence({Element(('B', 'A')): 1.0})
        >>> adjacency_rule(first, second, 'AB', side='right') == second
        True
    """
    _check_rps(left)
    _check_rps(right)
    first = [(encode_adjacency(key, frame), mass) for key, mass in left.items() if mass]
    second = [(encode_adjacency(key, frame), mass) for key, mass in right.items() if mass]
    result = Evidence()
    for a, mass_a in first:
        for b, mass_b in second:
            common = adjacency_intersection(a, b, side=side)
            key = decode_adjacency(common, frame)
            result[key] = result.get(key, 0.0) + mass_a * mass_b
    if normalize:
        return _drop_empty_and_renormalize(result, Element(()))
    return result


def sample_rankings(scores: Mapping, *, samples: int = 1000,
                    seed: int | None = None) -> tuple[Evidence, dict]:
    r"""从各候选的重复评分中抽样，按降序排名并统计每种排列的频率。

    每项用样本均值和标准误 $s=\hat\sigma/\sqrt{N}$ 定义独立正态分布。
    排列与邻接编码一一对应，按元组计数与合并相同矩阵得到的频率相同。

    Usage:
        从多次打分估计一份排名分布

        传入一位评委给各候选的重复评分。示例中 A、B 得分固定，C 只有一次评分，
        所以所有样本的排名均为 A、B。

    Args:
        scores: 可哈希候选标签到有限实数评分序列的映射，各项使用相同量表。
        samples: 正整数抽样次数，默认 1000。得分相同时保留映射迭代顺序。
        seed: 局部随机数生成器的整数种子，默认 `None` 使用系统随机源。

    Returns:
        tuple[Evidence, dict]: 排列分布、有效候选到均值标准误的映射。少于两次评分的
            候选不参与排名。没有有效候选时两个结果均为空，供融合时排除该来源。

    Raises:
        ValueError: 抽样次数非法或评分非有限。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (40)–(45)。

    Examples:
        >>> from dstz import Element
        >>> from dstz.evpiece.rps import sample_rankings
        >>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
        >>> ev[Element(('A', 'B'))], errors['A']
        (1.0, 0.0)
    """
    if not isinstance(samples, int) or isinstance(samples, bool) or samples < 1:
        raise ValueError('抽样次数必须为正整数')
    means = {}
    errors = {}
    for label, observations in scores.items():
        values = [float(value) for value in observations]
        if not all(map(math.isfinite, values)):
            raise ValueError('评分必须为有限数')
        if len(values) >= 2:
            means[label] = statistics.mean(values)
            errors[label] = statistics.stdev(values) / math.sqrt(len(values))
    if not means:
        return Evidence(), errors
    rng = random.Random(seed)
    counts = Counter()
    for _ in range(samples):
        draw = {key: rng.gauss(mean, errors[key]) for key, mean in means.items()}
        counts[tuple(sorted(draw, key=draw.get, reverse=True))] += 1
    return Evidence({Element(order): count / samples for order, count in counts.items()}), errors


def fuse_rankings(sources: Sequence[tuple[Evidence, Mapping]], frame: Sequence, *,
                  coverage_weight: float = 0.5) -> tuple[Evidence, dict[int, float]]:
    """根据覆盖率与平均标准误计算可靠度，按可靠度递减顺序逐次左组合。

    Usage:
        合并覆盖范围不同的评分来源

        将各来源的 `sample_rankings` 结果按输入顺序列出。示例中两方评分都稳定，
        覆盖全部候选的来源得分更高。共同候选只有 A，最终只保留 A。

    Args:
        sources: 各来源的排列分布和标准误映射。每个正质量排列应覆盖该来源的全部
            有效候选，两个分量都为空的来源将被排除。所有来源的评分须同量纲。
        frame: 所有候选组成的非空有序框架。
        coverage_weight: 覆盖率权重，取值 `[0, 1]`，默认 0.5，余下权重分给精度。
            若平均标准误相同，各来源精度均取 1。可靠度相同则沿用输入顺序。

    Returns:
        tuple[Evidence, dict[int, float]]: 归一化排列分布，以及从零开始的来源下标到
            可靠度的映射。映射按可靠度由高到低排列。

    Raises:
        ValueError: 权重、框架、分布或标准误非法，缺少有效来源或组合完全冲突。
        TypeError: 框架或排列焦元类型错误。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (46)、(47)。

    Examples:
        >>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
        >>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
        >>> b = sample_rankings({'A': [8, 8]})
        >>> result, scores = fuse_rankings([a, b], 'AB')
        >>> next(iter(result)).value, scores
        (('A',), {0: 1.0, 1: 0.75})
    """
    labels = _labels(frame)
    if not labels or not 0 <= coverage_weight <= 1:
        raise ValueError('框架须非空，覆盖率权重须在 [0, 1] 内')
    mean_errors = {}
    for index, (ev, errors) in enumerate(sources):
        if not ev and not errors:
            continue
        _check_rps(ev)
        if not errors or not set(errors).issubset(labels):
            raise ValueError('标准误映射须覆盖至少一个候选且不能超出框架')
        if any(set(key.value) != errors.keys() for key, mass in ev.items() if mass):
            raise ValueError('每个正质量排列的支持集须等于标准误映射的键集')
        if not all(0 <= error < math.inf for error in errors.values()):
            raise ValueError('标准误须非负且有限')
        mean_errors[index] = statistics.fmean(errors.values())
    if not mean_errors:
        raise ValueError('没有可用的评分来源')
    low, high = min(mean_errors.values()), max(mean_errors.values())
    scores = {}
    for index, error in mean_errors.items():
        precision = 1.0 if low == high else (high - error) / (high - low)
        coverage = len(sources[index][1]) / len(labels)
        scores[index] = coverage_weight * coverage + (1 - coverage_weight) * precision
    order = sorted(scores, key=scores.get, reverse=True)
    result = Evidence(sources[order[0]][0])
    for index in order[1:]:
        result = rps_left_rule(result, sources[index][0])
    return result, {index: scores[index] for index in order}


def _meowa_weights(size: int, orness: float) -> list[float]:
    r"""在给定位置偏好下求最大熵有序加权平均的权重。

    对 $k>1$，约束为 $\sum_{i=0}^{k-1}(k-1-i)w_i=(k-1)\mathrm{Orn}$。
    最大熵解满足 $w_i\propto\exp(-\beta i)$。在偏向前排的一侧二分求解，
    偏向后排时反转权重。

    Usage:
        核对每个名次分到的比例

        两项排名中，首位直接取得给定的偏好比例。单项排名始终得到全部质量。

    Args:
        size: 非空排列的正整数长度，由调用方检查。
        orness: 已校验的 `[0, 1]` 位置偏好，1 只选首项，0 只选末项。

    Returns:
        list[float]: 按排列先后给出的非负单位和权重。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (48) 及参考文献 30。
        二分求解指数族参数是本包的数值实现。

    Examples:
        >>> from dstz.evpiece.rps import _meowa_weights
        >>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
        [0.7, 0.3]
    """
    if size == 1 or orness == 0.5:
        return [1.0 / size] * size
    target = min(orness, 1 - orness) * (size - 1)
    if target == 0:
        weights = [1.0] + [0.0] * (size - 1)
    else:
        low, high = 0.0, 746.0  # exp(-746) 在双精度下为零。
        for _ in range(80):
            beta = (low + high) / 2
            weights = [math.exp(-beta * i) for i in range(size)]
            total = math.fsum(weights)
            if math.fsum(i * w for i, w in enumerate(weights)) > target * total:
                low = beta
            else:
                high = beta
        weights = [w / total for w in weights]
    return weights if orness > 0.5 else weights[::-1]


def rps_marginal(ev: Evidence, *, orness: float = 0.7) -> Evidence:
    """按照每个排列的长度和位置偏好，将质量分配到单个候选。

    Usage:
        从相反的排名得到候选概率

        A 排第一的质量为 0.6，排第二的质量为 0.4。按 0.7、0.3 分配得到 0.54。

    Args:
        ev: 归一化排列分布，空排列的质量须为零。
        orness: 位置偏好，取值 `[0, 1]`，按文中算例默认 0.7。0 只选末项，
            0.5 均分，1 只选首项。

    Returns:
        Evidence: 以单个标签包装的 `Element` 为键的概率分布，按概率降序排列。

    Raises:
        TypeError: 焦元类型错误。
        ValueError: 分布或位置偏好非法。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (48)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.evpiece.rps import rps_marginal
        >>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
        >>> round(rps_marginal(ev)[Element('A')], 2)
        0.54
    """
    _check_rps(ev)
    if not 0 <= orness <= 1:
        raise ValueError('位置偏好须在 [0, 1] 内')
    by_size = {}
    probabilities = {}
    for event, mass in ev.items():
        if not mass:
            continue
        size = len(event.value)
        if size not in by_size:
            by_size[size] = _meowa_weights(size, orness)
        weights = by_size[size]
        for position, label in enumerate(event.value):
            key = Element(label)
            probabilities[key] = probabilities.get(key, 0.0) + mass * weights[position]
    ranking = sorted(probabilities, key=probabilities.get, reverse=True)
    return Evidence({key: probabilities[key] for key in ranking})
