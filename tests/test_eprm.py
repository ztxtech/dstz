"""用 arXiv:2402.13058v2 表 2、图 9 和图 11 核对 EPRM，并覆盖规则边界。"""

from operator import sub

import pytest

from dstz import Element, Evidence, Graph
from dstz.evpiece.eprm import (
    eprm,
    pattern_fusion,
    ranking_decision,
    ranking_pattern,
    score_evidence,
    score_interval_counts,
)


def test_table_two() -> None:
    """表 2 的两个类别依次记作 A、B，第二行按表内的 A 录入。

    第 3.3 节的最大概率规则应用到图 4 会选择 B。这里以表 2 作为给定的
    三份证据，分别检验交、并两种模式算子和默认决策。

    Returns:
        None: 交集移除 0.075 的冲突，并集归并到全集。

    Examples:
        >>> test_table_two()
    """
    a, b, both = Element({'A'}), Element({'B'}), Element({'A', 'B'})
    sources = [Evidence({a: 0.925, b: 0.075}), Evidence({a: 1.0}), Evidence({both: 1.0})]
    assert pattern_fusion(sources, set.intersection) == {a: 1.0}
    assert pattern_fusion(sources, set.union) == {both: 1.0}
    assert eprm(sources, set.intersection) == {a}
    assert eprm(sources, set.union) == {a, b}
    assert sources[0] == {a: 0.925, b: 0.075}


def test_case_twelve() -> None:
    """将图 9 四组图的顶点依次改记为 A、B、C，复算图 11。

    表 4 第 1、3、4 行列出的均值均为 A < B < C，排序栏却为 A < C < B。
    此处直接按图 9 的箭头与标注质量录入，用各组标注总和消除舍入误差。

    Returns:
        None: 顺次融合的最大质量图和决策均给出 A < C < B。

    Examples:
        >>> test_case_twelve()
    """
    acb = Graph.from_order('ACB')
    abc = Graph.from_order('ABC')
    a_first = Graph('ABC', [('A', 'B'), ('A', 'C')])
    b_last = Graph('ABC', [('A', 'B'), ('C', 'B')])
    c_first = Graph('ABC', [('C', 'B'), ('C', 'A')])
    c_last = Graph('ABC', [('A', 'C'), ('B', 'C')])
    b_first = Graph('ABC', [('B', 'C'), ('B', 'A')])
    rows = [
        {acb: 507, a_first: 167, b_last: 165, c_first: 160},
        {abc: 509, a_first: 175, c_last: 158, b_first: 158},
        {acb: 504, b_last: 166, a_first: 166, c_first: 163},
        {acb: 505, b_last: 168, c_first: 163, a_first: 163},
    ]
    sources = []
    for row in rows:
        total = sum(row.values())
        sources.append(Evidence({Element(graph): weight / total for graph, weight in row.items()}))
    fused = pattern_fusion(sources, ranking_pattern)
    assert sum(fused.values()) == pytest.approx(1)
    assert max(fused, key=fused.get) == Element(acb)
    assert eprm(sources, ranking_pattern, ranking_decision) == {('A', 'C', 'B')}


def test_fusion_order_and_preferences() -> None:
    """非结合算子按左结合运算，保留数值零和外部偏好。

    Returns:
        None: 模式只作用于原始值，偏好只交给决策算子。

    Examples:
        >>> test_fusion_order_and_preferences()
    """
    values = [Evidence({Element(x): 1.0}) for x in (7, 4, 3)]
    assert pattern_fusion(iter(values), sub) == {Element(0): 1.0}
    assert pattern_fusion(reversed(values), sub) == {Element(-8): 1.0}
    assert eprm(values, sub, lambda ev, *, offset: next(iter(ev)).value + offset,
                preferences={'offset': 3}) == 3
    with pytest.raises(ValueError, match='完全冲突'):
        pattern_fusion(values, sub, is_empty=lambda value: value == 0)
    left = Evidence({Element({'A'}): 0.125, Element({'B'}): 0.25, Element({'C'}): 0.625})
    right = Evidence({Element({'A', 'B'}): 1.0})
    assert pattern_fusion([left, right], set.intersection) == {
        Element({'A'}): 1 / 3, Element({'B'}): 2 / 3,
    }


def test_invalid_sources() -> None:
    """拒绝非法质量、正空事件质量、无来源和完全冲突。

    Returns:
        None: 归一化只用于保留了正质量的组合结果。

    Examples:
        >>> test_invalid_sources()
    """
    a, b = Element({'A'}), Element({'B'})
    for mass in (-0.1, 0.5, float('nan'), float('inf')):
        with pytest.raises(ValueError):
            pattern_fusion([Evidence({a: mass})], set.union)
    for empty in (set(), (), Graph(())):
        with pytest.raises(ValueError, match='空事件'):
            pattern_fusion([Evidence({Element(empty): 1.0})], set.union)
    with pytest.raises(ValueError):
        pattern_fusion([], set.union)
    with pytest.raises(ValueError, match='完全冲突'):
        pattern_fusion([Evidence({a: 1.0}), Evidence({b: 1.0})], set.intersection)
    graph = Evidence({Element(Graph('A')): 1.0})
    assert pattern_fusion([graph, graph], Graph.intersection) == graph


