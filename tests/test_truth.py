"""将三值编码与论文算例、传统集合质量和实际图运算逐一比较。"""

import json
from collections import Counter
from enum import Enum
from functools import partial

import pytest

from dstz import Element, Evidence, Graph, graph_rule, pl, plot_focals, ternary_codes
from dstz.element.combination import max_deng_codes, powerset, simple_space, ternary_features
from dstz.element.permutation import permutation_set
from dstz.evpiece import generalized_bayes, ternary_mass
from dstz.math.stat.distribution import max_deng_entropy_distribution
from dstz.serialization import dumps, loads


def test_focal_truth() -> None:
    """验证七行 TBM 对照表和相同顶点上的不同判断。

    **Args:** 无需传参，使用 A、B、C 框架。

    Returns:
        None: 逐行核对真值及质量，检查 JSON 往返。

    Examples:
        >>> test_focal_truth()
    """
    expected = {'A': (1, -1, -1), 'B': (-1, 1, -1), 'C': (-1, -1, 1),
                'AB': (0, 0, -1), 'AC': (0, -1, 0), 'BC': (-1, 0, 0), 'ABC': (0, 0, 0)}
    for subset, code in expected.items():
        assert tuple(ternary_features('ABC', Element(set(subset))).values()) == code
    values = ternary_features(simple_space(3), {'A', 'B'})
    uncertain = Graph('ABC', [('A', 'B')], features=values)
    values.update(A=1, B=1)
    together = Graph('ABC', [('A', 'B')], features=values)
    evidence = Evidence({Element(uncertain): 0.2, Element(together): 0.8})
    assert len(evidence) == 2
    assert dict(uncertain.features) == {'A': 0, 'B': 0, 'C': -1}
    assert uncertain != Graph('ABC', [('A', 'B')])
    assert loads(dumps(evidence)) == evidence
    assert dumps(Evidence(reversed(list(evidence.items())))) == dumps(evidence)
    assert ternary_features(['red', 'blue'], 'red') == {'red': 1, 'blue': -1}
    labels = Enum('Labels', {'A': 1, 'B': 2})
    assert ternary_features(labels, {labels.A}) == {labels.A: 1, labels.B: -1}
    assert {tuple(ternary_features(labels, focal).values()) for focal in powerset(set(labels))} == {
        (1, -1), (-1, 1), (0, 0),
    }
    assert {order.value for order in permutation_set(set(labels))} == {
        (labels.A,), (labels.B,), (labels.A, labels.B), (labels.B, labels.A),
    }
    with pytest.raises(ValueError):
        ternary_features(labels, {1})


def test_joint_states() -> None:
    """核对 FSS 式 (11)–(12) 的独立事件和式 (14) 的两行三值记录。

    **Args:** 无需传参。取两个独立事件的概率为 0.6 和 0.25。

    Returns:
        None: 四个确定状态保留全假事件，三命题算例保留半真与同时为真的差别。

    Examples:
        >>> test_joint_states()
    """
    states = {(-1, -1): 0.30, (1, -1): 0.45, (-1, 1): 0.10, (1, 1): 0.15}
    records = Evidence({Element(Graph('AB', features={'A': x, 'B': y})): p
                        for (x, y), p in states.items()})
    independent = generalized_bayes({'A': 0.6, 'B': 0.25}, normalize=False)
    assert ternary_mass(records) == pytest.approx(dict(independent))

    open_record = Graph('ABC', features={'A': 0, 'B': 0, 'C': 0})
    joint_record = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
    records = Evidence({Element(open_record): 0.2, Element(joint_record): 0.8})
    assert ternary_mass(records) == {Element(set('ABC')): 0.2, Element(set('AB')): 0.8}


def test_maximum_entropy_projection() -> None:
    """验证 FSS 表 3–4 的 5、19 个状态及对应的集合质量。

    **Args:** 无需传参，使用两个小框架。

    Returns:
        None: 所有投影与独立的最大 Deng 熵分布吻合。

    Examples:
        >>> test_maximum_entropy_projection()
    """
    assert list(ternary_codes(2)) == [
        (-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 0), (0, 1), (1, -1), (1, 0), (1, 1),
    ]
    assert list(max_deng_codes(1)) == [(0,)]
    assert set(max_deng_codes(2)) == {(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)}
    for frame, count in [('AB', 5), ('ABC', 19)]:
        codes = list(max_deng_codes(len(frame)))
        assert len(codes) == len(set(codes)) == count
        assert all(0 in code for code in codes)
        totals = Counter(Element({frame[i] for i, value in enumerate(row) if value != -1})
                         for row in codes)
        expected = max_deng_entropy_distribution(len(frame))
        assert {key: n / count for key, n in totals.items()} == pytest.approx(dict(expected))


