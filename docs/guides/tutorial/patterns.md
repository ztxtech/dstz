# 22　图特征与模式推理

!!! abstract "本章要点"
    - **问题**：两次检查顶点与边全同而判断不同，焦元只装顶点和边时都落成同一张图，读不出确认与待分辨。
    - **引导**：顶点只有真与假两个值，能表示尚未分辨吗？怎样把判断与图一起放进焦元，使同一张图能带不同判断？两张图融合时，顶点判断按什么规则合并？
    - **做法**：图整个作为焦元，顶点挂三值特征：$-1$ 为假，0 为半真，$+1$ 为真；图交取共同顶点和共同边，特征按任务给定规则合并（如取最小或最大）。
    - **边界**：编码空间 $3^n$ 行，$n=3$ 时 27 行；算最大 Deng 熵时排除只取 $\pm1$ 的 8 行，只剩 19 行。

**本章结构**

```mermaid
mindmap
  root((图特征与模式推理))
    22.1 同一张图两张真值表
      顶点挂三值特征
      判断写入顶点特征
    22.2 至少一个 0 的条件
      最大 Deng 熵限定
      27 行与 19 行
    22.3 特征如何参加融合
      共同边取交
      最小或最大规则
    22.4 从评分区间推断排序图
      计数与分层
      零分母无定义
    边界
      特征规则不唯一
```

### 前文回顾

第 13 单元把整张有向图当作焦元，两份记录逐对求交，只保留共同顶点和共同直达边：第一份记录给链 A → B → C 质量 0.6、分叉 A → B、A → C 质量 0.4，第二份记录给只有 A → C 的直达图质量 0.75、只含 D 的图质量 0.25，未归一化合取后直达图得 $0.4\times0.75=0.30$、只有 A、C 两个孤立顶点的图得 $0.6\times0.75=0.45$、空图得 0.25，去掉空图归一化后分别为 0.40 与 0.60。第 21 单元再把路径写成框架 ABC 上的邻接矩阵，对角线上的 1 记出现过的站，其余位置的 1 记直达边，B → C → A 只占这张固定的表。

这两套表示都把顶点和边当作全部信息：图交读的是共同画出了什么，邻接矩阵的对角线只记站是否出现过。两次检查若顶点与边全同、只是对顶点的判断不同（一处确认两者都打开，一处尚待分辨），去掉顶点特征后两张图是同一个图焦元，质量 0.2 与 0.8 相加得 1.0，判断本身在表里没有位置。按三值投影只保留取值为 0 或 $+1$ 的顶点时，两条记录都落成集合 $\{A,B\}$，C 因取值为 $-1$ 被排除。把判断与图一起放进焦元，并规定顶点上的值怎样表示中间状态、融合时怎样合并，是本章要回答的问题。

### 此前的局限

- **表示未带判断**：第 13 单元让焦元装下图，图交取共同顶点和共同边；第 21 单元把路径存成邻接矩阵，两者都未给顶点留判断的位置。
- **判断没有位置**：两次检查顶点、边全同，不加特征时都落成同一个图焦元，质量 0.2 与 0.8 相加得 1.0；按三值特征投影时 C 因取值为 $-1$ 被排除，都落成 $\{A,B\}$（质量见 22.1）。
- **判断无法恢复**：22.1 把 0.8 改为 0.3、另一条改为 0.7，投影集合质量不变，差别无法恢复。
- **二值记录不够**：中间状态只能在假与真之间二选一，与真正的假或真共用同一编码。

### 本单元的洞察

- **判断随焦元登记**：焦元由图与一组顶点特征共同确定；两条记录成为两个不同焦元，各占一份质量。
- **三值容纳中间状态**：$-1$ 为假、0 为半真、$+1$ 为真；按 A、B、C 顺序，$(0,0,-1)$ 与 $(1,1,-1)$ 在编码上分开。
- **融合分工**：图交固定取共同顶点和共同边，共同顶点特征由另给规则决定。
- **阈值可读**：22.3 用最小或最大对应两台都达标或任一台达标，阈值 $t$ 在特征值上直接可读。
- **内部计数结构**：非空焦元 $S$ 有 $2^{|S|}-1$ 种内部选择，求和即 22.2 中 $3^3$ 减 $2^3$ 得到的 19 行。

!!! important "关键结论"
    三值特征让 $(0,0,-1)$ 与 $(1,1,-1)$ 成为两个焦元，各占一份质量；融合时图交取共同顶点和共同边，顶点特征按任务给定规则取值。

