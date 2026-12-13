"""用焦元运算组合两份集合、排列或图证据。

* 集合或标量原子可用 `conjunctive_rule`、`disjunctive_rule` 和 `ds_rule`。
* 排列可用 `rps_left_rule`、`rps_right_rule` 和 `wang_orthogonal_rule`。
* 图通过 `graph_rule` 求交，也可传入图并或自定义运算。

`combine_focals` 只累加质量乘积。合取和析取保留全部质量，Dempster 与排列
正交和移除冲突并归一化。多值的 Wang 算子还需要在候选排列间均分质量。
"""

import itertools
import math
from typing import Callable

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.element.graph import Graph
from dstz.element.permutation import left_intersection, order_code_intersection


def combine_focals(ev1: Evidence, ev2: Evidence, operation: Callable,
                   curItem: Callable = Element) -> Evidence:
    r"""把单值焦元运算提升为两条证据的组合，保留空结果的质量。

    设 $f$ 为 `operation`，对结果相同的焦元对累加质量乘积。

    $$
    m(C)=\sum_{A,B:\,f(A,B)=C}m_1(A)m_2(B)
    $$

    Usage:
        用自定义集合运算组合两份报告

        已经有一条处理两个集合的规则时，先确认它每次只给出一个结果。
        例中把同一份只支持 A 的报告与自身求并，结果和原报告相等，所以输出 True。
        若运算可能给出空集，后续要单独决定如何处理它的质量。

    Args:
        ev1 (Evidence): 左证据，键需提供 `value`，质量可未归一化。
        ev2 (Evidence): 右证据，键需提供 `value`，质量可未归一化。
        operation (Callable): 接收两个原始取值并返回一个新取值的函数，不能修改输入。
        curItem (Callable): 把结果包装成可哈希 `Item` 键的工厂，默认使用 `Element`。

    Returns:
        Evidence: 未归一化的分布，总质量为两个输入总质量之积。

    Raises:
        TypeError: 工厂返回不可哈希的键或非 `Item` 对象。

    References:
        Zhan、Li 与 Deng（2024），[Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)，算法 1。
        本包把乘积累加与归一化分开，允许自定义单值运算。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import combine_focals
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> combine_focals(source, source, set.union) == source
        True
    """
    result = Evidence()
    for left, left_mass in ev1.items():
        for right, right_mass in ev2.items():
            key = curItem(operation(left.value, right.value))
            result[key] = result.get(key, 0.0) + left_mass * right_mass
    return result


def _drop_empty_and_renormalize(res, empty_key) -> Evidence:
    r"""丢掉空集焦元，直接累加非空质量作为归一化分母。

    用 $e$ 表示空键。对单位质量输入，分母等于 $1-m(e)$。直接求和能避免
    高冲突下的相消误差，也适用于未归一化的非负权重。

    $$
    m'(C)=\frac{m(C)}{\sum_{B\ne e}m(B)},\qquad C\ne e
    $$

    Usage:
        从组合结果中扣除冲突并重新分配

        需要保留原始冲突量做分析时，先记下空键的质量，再传入与焦元类型一致的空键。
        例中移除 0.75 后只剩 A，原来的 0.25 归一化为 1.0。
        这个操作直接修改传入的表，之后无法再从表中读出原冲突量。

    Args:
        res (Evidence): 就地修改的组合结果，不能包含 `empty_key` 之外的空集写法
            （`empty_key` 需与构造时用的类型一致，例如 `Element(set())` 或
            `Element(())`）。
        empty_key (Item): 表示空集的键。检查质量后先移除此键，再检查分母。

    Returns:
        Evidence: 同一个 `res` 对象，便于链式返回。

    Raises:
        ValueError: 存在非有限或负质量，或移除空键后无正质量。
        OverflowError: 非空权重之和超出浮点数范围。

    References:
        Dempster（1967），DOI 10.1214/aoms/1177698950。
        本包 `dstz/evpiece/dual.py @ v0.0.8` 的集合、排列和图组合共用此原地归一化。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import _drop_empty_and_renormalize
        >>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
        >>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
        1.0
    """
    if not all(math.isfinite(mass) and mass >= 0 for mass in res.values()):
        raise ValueError("组合质量必须非负且有限")
    res.pop(empty_key, None)
    denom = math.fsum(res.values())
    if denom <= 0:
        raise ValueError("两证据完全冲突或没有非空质量，无法归一化")
    if denom == 1:
        return res
    for key in res:
        res[key] = res[key] / denom
    return res


