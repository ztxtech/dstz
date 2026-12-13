# 集合、排列、图与数值后端

同样是 A、B、C 三个原子，集合能表达有哪些成员，排列还能表达先后次序，图可以表达分叉和汇合。先确定焦元的含义，再选焦元间的运算，最后决定如何处理空结果。

## 每个焦元有自己的真值表

两台传感器监测 A、B、C 三个开关。第一条记录只知道 A 和 B 中有一个打开，第二条记录确认 A、B 都打开。两条记录都排除了 C。如果只写下涉及的开关 `{A, B}`，就会丢掉两条记录的区别。

[![The “A or B” row has features (0, 0, −1) and mass 0.2. The “A and B” row has features (+1, +1, −1) and mass 0.8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

按 [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913) 第 2.4 节的平衡三进制约定，`−1` 表示假，`0` 表示半真，`1` 表示真。只知道一个判断没有达到 `1` 时，它仍有 `0` 和 `−1` 两种可能。下面将表 2 中的待分辨状态和式 (14) 中的同时发生状态放在同一个例子里。

| 记录 | A | B | C | 分配给整条记录的质量 |
| --- | ---: | ---: | ---: | ---: |
| A、B 待分辨 | 0 | 0 | −1 | 0.2 |
| A、B 同时打开 | 1 | 1 | −1 | 0.8 |

在随机图集中，每一行都是一张图。这里用同一个顶点集，在 `features` 里记录这一行的判断。改变任一顶点的值，就能单独给这张图分配质量。没有观测的顶点可以省略特征，显式的 `0` 则有自己的含义。

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` 按可转移信念模型（TBM）转换集合焦元。单元素焦元的成员取 `1`，多元素焦元的各成员取 `0`，框架内其余命题取 `−1`。要表达“同时发生”，像 `both` 那样直接给出这一行。

论文式 (14) 的第一行把 C 也保留为半真，编码是 `(0, 0, 0)`。把这行和第二行一起投影到集合，就能看到 `0.2` 的质量分给了 `{A, B, C}`。

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

图交决定保留哪些顶点和边。共同顶点上的两个判断如何合并，由 `feature_rule` 指定。下面仅在这个例子中约定两个判断取较小值。第一条记录与第二条记录求交后，A 和 B 仍保留中间值。`graph_rule` 把相同结果的质量累加。

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

运算接收顶点、左值和右值，因此不同顶点可以有各自的规则。要按焦元选择规则，可在 `graph_rule` 的 `operation` 中读取两张图的 `features` 后再调用图交或图并。双方给出了不同的值而未指定规则时，会抛出 `ValueError`。只给出一侧的值时，结果中保留该顶点就沿用该值。

浮点特征可以记录连续测量值。若观测本身是一段范围，且左右端点都有不确定性，可对[区间焦元的密度积分](evidence.md#interval-evidence)。

### 用三值记录计算似然度

论文表 5 中，A 和 B 分别表示检测到裂纹和涂层缺陷。五类检测记录的两个字段都用 `1`、`−1`、`0` 表示检出、排除、结果待定。每一行都有自己的概率。要计算裂纹的似然度，可以把每行取值为 `0` 或 `1` 的字段放进一个集合，再对相同集合累加概率。

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

最后三行都保留了 A 和 B，质量合计为 `0.85`。再加上只保留 A 的 `0.10`，得到 `Pl(A) = 0.95`。这一步把三种记录合到一个集合中，需要区分检出与待定时仍可查原来的 `records`。

同一批记录还可以核对表 6 的三进制前缀码。根据各行的出现概率计算平均码长，单位是每条记录用多少个三进制位。把以比特为单位的 Shannon 熵除以 `log₂ 3`，就得到相同单位下的熵。

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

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

1. **两个焦元怎么运算？** `combine_focals` 把两个焦元的原始取值交给 `operation`，每对得到一个结果。上例用 `Graph.intersection` 求图交。
2. **两份质量（mass）怎么合并？** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) 把每对焦元的质量相乘，再对相同结果累加乘积。若要改变质量的合并方式，就需要另写质量计算函数。

一对排列可能产生多种候选顺序，`wang_orthogonal_rule` 会把这对排列的质量乘积均分给各个候选。`graph_rule` 默认按非空图的质量之和归一化，传 `normalize=False` 可保留冲突。图只要还有顶点就不算空。

## 用邻接矩阵表示排列

对角线记录哪些项出现过，非对角线只连接相邻的两项。在 `A → B → C` 中去掉 B，排列仍能断定 A 在 C 前面，因此限制到 A、C 时要把路径重新接起来。

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

两份排列都包含 A 和 C，所以支持集似然为 1。如果还要求两者的先后关系一致，就只剩 0.7。
给定多组评分时，可以用 [sample_rankings、fuse_rankings 和 rps_marginal](functions/evpiece/rps.md) 从观测生成排列证据、按可靠度融合，再按位置分配质量。这里分数高的排在前面。[Cheng 等，定义 9–12 和第 6.2 节](https://doi.org/10.1016/j.cja.2026.104569)

## 从分数区间推断图上的次序

第一组里 A 和 B 的取值范围在 2 处相交，第二组能把它们分开。`score_evidence` 根据区间重叠生成图证据。这里的箭头从低分指向高分，`ranking_decision` 返回从低到高的路径。

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

要查看决策前的各张图及其质量，调用 `pattern_fusion([group1, group2], ranking_pattern)`。
它按给定顺序逐对融合，每步都除以非空事件的总质量。完全冲突时抛出 `ValueError`。
具体约定见 [模式融合与决策](functions/evpiece/eprm.md) 和 [Zhan 等，第 3.5 节及算法 1–5](https://arxiv.org/abs/2402.13058v2)。

## 用 NetworkX 扩展随机图集

在随机图集（Random Graph Set，RGS）中，一张图就是一个焦元，质量分给整张图。`A → B → C` 和 `A → C` 都能从 A 到达 C。要让融合结果保留这种共同的可达关系，只需给 `graph_rule` 的 `operation` 传入一个接收两张图、返回一张图的函数。

可用 `python -m pip install networkx` 安装本例的可选依赖 NetworkX。先向有向图加入全部顶点，再加入边，这样能保留孤立点和边的方向。用 [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) 给可达的顶点对补上边，`reflexive=None` 可避免生成自环。

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

三列依次给出只有一条边的图 `A → C`、只有 A 和 C 两个孤立点的图、空图的原始质量。

第一行的箭头表示直达。只有两条直达路线相交才保留这条边，质量为 `0.4 × 0.75 = 0.30`。链与直达路线求交只剩两个孤立点，得到 `0.6 × 0.75 = 0.45`。第二行的箭头表示可达，经过 B 也算，所以 `A → C` 的质量为 `0.30 + 0.45 = 0.75`。

只有 D 的图与第一份证据中的两张图都没有共同顶点，所以两次冲突都是 `0.25`。试着把 D 换成 A，重新运行示例。此时两行的冲突都为零，用 `reachable.get(Element(Graph({"A"})), 0.0)` 就能读出只有顶点 A 的图得到的 `0.25`。

想保留任一来源支持的可达关系，可以先把第二份证据中的 A 换回原例的 D，再把 `common_reachability` 里的 `intersection` 换成 `union`。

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

`ternary_codes` 给出式 (18) 中的完整三值空间，包括全假和全真。计算最大 Deng 熵时，论文表 3 和表 4 只枚举至少含一个半真位的编码。$n$ 个命题共有 $3^n-2^n$ 个这样的编码，每行质量相等。

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

把每行中取值为 `0` 或 `1` 的原子收集成一个集合。两原子时，最后三行都对应 `{A, B}`，所以这个集合得到 `3/5`，两个单元素集合各得到 `1/5`。要从编码核对论文式 (15)，可以把各行等分的质量投影到集合，再计算 Deng 熵。

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### 只知道原子数时，怎样算出熵的上限

如果只需要上限，直接传入识别框架中的原子数即可。`max_deng_entropy` 用式 (15) 的 $3^n-2^n$ 计算状态数。`max_rps_entropy` 按排列长度计数，两个函数都省去了枚举焦元的开销。

比较实测熵与上限前，先统一焦元的表示，合并同一焦元的质量。例如，若 `Element("A")` 和 `Element({"A"})` 都表示单元素集合 A，且各有 `0.5` 的质量，直接把两个键交给 `deng_entropy` 会算出 1 bit。合并后 A 的质量为 `1.0`，熵为 0 bit。排列中的单元素也应统一写成 `Element(("A",))`。

例如，A、B、C 允许按任意次序出现时，三个单元素排列各有 1 个内部状态，六个双元素排列各有 4 个，六个三元素排列各有 15 个。总计 $3\times1+6\times4+6\times15=117$，对应的最大 RPS 熵为 $\log_2 117$ bit。[Maximum Entropy of Random Permutation Set，式 (19) 和表 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

需要查看各个焦元分到了多少质量时，可以在小框架上调用 `dstz.math.stat.distribution` 中的 `max_deng_entropy_distribution` 或 `max_rps_entropy_distribution`。

下一篇介绍[如何训练证据模型](learning.md)。
