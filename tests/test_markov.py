"""核对精确预测的质量、冲突和输入约束。"""

from copy import deepcopy

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.evpiece import markov_predict


def test_prediction() -> None:
    """手算两条非确定转移的并集，检查同像累加和输入不变。

    Returns:
        None: 断言通过。

    Examples:
        >>> test_prediction()
    """
    prior = Evidence({Element('a'): 0.4, Element({'a', 'b'}): 0.6})
    model = {
        'a': Evidence({Element('x'): 0.5, Element('y'): 0.5}),
        'b': Evidence({Element({'x'}): 0.25, Element({'y'}): 0.75}),
    }
    original = deepcopy((prior, model))
    assert markov_predict(prior, model) == pytest.approx({
        Element({'x'}): 0.275, Element({'y'}): 0.425, Element({'x', 'y'}): 0.3,
    })
    assert (prior, model) == original


def test_conflict() -> None:
    """检查先验冲突、后继空集与零质量原子。

    Returns:
        None: 断言通过。

    Examples:
        >>> test_conflict()
    """
    empty = Element(set())
    prior = Evidence({empty: 0.2, Element('a'): 0.8, Element('b'): 0.0})
    model = {'a': Evidence({empty: 0.25, Element('x'): 0.75})}
    assert markov_predict(prior, model) == pytest.approx({empty: 0.4, Element({'x'}): 0.6})
    assert markov_predict(Evidence({empty: 1.0}), {}) == {empty: 1.0}


def test_pyds_prediction() -> None:
    """用 pyds 0.7 的单点预测和显式析取对照三个原子和复合后继。

    复合先验调用上游 `markov` 会触发 `dict.__ior__` 原地合并，故直接
    用上游 `combine_disjunctive` 构造两种复合状态的转移。

    Returns:
        None: 断言通过，缺少 pyds 时跳过。

    Examples:
        >>> test_pyds_prediction()
    """
    reference = pytest.importorskip('pyds').MassFunction
    model = {'a': reference({'x': 0.3, 'yz': 0.7}), 'b': reference({'y': 1.0}),
             'c': reference({'z': 0.6, 'x': 0.4})}
    pair = model['b'].combine_disjunctive(model['c'])
    triple = model['a'].combine_disjunctive(pair)
    expected = reference({'1': 0.7, '2': 0.3}).markov({'1': triple, '2': pair}.__getitem__)
    source = Evidence({Element(set('abc')): 0.7, Element(set('bc')): 0.3})
    transitions = {
        atom: Evidence({Element(set(key)): mass for key, mass in row.items()})
        for atom, row in model.items()
    }
    actual = markov_predict(source, transitions)
    assert {frozenset(key.value): mass for key, mass in actual.items()} == pytest.approx(dict(expected))


def test_invalid_inputs() -> None:
    """先验和转移均须满足有限集合与质量约束。

    Returns:
        None: 断言通过。

    Examples:
        >>> test_invalid_inputs()
    """
    valid = Evidence({Element('a'): 1.0})
    with pytest.raises(ValueError, match='缺少转移'):
        markov_predict(valid, {})
    for prior, model in [({}, {}), (valid, []), (valid, {'a': {}})]:
        with pytest.raises(TypeError):
            markov_predict(prior, model)
    for value in [('a', 'b'), Graph('ab')]:
        invalid = Evidence({Element(value): 1.0})
        with pytest.raises(TypeError):
            markov_predict(invalid, {'a': valid, 'b': valid})
        with pytest.raises(TypeError):
            markov_predict(valid, {'a': invalid})
    for mass in [0.5, -0.1, 1.1, float('nan'), float('inf')]:
        invalid = Evidence({Element('a'): mass})
        with pytest.raises(ValueError):
            markov_predict(invalid, {'a': valid})
        with pytest.raises(ValueError):
            markov_predict(valid, {'a': invalid})
