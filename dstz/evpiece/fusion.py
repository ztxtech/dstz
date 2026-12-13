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
    r"""校验闭世界质量并合并同义焦元，忽略零质量项。

    标量与相应的单元素集合合并，检查总和时相对容差为 $10^{-12}$。

    $$
    m(\varnothing)=0,\qquad 0\le m(A)\le 1,\qquad \sum_A m(A)=1
    $$

    Usage:
        在融合前核对闭世界证据的格式

        导入分类报告时，先确认所有可能类别都在框架内，空集没有正质量。
        例中用标量 1 输入，再用单元素集合查询，仍能读出 1.0。
        若原报告给空集分了质量，应先弄清这部分质量代表什么，再决定是否采用闭世界规则。

    Args:
        ev (Evidence): 待检查的集合或标量单点证据，空集只能取零质量。

    Returns:
        Evidence: 仅含正质量集合焦元的新证据。

    Raises:
        ValueError: 质量非有限、越界、总和不为一或空集有正质量。
        TypeError: 焦元为排列等非集合容器。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        本包 `dstz/evpiece/fusion.py @ v0.0.8` 统一单点写法，避免重复计算同一焦元。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import _closed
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
    r"""计算两条闭世界证据合取后落到空集上的质量。

    $$
    K=\sum_{A\cap B=\varnothing}m_1(A)m_2(B)
    $$

    Usage:
        检查两个来源是否完全互相排斥

        选归一化组合之前，先对齐类别编码并计算冲突量。
        例中一个来源只认类别 1，另一个只认类别 2，返回 1.0 表示没有相容的质量。
        此时归一化合取没有可用分母，可回查观测或明确选择保留冲突的规则。

    Args:
        ev1 (Evidence): 第一条闭世界证据，质量非负、总和为 1，空集质量为零。
        ev2 (Evidence): 同一框架上的第二条闭世界证据，质量要求相同。

    Returns:
        float: 冲突质量 $K$，完全冲突时为 1，完全相容时为 0。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Dempster（1967），DOI 10.1214/aoms/1177698950。
        本包返回归一化前的空集质量，未取对数。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import conflict_mass
        >>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
        1.0
    """
    return conjunctive_rule(_closed(ev1), _closed(ev2)).get(Element(set()), 0.0)


def yager_rule(ev1: Evidence, ev2: Evidence, frame: Optional[object] = None) -> Evidence:
    r"""用 Yager 规则将全部冲突质量转给全集。

    令 $m_{\land}$ 为未归一化合取质量，$K=m_{\land}(\varnothing)$，全集为 $\Omega$。

    $$
    m_Y(C)=m_{\land}(C)+K\,\mathbf{1}_{C=\Omega},\qquad C\ne\varnothing
    $$

    Usage:
        把无法调和的判断退回全部候选

        若报告发生矛盾时希望重新考虑所有类别，请传入完整框架，包括两份报告都没有提及的类别。
        例中类别 1 与 2 完全冲突，所以包含 1、2、3 的全集得到 1.0。
        若省略框架，类别 3 就不会出现在结果中。

    Args:
        ev1 (Evidence): 第一条闭世界证据，质量非负、总和为 1，空集质量为零。
        ev2 (Evidence): 第二条闭世界证据，质量要求相同。
        frame (Optional[object]): 默认 `None`，取两源正质量焦元的并集。显式给出的
            集合、标量或其 `Element` 须覆盖该并集，可包含未观测原子。

    Returns:
        Evidence: 转移冲突后的证据。

    Raises:
        ValueError: 质量不合法或全集遗漏原子。
        TypeError: 焦元或全集为排列等非集合容器。

    References:
        Yager（1987），DOI 10.1016/0020-0255(87)90007-7。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import yager_rule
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
    r"""按 Dubois–Prade 规则，相容时取交集，冲突时取并集。

    $$
    m(C)=\sum_{A\cap B=C}m_1(A)m_2(B)
    +\sum_{\substack{A\cap B=\varnothing\\A\cup B=C}}m_1(A)m_2(B),
    \qquad C\ne\varnothing
    $$

    Usage:
        把分歧限制在发生冲突的候选之间

        两份报告都能缩小候选范围，但对具体类别判断不同时，可以保留这对报告提出的所有选项。
        例中类别 1 和 2 互斥，它们组成的集合得到 1.0。
        即使目录里还有类别 3，这一对冲突也不会把它带入候选。

    Args:
        ev1 (Evidence): 第一条闭世界证据，质量非负、总和为 1，空集质量为零。
        ev2 (Evidence): 第二条闭世界证据，质量要求相同。

    Returns:
        Evidence: 将各对冲突质量分配至对应并集的证据。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Dubois 与 Prade（1988），DOI 10.1111/j.1467-8640.1988.tb00279.x。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import dubois_prade_rule
        >>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
        >>> dubois_prade_rule(a, b)[Element({1, 2})]
        1.0
    """
    return combine_focals(_closed(ev1), _closed(ev2),
                          lambda left, right: (left & right) or (left | right))


