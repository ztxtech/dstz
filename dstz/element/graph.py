"""图焦元与组合规则，参考 arXiv:2402.13058v2 §4 的随机图集与模式运算。

这里选用无自环的简单有向图。默认图交只保留共同顶点与共同边，
不会像 RPS 左交那样按左侧顺序重新连接剩余顶点。
"""

from collections.abc import Hashable, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Graph:
    """以顶点集和有向边集共同标识的不可变图，可用作 `Element` 的值。"""

    vertices: frozenset[Hashable]
    edges: frozenset[tuple[Hashable, Hashable]]

    def __init__(
        self,
        vertices: Iterable[Hashable],
        edges: Iterable[tuple[Hashable, Hashable]] = (),
    ) -> None:
        """构造简单有向图，保留孤立顶点并合并重复边。

        Args:
            vertices: 所有可哈希的顶点。
            edges: 从起点到终点的二元组序列，默认无边。

        Returns:
            None: 初始化当前图。

        Raises:
            ValueError: 边的端点数量不为二、端点不在图中或存在自环。

        Examples:
            >>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
            True
        """
        nodes = frozenset(vertices)
        arcs = frozenset((source, target) for source, target in edges)
        for source, target in arcs:
            if source not in nodes or target not in nodes:
                raise ValueError('边的两个端点必须属于顶点集')
            if source == target:
                raise ValueError('简单有向图不允许自环')
        object.__setattr__(self, 'vertices', nodes)
        object.__setattr__(self, 'edges', arcs)

    @classmethod
    def from_order(cls, order: Iterable[Hashable]) -> 'Graph':
        """按给定顺序连接相邻顶点。

        Args:
            order: 不含重复顶点的排列，允许为空。

        Returns:
            Graph: 每条边从前一个顶点指向后一个顶点的链。

        Raises:
            ValueError: 排列中含重复顶点。

        Examples:
            >>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
            True
        """
        sequence = tuple(order)
        vertices = frozenset(sequence)
        if len(vertices) != len(sequence):
            raise ValueError('有向链的顶点不能重复')
        edges = ((sequence[index - 1], sequence[index]) for index in range(1, len(sequence)))
        return cls(vertices, edges)

    def intersection(self, other: 'Graph') -> 'Graph':
        """分别求顶点集和边集的交集。

        Args:
            other: 参与求交的另一张图。

        Returns:
            Graph: 只含共同顶点和共同有向边的图。

        Examples:
            >>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
            True
        """
        return Graph(self.vertices & other.vertices, self.edges & other.edges)

    def union(self, other: 'Graph') -> 'Graph':
        """分别求顶点集和边集的并集。

        Args:
            other: 参与求并的另一张图。

        Returns:
            Graph: 包含双方所有顶点和有向边的图。

        Examples:
            >>> Graph('a').union(Graph('b')) == Graph('ab')
            True
        """
        return Graph(self.vertices | other.vertices, self.edges | other.edges)
