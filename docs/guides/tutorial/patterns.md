# 22　图特征与模式推理

A、B、C 是三个可以同时打开的开关。一次检查只知道 A 或 B 打开，另一次确认两者都开，两次都排除了 C。只记涉及哪些开关，两条记录都会写成 AB。怎样保留判断上的差别？

## 22.1　同一张图，两张真值表 {#truth}

按 A、B、C 的顺序，用 $-1$ 表示假，0 表示半真，$+1$ 表示真。第一条记录中，A、B 哪个打开尚待分辨，编码为 $(0,0,-1)$。第二条记录确认两者都打开，编码为 $(1,1,-1)$。两张图的顶点和边相同，顶点特征不同，因此可以作为两个焦元分别保存。0.2 和 0.8 分别是这两个焦元的质量。

[![The same three vertices support two feature vectors, (0, 0, −1) and (+1, +1, −1).](../../assets/features.png){ .lesson-figure }](../../assets/features.png)

```pycon
>>> from dstz import Element, Evidence, Graph, ternary_features, graph_rule
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph('ABC', features=ternary_features('ABC', {'A', 'B'}))
>>> confirmed = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
>>> reports = Evidence({Element(pending): 0.2, Element(confirmed): 0.8})
>>> for key, mass in reports.items():
...     print(tuple(dict(key.value.features)[x] for x in 'ABC'), mass)
(0, 0, -1) 0.2
(1, 1, -1) 0.8
>>> ternary_mass(reports) == {Element(set('AB')): 1.0}
True

```

`ternary_mass` 保留取值为 0 或 $+1$ 的顶点，再把投影到同一集合的质量相加。两条记录都投影到 AB，合计质量为 $0.2+0.8=1$。投影前可以读出确认两项都打开的质量为 0.8。若把它改成 0.3，另一条改成 0.7，投影结果仍然相同，因此无法从集合质量恢复这项判断。

## 22.2　什么时候才要求至少一个 0 {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

计算最大 Deng 熵的编码空间时，每个非空焦元 $S$ 对应 $2^{|S|}-1$ 种内部选择。将 $S$ 外的项固定为 $-1$，内部每项取 0 或 1，排除内部全为 1 的一种，就得到这个数。以 $S=\{A,B\}$ 为例，保留 $(0,0,-1)$、$(0,1,-1)$ 和 $(1,0,-1)$。在整个三项框架上，从 $3^3$ 行中减去只含 $-1$ 和 $+1$ 的 $2^3$ 行，剩下 19 行。记录开关状态时可用全部 27 行，包括 $(1,1,-1)$。参见[三值编码论文与表格算例](../structure.md)及[最大熵推导](information.md#maximum)。

## 22.3　特征如何参加融合 {#_1}

两台仪器在同一尺度上给 A 的评分分别为 0 和 0.6。设判定条件为评分至少达到阈值 $t$。若要求两台都达标，等价条件是 $\min(x,y)\ge t$。若任一台达标即可，等价条件是 $\max(x,y)\ge t$。下面固定图交，只改变共同顶点的特征规则。

```pycon
>>> from functools import partial
>>> first = Evidence({Element(Graph('A', features={'A': 0.0})): 1.0})
>>> second = Evidence({Element(Graph('A', features={'A': 0.6})): 1.0})
>>> for rule in (min, max):
...     operation = partial(Graph.intersection, feature_rule=lambda node, x, y: rule(x, y))
...     fused = graph_rule(first, second, operation)
...     key = next(iter(fused))
...     print(dict(key.value.features)['A'], fused[key])
0.0 1.0
0.6 1.0

```

例如取 $t=0.5$，按最小值判定时 A 未达标，按最大值判定时 A 达标。两次融合都只有一对质量为 1 的图焦元，交图都含 A，所以结果的图质量均为 1。特征值 0 在这里是实际评分。若要表示端点随机的一段测量范围，需另建[区间证据模型](continuous.md)。

## 22.4　从评分区间推断排序图 {#eprm}

证据模式推理模型（EPRM）分别指定焦元的融合规则和基于融合结果的决策规则。先用每项评分的最小值和最大值构造闭区间，得到 A 的 $[1,2]$、B 的 $[2,3]$ 和 C 的 $[4,4]$。

对每次观测，找出包含该分数的所有区间，给对应候选的每个非空子集各计一次。若分数落入所有候选的区间，则跳过该观测。分数 2 位于 A、B 的共同边界，两次出现都给 A、B、AB 各贡献一次。分数 1、3、4 分别给 A、B、C 各贡献一次，故五次观测共产生九次计数。

```pycon
>>> from dstz import pattern_fusion, eprm
>>> from dstz.evpiece import score_interval_counts, score_evidence, ranking_pattern, ranking_decision
>>> scores = {'A': [1, 2], 'B': [2, 3], 'C': [4]}
>>> counts = score_interval_counts(scores)
>>> sorted((''.join(sorted(k)), v) for k, v in counts.items())
[('A', 3), ('AB', 2), ('B', 3), ('C', 1)]
>>> group = score_evidence(scores)
>>> sorted((round(p, 4), sorted(k.value.edges)) for k, p in group.items())
[(0.2222, [('A', 'C'), ('B', 'C')]), (0.7778, [('A', 'B'), ('B', 'C')])]

```

每一组内的候选共用组内全部观测的均值，组外候选保留各自的均值。按均值从低到高分层，只在相邻层之间从低分向高分连边。

- 单项组 A、B、C 都保留原均值 1.5、2.5、4，生成同一条链 A → B → C，合计质量为 $(3+3+1)/9=7/9$。
- AB 组的合并均值为 $(1+2+2+3)/4=2$。A、B 并列，分别指向 C，这张图的质量为 $2/9$。

由计数得到质量的前提是总计数大于零。若只有 A、B 两个候选，且各自只得到一次评分 2，两个闭区间都为 $[2,2]$。两次观测都落入全部区间，按规则均被跳过。此时 `score_evidence` 会抛出 `ValueError`，因为归一化的分母为零。

再加入一份全部质量都给 A → B → C 的证据，检查融合后的图质量和决策路径。

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` 先比较每条边与其反向边的出现次数，保留次数严格占优的方向。两条链配对时仍得到原链。并列图与链配对时，A → B、B → C、A → C 都没有反向边。在这张无环图中，从起点 A 到终点 C 的最长路径是 A → B → C，故排序算子舍去直达边 A → C。两种配对得到同一张图，质量为 $(7/9)\times1+(2/9)\times1=1$。`ranking_decision` 从这张唯一的最高质量图中读出从低分到高分的路径。若对并列图与链取普通图交，哪些边会消失？对读[预印本 v2，算法 1–5](https://arxiv.org/abs/2402.13058v2)、[排序算子源码](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)和[图交练习](graphset.md)。

## 22.5　相关资源 {#resources}

用 [NetworkX 的传递约简](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html)检查本章的三点有向无环图。加入 A → B、B → C、A → C，观察哪条边可以删掉，同时保持任意两点之间的可达性。

## 22.6　参考文献（References） {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[综合实验　一次被转发的预报](lab.md) · [学习路线](index.md)
