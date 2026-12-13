"""独立核对 Cheng 等（2026）例 1–7、命题 14 与通用评分排名计算。"""

from itertools import permutations, product

import numpy as np
import pytest

from dstz import Element, Evidence, rps_left_rule, rps_right_rule, use_backend
from dstz.element.adjacency import (
    adjacency_contains,
    adjacency_intersection,
    decode_adjacency,
    encode_adjacency,
    is_valid_adjacency,
    restrict_adjacency,
)
from dstz.evpiece.rps import (
    adjacency_rule,
    fuse_rankings,
    rps_marginal,
    rps_measures,
    rps_support_mass,
    sample_rankings,
)


@pytest.mark.parametrize('name', ['numpy', 'torch', 'jax'])
def test_encoding_and_restriction(name: str) -> None:
    """对照例 1、2 的手写矩阵，验证删掉连续节点后的重连。

    Args:
        name: 已安装的数组后端名称，允许 numpy、torch、jax。

    Returns:
        None: 断言矩阵类型、条目和还原次序。

    Examples:
        >>> test_encoding_and_restriction('numpy')
    """
    pytest.importorskip(name)
    with use_backend(name):
        matrix = encode_adjacency(Element(('B', 'D', 'C')), 'ABCD')
        assert type(matrix).__module__.startswith(name)
        assert matrix.tolist() == [[0, 0, 0, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 1, 1]]
        assert decode_adjacency(matrix, 'ABCD') == Element(('B', 'D', 'C'))
        full = encode_adjacency('ABCD', 'ABCD')
        part = restrict_adjacency(full, np.diag([1, 0, 1, 1]))
        assert type(part).__module__.startswith(name)
        assert part.tolist() == [[1, 0, 1, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 0, 1]]
        ends = restrict_adjacency(full, np.diag([1, 0, 0, 1]))
        assert decode_adjacency(ends, 'ABCD').value == ('A', 'D')
        assert adjacency_intersection(full, matrix).tolist() == encode_adjacency('BCD', 'ABCD').tolist()


def test_exact_encoding_image() -> None:
    """穷举三阶二值矩阵，验证可解码集合恰好等于含空排列的全部 16 种编码。

    Returns:
        None: 检查双射、秩、幂零性与非法输入的拒绝行为。

    Examples:
        >>> test_exact_encoding_image()
    """
    codes = {}
    for size in range(4):
        for event in permutations('ABC', size):
            matrix = encode_adjacency(event, 'ABC')
            codes[tuple(matrix.flat)] = event
            edges = matrix - np.diag(matrix.diagonal())
            assert np.linalg.matrix_rank(matrix) == size
            assert np.linalg.matrix_rank(edges) == max(size - 1, 0)
            assert not np.linalg.matrix_power(edges, max(size, 1)).any()
            if size >= 2:
                assert np.linalg.matrix_power(edges, size - 1).any()
    assert len(codes) == 16
    for entries in product((0, 1), repeat=9):
        matrix = np.array(entries).reshape(3, 3)
        assert is_valid_adjacency(matrix) == (entries in codes)
        if entries in codes:
            assert decode_adjacency(matrix, 'ABC').value == codes[entries]
        else:
            with pytest.raises(ValueError):
                decode_adjacency(matrix)


def test_invalid_inputs() -> None:
    """检查非二值输入、重复标签、越界选择与矩阵阶数不一致的反例。

    Returns:
        None: 所有非法输入应在返回计算结果前被拒绝。

    Examples:
        >>> test_invalid_inputs()
    """
    for value in ([], [1], [[0], [0, 1]], [[0.5]], [[float('nan')]], [[1 + 1j]], [[2]]):
        assert not is_valid_adjacency(value)
    for event, frame in [('A', ''), ('AA', 'AB'), ('B', 'AA'), ('C', 'AB')]:
        with pytest.raises(ValueError):
            encode_adjacency(event, frame)
    with pytest.raises(TypeError):
        encode_adjacency({'A', 'B'}, 'AB')
    matrix = encode_adjacency('A', 'AB')
    for mask in (np.eye(2), [[1, 1], [0, 0]], [[1]], [[0.5, 0], [0, 0]]):
        with pytest.raises(ValueError):
            restrict_adjacency(matrix, mask)
    with pytest.raises(ValueError):
        adjacency_intersection(matrix, matrix, side='both')
    with pytest.raises(ValueError):
        adjacency_contains(matrix, [[1]])
    with pytest.raises(ValueError):
        decode_adjacency(matrix, 'AA')
    for ev in (Evidence({Element(('A',)): 0.9}), Evidence({Element(()): 1.0}),
               Evidence({Element(('A', 'A')): 1.0}), Evidence({Element(('A',)): float('nan')})):
        with pytest.raises(ValueError):
            rps_measures('A', ev)
    with pytest.raises(TypeError):
        rps_support_mass(Evidence({Element({'A'}): 1.0}))


