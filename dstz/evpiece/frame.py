"""有限 DST 框架变换，保留空集质量，合并同像焦元，不改变输入。

细化与粗化见 Shafer (1976), A Mathematical Theory of Evidence，第 6 章。
柱状延拓和投影参照 CRAN dst 1.8.0 的 R/extmin.R 与 R/elim.R，
https://cran.r-project.org/package=dst 。这里直接对集合运算，独立实现二元情形。
"""

import math
from collections.abc import Callable, Mapping
from itertools import product

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set


def _transform(ev: Evidence, image: Callable[[set], set]) -> Evidence:
    r"""逐焦元计算集合像，累加投到同一集合的质量。

    给定集合映射 $f$，每个焦元的质量完整地转给它的像。

    $$
    m'(B)=\sum_{A:\,f(A)=B}m(A)
    $$

    Usage:
        在变换前统一单点焦元的写法

        处理混用标量和集合的数据时，可先用集合构造器作为映射。
        例中标量 1 变成仅含 1 的集合，查到的质量仍为 1.0。
        换成自己的映射时要覆盖所有键，零质量项也会经过映射检查。

    Args:
        ev (Evidence): 集合或标量单点证据，质量在 $[0,1]$ 内且总和为 1，允许空集。
        image (Callable[[set], set]): 把原子集合映到目标集合的函数，也会处理零质量键。

    Returns:
        Evidence: 新建的集合焦元证据，省略零质量项。

    Raises:
        TypeError: 焦元为排列或其他不支持的容器。
        ValueError: 质量不合法或焦元不在映射定义域内。

    References:
        本包 `dstz/evpiece/frame.py @ v0.0.8` 的 `refinement` 和 `coarsening`
        共用此映射，合并同像焦元以保持总质量。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.frame import _transform
        >>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
        1.0
    """
    result = Evidence()
    for key, mass in ev.items():
        if not isinstance(key, Element):
            raise TypeError('焦元必须为 Element')
        if not 0 <= mass <= 1:
            raise ValueError('质量必须在 [0, 1] 内')
        target = Element(image(focal_set(key.value)))
        if mass:
            result[target] = result.get(target, 0.0) + mass
    if not math.isclose(math.fsum(ev.values()), 1.0, rel_tol=1e-12):
        raise ValueError('总质量必须为一')
    return result


def _owners(mapping: Mapping) -> dict:
    """检查划分并建立从细原子到粗原子的反查表。

    Usage:
        检查细分类别是否只有一个归属

        汇总细分类别前，先按粗类别列出各自包含的细类别。
        例中反查表把细类别 1 指回粗类别 a，后续可直接据此归类。
        如果两个粗类别都列入了 1，先修正这份划分再做粗化。

    Args:
        mapping (Mapping): 非空映射，粗原子对应非空且两两不相交的 `set` 或 `frozenset`。

    Returns:
        dict: 细原子及其唯一所属的粗原子。

    Raises:
        TypeError: 未提供映射或块不是集合。
        ValueError: 划分为空、含空块或块相交。

    References:
        Shafer（1976）第 6 章，DOI 10.1515/9780691214696-008。
        本包 `dstz/evpiece/frame.py @ v0.0.8` 用反查表检查分块重叠并供粗化查询。

    Examples:
        >>> from dstz.evpiece.frame import _owners
        >>> _owners({'a': {1}})
        {1: 'a'}
    """
    if not isinstance(mapping, Mapping):
        raise TypeError('划分必须是映射')
    if not mapping:
        raise ValueError('划分不能为空')
    owners = {}
    for coarse, block in mapping.items():
        if not isinstance(block, (set, frozenset)):
            raise TypeError('细原子块必须是集合')
        if not block or not block.isdisjoint(owners):
            raise ValueError('细原子块必须非空且两两不相交')
        owners.update(dict.fromkeys(block, coarse))
    return owners


