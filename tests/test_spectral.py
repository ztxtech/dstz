"""用论文算例、子集枚举和解析导数核对 BPA 的两种频谱。"""

import operator

import numpy as np
import pytest

from dstz import use_backend
from dstz.math.matrix.spectral import (
    fourier_transform,
    inverse_fourier_transform,
    walsh_hadamard_transform,
)
from dstz.math.matrix.transforms import combine_vectors, powerset_transform


@pytest.mark.parametrize("backend", ["numpy", "torch", "jax"])
def test_frequency_grid(backend: str) -> None:
    """用 Fourier 例 3.1、3.2 核对任意频点、批次、非方形网格和反演。

    Args:
        backend: 运行测试的 numpy、torch 或 jax。

    Returns:
        None: 原子顺序、相位符号或空集贡献错误时断言失败。

    Examples:
        >>> test_frequency_grid("numpy")
    """
    pytest.importorskip(backend)
    x, y = np.meshgrid(2 * np.pi * np.arange(3) / 3, np.pi * np.arange(4) / 2,
                       indexing="ij")
    angles = np.stack((x, y), axis=-1)
    expected = .4 * np.exp(-1j*x) + .3 * np.exp(-1j*y) + .3 * np.exp(-1j*(x+y))
    masses = np.array([[0, .4, .3, .3], [.5, .5, 0, 0]])
    with use_backend(backend):
        spectrum = fourier_transform(masses[:, None, None, :], angles)
        np.testing.assert_allclose(spectrum.tolist(), [expected, .5 + .5*np.exp(-1j*x)],
                                   atol=1e-14)
        restored = inverse_fourier_transform(spectrum, 2)
        np.testing.assert_allclose(restored.tolist(), masses, atol=1e-14)
        assert fourier_transform([1], []).tolist() == 1
        assert inverse_fourier_transform(1, 0).tolist() == [1]


@pytest.mark.parametrize("backend", ["numpy", "torch", "jax"])
def test_boolean_spectrum(backend: str) -> None:
    """对照 WHT 例 2、命题 1、5、6 和 Fourier 例 5.1。

    Args:
        backend: 运行测试的 numpy、torch 或 jax。

    Returns:
        None: 核对原点混合矩、加权子集和、能量和逆变换。

    Examples:
        >>> test_boolean_spectrum("numpy")
    """
    pytest.importorskip(backend)
    masses = np.array([[0, .3, 0, 0, 0, 0, .5, .2], [.1, .2, .3, .1, 0, .1, .2, 0]])
    bits = (np.arange(8)[:, None] >> np.arange(3)) & 1
    with use_backend(backend):
        example = walsh_hadamard_transform([0, .3, .2, .5])
        np.testing.assert_allclose(example.tolist(), [1, -.6, -.4, 0], atol=1e-14)
        moments = np.array(powerset_transform(masses).tolist())
        np.testing.assert_allclose(moments[0], [1, .5, .7, .2, .7, .2, .7, .2])
        weighted = moments * (-2) ** bits.sum(axis=1)
        bridge = powerset_transform(weighted, domain="implicability")
        samples = fourier_transform(masses[:, None, :], np.pi * bits)
        spectrum = walsh_hadamard_transform(masses)
        np.testing.assert_allclose(spectrum.tolist(), samples.tolist(), atol=1e-14)
        np.testing.assert_allclose(spectrum.tolist(), bridge.tolist(), atol=1e-14)
        np.testing.assert_allclose(np.square(spectrum.tolist()).sum(axis=-1),
                                   8 * np.square(masses).sum(axis=-1))
        recovered = walsh_hadamard_transform(spectrum, inverse=True)
        np.testing.assert_allclose(recovered.tolist(), masses, atol=1e-14)


@pytest.mark.parametrize("backend", ["numpy", "torch", "jax"])
def test_four_combinations(backend: str) -> None:
    """按 Fourier 例 6.1 的两份质量逐对枚举，另加有空集质量的一行。

    Args:
        backend: 运行测试的 numpy、torch 或 jax。

    Returns:
        None: 按位组合与变换域结果逐项比较。

    Examples:
        >>> test_four_combinations("numpy")
    """
    pytest.importorskip(backend)
    left = [[0, .5, 0, 0, 0, 0, .3, .2], [.1, .1, .1, .2, .1, .1, .1, .2]]
    right = [0, 0, .4, 0, 0, .4, 0, .2]
    with use_backend(backend):
        for rule, op in [("conjunctive", operator.and_), ("disjunctive", operator.or_),
                         ("xor", operator.xor), ("xnor", operator.xor)]:
            expected = np.zeros((2, 8))
            for row, masses in enumerate(left):
                for a, first in enumerate(masses):
                    for b, second in enumerate(right):
                        index = op(a, b)
                        expected[row, 7 - index if rule == "xnor" else index] += first * second
            result = combine_vectors(left, right, rule=rule)
            np.testing.assert_allclose(result.tolist(), expected, atol=1e-14)


def test_spectral_errors() -> None:
    """拒绝不匹配的框架、欠采样的轴和复数质量。

    Returns:
        None: 缺失预期的异常时测试失败。

    Examples:
        >>> test_spectral_errors()
    """
    for invalid in (0, [], [1, 2, 3]):
        with pytest.raises(ValueError):
            walsh_hadamard_transform(invalid)
    with pytest.raises(ValueError):
        fourier_transform([0, 1], [0, 0])
    with pytest.raises(ValueError):
        inverse_fourier_transform([[1], [1]], 2)
    with pytest.raises(ValueError):
        inverse_fourier_transform([1, 1j], 1)
    with pytest.raises(ValueError):
        inverse_fourier_transform([1, 0], 2)
    with pytest.raises(ValueError):
        combine_vectors([1], [0, 1], rule="xor")


def test_fourier_gradient() -> None:
    """核对频率导数、复数反演和实数谱的求导链。

    Returns:
        None: 频率梯度等于负的一阶原点矩。

    Examples:
        >>> test_fourier_gradient()
    """
    torch = pytest.importorskip("torch")
    with use_backend("torch"):
        masses = torch.tensor([0., .4, .3, .3], dtype=torch.float64, requires_grad=True)
        angles = torch.zeros(2, dtype=torch.float64, requires_grad=True)
        fourier_transform(masses, angles).imag.backward()
        np.testing.assert_allclose(angles.grad.tolist(), [-.7, -.6])
        grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
        restored = inverse_fourier_transform(fourier_transform(masses, grid), 2)
        walsh_hadamard_transform(restored)[1].backward()
        np.testing.assert_allclose(masses.grad.tolist(), [1, -1, 1, -1])