### 边界与代价

- **规则不唯一**：读数 0 与 0.6，取最小 0、取最大 0.6，阈值 0.5 上分别判未达标与达标。
- **数值评分与区间模型不同**：这里把特征值当作实际评分，规则须任务给定；若要表示随机端点范围，需另建区间证据模型。
- **区间排序靠计数**：评分只有区间时，次序由计数与分层推断，排序图的质量来自组计数占总计数的比例（22.4）。
- **零计数无定义**：22.4 中两候选的区间同为 $[2,2]$，观测全被跳过，归一化分母为零，代码抛出 `ValueError`。

!!! warning "容易走偏"
    融合规则不是由数据自动决定：取最小值或最大值会改变结论，必须先由任务约定。

## 22.1　同一张图，两张真值表 {#truth}

要把“待分辨”与“已确认”分成两个焦元，先得给每个顶点一个能装中间值的坐标。按 A、B、C 的顺序，用 $-1$ 表示假，0 表示半真，$+1$ 表示真。第一条记录中，A、B 哪个打开尚待分辨，多成员焦元的每个成员记为半真 0，焦元外记为 $-1$，编码为 $(0,0,-1)$。第二条记录确认两者都打开，编码为 $(1,1,-1)$。两张图的顶点和边相同，顶点特征不同，因此可以作为两个焦元分别保存。0.2 和 0.8 分别是这两个焦元的质量。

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

记录开关状态时全部编码行都能用，算最大 Deng 熵时只有其中一部分参与计数，差别在哪里要先数清。计算最大 Deng 熵的编码空间时，每个非空焦元 $S$ 对应 $2^{|S|}-1$ 种内部选择。固定 $S$ 后，对每个非空 $T\subseteq S$，令 $S\setminus T$ 的位为 $+1$、$T$ 的位为 0、$S$ 外的位为 $-1$，恰好得到 $2^{|S|}-1$ 行；当 $T=\varnothing$ 时，$S$ 内的位全为 $+1$、$S$ 外仍为 $-1$，这些行连同全 $-1$ 行（$S=\varnothing$）正好构成只含 $-1$ 与 $+1$ 的 $2^n$ 行，因此被排除。以 $S=\{A,B\}$ 为例，保留 $(0,0,-1)$、$(0,1,-1)$ 和 $(1,0,-1)$。在整个三项框架上，从 $3^3$ 行中减去只含 $-1$ 和 $+1$ 的 $2^3$ 行，剩下 19 行。记录开关状态时可用全部 27 行，包括 $(1,1,-1)$。参见[三值编码论文与表格算例](../structure.md)及[最大熵推导](information.md#maximum)。

## 22.3　特征如何参加融合 {#_1}

图结构（共同顶点和共同边）的交固定后，共同顶点上的特征还需另行约定合并规则。这里使用浮点评分，0.0 是实际读数 0，不是 22.1 的半真编码。两台仪器在同一尺度上给 A 的评分分别为 0 和 0.6。设判定条件为评分至少达到阈值 $t$。若要求两台都达标，等价条件是 $\min(x,y)\ge t$。若任一台达标即可，等价条件是 $\max(x,y)\ge t$。下面固定图交，只改变共同顶点的特征规则。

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

评分只有一个数时，先后由大小直接给出；每个候选只有一段范围时，次序要靠计数和分层读出来。证据模式推理模型（EPRM）分别指定焦元的融合规则和基于融合结果的决策规则。先用每项评分的最小值和最大值构造闭区间，得到 A 的 $[1,2]$、B 的 $[2,3]$ 和 C 的 $[4,4]$。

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

留下的问题在计数与语义两侧：$3^n$ 随顶点数指数增长，记录口径（27 行）与熵的计数口径（19 行）须分开约定；取最小值或最大值时，共同顶点上的读数分别为 0 和 0.6，规则本身没有唯一答案。正文的方法到这里收口，下一页的综合实验只组合已有表示，把已有的质量、冲突与决策用在被转发的预报上。

## 22.5　相关资源 {#resources}

用 [NetworkX 的传递约简](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html)检查本章的三点有向无环图。加入 A → B、B → C、A → C，观察哪条边可以删掉，同时保持任意两点之间的可达性。

## 22.6　参考文献（References） {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[综合实验　一次被转发的预报](lab.md) · [学习路线](index.md)
