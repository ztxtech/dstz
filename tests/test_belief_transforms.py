"""用稀疏查询和解析梯度核对批量 Bel、Pl 变换。"""

import numpy as np
import pytest

from dstz import Element, use_backend
from dstz.math.func import bel, pl
from dstz.math.matrix.transforms import belief_transform, from_mass_vector


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_belief_batch(name: str) -> None:
    """核对不同总质量的批次、空框架及逆变换。

    Args:
        name (str): 后端名，可选 numpy、torch、jax。

    Returns:
        None: 与逐集合查询或原质量不符时断言失败。

    Examples:
        >>> test_belief_batch("numpy")
    """
    pytest.importorskip(name)
    frame = ["red", "blue"]
    hypotheses = [Element(set()), Element({"red"}), Element({"blue"}), Element(set(frame))]
    rows = [[0.1, 0.2, 0.3, 0.4], [0.5, 0.0, 1.25, 0.25]]
    with use_backend(name):
        evidence = [from_mass_vector(row, frame) for row in rows]
        for domain, query in [("belief", bel), ("plausibility", pl)]:
            expected = [[query(key, item) for key in hypotheses] for item in evidence]
            result = belief_transform([rows], domain=domain)
            assert type(result).__module__.startswith(name)
            np.testing.assert_allclose(result.tolist(), [expected], atol=1e-14)
            restored = belief_transform(result, domain=domain, inverse=True,
                                        total_mass=[[1.0, 2.0]])
            np.testing.assert_allclose(restored.tolist(), [rows], atol=1e-14)
            np.testing.assert_allclose(
                belief_transform(result[0, 0], domain=domain, inverse=True).tolist(), rows[0])
            assert belief_transform([2.0], domain=domain).tolist() == [0.0]
            assert belief_transform([0.0], domain=domain, inverse=True,
                                    total_mass=2.0).tolist() == [2.0]


def test_belief_shapes() -> None:
    """拒绝错误子集轴、未知域与不匹配的总质量。

    Returns:
        None: 错误输入未被拒绝时断言失败。

    Examples:
        >>> test_belief_shapes()
    """
    for inverse in (False, True):
        for values in (1.0, [], [0, 1, 2]):
            with pytest.raises(ValueError, match="二的幂"):
                belief_transform(values, inverse=inverse)
    with pytest.raises(ValueError, match="domain"):
        belief_transform([1], domain="implicability")
    with pytest.raises(ValueError, match="总质量"):
        belief_transform([[0, 1]], inverse=True, total_mass=[1, 2])


@pytest.mark.parametrize("name", ["torch", "jax"])
@pytest.mark.parametrize("domain", ["belief", "plausibility"])
def test_belief_gradient(name: str, domain: str) -> None:
    """核对正逆变换在固定总质量下的梯度。

    Args:
        name (str): 自动求导后端，可选 torch、jax。
        domain (str): 变换域，可选 `belief`、`plausibility`。

    Returns:
        None: 梯度与解析结果不符时断言失败。

    Examples:
        >>> test_belief_gradient("torch", "belief")
    """
    backend = pytest.importorskip(name)

    def empty_mass(values) -> object:
        """计算往返后由单位总量恢复的空集质量。

        Args:
            values (Tensor 或 Array): 四项质量向量。

        Returns:
            object: 可求导的标量空集质量张量。

        Examples:
            >>> float(empty_mass([0.25] * 4))
            0.25
        """
        result = belief_transform(values, domain=domain)
        return belief_transform(result, domain=domain, inverse=True)[0]

    with use_backend(name):
        if name == "torch":
            values = backend.tensor([0.25] * 4, requires_grad=True)
            gradient, = backend.autograd.grad(empty_mass(values), values)
        else:
            gradient = backend.grad(empty_mass)(backend.numpy.array([0.25] * 4))
        np.testing.assert_allclose(gradient.tolist(), [0, -1, -1, -1])
