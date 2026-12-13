"""以稀疏枚举、显式矩阵和解析导数交叉验证三个数值后端。"""

import ast
from pathlib import Path

import numpy as np
import pytest

from dstz import Element, Evidence, get_backend, use_backend
from dstz.evpiece import dual
from dstz.evpiece.single import pignistic_probability_transformation, temperature_transformation
from dstz.math.matrix import dual as matrix
from dstz.math.matrix.const import get_bfrm, get_qfrm
from dstz.math.matrix.transforms import (
    combine_vectors,
    from_mass_vector,
    mass_vector,
    powerset_transform,
)


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_array_contract(name: str) -> None:
    """检查未来后端仍能使用相同编码、批次、矩阵和冲突约定。

    Args:
        name: `numpy`、`torch` 或 `jax`，按安装情况运行。

    Returns:
        None: 数值或作用域恢复不一致时断言失败。

    Examples:
        >>> test_array_contract("numpy")
    """
    pytest.importorskip(name)
    frame = ["red", 7, "blue"]
    left = Evidence({Element("red"): 0.1, Element({"red"}): 0.2,
                     Element(set(frame)): 0.6, Element(set()): 0.1})
    right = Evidence({Element({7}): 0.7, Element(set(frame)): 0.3})
    assert get_backend() == "numpy"
    with use_backend(name):
        assert get_backend() == name
        with pytest.raises(ValueError), use_backend("numpy"):
            powerset_transform([1.0, 0.0, 0.0])
        assert get_backend() == name
        first = mass_vector(left, frame)
        second = mass_vector(right, frame)
        np.testing.assert_allclose(first.tolist(), [0.1, 0.3, 0, 0, 0, 0, 0, 0.6])
        for domain, transform, sparse, standard, rule in [
            ("commonality", get_qfrm, dual.conjunctive_rule, matrix.conjunctive_rule,
             "conjunctive"),
            ("implicability", get_bfrm, dual.disjunctive_rule, matrix.disjunctive_rule,
             "disjunctive"),
        ]:
            expected = mass_vector(sparse(left, right), frame).tolist()
            transformed = powerset_transform(first, domain=domain)
            np.testing.assert_allclose(
                powerset_transform(transformed, domain=domain, inverse=True).tolist(),
                first.tolist(), atol=1e-14)
            batch = combine_vectors([first.tolist()] * 2, second, rule=rule)
            assert type(batch).__module__.startswith(name)
            np.testing.assert_allclose(batch.tolist(), [expected] * 2, atol=1e-14)
            explicit = matrix.matrix_rule(left, right, transform(3), frame)
            for result in (explicit, standard(left, right)):
                np.testing.assert_allclose(mass_vector(result, frame).tolist(), expected,
                                           atol=1e-14)
                assert all(type(weight) is float for weight in result.values())
        assert powerset_transform([1.0]).tolist() == [1.0]
        assert powerset_transform(np.arange(4)[::-1]).tolist() == [6, 2, 1, 0]
        equal = Evidence({Element({1}): 0.5, Element({2}): 0.5})
        with pytest.raises(ValueError, match="负质量"):
            matrix.de_disjunctive_rule(equal, equal)
        with pytest.raises(ValueError, match="负质量"):
            matrix.matrix_rule(equal, equal, get_bfrm(2), [1, 2], mul=False)
        assert matrix.de_conjunctive_rule(
            matrix.conjunctive_rule(right, right), right
        ) == pytest.approx(right)
        with pytest.raises(ValueError, match="逆组合"):
            matrix.de_conjunctive_rule(right, Evidence({Element({7}): 1.0}))
    assert get_backend() == "numpy"


def test_invalid_frame_and_backend() -> None:
    """拒绝不明确的框架、无效形状和未知后端。

    Returns:
        None: 任一非法输入被接受时断言失败。

    Examples:
        >>> test_invalid_frame_and_backend()
    """
    source = Evidence({Element("red"): 1.0})
    for frame in (["blue"], ["red", "red"]):
        with pytest.raises(ValueError):
            mass_vector(source, frame)
    with pytest.raises(TypeError):
        mass_vector(source, {"red"})
    with pytest.raises(ValueError):
        from_mass_vector([float("nan"), 1], ["red"])
    with pytest.raises(ValueError):
        combine_vectors([1.0], [0.0, 1.0])
    with pytest.raises(ValueError), use_backend("invalid"):
        pytest.fail("不应进入未知后端")
    assert get_backend() == "numpy"


def test_conflict_and_order() -> None:
    """验证极小非冲突质量不会被相消误差放大，并区分左右排列交。

    Returns:
        None: 归一化、完全冲突或次序错误时断言失败。

    Examples:
        >>> test_conflict_and_order()
    """
    certain = Evidence({Element({"red"}): 1.0})
    other = Evidence({Element({"blue"}): 1 - 1e-14, Element({"red"}): 1e-14})
    assert dual.ds_rule(certain, other) == certain
    assert dual.ds_rule(Evidence({Element("red"): 0.5}), other) == certain
    with pytest.raises(ValueError):
        dual.ds_rule(certain, Evidence({Element({"blue"}): 1.0}))
    left = Evidence({Element(("red", "blue")): 1.0})
    right = Evidence({Element(("blue", "red")): 1.0})
    assert dual.rps_right_rule(left, right) == right
    assert dual.rps_left_rule(left, right) == left
    with pytest.raises(TypeError, match="RPS"):
        dual.ds_rule(left, right)
    scalar = Evidence({Element("red"): 0.5, Element(7): 0.5})
    assert pignistic_probability_transformation(scalar) == scalar
    assert temperature_transformation(scalar, 2) == scalar


def test_torch_derivative() -> None:
    """对交集落在第一个单原子的质量求导。

    Returns:
        None: 当且仅当左焦元包含该原子时导数应为 1。

    Examples:
        >>> test_torch_derivative()
    """
    torch = pytest.importorskip("torch")
    with use_backend("torch"):
        source = torch.tensor([0.0, 0.2, 0.3, 0.5], requires_grad=True)
        combine_vectors(source, [0, 1, 0, 0])[1].backward()
        assert source.grad.tolist() == [0, 1, 0, 1]


def test_backend_import_boundary() -> None:
    """防止对数值库的直接导入扩散到算法和数据结构中。

    Returns:
        None: 新增的直接依赖将报告相应模块和行号。

    Examples:
        >>> test_backend_import_boundary()
    """
    root = Path(__file__).resolve().parents[1] / "dstz"
    for path in root.rglob("*.py"):
        if path == root / "math" / "backend.py":
            continue
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                assert node.func.id != "get_backend", (path, node.lineno)
            if isinstance(node, ast.ImportFrom):
                imports = [node.module or ""]
            elif isinstance(node, ast.Import):
                imports = [item.name for item in node.names]
            else:
                continue
            for module in imports:
                assert module.partition(".")[0] not in {"numpy", "torch", "jax", "scipy"}, (
                    path, node.lineno
                )
