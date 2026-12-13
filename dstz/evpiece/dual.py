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
    """把单值焦元运算提升为两条证据的组合，保留空结果的质量。

    对每个结果 C 累加满足 `operation(A, B) == C` 的 `m1(A) * m2(B)`。
    参见 Zhan 等的 EPRM 算法 1，https://arxiv.org/abs/2402.13058v2 。

    Args:
        ev1: 左证据，键需提供 `value`。
        ev2: 右证据，键需提供 `value`。
        operation: 接收两个原始取值并返回一个新取值的函数，不能修改输入。
        curItem: 把结果取值包装成可哈希键的工厂，默认使用 `Element`。

    Returns:
        Evidence: 未归一化的分布，总质量为两个输入总质量之积。

    Examples:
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
    """丢掉空集焦元，直接累加非空质量作为归一化分母。

    组合规则产生空集时，其质量代表“两证据互相矛盾”的份额。本函数把它从结果中
    移除。对总和为 1 的输入，分母等于 `1 - m(∅)`，直接求和能避免高冲突下
    的相消误差。对非负但未归一化的输入，按相对权重处理。

    Args:
        res (Evidence): 就地修改的组合结果，不能包含 `empty_key` 之外的空集写法
            （`empty_key` 需与构造时用的类型一致，例如 `Element(set())` 或
            `Element(())`）。
        empty_key (Item): 表示空集的键，用于从 `res` 中取出冲突质量。

    Returns:
        Evidence: 同一个 `res` 对象，便于链式返回。

    Raises:
        ValueError: 非空总质量不为有限正数，或结果含负质量。

    Examples:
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
    """用 Dempster-Shafer（DS）规则组合两个 DST 证据。

    对每一对焦元取交集、把质量相乘后累加，得到未归一化的合取结果；随后丢弃空集
    焦元 `m(∅)`，按剩余质量之和归一化。对单位质量输入，分母为 `1 - m(∅)`。这是经典
    Dempster 规则：它把“两个信息源互相矛盾”的份额当作可用信息重新分配。

    Args:
        ev1 (Evidence): 第一个证据，焦元为集合或标量原子。
        ev2 (Evidence): 第二个证据，焦元为集合或标量原子。
        curItem (callable, optional): 由交集构造新焦元的工厂，需要可哈希。默认
            `Element`。有序交应使用 `rps_left_rule`。

    Returns:
        Evidence: 组合后的新 `Evidence`，质量之和为 1。

    Raises:
        ValueError: 两证据完全冲突（`1 - m(∅) = 0`）时。

    Example:
        >>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
        >>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
        >>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
        [(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]
    """
    res = conjunctive_rule(ev1, ev2, curItem)
    return _drop_empty_and_renormalize(res, curItem(set()))


def disjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用析取（disjunctive）规则组合两个 DST 证据，焦元取并集。

    析取规则把“至少一个源认为可能”的取值都保留下来，因此对每对焦元取**并集**、
    质量相乘后累加。并集不会为空（两侧焦元非空时），所以结果天然不需要去冲突
    归一化，质量之和为 1。

    注意与 `conjunctive_rule` 的方向：析取 = 并集，合取 = 交集；两者不可互换，
    否则大焦元会越并越大、小焦元会越交越小，语义完全相反。

    Args:
        ev1 (Evidence): 第一个证据，焦元为集合或标量原子。
        ev2 (Evidence): 第二个证据，焦元为集合或标量原子。
        curItem (callable, optional): 由并集构造新焦元的工厂，默认 `Element`。

    Returns:
        Evidence: 组合后的新 `Evidence`，质量之和为 1。

    Example:
        >>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
        >>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
        >>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
        [(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]
    """
    return combine_focals(ev1, ev2, lambda left, right: focal_set(left) | focal_set(right),
                          curItem)


def conjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用合取（conjunctive）规则组合两个 DST 证据，焦元取交集。

    合取规则要求“两个源同时认为可能”，因此对每对焦元取**交集**、质量相乘后累加。
    与 `ds_rule` 的差别在于这里**不做去冲突归一化**：落到空集上的质量会被保留为
    `m(∅)`，作为显式的冲突量，便于调用方自行处理（例如做冲突度分析）。若要去掉
    冲突并归一化，用 `ds_rule`。

    Args:
        ev1 (Evidence): 第一个证据，焦元为集合或标量原子。
        ev2 (Evidence): 第二个证据，焦元为集合或标量原子。
        curItem (callable, optional): 由交集构造新焦元的工厂，默认 `Element`。

    Returns:
        Evidence: 组合后的新 `Evidence`，可能含空集焦元，质量之和仍为 1。

    Example:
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
    """对图焦元应用二元运算，累加所得图的质量乘积。

    Args:
        ev1: 左侧证据，键为 `Element(Graph(...))`。
        ev2: 右侧图证据，键的形式与左侧相同。
        operation: 输入两张图并返回一张图的函数，默认对顶点和边分别求交。
        normalize: `True`（默认）去掉空顶点图并归一化，`False` 保留冲突。

    Returns:
        Evidence: 图证据，有顶点的无边图保留质量。

    Raises:
        TypeError: 输入或运算结果不是图。
        ValueError: 要求归一化且两份证据完全冲突。

    Examples:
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
    """用排列集左交规则组合两个 RPS 证据。

    每次取 `ev1` 的一个焦元 `a` 与 `ev2` 的一个焦元 `b`，按 Deng 的左交定义求
    `left_intersection(a, b)`：保留 `a` 中同时出现在 `b` 里的元素，次序与重复
    次数沿用 `a`。因此结果总是 `a` 的子序列，`ev1` 在组合中处于“主导次序”的
    位置，规则名里的 left 即由此而来。

    组合完成后丢弃空元组 `()` 对应的冲突质量，用 `1 - m(∅)` 归一化，与
    `ds_rule` 的空集处理保持一致。

    Args:
        ev1 (Evidence): 左证据，焦元取值是可迭代的有序序列（通常是 `tuple`）。
        ev2 (Evidence): 右证据，焦元取值同上，只用于判定元素能否保留。
        curItem (callable, optional): 由元组构造新焦元的工厂，默认 `Element`；
            结果需要以元组为取值，因此不要传入会把元组拆成集合的类型。

    Returns:
        Evidence: 组合后的新 `Evidence`，键为元组形式的 `Element`，质量之和为 1。

    Raises:
        ValueError: 两证据完全冲突（`1 - m(∅) = 0`）时。

    Example:
        >>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
        >>> ev2 = Evidence({Element((2, 3)): 1.0})
        >>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
        {'(3, 2)': 1.0}
    """
    res = combine_focals(ev1, ev2, left_intersection, curItem)
    return _drop_empty_and_renormalize(res, curItem(()))


def rps_right_rule(ev1: Evidence, ev2: Evidence,
                   curItem: Callable = Element) -> Evidence:
    """按右证据的排列顺序取交，再去除空排列并归一化。

    Args:
        ev1: 左侧排列证据，提供成员筛选条件。
        ev2: 右侧排列证据，决定结果中的次序。
        curItem: 包装元组的工厂，默认为 `Element`。

    Returns:
        Evidence: 归一化的排列证据。

    Raises:
        ValueError: 所有正质量焦元对都没有公共成员。

    Examples:
        >>> left = Evidence({Element((1, 2)): 1.0})
        >>> right = Evidence({Element((2, 1)): 1.0})
        >>> rps_right_rule(left, right) == right
        True
    """
    return rps_left_rule(ev2, ev1, curItem)


def wang_orthogonal_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用 Wang 正交和组合两个 RPS 证据。

    对每对焦元调用 `order_code_intersection` 求候选顺序：该算子按“两侧位置码取
    大”合并两边的次序，交集元素若落在同一位置码上会被拆成多条候选。得到 `n` 条
    候选顺序后，本规则把该对焦元的质量 `m1(A) * m2(B)` **平均分成 `n` 份**，每条
    候选各得一份。这与“单一交结果”的规则不同：前者是多值算子，质量必须在多个
    可能顺序之间平摊，否则总质量会凭空翻倍。

    组合完成后同样丢弃空元组冲突质量并归一化。

    参考：Wang Y., Li Z., Deng Y. A new orthogonal sum in Random Permutation Set.
    Fuzzy Sets and Systems, 2024, 109034.

    Args:
        ev1 (Evidence): 第一个 RPS 证据，焦元取值为有序序列。
        ev2 (Evidence): 第二个 RPS 证据，焦元取值为有序序列。
        curItem (callable, optional): 由元组构造新焦元的工厂，默认 `Element`。

    Returns:
        Evidence: 组合后的新 `Evidence`，键为元组形式的 `Element`，质量之和为 1。

    Raises:
        ValueError: 两证据完全冲突（`1 - m(∅) = 0`）时。

    Example:
        >>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
        >>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
        >>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
        [(['a'], 0.217), (['b', 'c'], 0.783)]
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