def refinement(ev: Evidence, mapping: Mapping) -> Evidence:
    r"""将粗焦元替换为其各原子对应的细分块之并。

    设 $R(a)$ 为粗原子 $a$ 对应的细分块，原质量整体转入并集。

    $$
    m_{\mathrm{fine}}\left(\bigcup_{a\in A}R(a)\right)=m_{\mathrm{coarse}}(A)
    $$

    Usage:
        将粗分类报告映射到细分类目录

        老报告只给出了大类 a，新目录把它分成 1 和 2 时，为 a 提供这两个子类组成的块。
        示例中 1.0 留在整个块上，表示只知道二者之一成立。
        后续可以与细分类证据合并，无须自行给两个子类各分一半。

    Args:
        ev (Evidence): 粗框架上的集合或标量证据，质量非负、总和为 1，允许空集。
        mapping (Mapping): 覆盖全部粗原子的非空映射，各值为非空且两两互斥的
            `set` 或 `frozenset`，它们的并集定义细框架。

    Returns:
        Evidence: 细框架上的新证据，整块继承原质量。

    Raises:
        TypeError: 映射、块或焦元类型错误。
        ValueError: 划分或质量无效，或遗漏粗原子。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，第 6 章，
        DOI 10.1515/9780691214696-008。空集质量按本包约定保留。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.frame import refinement
        >>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
        1.0
    """
    _owners(mapping)

    def expand(atoms: set) -> set:
        r"""合并粗焦元选中的细分块。

        $$
        R(A)=\bigcup_{a\in A}R(a)
        $$

        Usage:
            核对粗焦元展开后包含哪些子类

            排查细化结果漏项时，通过外层细化函数传入一个只含 a 的焦元及其分块。
            示例返回 True，说明展开后的同一集合里既有 1 也有 2。
            若原焦元含多个大类，预期结果要取所有对应分块的并集。

        Args:
            atoms (set): 粗原子集合，可为空。各原子必须是外层 `mapping` 的键。

        Returns:
            set: 细原子集合。

        Raises:
            ValueError: 映射未覆盖粗焦元。

        References:
            Shafer（1976），DOI 10.1515/9780691214696-008。
            本包 `dstz/evpiece/frame.py @ v0.0.8` 的 `refinement` 将 `expand` 传给 `_transform`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> from dstz.core.distribution import Evidence
            >>> from dstz.evpiece.frame import refinement
            >>> source = Evidence({Element({'a'}): 1.0})
            >>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
            True
        """
        if not atoms <= mapping.keys():
            raise ValueError('映射未覆盖粗原子')
        return {fine for atom in atoms for fine in mapping[atom]}

    return _transform(ev, expand)


def coarsening(ev: Evidence, mapping: Mapping) -> Evidence:
    r"""将细焦元投到所有与它相交的粗分块。

    设 $R(a)$ 为粗原子 $a$ 对应的细分块。把投到同一粗焦元的质量相加。

    $$
    C(B)=\{a:R(a)\cap B\ne\varnothing\}
    $$

    $$
    m_{\mathrm{coarse}}(A)=\sum_{B:\,C(B)=A}m_{\mathrm{fine}}(B)
    $$

    Usage:
        将细分类预测汇总为大类证据

        汇报大类结果时，沿用细化时的目录，把大类写作键、子类集合写作值。
        例中细类别 1 已经能确定属于 a，所以大类 a 得到 1.0。
        如果一个焦元跨越两个大类，质量会保留在这两个大类组成的集合上。

    Args:
        ev (Evidence): 细框架上的集合或标量证据，质量非负、总和为 1，允许空集。
        mapping (Mapping): 粗原子到细分块的非空映射。各块为非空且两两互斥的
            `set` 或 `frozenset`，并集须覆盖输入的全部细原子。

    Returns:
        Evidence: 汇总重复投影后的粗框架证据。

    Raises:
        TypeError: 映射、块或焦元类型错误。
        ValueError: 划分或质量无效，或遗漏细原子。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，第 6 章，
        DOI 10.1515/9780691214696-008。空集质量按本包约定保留。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.frame import coarsening
        >>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
        1.0
    """
    owners = _owners(mapping)
    try:
        return _transform(ev, lambda atoms: {owners[atom] for atom in atoms})
    except KeyError as error:
        raise ValueError('映射未覆盖细原子') from error