def test_belief_and_commonality() -> None:
    """复算例 3、4 的支持集质量、有序和无序信度与共性。

    Returns:
        None: 同时核对空查询的共性与似然。

    Examples:
        >>> test_belief_and_commonality()
    """
    ev = Evidence({Element(('A',)): 0.1, Element(('B',)): 0.2, Element(('C',)): 0.1,
                   Element(('A', 'C')): 0.2, Element(('C', 'A')): 0.15,
                   Element(('A', 'B', 'C')): 0.25})
    assert rps_support_mass(ev)[Element({'A', 'C'})] == pytest.approx(0.35)
    assert rps_measures(Element(('A', 'C')), ev) == pytest.approx({
        'bel_o': 0.4, 'bel_u': 0.55, 'q_o': 0.45, 'q_u': 0.6, 'pl_sup': 0.8, 'pl_oc': 0.65,
    })
    assert rps_measures((), ev) == pytest.approx({
        'bel_o': 0, 'bel_u': 0, 'q_o': 1, 'q_u': 1, 'pl_sup': 0, 'pl_oc': 0,
    })


def test_plausibility_and_intersection() -> None:
    """用例 5、6 与命题 14 复核两种似然、非单调性和左右次序。

    Returns:
        None: 反序事件仅贡献支持似然，左右交保留各自次序。

    Examples:
        >>> test_plausibility_and_intersection()
    """
    ev = Evidence({Element(('A',)): 0.2, Element(('C',)): 0.1,
                   Element(('A', 'C')): 0.3, Element(('C', 'A')): 0.15,
                   Element(('A', 'B', 'C')): 0.25})
    values = rps_measures('AC', ev)
    assert values['pl_sup'] == pytest.approx(1.0)
    assert values['pl_oc'] == pytest.approx(0.85)
    reverse = Evidence({Element(('B', 'A')): 1.0})
    assert rps_measures('A', reverse)['pl_oc'] == 1
    assert rps_measures('AB', reverse)['pl_oc'] == 0
    a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
    assert not adjacency_contains(a, b)
    assert adjacency_contains(a, b, ordered=False)
    assert adjacency_contains(a, encode_adjacency('AC', 'ABC'))
    assert adjacency_contains(a, encode_adjacency((), 'ABC'))
    assert adjacency_intersection(a, b).tolist() == [[1, 0, 1], [0, 0, 0], [0, 0, 1]]
    assert adjacency_intersection(a, b, side='right').tolist() == [[1, 0, 0], [0, 0, 0], [1, 0, 1]]


def test_orthogonal_sums() -> None:
    """对照例 7 的两组独立结果、共同冲突量和现有事件域左右规则。

    Returns:
        None: 检验部分冲突和完全冲突时的行为。

    Examples:
        >>> test_orthogonal_sums()
    """
    a, ab, ba = Element(('A',)), Element(('A', 'B')), Element(('B', 'A'))
    left = Evidence({a: 0.4, ab: 0.3, ba: 0.3})
    right = Evidence({Element(('C',)): 0.4, ab: 0.1, Element(('A', 'C', 'B')): 0.15,
                      Element(('C', 'B', 'A')): 0.35})
    for side, rule, expected in [('left', rps_left_rule, {a: 0.4, ab: 0.3, ba: 0.3}),
                                 ('right', rps_right_rule, {a: 0.4, ab: 0.25, ba: 0.35})]:
        raw = adjacency_rule(left, right, 'ABC', side=side, normalize=False)
        assert raw[Element(())] == pytest.approx(0.4)
        combined = adjacency_rule(left, right, 'ABC', side=side)
        assert combined == pytest.approx(expected)
        assert combined == pytest.approx(rule(left, right))
        with pytest.raises(ValueError, match='冲突'):
            adjacency_rule(left, Evidence({Element(('C',)): 1.0}), 'ABC', side=side)


