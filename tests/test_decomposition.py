"""用含冲突和不可分离的证据检验规范分解。"""

import pytest

from dstz import Element, Evidence, use_backend
from dstz.evpiece.decomposition import canonical_weights, cautious_rule, from_canonical_weights
from dstz.evpiece.dual import conjunctive_rule


@pytest.mark.parametrize("name", ["numpy", "torch", "jax"])
def test_canonical_roundtrip(name: str) -> None:
    """检验权重大于 1 的广义因子和空集参与重建的情形。

    Args:
        name: `numpy`、`torch` 或 `jax`。

    Returns:
        None: 分解、重建或幂等性错误时断言失败。

    Examples:
        >>> test_canonical_roundtrip("numpy")
    """
    pytest.importorskip(name)
    frame = {"rain", "dry"}
    rain, dry, full = Element({"rain"}), Element({"dry"}), Element(frame)
    source = Evidence({rain: 0.4, dry: 0.3, full: 0.3})
    with use_backend(name):
        weights = canonical_weights(source)
        assert weights == pytest.approx({Element(set()): 1.4, rain: 3 / 7, dry: 0.5})
        assert from_canonical_weights(weights, frame) == pytest.approx(source)
        assert cautious_rule(source, source) == pytest.approx(source)
        first = Evidence({rain: 0.6, full: 0.4})
        second = Evidence({dry: 0.5, full: 0.5})
        combined = conjunctive_rule(first, second)
        assert combined[Element(set())] == 0.3
        assert cautious_rule(first, second) == pytest.approx(combined)
        assert cautious_rule(combined, first) == pytest.approx(combined)
        assert from_canonical_weights(canonical_weights(combined), frame) == pytest.approx(combined)
        assert from_canonical_weights({}, frame) == {full: 1.0}


def test_invalid_decomposition() -> None:
    """分解拒绝零公共函数，重建拒绝负质量或无穷权重。

    Returns:
        None: 非法分解未被拦截时断言失败。

    Examples:
        >>> test_invalid_decomposition()
    """
    frame = {1, 2}
    with pytest.raises(ValueError, match="全集质量"):
        canonical_weights(Evidence({Element({1}): 1.0}), frame)
    for weight in (0.0, float("inf"), 1.5):
        with pytest.raises(ValueError):
            from_canonical_weights({Element({1}): weight}, frame)
    with pytest.raises(ValueError):
        from_canonical_weights({Element(frame): 1.0}, frame)
    with pytest.raises(ValueError):
        canonical_weights(Evidence({Element({1}): 0.2}), frame)
    with pytest.raises(ValueError):
        from_canonical_weights({Element(set()): 1 + 5e-13}, frame)


def test_small_frame_mass() -> None:
    """小于旧截断阈值的全集质量应当能再次分解。

    Returns:
        None: 若全集丢失或对无用的全集权重取指数溢出则失败。

    Examples:
        >>> test_small_frame_mass()
    """
    full, single = Element({1, 2}), Element({1})
    for tiny in (1e-13, 1e-310):
        source = Evidence({single: 1 - tiny, full: tiny})
        weights = canonical_weights(source)
        assert weights[single] == pytest.approx(tiny, rel=1e-12, abs=0)
        restored = from_canonical_weights(weights, full.value)
        assert restored[full] == pytest.approx(tiny, rel=1e-12, abs=0)
        assert canonical_weights(restored)[single] > 0
