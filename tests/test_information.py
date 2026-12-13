"""验证质量分布的信息量与熵。"""

import math
from unittest.mock import Mock

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import powerset, simple_space
from dstz.math.stat import moment
from dstz.math.stat.distribution import (
    max_deng_entropy_distribution,
    max_entropy_distribution,
    max_rps_entropy_distribution,
)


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
        assert moment.max_rps_entropy(size) == pytest.approx(math.log2(states))


def test_entropy_limits() -> None:
    """用枚举分布及论文表格核对两种最大熵。

    **Args:** 无需传参。枚举至四个原子，另核对十个原子的表值。

    Returns:
        None: 直接计算与各自的最大熵分布一致，表值精确到小数点后四位。

    References:
        Zhan 等（2026），DOI 10.1016/j.fss.2026.109913，表 3–4。
        Deng 与 Deng，[Maximum Entropy of Random Permutation Set](https://arxiv.org/abs/2203.11941v1)，表 1。

    Examples:
        >>> test_entropy_limits()
    """
    for size, states in [(1, 1), (2, 5), (3, 19), (4, 65)]:
        deng = moment.deng_entropy(max_deng_entropy_distribution(size))
        rps = moment.rps_entropy(max_rps_entropy_distribution(size))
        assert moment.max_deng_entropy(size) == pytest.approx(math.log2(states))
        assert moment.max_deng_entropy(size) == pytest.approx(deng)
        assert moment.max_rps_entropy(size) == pytest.approx(rps)
    assert round(moment.max_deng_entropy(10), 4) == 15.8244
    assert round(moment.max_rps_entropy(10), 4) == 45.1699


def test_large_entropy_limits() -> None:
    """用大框架的解析值与排列计数核对超出浮点范围的状态数。

    **Args:** 无需传参。分别使用 2048 个和 200 个原子。

    Returns:
        None: 两个最大熵均为有限的比特数。

    Examples:
        >>> test_large_entropy_limits()
    """
    assert moment.max_deng_entropy(2048) == pytest.approx(2048 * math.log2(3), rel=1e-14)
    states = sum(
        math.perm(200, k) * sum(math.perm(k, j) for j in range(1, k + 1))
        for k in range(1, 201)
    )
    assert moment.max_rps_entropy(200) == pytest.approx(math.log2(states), rel=1e-14)


def test_entropy_limit_inputs() -> None:
    """最大熵只接受正整数原子数。

    **Args:** 无需传参。覆盖空框架、负数及容易混淆的布尔和浮点输入。

    Returns:
        None: 检查类型与取值范围对应的异常。

    Examples:
        >>> test_entropy_limit_inputs()
    """
    for entropy in (moment.max_deng_entropy, moment.max_rps_entropy):
        for invalid in (True, False, 1.0, "3", None):
            with pytest.raises(TypeError):
                entropy(invalid)
        for invalid in (0, -1):
            with pytest.raises(ValueError):
                entropy(invalid)


def test_rare_event_space() -> None:
    """复算广义信息熵例 7 中排除全集后的六个事件。

    **Args:** 无需传参。取三个原子，单元素事件的内部状态数为一。

    Returns:
        None: 验证分配给每个事件的质量以及广义信息熵的最大值。

    References:
        Zhan 等（2024），DOI 10.1016/j.chaos.2024.114976，表 1 和式 (49)。

    Examples:
        >>> test_rare_event_space()
    """
    def events(atoms: set) -> set:
        """用非空真子集构造事件空间，单原子保留自身。

        Args:
            atoms: 当前框架或焦元的原子集合。

        Returns:
            set: 允许出现的集合型焦元。

        Examples:
            >>> test_rare_event_space()
        """
        return {event for event in powerset(atoms) if len(atoms) == 1 or len(event) < len(atoms)}

    ev = max_entropy_distribution(3, simple_space, events)
    expected = {Element(set(name)): 1 / 9 for name in ("A", "B", "C")}
    expected.update({Element(set(name)): 2 / 9 for name in ("AB", "AC", "BC")})
    assert ev == pytest.approx(expected)
    entropy = moment.high_order_moment(ev, moment.information_content, 1, events)
    assert entropy == pytest.approx(math.log2(9))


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
