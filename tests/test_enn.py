"""用解析质量、稀疏证据和数值梯度验证原型证据层。"""

import math

import pytest

from dstz import Element, Evidence, use_backend
from dstz.enn import prototype_masses
from dstz.evpiece.dual import ds_rule
from dstz.math.backend import array_namespace, as_array


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_prototype_masses(name: str) -> None:
    """核对批次、距离衰减、稀疏融合及两种冲突边界。

    Args:
        name: 后端名称，可选 `numpy`、`torch` 或 `jax`。

    Returns:
        None: 质量或异常不符时断言失败。

    Examples:
        >>> test_prototype_masses("numpy")
    """
    pytest.importorskip(name)
    with use_backend(name), array_namespace() as xp:
        masses = prototype_masses([[[0], [2]]], [[0]], [[0.25, 0.75]], [0.8],
                                  [math.log(2) / 4])
        assert masses.shape == (1, 2, 3)
        assert xp.allclose(masses, as_array([[[0.2, 0.6, 0.2], [0.1, 0.3, 0.6]]]))
        keys = [Element({0}), Element({1}), Element({0, 1})]
        first, second, whole = keys
        left = Evidence({first: 0.2, second: 0.6, whole: 0.2})
        right = Evidence({first: 0.4, second: 0.1, whole: 0.5})
        expected = ds_rule(ds_rule(left, right), left)
        result = prototype_masses([0], [[0], [1], [0]],
                                  [[0.25, 0.75], [0.8, 0.2], [0.25, 0.75]],
                                  [0.8, 1, 0.8], [1, math.log(2), 1])
        assert xp.allclose(result, as_array([expected[key] for key in keys]))
        opposing = [[1, 0], [0, 1]]
        close = prototype_masses([0], [[1e-10], [2e-10]], opposing, [1, 1], [1, 1])
        assert xp.allclose(close, as_array([0.8, 0.2, 8e-21]), atol=0.0)
        with pytest.raises(ValueError, match="完全冲突"):
            prototype_masses([0], [[0], [0]], opposing, [1, 1], [1, 1])


@pytest.mark.parametrize("index, value", [
    (0, []), (0, [math.nan]), (1, [[0, 1]]), (1, [[math.inf]]),
    (2, [[1]]), (2, [[0.3, 0.6]]), (2, [[-0.1, 1.1]]), (2, [[math.nan, 0]]),
    (3, [[1]]), (3, [-0.1]), (3, [1.1]), (4, []), (4, [-1]), (4, [math.inf]),
])
def test_invalid_parameters(index: int, value: list) -> None:
    """检查错误形状和非法质量参数能否被拒绝。

    Args:
        index: 待替换参数的位置，从零开始。
        value: 替换用的非法数组。

    Returns:
        None: 未抛出 ValueError 时断言失败。

    Examples:
        >>> test_invalid_parameters(3, [-1])
    """
    args = [[0], [[0]], [[1, 0]], [1], [1]]
    args[index] = value
    with pytest.raises(ValueError):
        prototype_masses(*args)


def test_torch_gradients() -> None:
    """通过中心差分检查五组输入的导数，使用 softmax 保持隶属度合法。

    Returns:
        None: 自动求导与数值梯度不符时断言失败。

    Examples:
        >>> test_torch_gradients()
    """
    torch = pytest.importorskip("torch")
    with use_backend("torch"):
        values = ([0.2], [[0.1], [1.0]], [[0.2, 0.8], [0.5, 0.1]], [0.7, 0.8], [1, 2])
        inputs = tuple(as_array(value).requires_grad_() for value in values)
        assert torch.autograd.gradcheck(
            lambda samples, centers, logits, alpha, gamma: prototype_masses(
                samples, centers, logits.softmax(-1), alpha, gamma
            ), inputs
        )
