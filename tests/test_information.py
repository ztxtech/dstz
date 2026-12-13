"""验证质量分布的信息量与熵。"""

import math
from unittest.mock import Mock

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.math.stat import moment
from dstz.math.stat.distribution import max_rps_entropy_distribution


def test_maximum_rps_entropy() -> None:
    """按长度分别计入 3、6、6 个排列的内部状态。

    Returns:
        None: 断言最大熵的解析值。

    Examples:
        >>> test_maximum_rps_entropy()
    """
    for size, states in [(1, 1), (2, 10), (3, 3 + 6 * 4 + 6 * 15)]:
        ev = max_rps_entropy_distribution(size)
        assert moment.rps_entropy(ev) == pytest.approx(math.log2(states))


def test_singletons() -> None:
    """验证单原子分布的熵退化为 Shannon 熵。

    Returns:
        None: 检查非均匀分布的熵和方差。

    Examples:
        >>> test_singletons()
    """
    ev = Evidence({Element('AB'): 0.5, Element(('C',)): 0.25, Element({'D'}): 0.25})
    assert moment.shannon_entropy(ev) == 1.5
    assert moment.deng_entropy(ev) == moment.rps_entropy(ev) == 1.5
    assert moment.nonspecificity(ev) == 0
    assert moment.information_var(ev) == 0.25


def test_ordered_events() -> None:
    """相反顺序分别计权，非特异性只取原子数。

    Returns:
        None: 检查三种指标的差异。

    Examples:
        >>> test_ordered_events()
    """
    ev = Evidence({Element((1, 2)): 0.25, Element((2, 1)): 0.25, Element(3): 0.5})
    assert moment.rps_entropy(ev) == 2.5
    assert moment.nonspecificity(ev) == 0.5
    assert moment.shannon_entropy(ev) == 1.5


def test_large_events() -> None:
    """以超出浮点数范围的状态数检验计数和对数算法。

    Returns:
        None: 检查大焦元的解析结果。

    Examples:
        >>> test_large_events()
    """
    ev = Evidence({Element(tuple(range(2048))): 1.0})
    assert moment.deng_entropy(ev) == 2048
    assert moment.nonspecificity(ev) == 11
    expected = (math.lgamma(2049) + 1) / math.log(2)
    assert moment.rps_entropy(ev) == pytest.approx(expected)


def test_custom_generators() -> None:
    """自定义组件与事件生成器仍依次生效。

    Returns:
        None: 校验调用参数、状态数与空结果异常。

    Examples:
        >>> test_custom_generators()
    """
    element = Element((1, 2))
    components = Mock(return_value=(2,))
    events = Mock(return_value=[1, 2])
    assert moment.information_content(element, 0.5, events, components) == 2
    components.assert_called_once_with({1, 2})
    events.assert_called_once_with((2,))
    with pytest.raises(ValueError, match='内部状态数为 0'):
        moment.information_content(element, 1.0, Mock(return_value=[]))


def test_empty_and_invalid_inputs() -> None:
    """区分空分布、空集焦元、零质量及非法排列。

    Returns:
        None: 核对各指标的定义域和旧异常。

    Examples:
        >>> test_empty_and_invalid_inputs()
    """
    empty = Element(set())
    for metric in (moment.shannon_entropy, moment.rps_entropy, moment.nonspecificity):
        assert metric(Evidence()) == 0
        assert metric(Evidence({empty: 0.0, Element(1): 1.0})) == 0
        for mass in (-0.5, math.nan, math.inf, 1.1):
            with pytest.raises(ValueError):
                metric(Evidence({Element(1): mass}))
    assert moment.shannon_entropy(Evidence({empty: 0.5, Element(1): 0.5})) == 1
    for metric in (moment.deng_entropy, moment.rps_entropy, moment.nonspecificity):
        with pytest.raises(ValueError):
            metric(Evidence({empty: 1.0}))
    with pytest.raises(ValueError, match='重复'):
        moment.rps_entropy(Evidence({Element((1, 1)): 1.0}))
    for mass in (0.0, -1.0):
        with pytest.raises(ValueError, match='质量必须为正'):
            moment.information_content(empty, mass)
