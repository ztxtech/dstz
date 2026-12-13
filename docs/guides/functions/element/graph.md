# 构造和合并有向图

[`dstz.element.graph` 的 API](../../../api/element/graph.md)

## 用有向边记录候选之间的关系 {#usage-dstz.element.graph.Graph}

[`Graph` · 查看原理和参数](../../../api/element/graph.md#dstz.element.graph.Graph)

若观测同时包含先后关系和没有连线的候选，分别收集全部顶点与已知的有向边。
例中只有一条边，三个顶点却都在图中。
把图包装成元素后，即可为整张图分配质量。

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## 检查没有连边的顶点是否保留 {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · 查看原理和参数](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

从边表建图前先准备完整的顶点清单，尤其要列出没有出现在边表里的节点。
示例只连了 a 到 b，核对顶点集仍得到 `True`，说明 c 也被保存了。
还可以用 `features` 分别记录顶点的判断。第二次建图时，A 的值为 `0`，
B 的值为 `0.25`，C 没有记录。读取 A 能得到 `0`，可以和缺失的 C 区分。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## 把操作步骤转成相邻依赖关系 {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · 查看原理和参数](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

已知步骤顺序时，按执行先后传入互不重复的步骤名。
示例确认先 a 后 b 等价于一条从 a 指向 b 的边。
步骤名含多个字符时用列表传入，避免按字符拆分。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## 找出两份流程中一致的方向 {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · 查看原理和参数](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

比较流程之前先统一步骤名称，再取两张图的交集。
例中双方都有 a 和 b，但连接方向相反，因此结果与只含两个顶点的无边图相等。
判断是否完全没有共同步骤时要检查顶点集。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## 汇总多份记录中出现的步骤 {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · 查看原理和参数](../../../api/element/graph.md#dstz.element.graph.Graph.union)

整理两份局部流程时，把各自观察到的顶点和边放入不同图中，再取并集。
例中两个孤立顶点都得以保留，结果与仅含 a 和 b 的图相等。
若还要推断先后关系，需要额外证据来补边。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 核对两张图在同一个顶点上的不同判断 {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · 查看原理和参数](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

调用图交或图并时传入处理两侧取值的规则。只出现一次的值直接保留，
双方都未赋值的顶点仍然缺省。

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
