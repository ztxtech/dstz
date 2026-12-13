"""用二值网络全枚举核对局部变量消元。"""

from itertools import product
from math import prod

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece import infer_marginal


def test_joint_enumeration() -> None:
    """逐组枚举焦元和全局赋值，核对乱序、多列连接及投影。

    Returns:
        None: 所有查询的焦元和质量均与枚举一致。

    Examples:
        >>> test_joint_enumeration()
    """
    factors = [
        (('雨', '湿'), Evidence({Element({(1, 1), (0, 0)}): 0.75,
                                Element({(1, 0), (0, 1)}): 0.25})),
        (('湿', '雨', '滑'), Evidence({Element({(1, 1, 1), (0, 0, 0), (0, 1, 0)}): 1.0})),
        (('雨',), Evidence({Element({1}): 0.6, Element({0, 1}): 0.4})),
        (('滑',), Evidence({Element({0}): 0.3, Element({0, 1}): 0.7})),
    ]
    for query in [('滑',), ('滑', '雨'), ('湿', '雨', '滑')]:
        expected = Evidence()
        for selected in product(*(evidence.items() for _, evidence in factors)):
            rows = set()
            for values in product((0, 1), repeat=3):
                state = {'雨': values[0], '湿': values[1], '滑': values[2]}
                for index, (scope, _) in enumerate(factors):
                    key = selected[index][0]
                    row = tuple(state[name] for name in scope)
                    if (row[0] if len(scope) == 1 else row) not in key.value:
                        break
                else:
                    target = tuple(state[name] for name in query)
                    rows.add(target[0] if len(query) == 1 else target)
            focal = Element(rows)
            expected[focal] = expected.get(focal, 0.0) + prod(mass for _, mass in selected)
        for ordered in (factors, factors[::-1]):
            assert infer_marginal(ordered, query, normalize=False) == pytest.approx(expected)
            valid = {key: mass for key, mass in expected.items() if key.value}
            normalized = {key: mass / sum(valid.values()) for key, mass in valid.items()}
            assert infer_marginal(ordered, query) == pytest.approx(normalized)


def test_disconnected_conflict() -> None:
    """核对独立分量消至零列后的冲突及全冲突行为。

    Returns:
        None: 未归一化时冲突完整保留，全冲突时拒绝归一化。

    Examples:
        >>> test_disconnected_conflict()
    """
    source = Evidence({Element(1): 1.0})
    factors = [(('雨',), source), (('灯',), source)]
    assert infer_marginal(factors, ('雨',), normalize=False) == {Element({1}): 1.0}
    factors.append((('灯',), Evidence({Element({0}): 0.25, Element({1}): 0.75})))
    factors.append((('门',), Evidence({Element(set()): 0.5, Element({0}): 0.5})))
    assert infer_marginal(factors, ('雨',), normalize=False) == {
        Element(set()): 0.625, Element({1}): 0.375}
    assert infer_marginal(factors, ('雨',)) == {Element({1}): 1.0}
    factors.append((('灯',), Evidence({Element(0): 1.0})))
    assert infer_marginal(factors, ('雨',), normalize=False) == {Element(set()): 1.0}
    with pytest.raises(ValueError, match='无法归一化'):
        infer_marginal(factors, ('雨',))
    assert source == {Element(1): 1.0}


def test_rare_compatible_paths() -> None:
    """即使所有相容路径的质量乘积小于浮点下限，归一化仍保留相对权重。

    Returns:
        None: 两条路径的质量比为一比二，独立分量不改变比例。

    Examples:
        >>> test_rare_compatible_paths()
    """
    first = Evidence({Element(0): 1.0, Element(1): 1e-200, Element(2): 2e-200})
    second = Evidence({Element(3): 1.0, Element(1): 1e-200, Element(2): 1e-200})
    factors = [(('状态',), first), (('状态',), second)]
    expected = {Element({1}): 1 / 3, Element({2}): 2 / 3}
    assert infer_marginal(factors, ('状态',)) == pytest.approx(expected)
    independent = Evidence({Element(set()): 1 - 1e-10, Element(0): 1e-10})
    factors.extend(((str(index),), independent) for index in range(33))
    assert infer_marginal(factors, ('状态',)) == pytest.approx(expected)


def test_invalid_inputs() -> None:
    """拒绝无效变量、质量、关系行和类型。

    Returns:
        None: 所有无效调用均抛出对应异常。

    Examples:
        >>> test_invalid_inputs()
    """
    source = Evidence({Element({1}): 1.0})
    factors = [(('雨',), source)]
    with pytest.raises(ValueError):
        infer_marginal([], ('雨',))
    for query in [(), ('未知',), ('雨', '雨'), (' ',)]:
        with pytest.raises(ValueError):
            infer_marginal(factors, query)
    for scope in [(), ('雨', '雨'), ('雨', '')]:
        with pytest.raises(ValueError):
            infer_marginal([(scope, source)], ('雨',))
    for atoms in [{1}, {(1,)}, {(1, 2, 3)}]:
        with pytest.raises(ValueError, match='等长'):
            infer_marginal([(('雨', '湿'), Evidence({Element(atoms): 1.0}))], ('雨',))
    for mass in [-0.5, 0.5, float('nan'), float('inf')]:
        with pytest.raises(ValueError):
            infer_marginal([(('雨',), Evidence({Element(1): mass}))], ('雨',))
    with pytest.raises(TypeError):
        infer_marginal(factors, '雨')
    with pytest.raises(TypeError):
        infer_marginal(factors, ('雨',), normalize=1)
    with pytest.raises(TypeError):
        infer_marginal([(('雨',), {})], ('雨',))
    with pytest.raises(TypeError):
        infer_marginal([(('雨',), Evidence({Element((1, 0)): 1.0}))], ('雨',))
