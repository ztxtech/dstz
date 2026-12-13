"""用解析解核对全幂集 ECM。"""

import math

import pytest

from dstz import Element, use_backend
from dstz.clustering import evidential_cmeans
from dstz.math.backend import array_namespace, as_array
from dstz.math.matrix.transforms import from_mass_vector


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_ecm(name: str) -> None:
    """核对解析质量、一次更新、收敛及奇异系统。

    Args:
        name: 数组后端，可选 `numpy`、`torch` 或 `jax`。

    Returns:
        None: 数值、列顺序或收敛状态错误时断言失败。

    Examples:
        >>> test_ecm("numpy")
    """
    pytest.importorskip(name)
    with use_backend(name), array_namespace() as arrays:
        fixed = evidential_cmeans([[-1], [1]], [[0]], delta=2)
        assert fixed.converged and fixed.iterations == 1
        assert fixed.objective == pytest.approx(1.6)
        assert arrays.allclose(fixed.masses, as_array([[0.2, 0.8], [0.2, 0.8]]))

        # 初始非空质量为 1 和 1/2，平方加权均值为 2/5。
        step = evidential_cmeans([[0], [2]], [[0]], delta=2, max_iter=1)
        assert not step.converged and step.iterations == 1
        assert arrays.allclose(step.centers, as_array([[0.4]]))
        assert arrays.allclose(step.masses, as_array([[1 / 26, 25 / 26], [16 / 41, 25 / 41]]))
        assert step.objective == pytest.approx(4 * (1 / 26 + 16 / 41))

        # 左样本初始代价为 4、1、9、8。对称性使复合焦元均心保持在原点。
        pair = evidential_cmeans([[-2], [2]], [[-1], [1]], delta=2, max_iter=1)
        position = 2 * (81 - 1) / (81 + 1)
        assert arrays.allclose(pair.centers, as_array([[-position], [position]]))
        inverse = as_array([1 / 4, (2 - position) ** -2, (2 + position) ** -2, 1 / 8])
        assert arrays.allclose(pair.masses[0], inverse / inverse.sum())

        exact = evidential_cmeans([[0], [1], [2]], [[0], [2]])
        assert exact.objective == 0
        assert exact.masses.tolist() == [[0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]
        evidence = from_mass_vector(exact.masses[1], ["left", "right"])
        assert evidence[Element({"left", "right"})] == 1
        tied = evidential_cmeans([[3]], [[3], [3]])
        assert arrays.allclose(tied.masses, as_array([[0, 1 / 3, 1 / 3, 1 / 3]]))
        singular = evidential_cmeans([[1]], [[0], [2]])
        assert singular.converged and singular.centers.tolist() == [[0], [2]]


def test_invalid_inputs() -> None:
    """拒绝无效矩阵、超参数和不可表示的离群代价。

    Returns:
        None: 未抛出约定异常时断言失败。

    Examples:
        >>> test_invalid_inputs()
    """
    for invalid in ([], [[]], [1], [[1, 2]], [[math.inf]], [[math.nan]]):
        with pytest.raises(ValueError):
            evidential_cmeans(invalid, [[0]])
        with pytest.raises(ValueError):
            evidential_cmeans([[0]], invalid)
    for options in ({"alpha": -1}, {"beta": 1}, {"delta": 0}, {"max_iter": 0},
                    {"tol": -1}, {"max_iter": True}, {"max_iter": 1.5},
                    {"alpha": math.nan}, {"delta": math.inf}, {"tol": math.inf}):
        with pytest.raises(ValueError):
            evidential_cmeans([[0]], [[0]], **options)
    with pytest.raises(FloatingPointError):
        evidential_cmeans([[0]], [[0]], delta=1e-300)