def vacuous_extension(ev: Evidence, other_frame: set, axis: int = 0) -> Evidence:
    r"""将每个焦元与另一框架作笛卡尔积，保留整根柱的质量。

    设另一框架为 $Y$。已知坐标在左时有下式，在右时交换两个因子。

    $$
    m^{\uparrow}(A\times Y)=m(A)
    $$

    Usage:
        给单变量报告补上未知的另一维

        想把一份单变量报告和联合报告合并时，先列出另一维所有可能取值，并对齐列顺序。
        例中已知值 a 在左，右侧只有 1，因此二元组组成的单点集合得到 1.0。
        右侧若还有其他取值，应把它们都列入全集，整组可能组合共用原质量。

    Args:
        ev (Evidence): 已知坐标的集合或标量证据，质量非负、总和为 1，允许空集。
        other_frame (set): 另一坐标的非空全集，也接受 `frozenset`。
        axis (int): 已知坐标的位置，默认 `0` 表示左侧，`1` 表示右侧，不接受布尔值。

    Returns:
        Evidence: 焦元为二元组集合的新证据。

    Raises:
        TypeError: 框架或焦元类型错误。
        ValueError: 框架为空、质量或坐标无效。

    References:
        Shafer（1976），DOI 10.1515/9780691214696-008。
        参照 [CRAN dst](https://cran.r-project.org/package=dst) 1.8.0 的 `R/extmin.R`，
        本包限定为二元积框架。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.frame import vacuous_extension
        >>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
        1.0
    """
    if not isinstance(other_frame, (set, frozenset)):
        raise TypeError('另一框架必须为集合')
    if not other_frame:
        raise ValueError('另一框架不能为空')
    if type(axis) is not int or axis not in (0, 1):
        raise ValueError('坐标必须为 0 或 1')
    if axis == 0:
        return _transform(ev, lambda atoms: set(product(atoms, other_frame)))
    return _transform(ev, lambda atoms: set(product(other_frame, atoms)))


def marginalization(ev: Evidence, axis: int = 0) -> Evidence:
    r"""将积空间的每个焦元投影到保留的坐标。

    令 $\pi_i$ 取出每行的第 $i$ 个坐标并去重。空集的投影仍为空集。

    $$
    m^{\downarrow i}(B)=\sum_{A:\,\pi_i(A)=B}m(A)
    $$

    Usage:
        从两列联合记录提取一列证据

        联合记录要把二元组放在集合里，再指定想保留的列。
        示例保留左列，所以 a 所在的单点集合得到 1.0。若关心右列，改选坐标 1，
        再用右列的取值查询结果。

    Args:
        ev (Evidence): 焦元为二元组集合的联合证据，质量非负、总和为 1，允许空集。
        axis (int): 保留的坐标，默认 `0` 表示左侧，`1` 表示右侧，不接受布尔值。

    Returns:
        Evidence: 同一投影的质量相加后的边缘证据。

    Raises:
        TypeError: 焦元不是二元组的集合。
        ValueError: 质量或坐标无效。

    References:
        Shafer（1976），DOI 10.1515/9780691214696-008。
        参照 [CRAN dst](https://cran.r-project.org/package=dst) 1.8.0 的 `R/elim.R`，
        本包按二元组下标指定保留列。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.frame import marginalization
        >>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
        1.0
    """
    if type(axis) is not int or axis not in (0, 1):
        raise ValueError('坐标必须为 0 或 1')

    def project(atoms: set) -> set:
        r"""提取二元组中外层 `axis` 指定的分量。

        $$
        \pi_i(A)=\{x_i:(x_0,x_1)\in A\}
        $$

        Usage:
            判断多行投影后是否正确去重

            通过外层边缘化函数传入两行左列相同、右列不同的数据，保留左列。
            示例比较得到 True，说明两行投影后只剩一个 a。
            两行原本属于同一焦元，因此只应计入一次该焦元的质量。

        Args:
            atoms (set): 积框架的二元组集合，允许空集。

        Returns:
            set: 去重后的坐标值集合。

        Raises:
            TypeError: 存在非二元组原子。

        References:
            本包 `dstz/evpiece/frame.py @ v0.0.8` 的 `marginalization` 用 `project`
            检查行宽，再由 `_transform` 累加投影质量。

        Examples:
            >>> from dstz.core.atom import Element
            >>> from dstz.core.distribution import Evidence
            >>> from dstz.evpiece.frame import marginalization
            >>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
            >>> next(iter(marginalization(source, axis=0))).value == {'a'}
            True
        """
        if any(not isinstance(atom, tuple) or len(atom) != 2 for atom in atoms):
            raise TypeError('积框架焦元必须是二元组的集合')
        return {atom[axis] for atom in atoms}

    return _transform(ev, project)