def test_score_sampling() -> None:
    """用同均值的两项评分检查标准误、独立抽样、缺项和稳定的同分顺序。

    Returns:
        None: 固定种子复现相同分布，两种顺序的概率接近各半。

    Examples:
        >>> test_score_sampling()
    """
    scores = {'A': [3, 5], 'B': [4, 4], 'C': [9]}
    ev, errors = sample_rankings(scores, samples=5000, seed=31)
    assert errors == pytest.approx({'A': 1.0, 'B': 0.0})
    assert (ev, errors) == sample_rankings(scores, samples=5000, seed=31)
    assert ev == pytest.approx({Element(('A', 'B')): 0.5, Element(('B', 'A')): 0.5}, abs=0.03)
    tie, _ = sample_rankings({'B': [3, 3], 'A': [3, 3]}, samples=1)
    assert tie == {Element(('B', 'A')): 1.0}
    with pytest.raises(ValueError):
        sample_rankings(scores, samples=0)
    with pytest.raises(ValueError):
        sample_rankings({'A': [1, float('inf')]})


def test_ranking_fusion() -> None:
    """用四份抽象评分分布复算第 6 节的可靠度次序、组合质量和边际概率。

    Returns:
        None: 全排名经过部分排名筛选后，仅 A、B 保有质量。

    Examples:
        >>> test_ranking_fusion()
    """
    first = Evidence({Element(('A', 'C', 'B')): 0.6, Element(('B', 'A', 'C')): 0.4})
    second = Evidence({Element(('C', 'B', 'A')): 1.0})
    partial = Evidence({Element(('B', 'A')): 1.0})
    # 选择能独立算出四个可靠度的合成标准误，最低为 0，最高为 1。
    sources = [(first, dict.fromkeys('ABC', 0.28)), (second, dict.fromkeys('ABC', 1.0)),
               (partial, dict.fromkeys('AB', 0.0)), (partial, dict.fromkeys('AB', 7 / 150)),
               sample_rankings({'A': [2]})]
    combined, reliability = fuse_rankings(sources, 'ABC')
    assert list(reliability) == [0, 2, 3, 1]
    assert list(reliability.values()) == pytest.approx([0.86, 5 / 6, 0.81, 0.5])
    assert combined == pytest.approx({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
    assert rps_marginal(combined) == pytest.approx({Element('A'): 0.54, Element('B'): 0.46})
    tied = [(first, dict.fromkeys('ABC', 1.0)), (second, dict.fromkeys('ABC', 1.0))]
    same, weights = fuse_rankings(tied, 'ABC')
    assert weights == {0: 1.0, 1: 1.0} and same == first
    with pytest.raises(ValueError):
        fuse_rankings([sources[-1]], 'ABC')
    with pytest.raises(ValueError):
        fuse_rankings([(partial, {'A': 0.1})], 'ABC')
    with pytest.raises(ValueError):
        fuse_rankings(sources, 'ABC', coverage_weight=-0.1)


def test_maximum_entropy_weights() -> None:
    """按三项最大熵解的等比性质及位置约束独立检查边际概率。

    Returns:
        None: 检查首末项极限、均分、两侧偏好和混合长度排列。

    Examples:
        >>> test_maximum_entropy_weights()
    """
    ev = Evidence({Element(('A', 'B', 'C')): 1.0})
    for orness in [0.0, 0.2, 0.5, 0.7, 1.0]:
        probabilities = rps_marginal(ev, orness=orness)
        a, b, c = (probabilities[Element(key)] for key in 'ABC')
        assert a + b + c == pytest.approx(1.0)
        assert a + b / 2 == pytest.approx(orness)
        assert b * b == pytest.approx(a * c)
    mixed = Evidence({Element(('A',)): 0.2, Element(('C', 'B')): 0.8, Element(()): 0.0})
    assert rps_marginal(mixed, orness=0.75) == pytest.approx({
        Element('A'): 0.2, Element('C'): 0.6, Element('B'): 0.2,
    })
    with pytest.raises(ValueError):
        rps_marginal(mixed, orness=1.1)