def pcr5_rule(ev1: Evidence, ev2: Evidence) -> Evidence:
    r"""按二源 PCR5 将每项冲突依两侧质量的比例退回原焦元。

    对每对不相交的正质量焦元 $A,B$，令 $x=m_1(A)$、$y=m_2(B)$。
    把下列两份增量加到非空合取结果上。

    $$
    \Delta m(A)=\frac{x^2y}{x+y},\qquad \Delta m(B)=\frac{xy^2}{x+y}
    $$

    Usage:
        将两份报告的冲突按原支持度分回

        希望争议质量回到原来的判断上时，保留每个来源给各焦元的原始质量。
        示例两侧分别以 1.0 支持不同类别，双方权重相同，因此类别 1 分得 0.5，
        另一半分给类别 2。若有三个以上来源同时参与，应一次传给多源规则。

    Args:
        ev1 (Evidence): 第一条闭世界证据，质量非负、总和为 1，空集质量为零。
        ev2 (Evidence): 第二条闭世界证据，质量要求相同。

    Returns:
        Evidence: 保留非空交集质量并逐对重分配冲突后的证据。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Smarandache 与 Dezert（2005），[Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064v3)，二源 PCR5。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import pcr5_rule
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
    r"""按 PCR6 一次组合所有来源，逐项分摊局部冲突。

    每源选一个正质量焦元 $A_i$，令 $x_i=m_i(A_i)$。交集非空时把乘积质量
    赋给交集。交集为空时，各来源分得下式的份额，相同焦元的份额相加。

    $$
    \Delta m_i=\frac{x_i}{\sum_j x_j}\prod_j x_j
    $$

    两源时等价于 PCR5。三源以上直接枚举组合，逐对合并通常会改变结果。

    Usage:
        一次处理多份互相冲突的分类报告

        把所有要计入的来源一起传入，避免逐对融合改变分摊结果。
        示例中两份报告只支持类别 1，另一份只支持类别 2，因此前者得到三分之二，
        比较结果为 True。重复传入同一份报告也会多计一份，使用前要排查重复记录。

    Args:
        *sources (Evidence): 至少两条闭世界证据，每条质量非负、总和为 1，
            空集质量为零。重复来源分别计数。

    Returns:
        Evidence: 保留非空交集并分摊冲突后的证据。

    Raises:
        ValueError: 来源不足两条或质量违反闭世界约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Martin 与 Osswald（2008 年预印本），[A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797)，式 (18)。
        对照 ibelief 1.3.1 的 `R/ConflictPCR6.R`，本包只枚举正质量项。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import pcr6_rule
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
    r"""用 Florea 对称权重混合析取与非空合取质量。

    设 $m_{\land}$ 为未归一化合取，$m_{\lor}$ 为析取，冲突量为 $K=m_{\land}(\varnothing)$。

    $$
    m(C)=\frac{(1-K)m_{\land}(C)+K m_{\lor}(C)}{1-K+K^2},\qquad C\ne\varnothing
    $$

    Usage:
        依据冲突程度调节交集和并集的权重

        希望报告一致时保留共同判断、分歧较大时放宽候选范围，可用这条规则。
        示例中两份报告完全冲突，交集部分权重降到零，类别 1 和 2 的并集得到 1.0。
        若下游必须选出单个类别，还需另选决策准则。

    Args:
        ev1 (Evidence): 第一条闭世界证据，质量非负、总和为 1，空集质量为零。
        ev2 (Evidence): 第二条闭世界证据，质量要求相同。

    Returns:
        Evidence: 无冲突时取合取，完全冲突时取析取的混合证据。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Florea 等（2009），DOI 10.1016/j.inffus.2008.08.007。
        对称权重见 [Martin 与 Osswald（2008 年预印本）式 (15)–(16)](https://arxiv.org/abs/0806.1640)。
        ibelief 1.3.1 的 `R/DST.R` 规则 7 使用另一组对数权重。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import florea_rule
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
    r"""逐焦元计算闭世界证据的算术平均，缺失质量按零计。

    $$
    \bar m(A)=\frac{1}{n}\sum_{i=1}^{n}m_i(A)
    $$

    Usage:
        给多份分类报告建立等权平均基线

        对齐各份报告的类别后，把每个来源传入一次，某来源缺少的焦元按零计。
        示例只给一份报告，所以类别 1 的质量仍为 1.0，可以据此核对键的写法。
        如果再加入一份只支持类别 2 的报告，两个类别就各占一半。

    Args:
        *sources (Evidence): 至少一条闭世界证据，每条质量非负、总和为 1，
            空集质量为零。重复来源分别计数。

    Returns:
        Evidence: 各焦元质量之和除以来源数得到的新证据。

    Raises:
        ValueError: 无来源或输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Murphy（2000），DOI 10.1016/S0167-9236(99)00084-6。本函数只做算术平均，
        不再对均值重复应用 Dempster 规则。
        对照 [ibelief](https://cran.r-project.org/package=ibelief) 1.3.1 的 `R/DST.R`
        规则 12。本包合并同义焦元，仅累加正质量项。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import mean_rule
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
    r"""计算以交并比为核的 Jousselme 距离，仅遍历两源出现的焦元。

    令 $\Delta(A)=m_1(A)-m_2(A)$。对出现过的非空焦元求和，缺失质量按零计。

    $$
    d_J(m_1,m_2)=\sqrt{\frac12\sum_{A,B}\Delta(A)\Delta(B)\frac{|A\cap B|}{|A\cup B|}}
    $$

    Usage:
        衡量两份含复合类别的报告差异

        比较两种方法的输出时，保留复合焦元并统一类别标识，这样有重叠的集合会体现出相似性。
        例中同一份报告与自身的距离为 0.0，可作为一致性检查。
        比较多份报告时，可按距离从小到大找出最接近参考报告的结果。

    Args:
        ev1 (Evidence): 第一条闭世界证据，质量非负、总和为 1，空集质量为零。
        ev2 (Evidence): 第二条闭世界证据，质量要求相同。

    Returns:
        float: 质量差向量的核二次型除以二后开平方。

    Raises:
        ValueError: 输入违反闭世界质量约束。
        TypeError: 焦元为排列等非集合容器。

    References:
        Jousselme 等（2001），DOI 10.1016/S1566-2535(01)00026-4。
        本包在开平方前将负的舍入误差截为零。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import jousselme_distance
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
    r"""对确定事件做归一化 Dempster 条件化。

    设条件事件为 $E$，保留与它相交的焦元，按相容总质量归一化。

    $$
    m(C\mid E)=\frac{\sum_{A\cap E=C}m(A)}{\sum_{A\cap E\ne\varnothing}m(A)},
    \qquad C\ne\varnothing
    $$

    Usage:
        用已确认的条件缩小候选集合

        只有在新信息可以当作确定事实时，才把它作为条件事件。
        例中原报告允许 1 或 2，确认事件为 1 后，单点 1 的质量变成 1.0。
        如果条件和所有正质量焦元都不相交，应回查条件来源，无法直接归一化。

    Args:
        ev (Evidence): 待更新的闭世界证据，质量非负、总和为 1，空集质量为零。
        event (object): 非空条件事件，可用集合、标量或包装它们的 `Element` 表示。

    Returns:
        Evidence: 与事件求交后按剩余质量归一化的证据。

    Raises:
        ValueError: 质量不合法、事件为空或与证据完全冲突。
        TypeError: 焦元或事件为排列等非集合容器。

    References:
        Dempster（1967），DOI 10.1214/aoms/1177698950。
        本包将条件事件写成单位质量证据，交给 `dstz/evpiece/dual.py @ v0.0.8` 的 `ds_rule`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.fusion import conditioning
        >>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
        1.0
    """
    atoms = focal_set(event)
    if not atoms:
        raise ValueError('条件事件不能为空集')
    return ds_rule(_closed(ev), Evidence({Element(atoms): 1.0}))