def ds_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""用 Dempster-Shafer（DS）规则组合两个 DST 证据。

    对每对焦元取交集，将质量乘积累加后去掉空集。单位质量输入的分母为
    $1-K$，其中 $K$ 是空交集的总质量。

    $$
    m(C)=\frac{\sum_{A\cap B=C}m_1(A)m_2(B)}
    {\sum_{A\cap B\ne\varnothing}m_1(A)m_2(B)},\qquad C\ne\varnothing
    $$

    Usage:
        在两份独立报告相容的部分做决策

        先把两份报告中的类别对齐，再检查相互排斥的质量有多大。
        示例中 A 与 B 的直接冲突占 0.4，剩余的 0.6 用作分母，
        因此 A 的单独支持从 0.4 变成约 0.667。若还要分析冲突，先保留未归一化的合取结果。

    Args:
        ev1 (Evidence): 第一条非负有限证据，焦元为集合或标量原子。
        ev2 (Evidence): 第二条非负有限证据，焦元为集合或标量原子。
        curItem (Callable): 由交集构造可哈希 `Item` 的工厂，默认 `Element`。

    Returns:
        Evidence: 组合后的新 `Evidence`，质量之和为 1。

    Raises:
        ValueError: 组合质量为负或非有限，或完全冲突等原因导致非空质量为零。
        TypeError: 焦元为排列或图，或工厂没有返回可哈希的 `Item`。

    References:
        Dempster（1967），DOI 10.1214/aoms/1177698950。
        本包直接累加非空质量，允许输入未归一化。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import ds_rule
        >>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
        >>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
        >>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
        [(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]
    """
    res = conjunctive_rule(ev1, ev2, curItem)
    return _drop_empty_and_renormalize(res, curItem(set()))


def disjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""用析取规则组合两个 DST 证据，焦元取并集。

    析取保留至少一个来源认为可能的取值。只有两侧焦元都为空时并集才为空。

    $$
    m_{\lor}(C)=\sum_{A\cup B=C}m_1(A)m_2(B)
    $$

    Usage:
        保留至少一个来源支持的可能类别

        只确定两份报告中至少一份可靠时，可以对每对候选集合求并。
        例中两侧各有两个等权单点，四种配对各占 0.25，只有两侧都选 B 时才留下单点 B。
        其余三项仍是复合事件，不能把每项的全部质量都记到其中一个类别上。

    Args:
        ev1 (Evidence): 第一个证据，焦元为集合或标量原子。
        ev2 (Evidence): 第二个证据，焦元为集合或标量原子。
        curItem (Callable): 由并集构造可哈希 `Item` 的工厂，默认 `Element`。

    Returns:
        Evidence: 未归一化的析取结果，总质量为两源总质量的乘积。

    Raises:
        TypeError: 焦元为排列或图，或工厂没有返回可哈希的 `Item`。

    References:
        Smets（1993），DOI 10.1016/0888-613X(93)90005-X。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import disjunctive_rule
        >>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
        >>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
        >>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
        [(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]
    """
    return combine_focals(ev1, ev2, lambda left, right: focal_set(left) | focal_set(right),
                          curItem)


def conjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""用合取规则组合两个 DST 证据，保留空交集的质量。

    对每对焦元取交集。$m_{\land}(\varnothing)$ 给出冲突量。需要去冲突并归一化时用 `ds_rule`。

    $$
    m_{\land}(C)=\sum_{A\cap B=C}m_1(A)m_2(B)
    $$

    Usage:
        在合并报告时保留矛盾所占的份额

        比较两份观测是否一致时，保留所有交集，先查看输出中的空集。
        例中两份报告分别给 A 和 B 一半质量，这一对贡献了 0.25 的冲突，
        其余三项各为 0.25。需要排除冲突做决策时，再对非空部分归一化。

    Args:
        ev1 (Evidence): 第一个证据，焦元为集合或标量原子。
        ev2 (Evidence): 第二个证据，焦元为集合或标量原子。
        curItem (Callable): 由交集构造可哈希 `Item` 的工厂，默认 `Element`。

    Returns:
        Evidence: 未归一化的合取结果，总质量为两源总质量的乘积。

    Raises:
        TypeError: 焦元为排列或图，或工厂没有返回可哈希的 `Item`。

    References:
        Smets 与 Kennes（1994），The transferable belief model，
        DOI 10.1016/0004-3702(94)90026-4。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import conjunctive_rule
        >>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
        >>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
        >>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
        [([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]
    """
    return combine_focals(ev1, ev2, lambda left, right: focal_set(left) & focal_set(right),
                          curItem)


def graph_rule(ev1: Evidence, ev2: Evidence,
               operation: Callable[[Graph, Graph], Graph] = Graph.intersection,
               *, normalize: bool = True) -> Evidence:
    r"""对图焦元应用二元运算，累加所得图的质量乘积。

    设 $f$ 是图运算，$V(G)$ 是图 $G$ 的顶点集。原始质量为

    $$
    u(G)=\sum_{A,B:\,f(A,B)=G}m_1(A)m_2(B)
    $$

    归一化时按本包约定只保留有顶点的图，并直接累加其质量作分母。

    $$
    m(G)=\frac{u(G)}{\sum_{H:\,V(H)\ne\varnothing}u(H)},\qquad V(G)\ne\varnothing
    $$

    Usage:
        提取两份关系图共同支持的结构

        先统一节点标识和边的方向，默认图交会保留两侧共有的顶点与边。
        例中两张图都只有顶点 a，没有边，组合结果仍等于原图，所以返回 True。
        若还想知道两份报告有多少质量落在无共同顶点的情形，可关闭归一化。

    Args:
        ev1 (Evidence): 左侧非负有限证据，键为 `Element(Graph(...))`。
        ev2 (Evidence): 右侧图证据，键和质量要求与左侧相同。
        operation (Callable[[Graph, Graph], Graph]): 输入两张图并返回一张图的函数，
            默认 `Graph.intersection` 对顶点和边分别求交，也可传 `Graph.union`。
        normalize (bool): `True`（默认）去掉空顶点图并归一化，`False` 保留冲突。

    Returns:
        Evidence: 图证据，有顶点的无边图保留质量。

    Raises:
        TypeError: 输入或运算结果不是图。
        ValueError: 要求归一化时组合质量为负或非有限，或有顶点图的总质量为零。

    References:
        Zhan、Li 与 Deng（2024），[Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)，第 4 节。
        默认图交和空图判据见 `dstz/element/graph.py @ v0.0.8` 与本函数。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.element.graph import Graph
        >>> from dstz.evpiece.dual import graph_rule
        >>> ev = Evidence({Element(Graph('a')): 1.0})
        >>> graph_rule(ev, ev) == ev
        True
    """
    if any(not isinstance(key.value, Graph) for key in itertools.chain(ev1, ev2)):
        raise TypeError("graph_rule 的焦元必须是 Graph")
    result = combine_focals(ev1, ev2, operation)
    if any(not isinstance(key.value, Graph) for key in result):
        raise TypeError("图运算必须返回 Graph")
    if normalize:
        return _drop_empty_and_renormalize(result, Element(Graph(())))
    return result


def rps_left_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""用排列集左交规则组合两个 RPS 证据。

    每次取 `ev1` 的一个焦元 `a` 与 `ev2` 的一个焦元 `b`，按 Deng 的左交定义求
    `left_intersection(a, b)`：保留 `a` 中同时出现在 `b` 里的元素，次序与重复
    次数沿用 `a`。因此结果总是 `a` 的子序列，`ev1` 在组合中处于“主导次序”的
    位置，规则名里的 left 即由此而来。

    记左交为 $L(A,B)$，用非空结果的质量和归一化。重复元素沿用左侧次数是本包约定。

    $$
    m(C)=\frac{\sum_{L(A,B)=C}m_1(A)m_2(B)}
    {\sum_{L(A,B)\ne()}m_1(A)m_2(B)},\qquad C\ne()
    $$

    Usage:
        按第一份排名筛出双方共有的选项

        把可信的排名放在左边，右边只提供入选名单。
        示例中 1 被剔除，3 仍排在 2 前面，唯一保留下来的排列获得 1.0。
        若换用右侧顺序，两个选项的排名会颠倒。

    Args:
        ev1 (Evidence): 左证据，焦元取值是可迭代的有序序列（通常是 `tuple`）。
        ev2 (Evidence): 右证据，焦元取值同上，只用于判定元素能否保留。
        curItem (Callable): 默认 `Element`，工厂须将元组包装成保序、可哈希的 `Item`。

    Returns:
        Evidence: 组合后的新 `Evidence`，键为元组形式的 `Element`，质量之和为 1。

    Raises:
        ValueError: 组合质量为负或非有限，或没有正质量的非空排列。
        TypeError: 焦元不可迭代、成员不可哈希或工厂返回非法键。

    References:
        Deng（2022），Random Permutation Set，定义 3.3–3.4，
        DOI 10.15837/ijccc.2022.1.4542。
        本包 `dstz/element/permutation.py @ v0.0.8` 的 `left_intersection` 保留左侧重复次数。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import rps_left_rule
        >>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
        >>> ev2 = Evidence({Element((2, 3)): 1.0})
        >>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
        {'(3, 2)': 1.0}
    """
    res = combine_focals(ev1, ev2, left_intersection, curItem)
    return _drop_empty_and_renormalize(res, curItem(()))


def rps_right_rule(ev1: Evidence, ev2: Evidence,
                   curItem: Callable = Element) -> Evidence:
    r"""按右证据的排列顺序取交，再去除空排列并归一化。

    用左交 $L$ 表示右交 $R(A,B)=L(B,A)$。次序和重复次数均由右侧决定。

    $$
    m(C)=\frac{\sum_{R(A,B)=C}m_1(A)m_2(B)}
    {\sum_{R(A,B)\ne()}m_1(A)m_2(B)},\qquad C\ne()
    $$

    Usage:
        用旧名单过滤选项并沿用新排名

        左侧放旧名单，右侧放最新排名，每条排名都用有序元组表示。
        例中两个名单的成员相同、顺序相反，结果等于右侧的排名，因此比较为 True。
        若希望保留旧排名，改用左交规则。

    Args:
        ev1 (Evidence): 左侧排列证据，元组中的可哈希成员提供筛选条件。
        ev2 (Evidence): 右侧排列证据，元组中的可哈希成员决定结果中的次序。
        curItem (Callable): 包装元组的工厂，默认为 `Element`，须返回保序、可哈希的 `Item`。

    Returns:
        Evidence: 归一化的排列证据。

    Raises:
        ValueError: 组合质量为负或非有限，或没有正质量的非空排列。
        TypeError: 焦元不可迭代、成员不可哈希或工厂返回非法键。

    References:
        Deng（2022），Random Permutation Set，定义 3.3–3.4，
        DOI 10.15837/ijccc.2022.1.4542。
        本包 `dstz/evpiece/dual.py @ v0.0.8` 交换输入顺序调用 `rps_left_rule`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import rps_right_rule
        >>> left = Evidence({Element((1, 2)): 1.0})
        >>> right = Evidence({Element((2, 1)): 1.0})
        >>> rps_right_rule(left, right) == right
        True
    """
    return rps_left_rule(ev2, ev1, curItem)


def wang_orthogonal_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""用 Wang 正交和组合两个 RPS 证据。

    记 `order_code_intersection` 给出的候选集为 $\mathcal I(A,B)$。公共元素取两侧
    位置码的较大值，每个位置码选一个元素，候选均分该对质量。无公共元素时只产生空元组。

    $$
    u(C)=\sum_{A,B:\,C\in\mathcal I(A,B)}
    \frac{m_1(A)m_2(B)}{|\mathcal I(A,B)|}
    $$

    $$
    m(C)=\frac{u(C)}{\sum_{D\ne()}u(D)},\qquad C\ne()
    $$

    Usage:
        处理两份排名中次序相互矛盾的选项

        两份排名都要参与排序时，用元组保留原位置。第一例为了展示成员而排序，
        含 b 和 c 的结果占约 0.783，查看实际次序时应直接读元组。
        第二例两份排名正好相反，a 与 b 的位置码相同，各自形成一个候选，平分为 0.5。

    Args:
        ev1 (Evidence): 第一个 RPS 证据，焦元取值为有序序列。
        ev2 (Evidence): 第二个 RPS 证据，焦元取值为有序序列。
        curItem (Callable): 由元组构造保序、可哈希的 `Item` 的工厂，默认 `Element`。

    Returns:
        Evidence: 组合后的新 `Evidence`，键为元组形式的 `Element`，质量之和为 1。

    Raises:
        ValueError: 组合质量为负或非有限，或没有正质量的非空排列。
        TypeError: 焦元不可迭代、成员不可哈希或工厂返回非法键。

    References:
        Wang、Li 与 Deng（2024），DOI 10.1016/j.fss.2024.109034。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.dual import wang_orthogonal_rule
        >>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
        >>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
        >>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
        [(['a'], 0.217), (['b', 'c'], 0.783)]
        >>> left = Evidence({Element(('a', 'b')): 1.0})
        >>> right = Evidence({Element(('b', 'a')): 1.0})
        >>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
        [(('a',), 0.5), (('b',), 0.5)]
    """
    res = Evidence()
    for key1, key2 in itertools.product(ev1.keys(), ev2.keys()):
        cur_keys = [
            curItem(key) for key in order_code_intersection(key1.value, key2.value)
        ]
        share = ev1[key1] * ev2[key2] / len(cur_keys)
        for key in cur_keys:
            if key in res:
                res[key] += share
            else:
                res[key] = share
    return _drop_empty_and_renormalize(res, curItem(()))
