"""闭世界 DST 组合与度量。标量等价于单元素集合，输出统一使用集合焦元。

冲突和条件化采用 Dempster 的合取与归一化，DOI 10.1214/aoms/1177698950。
Yager、Dubois–Prade 和 PCR5 的公式可对照 Smarandache 与 Dezert 的
《Proportional Conflict Redistribution Rules for Information Fusion》，
https://arxiv.org/abs/cs/0408064 中的第 2.6、2.7 节及二源 PCR5 算例。
"""

import math
from itertools import product
from typing import Optional

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.evpiece.dual import combine_focals, conjunctive_rule, disjunctive_rule, ds_rule


def _closed(ev: Evidence) -> Evidence:
    """校验闭世界质量并合并同义焦元，忽略零质量项。

    Args:
        ev: 待检查的证据。

    Returns:
        Evidence: 仅含正质量集合焦元的新证据。

    Raises:
        ValueError: 质量非有限、越界、总和不为一或空集有正质量。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
        1.0
    """
    result = Evidence()
    for key, mass in ev.items():
        atoms = focal_set(key.value)
        if not math.isfinite(mass) or not 0 <= mass <= 1:
            raise ValueError('质量必须是 [0, 1] 内的有限数')
        if mass == 0:
            continue
        if not atoms:
            raise ValueError('闭世界证据的空集质量必须为零')
        focal = Element(atoms)
        result[focal] = result.get(focal, 0.0) + mass
    if not math.isclose(math.fsum(result.values()), 1.0, rel_tol=1e-12):
        raise ValueError('证据总质量必须为 1')
    return result


def conflict_mass(ev1: Evidence, ev2: Evidence) -> float:
    """计算两条闭世界证据合取后落到空集上的质量。

    Args:
        ev1: 第一条证据。
        ev2: 第二条证据。

    Returns:
        float: 冲突质量，完全冲突时为一。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
        1.0
    """
    return conjunctive_rule(_closed(ev1), _closed(ev2)).get(Element(set()), 0.0)


def yager_rule(ev1: Evidence, ev2: Evidence, frame: Optional[object] = None) -> Evidence:
    """将全部冲突质量转给全集，见 Yager（1987），DOI 10.1016/0020-0255(87)90007-7。

    Args:
        ev1: 第一条闭世界证据。
        ev2: 第二条闭世界证据。
        frame: 全集，默认取两源正质量焦元的并集，可显式包含未观测原子。

    Returns:
        Evidence: 转移冲突后的证据。

    Raises:
        ValueError: 质量不合法或全集遗漏原子。
        TypeError: 焦元或全集为排列等非集合容器。

    Examples:
        >>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
        >>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
        1.0
    """
    left, right = _closed(ev1), _closed(ev2)
    observed = set().union(*(key.value for key in left.keys() | right.keys()))
    universe = observed if frame is None else focal_set(frame)
    if not observed <= universe:
        raise ValueError('全集必须覆盖两条证据的所有焦元')
    result = conjunctive_rule(left, right)
    conflict = result.pop(Element(set()), 0.0)
    if conflict:
        key = Element(universe)
        result[key] = result.get(key, 0.0) + conflict
    return result


def dubois_prade_rule(ev1: Evidence, ev2: Evidence) -> Evidence:
    """相容时取交集，冲突时取并集，见 Dubois 与 Prade（1988）。

    论文 DOI 10.1111/j.1467-8640.1988.tb00279.x。

    Args:
        ev1: 第一条闭世界证据。
        ev2: 第二条闭世界证据。

    Returns:
        Evidence: 将各对冲突质量分配至对应并集的证据。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
        >>> dubois_prade_rule(a, b)[Element({1, 2})]
        1.0
    """
    return combine_focals(_closed(ev1), _closed(ev2),
                          lambda left, right: (left & right) or (left | right))


def pcr5_rule(ev1: Evidence, ev2: Evidence) -> Evidence:
    """按二源 PCR5 将每项冲突 xy 依 x 与 y 的比例退回原焦元。

    见 Smarandache 与 Dezert，https://arxiv.org/abs/cs/0408064 。

    Args:
        ev1: 第一条闭世界证据。
        ev2: 第二条闭世界证据。

    Returns:
        Evidence: 保留非空交集质量并逐对重分配冲突后的证据。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
        >>> pcr5_rule(a, b)[Element({1})]
        0.5
    """
    left, right = _closed(ev1), _closed(ev2)
    result = conjunctive_rule(left, right)
    if result.pop(Element(set()), 0.0):
        for first, mass1 in left.items():
            for second, mass2 in right.items():
                if first.value.isdisjoint(second.value):
                    shared = mass1 * mass2 / (mass1 + mass2)
                    result[first] = result.get(first, 0.0) + shared * mass1
                    result[second] = result.get(second, 0.0) + shared * mass2
    return result