def test_interval_counts_and_pooled_mean() -> None:
    """按观测次数计闭区间端点，合并组均值按实际样本数加权。

    Returns:
        None: AB 合并后均值为 3.5，排在 C 的 4 之前。直接平均两项均值会得到 4.5。

    Examples:
        >>> test_interval_counts_and_pooled_mean()
    """
    scores = {'A': [0, 0, 0, 6], 'B': [6, 9], 'C': [4]}
    assert score_interval_counts(scores) == {
        frozenset('A'): 6, frozenset('B'): 3, frozenset('C'): 1,
        frozenset('AB'): 2, frozenset('AC'): 1,
    }
    assert score_evidence(scores) == {
        Element(Graph.from_order('ACB')): 10 / 13,
        Element(Graph('ABC', [('A', 'C'), ('B', 'C')])): 2 / 13,
        Element(Graph('ABC', [('A', 'B'), ('C', 'B')])): 1 / 13,
    }
    tied = score_evidence({'B': [1], 'A': [1], 'C': [4]})
    assert ranking_decision(tied) == {('A', 'C'), ('B', 'C')}
    assert score_interval_counts({'A': [0, 2], 'B': [1], 'C': [1]}) == {frozenset('A'): 2}


def test_score_to_decision() -> None:
    """由两组分数直接推得完整排序，验证算法 2–5 的连接。

    Returns:
        None: 两组观测均支持 A 与 B 低于 C，第二组还支持 A 低于 B。

    Examples:
        >>> test_score_to_decision()
    """
    first = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
    second = score_evidence({'A': [1], 'B': [2], 'C': [3]})
    assert pattern_fusion([first, second], ranking_pattern) == {Element(Graph.from_order('ABC')): 1.0}
    assert eprm([first, second], ranking_pattern, ranking_decision) == {('A', 'B', 'C')}


def test_interval_boundaries() -> None:
    """完全重叠的区间没有有效计数，缺测和非有限分数也不能分配质量。

    Returns:
        None: 对无可用分数的输入明确报错。

    Examples:
        >>> test_interval_boundaries()
    """
    for scores in ({'A': [1]}, {'A': [1, 2], 'B': [2, 1]}):
        assert score_interval_counts(scores) == {}
        with pytest.raises(ValueError, match='归一化'):
            score_evidence(scores)
    for scores in ({}, {'A': []}, {'A': [True]}, {'A': [float('nan')]}, {'A': [float('inf')]}):
        with pytest.raises(ValueError):
            score_interval_counts(scores)


def test_ranking_conflict_and_cycles() -> None:
    """方向相反的票逐一抵消，闭环按首次遍历的闭合边断开。

    Returns:
        None: 少数方向消失，平票得到空图，去环规则不受输入顺序影响。

    Examples:
        >>> test_ranking_conflict_and_cycles()
    """
    ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
    assert ranking_pattern(ab, ba) == Graph(())
    assert ranking_pattern(ba, ab, ab) == ab
    assert ranking_pattern(ab, ba, ba) == ba
    assert ranking_pattern(Graph.from_order('CA'), Graph.from_order('ABC')) == Graph.from_order('ABC')
    assert ranking_pattern(Graph.from_order('ABC'), Graph.from_order('CA')) == Graph.from_order('ABC')
    marked = Graph('AB', [('A', 'B')], features={'A': 0, 'B': 0.3})
    assert ranking_pattern(ab, marked) == marked
    with pytest.raises(ValueError, match='特征'):
        ranking_pattern(marked, Graph('A', features={'A': 1}))
    with pytest.raises(ValueError, match='完全冲突'):
        pattern_fusion([Evidence({Element(ab): 1.0}), Evidence({Element(ba): 1.0})], ranking_pattern)


def test_ranking_paths_and_ties() -> None:
    """算法 4 仅留最长分支，算法 5 保留并列路径、独立分量和无解情况。

    Returns:
        None: 单图按端点筛选最长路径，并列图先投票再读路径。

    Examples:
        >>> test_ranking_paths_and_ties()
    """
    long = Graph.from_order('ABCD')
    assert ranking_pattern(long, Graph.from_order('AED'), Graph.from_order('AD')) == long
    left = Graph.from_order('ABD')
    right = Graph.from_order('ACD')
    independent = Graph.from_order('EF')
    tied = Evidence({Element(left): 0.4, Element(right): 0.4, Element(independent): 0.2})
    assert ranking_decision(tied) == {('A', 'B', 'D'), ('A', 'C', 'D')}
    # S→A 和 A→T 分属两对端点的最长路径，拼出的 SAT 比 SBCT 短。
    shared = ranking_pattern(*map(Graph.from_order, ['SAT', 'SBCT', 'XAY']))
    assert ranking_decision(Evidence({Element(shared): 1.0})) == {
        tuple('SBCT'), tuple('SAY'), tuple('XAT'), tuple('XAY'),
    }
    graph = ranking_pattern(left, right, independent, Graph.from_order('AD'))
    assert ranking_decision(Evidence({Element(graph): 1.0})) == {
        ('A', 'B', 'D'), ('A', 'C', 'D'), ('E', 'F'),
    }
    assert ranking_decision(Evidence({Element(Graph('ABC')): 1.0})) == set()
    opposite = Evidence({Element(Graph.from_order(order)): 0.5 for order in ('AB', 'BA')})
    assert ranking_decision(opposite) == set()
    with pytest.raises(ValueError):
        ranking_decision(Evidence({Element(Graph('AB', [('A', 'B'), ('B', 'A')])): 1.0}))
    with pytest.raises(TypeError):
        ranking_decision(Evidence({Element({'A'}): 1.0}))
