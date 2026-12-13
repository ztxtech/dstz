# 22　图特征与模式推理

A、B、C 是三个可以同时打开的开关。一次检查只知道 A 或 B 打开，另一次确认两者都开，两次都排除了 C。只记涉及哪些开关，两条记录都会写成 AB。怎样保留判断上的差别？

## 22.1　同一张图，两张真值表 {#truth}

按 A、B、C 的顺序，用 $-1$ 表示假，0 表示半真，$+1$ 表示真。给每个图焦元单独保存一行。下面的 0.2 和 0.8 是抽到整条记录的概率。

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

`ternary_mass` 把仍可能为真的项投影到集合，再把相同集合的质量相加。投影前可以回答“两项都确认的记录占多少”，投影后只能看见 AB 共占 1。若把第二条质量改成 0.3，第一条改成 0.7，投影结果仍然相同。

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

计算最大 Deng 熵的编码空间时，每个非空焦元 $S$ 的内部选择有 $2^{|S|}-1$ 种。把 $S$ 外的项记为假，内部各项选 0 或 1，并要求至少一项取 0，恰好得到这个数。总计 $3^3-2^3=19$。平时记录开关状态时，仍可用全部 27 行。参见[三值编码论文与表格算例](../structure.md)及[最大熵推导](information.md#maximum)。

## 22.3　特征如何参加融合 {#_1}

两台仪器给 A 的评分分别为 0 和 0.6。若要求两边都达到某个阈值，就取较小值。若任一边达到即可，就取较大值。此处固定图交，只改变共同顶点的特征规则。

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

两次图质量都是 1。评分 0.6 是顶点的属性。若要表示端点随机的一段测量范围，需另建[区间证据模型](continuous.md)。

## 22.4　从评分区间推断排序图 {#eprm}

证据模式推理模型（EPRM）允许把“两个焦元合成什么”和“最后怎样决策”分别指定。用评分排序做一次实验。A 的分数区间是 [1,2]，B 是 [2,3]，C 只有 4。分数 2 出现两次，每次都会计入 A、B、AB 三个组。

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

三个单项组合计 7 次，按均值连成 A → B → C。AB 组共 2 次，合并取均值后 A 与 B 并列，分别指向 C。这里箭头从低分指向高分。再加一组明确区分三项的评分，检查输出路径和中间质量。

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

两张输入图合并后，A → C 有一条更长的路径 A → B → C。此处的排序算子保留最长路径，两种配对都产生同一条链，质量累加成 1。换成普通图交，哪些边会消失？对读[预印本 v2，算法 1–5](https://arxiv.org/abs/2402.13058v2)、[排序算子源码](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)和[图交练习](graphset.md)。

## 22.5　相关资源 {#resources}

用 [NetworkX 的传递约简](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html)检查本章的三点有向无环图。加入 A → B、B → C、A → C，观察哪条边可以删掉，同时保持任意两点之间的可达性。

## 22.6　参考文献（References） {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[综合实验　一次被转发的预报](lab.md) · [学习路线](index.md)
