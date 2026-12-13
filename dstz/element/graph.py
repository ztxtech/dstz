"""用有向图表示焦元，按指定规则合并顶点、边和特征。

图焦元与组合规则参考 arXiv:2402.13058v2 §4 的随机图集与模式运算。
这里选用无自环的简单有向图。默认图交只保留共同顶点与共同边，
不会像 RPS 左交那样按左侧顺序重新连接剩余顶点。
"""

import math
from collections.abc import Callable, Hashable, Iterable, Mapping
from dataclasses import dataclass
from numbers import Integral, Real
from typing import Optional, Union

Feature = Union[int, float]
FeatureRule = Callable[[Hashable, Feature, Feature], Feature]


@dataclass(frozen=True)
class Graph:
    """以顶点、有向边和可选的顶点特征共同标识一个图焦元。

    `dict(graph.features)` 给出这一个焦元对各顶点的判断。真值不同的两张图
    可以分别赋予质量。顶点上没有记录的特征与显式的 0 可以区分。

    Usage:
        用有向边记录候选之间的关系

        若观测同时包含先后关系和没有连线的候选，分别收集全部顶点与已知的有向边。
        例中只有一条边，三个顶点却都在图中。
        把图包装成元素后，即可为整张图分配质量。

    References:
        [Zhan、Li 与 Deng（2024）](https://arxiv.org/abs/2402.13058v2) 第 4 节给出图焦元的定义。
        `Graph.__init__` 说明本包如何额外保存每个顶点的特征。

    Examples:
        >>> from dstz.element.graph import Graph
        >>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
        >>> len(graph.edges), sorted(graph.vertices)
        (1, ['a', 'b', 'c'])
    """

    vertices: frozenset[Hashable]
    edges: frozenset[tuple[Hashable, Hashable]]
    features: frozenset[tuple[Hashable, Feature]] = frozenset()

    def __init__(
        self,
        vertices: Iterable[Hashable],
        edges: Iterable[tuple[Hashable, Hashable]] = (),
        *,
        features: Union[Mapping[Hashable, Feature], Iterable[tuple[Hashable, Feature]]] = (),
    ) -> None:
        """构造简单有向图，保留孤立顶点并合并重复边。

        Usage:
            检查没有连边的顶点是否保留

            从边表建图前先准备完整的顶点清单，尤其要列出没有出现在边表里的节点。
            示例只连了 a 到 b，核对顶点集仍得到 `True`，说明 c 也被保存了。
            还可以用 `features` 分别记录顶点的判断。第二次建图时，A 的值为 `0`，
            B 的值为 `0.25`，C 没有记录。读取 A 能得到 `0`，可以和缺失的 C 区分。

        Args:
            vertices (Iterable[Hashable]): 所有可哈希的顶点，允许为空。
            edges (Iterable[tuple[Hashable, Hashable]]): 起点和终点组成的二元组序列，
                默认 `()` 表示无边。两端必须不同且都属于顶点集。
            features: 顶点到真值或连续测量值的映射，也可传键值对序列。默认 `()` 表示
                无特征。整数限 −1、0、1，浮点数可取任意有限值，量纲由调用方约定。

        Returns:
            None: 初始化当前图。

        Raises:
            TypeError: 顶点不可哈希、输入不能迭代、特征为布尔值或非实数。
            ValueError: 边格式错误、有自环、端点或特征不在图中、特征重复、
                整数越界或连续值非有限。

        References:
            Zhan、Li 与 Deng（2024），[Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)
            第 4 节。顶点特征是本包对图结构的扩展。三值编码依据 Zhan 等（2026），
            [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913) 表 1–2。

        Examples:
            >>> from dstz.element.graph import Graph
            >>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
            True
            >>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
            0
        """
        nodes = frozenset(vertices)
        arcs = frozenset((source, target) for source, target in edges)
        for source, target in arcs:
            if source not in nodes or target not in nodes:
                raise ValueError('边的两个端点必须属于顶点集')
            if source == target:
                raise ValueError('简单有向图不允许自环')
        entries = features.items() if isinstance(features, Mapping) else features
        values = {}
        for node, value in entries:
            if node not in nodes or node in values:
                raise ValueError('特征必须对应图中唯一的顶点')
            if isinstance(value, bool) or not isinstance(value, Real):
                raise TypeError('特征需要三值整数或连续实数')
            if isinstance(value, Integral):
                if value not in (-1, 0, 1):
                    raise ValueError('整数特征只能取 -1、0、1')
                values[node] = int(value)
            else:
                if not math.isfinite(value):
                    raise ValueError('连续特征必须有限')
                values[node] = float(value)
        object.__setattr__(self, 'features', frozenset(values.items()))
        object.__setattr__(self, 'vertices', nodes)
        object.__setattr__(self, 'edges', arcs)

    @classmethod
    def from_order(cls, order: Iterable[Hashable]) -> 'Graph':
        r"""按给定顺序连接相邻顶点。

        对长度为 $n$ 的序列，边集为

        $$
        E=\{(v_i,v_{i+1})\mid 1\le i<n\}.
        $$

        Usage:
            把操作步骤转成相邻依赖关系

            已知步骤顺序时，按执行先后传入互不重复的步骤名。
            示例确认先 a 后 b 等价于一条从 a 指向 b 的边。
            步骤名含多个字符时用列表传入，避免按字符拆分。

        Args:
            order (Iterable[Hashable]): 由互异、可哈希顶点组成的序列，允许为空。

        Returns:
            Graph: 每条边从前一个顶点指向后一个顶点的链。

        Raises:
            TypeError: 顶点不可哈希或输入不可迭代。
            ValueError: 排列中含重复顶点。

        References:
            `dstz/element/graph.py @ v0.0.8` 的 `Graph.from_order` 约定用有向链表示排列。

        Examples:
            >>> from dstz.element.graph import Graph
            >>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
            True
        """
        sequence = tuple(order)
        vertices = frozenset(sequence)
        if len(vertices) != len(sequence):
            raise ValueError('有向链的顶点不能重复')
        edges = ((sequence[index - 1], sequence[index]) for index in range(1, len(sequence)))
        return cls(vertices, edges)

    def _merge_features(
        self, other: 'Graph', nodes: frozenset[Hashable], rule: Optional[FeatureRule],
    ) -> dict[Hashable, Feature]:
        """只合并结果图中存在的顶点特征。

        Usage:
            核对两张图在同一个顶点上的不同判断

            调用图交或图并时传入处理两侧取值的规则。只出现一次的值直接保留，
            双方都未赋值的顶点仍然缺省。

        Args:
            other: 右侧图，规则参数按左右次序传递。
            nodes: 参与结果的顶点集合。
            rule: 接收顶点、左值和右值的函数，或用 `None` 要求共有值一致。

        Returns:
            dict[Hashable, Feature]: 按顶点索引的合并结果，构造图时再校验数值。

        Raises:
            ValueError: 共有顶点特征不一致且没有提供规则。

        References:
            `dstz/element/graph.py @ v0.0.8` 的图交与图并。顶点值的合并由调用者指定。

        Examples:
            >>> from dstz import Graph
            >>> a = Graph('x', features={'x': 1})
            >>> b = Graph('x', features={'x': 0})
            >>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
            {'x': 0}
        """
        result = {node: value for node, value in self.features if node in nodes}
        for node, right in other.features:
            if node not in nodes:
                continue
            if node not in result:
                result[node] = right
            elif rule is not None:
                result[node] = rule(node, result[node], right)
            elif result[node] != right:
                raise ValueError(f'顶点 {node!r} 的特征不同，请指定 feature_rule')
        return result

    def intersection(self, other: 'Graph', *, feature_rule: Optional[FeatureRule] = None) -> 'Graph':
        r"""分别求顶点集和边集的交集。

        对图 $G_i=(V_i,E_i)$，交集保留共同边，不重连顶点。

        $$
        G_1\cap G_2=(V_1\cap V_2,E_1\cap E_2).
        $$

        Usage:
            找出两份流程中一致的方向

            比较流程之前先统一步骤名称，再取两张图的交集。
            例中双方都有 a 和 b，但连接方向相反，因此结果与只含两个顶点的无边图相等。
            判断是否完全没有共同步骤时要检查顶点集。

        Args:
            other (Graph): 参与求交的另一张图。
            feature_rule: 共有特征的运算，依次接收顶点、左值、右值。默认 `None` 要求
                共有值一致。结果顶点仅一侧有特征时直接沿用该值。

        Returns:
            Graph: 只含共同顶点和共同有向边的图。

        Raises:
            ValueError: 共有值不同且未提供规则，或规则返回非法数值。
            TypeError: 规则返回布尔值或非实数。

        References:
            Zhan、Li 与 Deng（2024），[随机图集第 4 节](https://arxiv.org/abs/2402.13058v2)。
            本包选用顶点和有向边分别相交的规则。

        Examples:
            >>> from dstz.element.graph import Graph
            >>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
            True
        """
        nodes = self.vertices & other.vertices
        features = self._merge_features(other, nodes, feature_rule)
        return Graph(nodes, self.edges & other.edges, features=features)

    def union(self, other: 'Graph', *, feature_rule: Optional[FeatureRule] = None) -> 'Graph':
        r"""分别求顶点集和边集的并集。

        对图 $G_i=(V_i,E_i)$，并集为

        $$
        G_1\cup G_2=(V_1\cup V_2,E_1\cup E_2).
        $$

        Usage:
            汇总多份记录中出现的步骤

            整理两份局部流程时，把各自观察到的顶点和边放入不同图中，再取并集。
            例中两个孤立顶点都得以保留，结果与仅含 a 和 b 的图相等。
            若还要推断先后关系，需要额外证据来补边。

        Args:
            other (Graph): 参与求并的另一张图。
            feature_rule: 共有特征的运算，依次接收顶点、左值、右值。默认 `None` 要求
                共有值一致。结果顶点仅一侧有特征时直接沿用该值。

        Returns:
            Graph: 包含双方所有顶点和有向边的图。

        Raises:
            ValueError: 共有值不同且未提供规则，或规则返回非法数值。
            TypeError: 规则返回布尔值或非实数。

        References:
            Zhan、Li 与 Deng（2024），[随机图集第 4 节](https://arxiv.org/abs/2402.13058v2)。
            本包选用顶点和有向边分别取并的规则。

        Examples:
            >>> from dstz.element.graph import Graph
            >>> Graph('a').union(Graph('b')) == Graph('ab')
            True
        """
        nodes = self.vertices | other.vertices
        features = self._merge_features(other, nodes, feature_rule)
        return Graph(nodes, self.edges | other.edges, features=features)
