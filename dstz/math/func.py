r"""证据理论中的信任函数 Bel、似然函数 Pl 与公共函数 Q。

三个查询都遍历一次质量分配 `ev`，按集合关系累加非空焦元的质量。
本包约定 $\mathrm{Bel}(\varnothing)=\mathrm{Pl}(\varnothing)=0$。
当总质量为 1 时，$Q(\varnothing)=1-m(\varnothing)$。
查询不校验总质量，也不重新分配冲突。

集合运算前统一用 `atom_set` 归一化：`Element.value` 为 `str`/`bytes` 等标量时
视作单元素原子，为 `set`/`tuple` 等容器时取其成员集合。这条约定让
`simple_space` 产出的标量原子与 `powerset` 产出的集合焦元走同一条计算路径；代价是
RPS 的有序焦元（`tuple`）会被展平成集合、顺序被忽略，需要保序语义时应改用
`dstz.evpiece.dual.rps_left_rule` 等专用算子。
"""

from dstz.core.atom import Element, atom_set
from dstz.core.distribution import Evidence


def pl(element: Element, ev: Evidence):
    r"""计算假设 $A$ 的似然度，累加所有与它相容的焦元质量。

    设焦元 $B$ 的质量为 $m(B)$。只要与 $A$ 共享至少一个原子，
    就计入 $B$ 的全部质量。空集与任何假设都没有交集。

    $$
    \mathrm{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
    $$

    Usage:
        估计候选类别能获得的支持上限

        筛选候选类别时，把想保留的类别单独组成集合，查看还有多少质量与它相容。
        例中有 0.4 的质量只支持 A，其余 0.6 在 A 和 B 之间尚未确定，所以 B 最多能获得 0.6。
        若要看已经明确支持 B 的份额，再对同一集合查询信任度。

    Args:
        element: 假设 $A$。标量视为单原子，容器取成员集合，忽略排列顺序。
        ev: 以 `Element` 为键的质量分配。通常质量在 `[0, 1]` 内且总和为 1，
            查询时不校验或归一化。

    Returns:
        (float | int): 似然度标量。没有相交焦元时返回整数 `0`，包括 $A=\varnothing$ 的情况。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        集合转换遵循 `dstz/core/atom.py @ v0.0.8` 的 `atom_set`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.math.func import pl
        >>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
        >>> round(pl(Element({'B'}), ev), 12)
        0.6
    """
    hypothesis = atom_set(element.value)
    res = 0
    for key in ev:
        focal = atom_set(key.value)
        if focal and not focal.isdisjoint(hypothesis):
            res += ev[key]
    return res


def q(element: Element, ev: Evidence):
    r"""计算公共函数，累加所有包含假设 $A$ 的非空焦元质量。

    设焦元 $B$ 的质量为 $m(B)$。本包排除空焦元，即使查询的假设为空集也如此。

    $$
    Q(A)=\sum_{\substack{B\supseteq A\\B\ne\varnothing}}m(B).
    $$

    Usage:
        查找同时保留多个候选类别的证据

        想知道有多少证据仍同时容许 A 和 B，就把两者放进同一个查询集合。
        第一个例子里只有覆盖两类的焦元符合条件，因此得到 0.6。
        第二个例子用空集查询所有非空焦元，得到 0.75，余下的 0.25 是已分给空集的质量。

    Args:
        element: 假设 $A$。标量视为单原子，容器取成员集合，忽略排列顺序。
        ev: 以 `Element` 为键的质量分配。通常质量在 `[0, 1]` 内且总和为 1，
            查询时不校验或归一化。

    Returns:
        (float | int): 公共函数值。没有符合条件的焦元时返回整数 `0`。总质量为 1 时，
            $Q(\varnothing)=1-m(\varnothing)$。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        排除空焦元是 `dstz/math/func.py @ v0.0.8` 对开放世界输入的约定。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.math.func import q
        >>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
        >>> round(q(Element({'A', 'B'}), ev), 12)
        0.6
        >>> empty = Element(set())
        >>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
        0.75
    """
    hypothesis = atom_set(element.value)
    res = 0
    for key in ev:
        focal = atom_set(key.value)
        if focal and hypothesis.issubset(focal):
            res += ev[key]
    return res


def bel(element: Element, ev: Evidence):
    r"""计算假设 $A$ 的信任度，只累加完全支持该假设的非空焦元质量。

    设焦元 $B$ 的质量为 $m(B)$。只要 $B$ 含有 $A$ 以外的原子，就不计入其质量。

    $$
    \mathrm{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
    $$

    Usage:
        核对单个类别已获得的明确支持

        若决策要求至少有一半质量明确支持 A，就只把 A 放进查询集合。
        例中有 0.6 的质量也允许 B，能明确归给 A 的只有 0.4，尚未达到决策要求。
        此时可以保留两个候选类别，等待更多证据。

    Args:
        element: 假设 $A$。标量视为单原子，容器取成员集合，忽略排列顺序。
        ev: 以 `Element` 为键的质量分配。通常质量在 `[0, 1]` 内且总和为 1，
            查询时不校验或归一化。

    Returns:
        (float | int): 信任度标量。没有符合条件的焦元时返回整数 `0`，包括 $A=\varnothing$ 的情况。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        `dstz/math/func.py @ v0.0.8` 允许输入带空集质量，求和时排除该项。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.math.func import bel
        >>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
        >>> round(bel(Element({'A'}), ev), 12)
        0.4
    """
    hypothesis = atom_set(element.value)
    res = 0
    for key in ev:
        focal = atom_set(key.value)
        if focal and focal.issubset(hypothesis):
            res += ev[key]
    return res
