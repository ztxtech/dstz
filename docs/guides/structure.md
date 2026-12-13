# 集合、排列、图与数值后端

同样是 A、B、C 三个原子，集合能表达有哪些成员，排列还能表达先后次序，图可以表达分叉和汇合。先确定焦元的含义，再选焦元间的运算，最后决定如何处理空结果。

## 让焦元决定怎么交

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

图交保留共同顶点和共同边。第一张图没有 `A → C` 这条边，交完只剩两个孤立点。排列左交则筛掉 B，让 A、C 在结果中相邻。这个差别决定了两种交不能互换。

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

`combine_focals` 将两个焦元的原始取值交给二元函数，对相同结果累加质量乘积。它要求每一对只产生一个结果。`wang_orthogonal_rule` 允许多种候选顺序，另行均分该对的质量。`graph_rule` 默认按非空质量之和归一化，传 `normalize=False` 就能保留冲突。图只要还有顶点就不算空。

## 画出连接关系

`plot_focals` 接受一份排列证据或一份图证据。每个焦元一个子图，按质量排序。下面第一张图中，A 与 B 之间有两个方向的边，D 是孤立点。最后一个焦元没有顶点，保留 0.1 的冲突。

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![质量依次为 0.55、0.35、0.1 的三个图焦元，分别表示四顶点图、链和空图。](structured.png)

用 `drawing.savefig("graphs.svg")` 保存。这里用短标签展示小图，复杂网络宜分组展示。

## 什么时候值得使用数组

若每条证据只有数个焦元，优先用稀疏的 `Evidence`。若已有整批向量，最后一维按二进制子集顺序排列，可使用快速 Möbius 变换。在框架 `["A", "B"]` 中，下标 0、1、2、3 依次表示空集、A、B、全集。两条向量必须使用相同的原子顺序。

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

将 `use_backend("numpy")` 中的名称换成 `torch` 或 `jax` 即可切换。可以嵌套，离开代码块后恢复原设置。`combine_vectors` 的前导维度可广播，末轴长度必须一致。数组接口保留计算图，回到稀疏 `Evidence` 后使用 Python 浮点数。

`powerset_transform` 的 `commonality` 求超集和，`implicability` 求子集和。二者都保留空集项，因此前者的第零项是总质量，后者的第零项是冲突。旧的标量查询 `dstz.q` 排除空集质量，`q(∅)` 是非空质量之和。若把这两个定义混用，逆变换就会丢掉冲突。

`belief_transform` 批量计算 Bel 或 Pl。二者都不直接记录空集质量，反演时用已知总质量减去全集的值来恢复冲突。默认总质量为 1，处理未归一化的数据时传 `total_mass`。

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

快速变换处理每个二进制位一次，每条向量需要 `O(n 2ⁿ)` 次运算和 `O(2ⁿ)` 存储。20 个原子的一条双精度向量占 8 MiB，显式方阵需要 8 TiB。实际计算还会产生中间数组和梯度。原子很多时可用 `monte_carlo_conjunctive` 估计交集频率，极高冲突时有限抽样可能碰不到任何相容对。

## 相同的质量，不同的内部状态数

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

质量集中在一个焦元上，按质量类别算 Shannon 熵是 0。这个焦元有两个原子，非特异性是 1 bit。Deng 熵计入三个非空子集，RPS 熵计入四个非空排列。两者分别给出 `log₂ 3` 和 `log₂ 4`。

下一篇介绍[如何训练证据模型](learning.md)。
