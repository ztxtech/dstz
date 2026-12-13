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
    """逐焦元计算集合像，累加投到同一集合的质量。

    Args:
        ev: 总质量为一的有限证据，允许标量单点。
        image: 把原子集合映到目标集合的函数。

    Returns:
        Evidence: 新建的集合焦元证据，省略零质量项。

    Raises:
        TypeError: 焦元为排列或其他不支持的容器。
        ValueError: 质量不合法或焦元不在映射定义域内。

    Examples:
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

    Args:
        mapping: 粗原子到非空细原子集合的映射。

    Returns:
        dict: 细原子及其唯一所属的粗原子。

    Raises:
        TypeError: 未提供映射或块不是集合。
        ValueError: 划分为空、含空块或块相交。

    Examples:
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
    """将粗焦元替换为其各原子对应的细分块之并。

    Args:
        ev: 粗框架证据。
        mapping: 粗原子到非空互斥集合的映射，键定义粗框架，值的并定义细框架。

    Returns:
        Evidence: 细框架上的新证据，整块继承原质量。

    Raises:
        TypeError: 映射、块或焦元类型错误。
        ValueError: 划分或质量无效，或遗漏粗原子。

    Examples:
        >>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
        1.0
    """
    _owners(mapping)

    def expand(atoms: set) -> set:
        """合并粗焦元选中的细分块。

        Args:
            atoms: 粗原子集合。

        Returns:
            set: 细原子集合。

        Raises:
            ValueError: 映射未覆盖粗焦元。

        Examples:
            >>> expand({'a'}) == {1, 2}
            True
        """
        if not atoms <= mapping.keys():
            raise ValueError('映射未覆盖粗原子')
        return {fine for atom in atoms for fine in mapping[atom]}

    return _transform(ev, expand)


def coarsening(ev: Evidence, mapping: Mapping) -> Evidence:
    """将细焦元投到所有与它相交的粗分块。

    Args:
        ev: 细框架证据。
        mapping: 与细化同向的粗原子到细原子集合的映射。

    Returns:
        Evidence: 汇总重复投影后的粗框架证据。

    Raises:
        TypeError: 映射、块或焦元类型错误。
        ValueError: 划分或质量无效，或遗漏细原子。

    Examples:
        >>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
        1.0
    """
    owners = _owners(mapping)
    try:
        return _transform(ev, lambda atoms: {owners[atom] for atom in atoms})
    except KeyError as error:
        raise ValueError('映射未覆盖细原子') from error


def vacuous_extension(ev: Evidence, other_frame: set, axis: int = 0) -> Evidence:
    """将每个焦元与另一框架作笛卡尔积，保留整根柱的质量。

    Args:
        ev: 已知坐标上的证据。
        other_frame: 另一坐标的非空全集，接受 set 或 frozenset。
        axis: 已知坐标的位置，默认 0 表示左侧，1 表示右侧。

    Returns:
        Evidence: 焦元为二元组集合的新证据。

    Raises:
        TypeError: 框架或焦元类型错误。
        ValueError: 框架为空、质量或坐标无效。

    Examples:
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
    """将积空间的每个焦元投影到保留的坐标。

    Args:
        ev: 焦元为二元组集合的联合证据。
        axis: 保留的坐标，默认 0 表示左侧，1 表示右侧。

    Returns:
        Evidence: 同一投影的质量相加后的边缘证据。

    Raises:
        TypeError: 焦元不是二元组的集合。
        ValueError: 质量或坐标无效。

    Examples:
        >>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
        1.0
    """
    if type(axis) is not int or axis not in (0, 1):
        raise ValueError('坐标必须为 0 或 1')

    def project(atoms: set) -> set:
        """提取二元组中指定位置的分量。

        Args:
            atoms: 积框架原子集合。

        Returns:
            set: 去重后的坐标值集合。

        Raises:
            TypeError: 存在非二元组原子。

        Examples:
            >>> project({('a', 1)}) == {'a'}
            True
        """
        if any(not isinstance(atom, tuple) or len(atom) != 2 for atom in atoms):
            raise TypeError('积框架焦元必须是二元组的集合')
        return {atom[axis] for atom in atoms}

    return _transform(ev, project)
