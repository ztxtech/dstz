"""有限框架的质量转移与输入约束。"""

from copy import deepcopy

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.frame import coarsening, marginalization, refinement, vacuous_extension


def test_partition() -> None:
    """验证整块细化、部分相交时的粗化和空集质量。

    Returns:
        None: 断言通过时正常结束。

    Examples:
        >>> test_partition()
    """
    mapping = {'A': {1, 2}, 'B': {3}}
    empty = Element(set())
    ev = Evidence({empty: 0.1, Element({'A'}): 0.4, Element({'A', 'B'}): 0.5})
    before = deepcopy((ev, mapping))
    fine = refinement(ev, mapping)
    assert fine == {empty: 0.1, Element({1, 2}): 0.4, Element({1, 2, 3}): 0.5}
    assert coarsening(fine, mapping) == ev
    assert (ev, mapping) == before
    partial = Evidence({Element(1): 0.25, Element({2}): 0.25, Element({1, 3}): 0.5})
    assert coarsening(partial, mapping) == {Element({'A'}): 0.5, Element({'A', 'B'}): 0.5}


def test_product() -> None:
    """检查两个方向的柱状延拓及往返投影。

    Returns:
        None: 断言通过时正常结束。

    Examples:
        >>> test_product()
    """
    empty = Element(set())
    ev = Evidence({empty: 0.2, Element({'AB'}): 0.8})
    frame = {1, 2}
    before = deepcopy((ev, frame))
    left = vacuous_extension(ev, frame)
    right = vacuous_extension(ev, frame, 1)
    assert left == {empty: 0.2, Element({('AB', 1), ('AB', 2)}): 0.8}
    assert right == {empty: 0.2, Element({(1, 'AB'), (2, 'AB')}): 0.8}
    assert marginalization(left) == marginalization(right, 1) == ev
    assert marginalization(left, 1) == {empty: 0.2, Element(frame): 0.8}
    assert (ev, frame) == before


def test_projection() -> None:
    """检查非矩形焦元投影和重复质量合并。

    Returns:
        None: 断言通过时正常结束。

    Examples:
        >>> test_projection()
    """
    joint = Evidence({Element({('a', 1)}): 0.25, Element({('a', 2)}): 0.25,
                      Element({('a', 1), ('b', 2)}): 0.5})
    before = deepcopy(joint)
    assert marginalization(joint) == {Element({'a'}): 0.5, Element({'a', 'b'}): 0.5}
    assert marginalization(joint, 1) == {Element({1}): 0.25, Element({2}): 0.25,
                                         Element({1, 2}): 0.5}
    assert joint == before


def test_invalid_inputs() -> None:
    """拒绝残缺划分、排列、非法坐标和异常质量。

    Returns:
        None: 所有非法输入均被拒绝时正常结束。

    Examples:
        >>> test_invalid_inputs()
    """
    ev = Evidence({Element(1): 1.0})
    for operation in (refinement, coarsening):
        for mapping in ({}, {1: set()}, {1: {1}, 2: {1}}, {2: {2}}):
            with pytest.raises(ValueError):
                operation(ev, mapping)
        with pytest.raises(TypeError):
            operation(ev, {1: (1, 2)})
        with pytest.raises(TypeError):
            operation(Evidence({Element((1, 2)): 1.0}), {1: {1}, 2: {2}})
    for focal in ((1, 2), {1}, {(1, 2, 3)}, {'ab'}):
        with pytest.raises(TypeError):
            marginalization(Evidence({Element(focal): 1.0}))
    with pytest.raises(TypeError):
        vacuous_extension(Evidence({Element((1, 2)): 1.0}), {3})
    with pytest.raises(ValueError):
        vacuous_extension(ev, set())
    for axis in (-1, 2, True, 0.0):
        with pytest.raises(ValueError):
            vacuous_extension(ev, {2}, axis)
        with pytest.raises(ValueError):
            marginalization(vacuous_extension(ev, {2}), axis)
    for mass in (-0.1, 0.5, float('nan'), float('inf')):
        with pytest.raises(ValueError):
            refinement(Evidence({Element(1): mass}), {1: {2}})
