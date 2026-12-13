"""闭世界决策与逆 BetP 的手算回归。"""

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.decision import decide, inverse_pignistic
from dstz.evpiece.single import pignistic_probability_transformation


def test_singletons() -> None:
    """核对单原子 Bel、Pl、BetP 的不同排序和全并列。

    Returns:
        None: 无返回值。

    Examples:
        >>> test_singletons()
    """
    mass = Evidence({Element('A'): 0.35, Element('B'): 0.15, Element({'B', 'C'}): 0.5})
    assert decide(mass, criterion='bel') == {Element({'A'})}
    assert decide(mass, criterion='pl') == {Element({'B'})}
    assert decide(mass) == {Element({'B'})}
    assert decide(mass, candidates=[Element('A'), Element('C')]) == {Element({'A'})}
    ignorance = Evidence({Element({0, 'red'}): 1.0})
    for criterion in ('bel', 'pl', 'betp', 'jousselme', 'appriou'):
        assert decide(ignorance, criterion=criterion) == {Element({0}), Element({'red'})}


def test_rejection() -> None:
    """比较完整补集的信任度，等号时保留并列者。

    Returns:
        None: 无返回值。

    Examples:
        >>> test_rejection()
    """
    mass = Evidence({Element('A'): 0.4, Element({'B', 'C'}): 0.6})
    assert decide(mass, criterion='bel_reject') == set()
    tied = Evidence({Element('A'): 0.5, Element('B'): 0.5})
    assert decide(tied, criterion='bel_reject') == {Element({'A'}), Element({'B'})}
    mixed = Evidence({Element('A'): 0.3, Element('B'): 0.3, Element({'A', 'C'}): 0.4})
    assert decide(mixed, criterion='bel_reject') == {Element({'A'})}


def test_set_decisions() -> None:
    """核对距离最近解和基数惩罚改变后的最优集合。

    Returns:
        None: 无返回值。

    Examples:
        >>> test_set_decisions()
    """
    pair = Element({'A', 'B'})
    first = Element({'A'})
    choices = [first, pair]
    mass = Evidence({first: 0.4, Element('B'): 0.3, pair: 0.3})
    # Jousselme 距离平方分别为 0.225 和 0.125，Pl 分别为 0.7 和 1。
    assert decide(mass, criterion='jousselme', candidates=choices) == {pair}
    assert decide(mass, criterion='appriou', candidates=choices) == {pair}
    assert decide(mass, criterion='appriou', candidates=choices, exponent=1) == {first}


def test_inverse() -> None:
    """核对嵌套质量、相同概率、零值及 BetP 往返。

    Returns:
        None: 无返回值。

    Examples:
        >>> test_inverse()
    """
    probabilities = {'red': 0.5, 0: 0.25, 'blue': 0.25, 'absent': 0.0}
    mass = inverse_pignistic(probabilities)
    assert mass == Evidence({Element({'red'}): 0.25, Element({'red', 0, 'blue'}): 0.75})
    recovered = pignistic_probability_transformation(mass)
    for atom, probability in probabilities.items():
        assert recovered.get(Element(atom), 0.0) == pytest.approx(probability)
    assert inverse_pignistic(recovered) == mass
    assert inverse_pignistic({Element({'A'}): 1.0}) == Evidence({Element({'A'}): 1.0})
    assert inverse_pignistic({'A': 0.5, 'B': 0.5}) == Evidence({Element({'A', 'B'}): 1.0})


def test_invalid_inputs() -> None:
    """拒绝非法候选、开放世界质量和非法概率。

    Returns:
        None: 无返回值。

    Examples:
        >>> test_invalid_inputs()
    """
    mass = Evidence({Element({'A', 'B'}): 1.0})
    for choices in ([], [Element(set())], [Element('C')], list(mass)):
        with pytest.raises(ValueError):
            decide(mass, candidates=choices)
    with pytest.raises(ValueError):
        decide(Evidence({Element(set()): 1.0}))
    with pytest.raises(ValueError):
        decide(mass, criterion='unknown')
    for exponent in (-0.1, 1.1, float('nan')):
        with pytest.raises(ValueError):
            decide(mass, criterion='appriou', exponent=exponent)
    for invalid in ({}, {'A': 0.9}, {'A': float('nan')}, {'A': -0.1, 'B': 1.1},
                    {'A': 0.5, Element('A'): 0.5}, mass):
        with pytest.raises(ValueError):
            inverse_pignistic(invalid)
