"""闭世界证据融合的手算样例和边界。"""

import math
from itertools import permutations

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.fusion import (
    conditioning, conflict_mass, dubois_prade_rule, florea_rule, jousselme_distance,
    mean_rule, pcr5_rule, pcr6_rule, yager_rule,
)


def test_conflict_destinations() -> None:
    """验证三原子全集与局部并集接收冲突质量的差别。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_conflict_destinations()
    """
    first, second = Element({'A'}), Element({'B'})
    union, frame = Element({'A', 'B'}), Element({'A', 'B', 'C'})
    left = Evidence({Element('A'): 0.6, frame: 0.4})
    right = Evidence({second: 0.3, frame: 0.7})
    assert conflict_mass(left, right) == pytest.approx(0.18)
    assert yager_rule(left, right) == pytest.approx({first: 0.42, second: 0.12, frame: 0.46})
    assert dubois_prade_rule(left, right) == pytest.approx(
        {first: 0.42, second: 0.12, union: 0.18, frame: 0.28})
    # PCR5 文献的二源算例将 0.18 按 2:1 分配，这里在全集中加入 C。
    assert pcr5_rule(left, right) == pytest.approx({first: 0.54, second: 0.18, frame: 0.28})
    assert pcr6_rule(left, right) == pcr5_rule(left, right)
    assert left == {Element('A'): 0.6, frame: 0.4}


def test_total_conflict() -> None:
    """验证完全冲突时各规则以及显式全集的行为。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_total_conflict()
    """
    left = Evidence({Element('AB'): 0.4, Element({'AB'}): 0.6, Element(set()): 0.0})
    right = Evidence({Element(2): 1.0})
    frame = {'AB', 2, 3}
    assert conflict_mass(left, right) == 1.0
    assert yager_rule(left, right, frame) == {Element(frame): 1.0}
    assert dubois_prade_rule(left, right) == {Element({'AB', 2}): 1.0}
    assert pcr5_rule(left, right) == {Element({'AB'}): 0.5, Element({2}): 0.5}
    assert pcr6_rule(left, right) == pcr5_rule(left, right)
    assert florea_rule(left, right) == {Element({'AB', 2}): 1.0}
    assert mean_rule(left) == {Element({'AB'}): 1.0}
    assert jousselme_distance(left, right) == 1.0
    with pytest.raises(ValueError):
        yager_rule(left, right, {2})
    with pytest.raises(ValueError):
        conditioning(left, 2)
    with pytest.raises(ValueError):
        conditioning(left, set())


def test_distance_and_conditioning() -> None:
    """验证非正交焦元的距离、条件化合并与剩余质量归一化。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_distance_and_conditioning()
    """
    ab, bc = Element({1, 2}), Element({2, 3})
    left = Evidence({ab: 0.75, bc: 0.25})
    right = Evidence({ab: 0.25, bc: 0.75})
    # 交并比为 1/3，距离平方为 (1/2)^2 × (1 - 1/3)。
    assert jousselme_distance(left, right) == pytest.approx(math.sqrt(1 / 6))
    assert jousselme_distance(right, left) == pytest.approx(math.sqrt(1 / 6))
    assert jousselme_distance(left, left) == 0.0
    assert conflict_mass(left, right) == 0.0
    assert conditioning(left, Element(2)) == {Element({2}): 1.0}
    ev = Evidence({ab: 0.3, bc: 0.2, Element(3): 0.5})
    assert conditioning(ev, {1, 2}) == pytest.approx({ab: 0.6, Element({2}): 0.4})


def test_multisource_rules() -> None:
    """验证重复来源、非等权局部冲突、排列不变性和质量守恒。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_multisource_rules()
    """
    first, second = Element({1}), Element({2})
    certain = Evidence({Element(1): 1.0})
    mixed = Evidence({first: 0.75, second: 0.25})
    # 三源中仅 (1, 1, 2) 冲突，第二个原子获得 (1/4) × (1/4)/(2+1/4)。
    assert pcr6_rule(certain, certain, mixed) == pytest.approx({first: 35 / 36, second: 1 / 36})
    assert mean_rule(certain, certain, mixed) == pytest.approx({first: 11 / 12, second: 1 / 12})
    sources = (certain, mixed, Evidence({Element({1, 2}): 0.6, second: 0.4}))
    for rule in (pcr6_rule, mean_rule):
        expected = rule(*sources)
        for ordering in permutations(sources):
            result = rule(*ordering)
            assert result == pytest.approx(expected)
            assert math.fsum(result.values()) == pytest.approx(1.0)
            assert Element(set()) not in result
    # 两两相交但三者无共同原子，冲突回到三个原焦元。
    pairs = [Element({1, 2}), Element({2, 3}), Element({1, 3})]
    assert pcr6_rule(*(Evidence({pair: 1.0}) for pair in pairs)) == pytest.approx(
        {pair: 1 / 3 for pair in pairs})


def test_florea_weights() -> None:
    """验证部分冲突时的对称权重和无冲突时的交集。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_florea_weights()
    """
    first, union = Element({1}), Element({1, 2})
    certain = Evidence({first: 1.0})
    mixed = Evidence({first: 0.75, Element(2): 0.25})
    # 冲突为 1/4，析取系数为 4/13，合取系数为 12/13。
    result = florea_rule(certain, mixed)
    assert result == pytest.approx({first: 12 / 13, union: 1 / 13})
    assert math.fsum(result.values()) == pytest.approx(1.0)
    assert florea_rule(mixed, certain) == pytest.approx(result)
    assert florea_rule(certain, Evidence({union: 1.0})) == {first: 1.0}


def test_invalid_sources() -> None:
    """检查两源校验及条件事件、全集的排列拒绝逻辑。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_invalid_sources()
    """
    good = Evidence({Element(1): 1.0})
    ordered = Evidence({Element((1, 2)): 1.0})
    invalid = [Evidence(), Evidence({Element(set()): 1.0}),
               Evidence({Element(1): -0.1, Element(2): 1.1})]
    invalid.extend(Evidence({Element(1): mass}) for mass in (0.9, math.inf, math.nan))
    with pytest.raises(ValueError):
        pcr6_rule(good)
    for rule in (pcr6_rule, mean_rule):
        with pytest.raises(ValueError):
            rule()
        with pytest.raises(ValueError):
            rule(good, good, invalid[1])
        with pytest.raises(TypeError):
            rule(good, good, ordered)
    for rule in (conflict_mass, yager_rule, dubois_prade_rule, pcr5_rule, jousselme_distance,
                 pcr6_rule, florea_rule, mean_rule):
        for bad in invalid:
            with pytest.raises(ValueError):
                rule(bad, good)
            with pytest.raises(ValueError):
                rule(good, bad)
        with pytest.raises(TypeError):
            rule(ordered, good)
    for bad in invalid:
        with pytest.raises(ValueError):
            conditioning(bad, 1)
    with pytest.raises(TypeError):
        conditioning(good, (1, 2))
    with pytest.raises(TypeError):
        yager_rule(good, good, (1, 2))