def pcr6_rule(*sources: Evidence) -> Evidence:
    """按 PCR6 一次组合所有来源，逐项分摊局部冲突。

    见 Martin 与 Osswald，https://arxiv.org/abs/0806.1797 式 (18)。
    对照 ibelief 1.3.1 的 R/ConflictPCR6.R，这里只枚举正质量焦元组合，
    无需幂集冲突表。交集为空时，各来源按自身质量占该组质量之和的比例
    分得乘积质量。相同焦元的份额累加，不能逐对折叠。

    Args:
        *sources: 至少两条闭世界证据，重复来源分别计数。

    Returns:
        Evidence: 保留非空交集并分摊冲突后的证据。

    Raises:
        ValueError: 来源不足两条或质量违反闭世界约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
        >>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
        True
    """
    if len(sources) < 2:
        raise ValueError('PCR6 至少需要两条证据')
    if len(sources) == 2:
        return pcr5_rule(*sources)
    result = Evidence()
    for combination in product(*(_closed(source).items() for source in sources)):
        intersection = set.intersection(*(focal.value for focal, _ in combination))
        masses = [mass for _, mass in combination]
        joint = math.prod(masses)
        if intersection:
            target = Element(intersection)
            result[target] = result.get(target, 0.0) + joint
        else:
            share = joint / math.fsum(masses)
            for focal, mass in combination:
                result[focal] = result.get(focal, 0.0) + share * mass
    return result


def florea_rule(ev1: Evidence, ev2: Evidence) -> Evidence:
    """用 Florea 对称权重混合析取与非空合取质量。

    见 Florea 等（2009），DOI 10.1016/j.inffus.2008.08.007，具体权重见
    https://arxiv.org/abs/0806.1640 式 (15)–(16)。冲突为 k 时，析取和
    合取系数分别为 k 和 1-k 除以 1-k+k²。ibelief 1.3.1 的 R/DST.R
    规则 7 使用另一组对数权重，清空空集后不保证质量守恒。

    Args:
        ev1: 第一条闭世界证据。
        ev2: 第二条闭世界证据。

    Returns:
        Evidence: 无冲突时取合取，完全冲突时取析取的混合证据。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
        >>> florea_rule(left, right)[Element({1, 2})]
        1.0
    """
    left, right = _closed(ev1), _closed(ev2)
    result = conjunctive_rule(left, right)
    conflict = result.pop(Element(set()), 0.0)
    if not conflict:
        return result
    denominator = 1 - conflict + conflict ** 2
    for focal in result:
        result[focal] *= (1 - conflict) / denominator
    for focal, mass in disjunctive_rule(left, right).items():
        result[focal] = result.get(focal, 0.0) + mass * conflict / denominator
    return result


def mean_rule(*sources: Evidence) -> Evidence:
    """逐焦元计算闭世界证据的算术平均，缺失质量按零计。

    对照 ibelief 1.3.1 的 R/DST.R 规则 12，这里合并同义焦元，
    仅遍历稀疏证据中出现的正质量项。

    Args:
        *sources: 至少一条闭世界证据，重复来源分别计数。

    Returns:
        Evidence: 各焦元质量之和除以来源数得到的新证据。

    Raises:
        ValueError: 无来源或输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
        1.0
    """
    if not sources:
        raise ValueError('算术平均至少需要一条证据')
    result = Evidence()
    for source in sources:
        for focal, mass in _closed(source).items():
            result[focal] = result.get(focal, 0.0) + mass
    for focal in result:
        result[focal] /= len(sources)
    return result


def jousselme_distance(ev1: Evidence, ev2: Evidence) -> float:
    """计算以交并比为核的 Jousselme 距离，仅遍历两源出现的焦元。

    见 Jousselme 等（2001），DOI 10.1016/S1566-2535(01)00026-4。

    Args:
        ev1: 第一条闭世界证据。
        ev2: 第二条闭世界证据。

    Returns:
        float: 质量差向量的核二次型除以二后开平方。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    Examples:
        >>> a = Evidence({Element(1): 1.0})
        >>> jousselme_distance(a, a)
        0.0
    """
    left, right = _closed(ev1), _closed(ev2)
    delta = [(key.value, left.get(key, 0.0) - right.get(key, 0.0))
             for key in left.keys() | right.keys()]
    quadratic = math.fsum(diff1 * diff2 * len(first & second) / len(first | second)
                          for first, diff1 in delta for second, diff2 in delta)
    return math.sqrt(max(0.0, quadratic / 2))


def conditioning(ev: Evidence, event: object) -> Evidence:
    """对确定事件做归一化 Dempster 条件化。

    Args:
        ev: 待更新的闭世界证据。
        event: 非空条件事件，可用集合、标量或包装它们的 Element 表示。

    Returns:
        Evidence: 与事件求交后按剩余质量归一化的证据。

    Raises:
        ValueError: 质量不合法、事件为空或与证据完全冲突。
        TypeError: 焦元或事件为排列等非集合容器。

    Examples:
        >>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
        1.0
    """
    atoms = focal_set(event)
    if not atoms:
        raise ValueError('条件事件不能为空集')
    return ds_rule(_closed(ev), Evidence({Element(atoms): 1.0}))
