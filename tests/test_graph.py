"""验证图焦元及其组合规则。"""

from collections.abc import Iterable
from dataclasses import FrozenInstanceError

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.evpiece.dual import ds_rule, graph_rule


@pytest.mark.parametrize('copies', [1, 2])
def test_graph_identity(copies: int) -> None:
    """验证图的不可变性、方向、孤立点和端点约束。

    Args:
        copies: 同一条边的输入次数。

    Returns:
        None: 断言通过时结束。

    Examples:
        >>> test_graph_identity(2)
    """
    graph = Graph('abc', [('a', 'b')] * copies)
    assert isinstance(graph.vertices, frozenset)
    assert isinstance(graph.edges, frozenset)
    assert {graph: 1}[Graph('cba', [('a', 'b')])] == 1
    with pytest.raises(FrozenInstanceError):
        graph.vertices = frozenset()
    with pytest.raises(ValueError):
        Graph('a', [('a', 'b')])
    with pytest.raises(ValueError):
        Graph('a', [('a', 'a')])
    reverse = Graph('abc', [('b', 'a')])
    ev = Evidence({Element(graph): 0.4, Element(reverse): 0.6})
    assert len(ev) == 2
    with pytest.raises(TypeError):
        ds_rule(ev, ev)
    with pytest.raises(TypeError):
        graph_rule(ev, ev, lambda left, right: left.vertices & right.vertices)
    assert graph_rule(ev, Evidence({Element(graph): 1.0})) == {
        Element(graph): 0.4, Element(Graph('abc')): 0.6,
    }


@pytest.mark.parametrize('order', ['cab', ('c', 'a', 'b')])
def test_chain_and_operation(order: Iterable[str]) -> None:
    """验证链的相邻顺序、图交和自定义图并。

    Args:
        order: 按 c、a、b 排列的字符串或元组。

    Returns:
        None: 断言通过时结束。

    Examples:
        >>> test_chain_and_operation('cab')
    """
    chain = Graph.from_order(iter(order))
    assert chain == Graph('abc', [('c', 'a'), ('a', 'b')])
    assert Graph.from_order('a') == Graph('a')
    assert Graph.from_order(()) == Graph(())
    with pytest.raises(ValueError):
        Graph.from_order('aba')
    assert chain.intersection(Graph.from_order('cb')) == Graph('cb')
    left = Evidence({Element(chain): 1.0})
    right = Evidence({Element(Graph.from_order('bd')): 1.0})
    assert graph_rule(left, right, Graph.union) == {
        Element(Graph.from_order('cabd')): 1.0,
    }


@pytest.mark.parametrize('mass', [0.25, 0.5])
def test_graph_dst_and_conflict(mass: float) -> None:
    """验证无边图退化为 DST，并核对部分和完全冲突。

    Args:
        mass: 左侧证据中单顶点焦元的质量。

    Returns:
        None: 断言通过时结束。

    Examples:
        >>> test_graph_dst_and_conflict(0.5)
    """
    left = Evidence({Element({'a'}): mass, Element({'a', 'b'}): 1.0 - mass})
    right = Evidence({Element({'b'}): 0.5, Element({'a', 'b'}): 0.5})
    first, second = (
        Evidence({Element(Graph(k.value)): m for k, m in ev.items()})
        for ev in (left, right)
    )
    result = graph_rule(first, second)
    projected = {Element(set(k.value.vertices)): m for k, m in result.items()}
    assert projected == ds_rule(left, right)
    empty = Element(Graph(()))
    assert graph_rule(first, second, normalize=False)[empty] == mass * 0.5
    other = Evidence({Element(Graph('c')): 1.0})
    assert graph_rule(first, other, normalize=False) == {empty: 1.0}
    with pytest.raises(ValueError, match='完全冲突'):
        graph_rule(first, other)
