"""用独立的合取枚举和手算样例核对置信规则库。"""

from itertools import product
from math import prod

import numpy as np
import pytest

from dstz import use_backend
from dstz.evpiece import brb_inference, reference_matching, rule_activation


@pytest.mark.parametrize("backend", ["numpy", "torch", "jax"])
def test_brb_inference(backend: str) -> None:
    """逐项枚举三个独立规则的贡献，检查批量推理和未决量。

    Args:
        backend: 数值后端，可取 numpy、torch 或 jax。

    Returns:
        None: 等级、归一化或激活出错时断言失败。

    Examples:
        >>> test_brb_inference('numpy')
    """
    pytest.importorskip(backend)
    with use_backend(backend):
        values = reference_matching([0, 60, 70, 100], [0, 60, 100])
        assert values.tolist() == [[1, 0, 0], [0, 1, 0], [0, 0.75, 0.25], [0, 0, 1]]
        narrow = reference_matching(0, [-1e16, 1])
        assert narrow.tolist()[0] == pytest.approx(1e-16, abs=0, rel=1e-12)
        assert rule_activation(narrow[..., None], rule_weights=[1, 0]).tolist() == [1, 0]
        weights = rule_activation([[0.25, 1], [1, 1]], attribute_weights=[1, 2])
        np.testing.assert_allclose(weights.tolist(), [1 / 3, 2 / 3])
        matches = [[[1], [1], [1]], [[1], [0], [0]]]
        beliefs = [[0.5, 0.25], [0, 1], [0.75, 0]]
        result = brb_inference(matches, beliefs, rule_weights=[1, 2, 1]).tolist()
        # 各行依次表示甲、乙、未决、未参与，激活比例为 1:2:1。
        masses = [[2/16, 1/16, 1/16, 12/16], [0, 0.5, 0, 0.5], [3/16, 0, 1/16, 12/16]]
        expected = np.zeros(3)
        for choices in product(range(4), repeat=3):
            grades = set(choices) & {0, 1}
            if len(grades) == 2 or min(choices) == 3:
                continue
            expected[min(choices)] += prod(masses[k][choice] for k, choice in enumerate(choices))
        np.testing.assert_allclose(result[0], expected / expected.sum())
        np.testing.assert_allclose(result[1], [0.5, 0.25, 0.25])
        incomplete = brb_inference([[1], [1]], [[0.5, 0], [0, 0.5]])
        np.testing.assert_allclose(incomplete.tolist(), [3/11, 3/11, 5/11])
        assert brb_inference([[1]], [[0, 0]]).tolist() == [0, 0, 1]
        assert brb_inference([[1], [1]], [[1, 0], [0, 1]]).tolist() == [0.5, 0.5, 0]


def test_brb_boundaries() -> None:
    """检验零权、数值下溢和非法输入的处理。

    **Args:** 无需传参，使用默认后端。

    Returns:
        None: 非法规则被接受或有效小权重丢失时断言失败。

    Examples:
        >>> test_brb_boundaries()
    """
    result = rule_activation([[0, 1], [1, 1]], attribute_weights=[0, 1], rule_weights=[1, 0])
    assert result.tolist() == [1, 0]
    tiny = rule_activation([[1e-200, 1e-200], [1e-200, 2e-200]])
    np.testing.assert_allclose(tiny, [1/3, 2/3])
    for levels in ([0], [0, 0], [1, 0], [0, float('inf')], [1, 2]):
        with pytest.raises(ValueError):
            reference_matching(0, levels)
    for degrees in ([], [[]], [[0]], [[-1]], [[1.1]], [[float('nan')]], [[[1]], [[0]]]):
        with pytest.raises(ValueError):
            rule_activation(degrees)
    for weights in ([0], [-1], [1, 2], [float('nan')]):
        with pytest.raises(ValueError):
            rule_activation([[1]], rule_weights=weights)
        with pytest.raises(ValueError):
            rule_activation([[1]], attribute_weights=weights)
    for beliefs in ([[1]], [[0.7, 0.4]], [[-0.1, 0.1]], [[1, 0], [0, 1]]):
        with pytest.raises(ValueError):
            brb_inference([[1]], beliefs)
