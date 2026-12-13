"""核对广义贝叶斯和独立抽样的数学行为。"""

import random

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.sampling import (
    from_histogram, generalized_bayes, monte_carlo_conjunctive, sample_focals,
)


def test_generalized_bayes() -> None:
    """核对两假设乘积及非空条件化，覆盖极小似然。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_generalized_bayes()
    """
    inputs = {'甲乙': 0.5, '丙': 0.25}
    first, second, both = Element({'甲乙'}), Element({'丙'}), Element({'甲乙', '丙'})
    assert generalized_bayes(inputs, normalize=False) == {
        Element(set()): 0.375, first: 0.375, second: 0.125, both: 0.125,
    }
    assert generalized_bayes(inputs.items()) == {first: 0.6, second: 0.2, both: 0.2}
    assert generalized_bayes({'甲乙': 1e-30}) == {first: 1.0}


def test_deterministic_likelihoods() -> None:
    """验证确定似然不分支，空集独占质量时无法归一化。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_deterministic_likelihoods()
    """
    inputs = {index: index % 2 for index in range(2000)}
    inputs[2000] = 0.25
    certain = set(range(1, 2000, 2))
    assert generalized_bayes(inputs) == {
        Element(certain): 0.75, Element(certain | {2000}): 0.25,
    }
    for likelihoods in ({}, {'甲': 0}):
        assert generalized_bayes(likelihoods, normalize=False) == {Element(set()): 1.0}
        with pytest.raises(ValueError, match='空集'):
            generalized_bayes(likelihoods)


def test_sampling_independence() -> None:
    """用同分布两源检验独立性、可复现性和全局随机状态。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_sampling_independence()
    """
    state = random.getstate()
    ev = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
    draws = sample_focals(ev, 10000, seed=17)
    assert draws == sample_focals(ev, 10000, seed=17)
    assert len(draws) == 10000
    assert draws.count(Element({'甲'})) / len(draws) == pytest.approx(0.75, abs=0.02)
    raw = monte_carlo_conjunctive(ev, ev, 20000, seed=17)
    assert raw == monte_carlo_conjunctive(ev, ev, 20000, seed=17)
    assert raw[Element(set())] == pytest.approx(0.375, abs=0.02)
    assert raw[Element({'甲'})] == pytest.approx(0.5625, abs=0.02)
    norm = monte_carlo_conjunctive(ev, ev, 20000, normalize=True, seed=17)
    assert Element(set()) not in norm
    assert norm[Element({'甲'})] == pytest.approx(0.9, abs=0.02)
    assert random.getstate() == state


def test_empty_intersections() -> None:
    """区分空集输入、真实全冲突和一次抽样未命中。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_empty_intersections()
    """
    empty = Evidence({Element(set()): 1.0})
    certain = Evidence({Element('甲'): 1.0})
    assert sample_focals(empty, 2) == [Element(set()), Element(set())]
    for other in (empty, Evidence({Element('乙'): 1.0, Element('甲'): 0.0})):
        assert monte_carlo_conjunctive(certain, other, 3) == empty
        with pytest.raises(ValueError, match='完全冲突'):
            monte_carlo_conjunctive(certain, other, 3, normalize=True)
    rare = Evidence({Element('甲'): 0.001, Element('乙'): 0.999})
    assert monte_carlo_conjunctive(certain, rare, 1, seed=0) == empty
    with pytest.raises(ValueError, match='样本数'):
        monte_carlo_conjunctive(certain, rare, 1, normalize=True, seed=0)
    assert monte_carlo_conjunctive(certain, rare, 1, normalize=True, seed=0,
                                  importance_sampling=True) == {Element({'甲'}): 1.0}


def test_stratified_counts_and_importance_weights() -> None:
    """检查最大余数计数并用不等相容概率区分加权与未经校正的条件抽样。

    Returns:
        None: 验证样本总数及归一化后的两类比例。

    Examples:
        >>> test_stratified_counts_and_importance_weights()
    """
    first, second = Element({"red"}), Element({"blue"})
    left = Evidence({first: 0.5, second: 0.5})
    right = Evidence({first: 0.9, second: 0.1})
    draws = sample_focals(right, 13, seed=6, quantization=True)
    assert len(draws) == 13 and draws.count(first) == 12
    result = monte_carlo_conjunctive(left, right, 10000, normalize=True,
                                     importance_sampling=True, seed=42)
    assert result == pytest.approx(right, abs=0.01)
    with pytest.raises(ValueError, match="normalize"):
        monte_carlo_conjunctive(left, right, 1, importance_sampling=True)
    with pytest.raises(ValueError, match="完全冲突"):
        monte_carlo_conjunctive(left, Evidence({Element("green"): 1.0}), 2,
                                normalize=True, importance_sampling=True)


def test_histogram() -> None:
    """核对无观测、退化框架和以类别数为先验强度的证据。

    Returns:
        None: 检查解析值与非法输入对应的异常。

    Examples:
        >>> test_histogram()
    """
    from dstz.edl import to_evidence

    assert from_histogram({"red": 2}) == {Element({"red"}): 1.0}
    assert from_histogram({"red": 0, "blue": 0}) == {Element({"red", "blue"}): 1.0}
    assert from_histogram({"red": 2, "blue": 0}, strength=2) == to_evidence([2, 0], ["red", "blue"])
    for counts in ({}, {"red": -1}, {"red": 1.5}, {"red": 0}):
        with pytest.raises(ValueError):
            from_histogram(counts, strength=0)


def test_invalid_inputs() -> None:
    """拒绝非法概率、重复假设、无效证据和错误抽样参数。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_invalid_inputs()
    """
    ev = Evidence({Element('甲'): 1.0})
    for bad in (-0.1, 1.1, float('nan'), float('inf')):
        with pytest.raises(ValueError):
            generalized_bayes({'甲': bad})
        with pytest.raises(ValueError):
            sample_focals(Evidence({Element('甲'): bad}), 1)
    with pytest.raises(ValueError):
        generalized_bayes([('甲', 0), (Element({'甲'}), 1)])
    with pytest.raises(TypeError):
        generalized_bayes({'甲': True})
    with pytest.raises(TypeError):
        sample_focals(Evidence({Element(('甲', '乙')): 1.0}), 1)
    with pytest.raises(ValueError):
        monte_carlo_conjunctive(ev, Evidence({Element('甲'): 0.5}), 1)
    with pytest.raises(ValueError):
        sample_focals(ev, 0)
    with pytest.raises(TypeError):
        monte_carlo_conjunctive(ev, ev, True)
    with pytest.raises(TypeError):
        sample_focals(ev, 1, seed=False)
    with pytest.raises(TypeError):
        monte_carlo_conjunctive(ev, ev, 1, normalize=1)