def test_feature_rules() -> None:
    """检查逐顶点规则、单侧值、相同结果的累加及真正的空交。

    **Args:** 无需传参，使用有向边、孤立点和连续特征。

    Returns:
        None: 判断随焦元合并，空图仍按原规则处理。

    Examples:
        >>> test_feature_rules()
    """
    left = Graph('ABC', [('A', 'B')], features={'A': 0, 'B': 0.25, 'C': 1})
    right = Graph('ABD', [('A', 'B')], features={'A': 1, 'B': 0.75, 'D': -1})
    with pytest.raises(ValueError, match='feature_rule'):
        left.intersection(right)
    rules = {'A': {(0, 1): 0, (1, 1): 0}}

    def merge(node: str, x: float, y: float) -> float:
        """按顶点分别查表或平均测量值。

        Args:
            node: 顶点名称。
            x: 左侧特征。
            y: 右侧特征。

        Returns:
            float: 新的顶点值。

        Examples:
            >>> test_feature_rules()
        """
        if node in rules:
            return rules[node][x, y]
        return (x + y) / 2

    shared = left.intersection(right, feature_rule=merge)
    assert shared == Graph('AB', [('A', 'B')], features={'A': 0, 'B': 0.5})
    assert dict(left.union(right, feature_rule=merge).features) == {
        'A': 0, 'B': 0.5, 'C': 1, 'D': -1,
    }
    assert left.intersection(Graph('AB')) == Graph('AB', features={'A': 0, 'B': 0.25})
    first = Evidence({Element(left): 0.4, Element(Graph('A', features={'A': 1})): 0.6})
    second = Evidence({Element(Graph('A', features={'A': 1})): 0.8, Element(Graph('Z')): 0.2})
    operation = partial(Graph.intersection, feature_rule=merge)
    result = graph_rule(first, second, operation, normalize=False)
    target = Element(Graph('A', features={'A': 0}))
    assert result == pytest.approx({target: 0.8, Element(Graph(())): 0.2})
    assert graph_rule(first, second, operation) == {target: 1.0}
    assert loads(dumps(Evidence({Element(shared): 1.0}))) == {Element(shared): 1.0}


def test_invalid_features() -> None:
    """检查特征、框架以及手写 JSON 的异常输入。

    **Args:** 无需传参，覆盖运行时构造与读回。

    Returns:
        None: 每种异常均在丢失信息之前被拒绝。

    Examples:
        >>> test_invalid_features()
    """
    for value in (True, '1', None):
        with pytest.raises(TypeError):
            Graph('A', features={'A': value})
    for value in (2, -2, float('nan'), float('inf')):
        with pytest.raises(ValueError):
            Graph('A', features={'A': value})
    for pairs in [[['A', 0], ['A', 1]], [['A', 1], ['A', 1]], [['B', 0]], [['A', 2]],
                  [['A', True]], [['A']], ['AB'], [['A', '1']]]:
        data = {'vertices': ['A'], 'edges': [], 'features': pairs}
        with pytest.raises(ValueError):
            loads(json.dumps({'version': 1, 'records': [[data, 1.0]]}))
    for frame, focal in [('AA', 'A'), ('A', set()), ('A', 'B')]:
        with pytest.raises(ValueError):
            ternary_features(frame, focal)
    with pytest.raises(TypeError):
        ternary_features('AB', ('A', 'B'))
    with pytest.raises(ValueError):
        max_deng_codes(0)
    with pytest.raises(TypeError):
        max_deng_codes(True)


def test_feature_labels() -> None:
    """核对绘图后两个同名顶点显示的真值。

    **Args:** 无需传参，使用绘图扩展。

    Returns:
        None: 图面文字能区分零和小数。

    Examples:
        >>> test_feature_labels()
    """
    pytest.importorskip('matplotlib')
    evidence = Evidence({Element(Graph('A', features={'A': 0})): 0.4,
                         Element(Graph('A', features={'A': 0.125})): 0.6})
    drawing = plot_focals(evidence)
    assert [axis.texts[0].get_text() for axis in drawing.axes] == ['A\n0.125', 'A\n0']


def test_project_records() -> None:
    """按 FSS 表 5 和式 (22)–(23) 计算集合质量和似然度。

    **Args:** 无需传参，使用两项检测的五种记录。

    Returns:
        None: 同时检查全假记录、字段缺失和非法输入。

    Examples:
        >>> test_project_records()
    """
    rows = {(1, -1): 0.1, (-1, 1): 0.05, (1, 1): 0.2, (1, 0): 0.25, (0, 0): 0.4}
    records = Evidence({Element(Graph('AB', features={'A': x, 'B': y})): p
                        for (x, y), p in rows.items()})
    mass = ternary_mass(records)
    assert mass == pytest.approx({Element({'A'}): 0.1, Element({'B'}): 0.05,
                                  Element({'A', 'B'}): 0.85})
    assert pl(Element('A'), mass) == pytest.approx(0.95)
    negative = Element(Graph('A', features={'A': -1}))
    assert ternary_mass(Evidence({negative: 1.0})) == {Element(set()): 1.0}
    for other in [Graph('A'), Graph('B', features={'B': 1}), Graph('A', features={'A': 0.1})]:
        with pytest.raises(ValueError):
            ternary_mass(Evidence({negative: 0.5, Element(other): 0.5}))
    for value in [0.5, float('nan'), -1.0]:
        with pytest.raises(ValueError):
            ternary_mass(Evidence({negative: value}))
    with pytest.raises(TypeError):
        ternary_mass(Evidence({Element('A'): 1.0}))
