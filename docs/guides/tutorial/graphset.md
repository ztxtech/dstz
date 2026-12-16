---
title: 随机排列集（RPS）与随机图集（RGS）的 Python 实现
description: 用包裹配送记录比较集合、排列和有向图。通过 DSTZ 的左右交和图融合算例，观察站点次序与直达关系如何影响结果。
image: assets/routes.png
---

# 13　从集合到排列与图集

!!! abstract "本章要点"
    - **问题**：记录带先后次序与直达关系时，集合焦元装不下。
    - **引导**：两份记录成员相同而次序不同，集合交还能区分吗？把焦元换成排列或有向图后，共同成员与共同边怎样形成输出？去掉空图后，其余焦元的质量怎样归一化？
    - **做法**：质量改给排列与有向图，逐对求交后按同一算式汇总。
    - **边界**：质量之和为 1；代价在规模与合并不唯一。

**本章结构**

```mermaid
mindmap
  root((从集合到排列与图集))
    13.1 排列交
      保留谁的顺序
      左交与右交
    13.2-13.3 图集、空图与研究练习
      整张图作焦元
      按共同直达边求交
      顶点为空才计空图
    13.4 缺边的语义
      未查边不能断言不存在
      缺边读法写进框架
    边界与代价
      规模随边数增长
      撤回留给第 14 单元
```

### 前文回顾

第 1 单元把完全落在事件内的焦元质量相加得下界 $\operatorname{Bel}(A)$，把与事件相交的焦元质量相加得上界 $\operatorname{Pl}(A)$。前 11 个单元的焦元都是集合，成员之间没有次序；第 4 单元把两份证据的焦元逐对相乘、按交集汇总，交集为空的质量记 $K$，非空项各除以 $1-K$ 归一化。第 12 单元给大小为 $k$ 的集合数出 $2^k-1$ 个非空子集，把全部质量给 $\{甲,乙\}$ 时 Deng 熵为 $\log_2 3\approx1.585$ bit；有序事件的内部状态数改用长度为 $k$ 的有序事件所含全部非空部分排列数 $\sum_{j=1}^k k!/(k-j)!$，甲、乙、甲乙、乙甲共 4 个，同一对原子给出 2 bit。12.6 把有序最大熵分布投影回集合，两个次序并回同一个集合后质量为 0.1、0.1、0.8，Deng 熵 2.1899 bit，与集合最大熵分布的 2.3219 bit 相差 0.1320 bit。

排列只用于内部状态计数和相应的熵计算，两个排列之间怎样合并却没有定义；集合交只留下共同成员，对先后次序和 A→C 这类直达路段都说不出什么。以整张图为焦元、按共同直达边配对求交的运算，此前同样没有定义。

### 此前的局限

- **次序盲区**：(A,B,C) 与 (A,C,B) 在集合表示下都是 $\{A,B,C\}$，逐对取交后仍只得到 $\{A,B,C\}$，看不出两条路线的次序不同。
- **投影丢结构**：[去掉次序](information.md#forget-order) 把两个次序并回集合，投影的 Deng 熵为 2.1899 bit，集合最大熵分布为 2.3219 bit；相差的 0.1320 bit 正是投影分布相对集合最优分布的 KL 散度。
- **边也说不出**：第二份记录有 A→C 直达边，第一份是 A→B→C，集合交集 $\{A,C\}$ 只留下共同顶点，对这条边说不出一个字。
- **合并缺位**：第 12 单元用排列计数算熵，未定义排列之间的合并；左交与右交见 Deng 2022 的随机排列集，13.1 采用；Wang、Li 与 Deng 2024 的正交和在 13.1 提及，算例见第 21 单元。

| 要保留的信息 | 第一份记录 | 第二份记录 | 两份都有的内容 |
| --- | --- | --- | --- |
| 到过哪些站 | {A,B,C} | {A,C} | A、C |
| 站点出现的次序 | (A,B,C) | (A,C) | A 在 C 之前 |
| 观测到的直达路段 | A → B → C | A → C | 两个顶点，零条共同直达边 |

[![Both routes visit A and C, but only the second has a direct edge from A to C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

上表三行分别对照成员、次序与直达路段；集合表示只能覆盖第一行，另两行是它回答不了的内容。

### 本单元的洞察

- **顺序归属**：保留全部候选次序会把质量摊到多个输出，不再是一个排列（Wang 正交和的算例见第 21 单元）；只保留一侧使结果仍是单个排列，代价是合并依赖输入次序。
- **左交与右交**：第一份为 (A,B,C)、第二份为 (C,A) 时，两者分别给出 (A,C) 与 (C,A)。
- **图焦元**：链 A→B→C 与分叉 A→B、A→C 顶点相同、边不同，作为图焦元是两个候选。
- **图交算例**：A→C 只在分叉图出现，贡献 $0.4\times0.75=0.30$；链与直达图只有共同顶点，贡献 $0.6\times0.75=0.45$；无共同顶点落到空图，$0.6\times0.25+0.4\times0.25=0.25$。
- **归一化**：分母 0.75，去掉空图后有直达边的图占 0.40，两个孤立顶点的图占 0.60；13.1 与 13.2 的算例只用逐对求交。

!!! important "关键结论"
    交的定义换成共同成员按一侧顺序排列，或换成共同直达边；未归一化累加式与按非空结果归一化的公式不变。

### 边界与代价

- **规模**：长度 $k$、内部无重复的排列有 $n!/(n-k)!$ 种，三个原子的内部状态从 19 涨到 117（口径见 12.4 节）；固定顶点集上若 $d$ 条边的有无组合都允许，候选网络最多 $2^d$ 张。
- **合并不唯一**：左交与右交给出 (A,C) 与 (C,A) 两个答案，用前先约定语义；顶点为空才计空图，顶点存在而边全缺仍是可承载质量的图，缺边的读法由框架规定，13.4 节写成一条约束。
- **撤回**：合并后想撤回一条，要从结果反推原来那条，留给第 14 单元的规范分解。

!!! warning "容易走偏"
    顶点存在而边全缺不是空图；缺的边读成不存在还是没查过须在框架里规定（13.4），两份有序记录合并前要先约定保留哪一侧的顺序。
## 13.1　排列交保留谁的顺序 {#_1}

次序进了焦元，合并就要回答共同成员按谁的顺序排列。随机排列集（Random Permutation Set，RPS）给有序事件分配质量。在有 $n$ 个原子的框架上，长度为 $k$、内部无重复的排列有 $n!/(n-k)!$ 种。左交和右交都只保留共同成员，左交沿用第一份记录的顺序，右交沿用第二份记录的顺序。将第二份记录改为 (C,A)，两种运算会得到什么结果？

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

如果第一份规定发车顺序，第二份只指定应保留的站点，就可以用左交得到 (A,C)。若两份排序同样重要，交换输入不应随意改变结果，就要考察其他运算。Wang、Li 与 Deng 研究了另一种正交和，DSTZ 的实现会在多个候选次序间分配一对输入的质量。先判断问题是否允许多个输出，再看具体算子。[Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang、Li 与 Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2　GraphSet 的起点　让整个图成为焦元 {#graphset}

排列只能给出一个线性次序，遇到分叉就要换焦元：一台分拣机把包裹从 A 送往 B 或 C，流程图会分叉。把模式写为 $G=(V,E)$，$V$ 是站点集，$E$ 是有向直达边集。随机图集（Random Graph Set，RGS）给每张候选图分配质量。两张图即使顶点相同，边也能携带不同的信息。

```pycon
>>> chain = Graph.from_order(("A", "B", "C"))
>>> fork = Graph("ABC", [("A", "B"), ("A", "C")])
>>> chain.vertices == fork.vertices, chain.edges == fork.edges
(True, False)
>>> scan = Evidence({Element(chain): 0.6, Element(fork): 0.4})
>>> direct = Graph.from_order(("A", "C"))
>>> check = Evidence({Element(direct): 0.75, Element(Graph({"D"})): 0.25})
>>> raw = graph_rule(scan, check, normalize=False)
>>> isolated, empty = Graph("AC"), Graph(())
>>> [round(raw[Element(g)], 3) for g in (direct, isolated, empty)]
[0.3, 0.45, 0.25]

```

假设两份记录的候选图独立取值，每对图的联合质量等于两项质量的乘积。默认图交只保留共同顶点和共同直达边。A→C 只在分叉图里出现，贡献 $0.4\times0.75=0.30$。链与直达图只有共同顶点，贡献 $0.6\times0.75=0.45$。只含 D 的图与两种候选都没有共同顶点，空图质量为 $0.6\times0.25+0.4\times0.25=0.25$。只含 A、C 两个孤立顶点的图仍是非空图。去掉空图后，有 A→C 直达边的图占 $0.30/0.75=0.40$。

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

最后两行演示了操作次序的影响。先把排列转成链，再求共同直达边，A 和 C 不相连；若先让 (A,B,C) 与 (C,A) 做排列左交再转成链，得到含 A→C 直达边的链，与孤立顶点图不同。这条边的意思已经变成“筛选之后相邻”。[换成可达关系的 NetworkX 示例](../structure.md)会得到第三种解释。

## 13.3　论文、实现和还可以研究的问题 {#_2}

13.1 的左右交与 13.2 的图交只用到合并算子本身，算子的定义与本包的约定要在这里补齐。Zhan、Li 与 Deng 的预印本用模式运算讨论不同类型的证据。读第 3.5 节的式 (21)–(22) 和算法 1 时，先记一对模式如何产生输出。再读第 4.2、4.3 节，检查图与图运算怎样进入这个框架。这里固定使用 v2 版。[Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

DSTZ 的 [Graph](../../api/element/graph.md#dstz.element.graph.Graph) 使用无自环简单有向图。上述例子只使用顶点和边。若顶点和边完全一样，记录对开关状态的判断却不同，可以给每个图焦元附上[各自的真值表](../structure.md)。下面仍用无特征图，默认运算取共同顶点和共同边，顶点为空才计作空图；换成自定义 $f$ 时，交换性与结合性由调用方确认。设 $f$ 是每对输入返回一张图的运算，原始质量为

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

归一化的分母取所有有顶点图的原始质量之和。这样上例的分母正好是 0.75。可从[图组合用法](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule)进入 [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)，再看 [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) 与 [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)。原文分母记号与本包约定的对照见[复现说明](../../development/validation.md)。

**研究练习一。** 假设没有顶点特征，默认求交后忘掉所有边，与先忘掉边再作集合交是否相同？将投影写成 $\rho(G)=V(G)$，就有

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

同一顶点集对应的图质量相加，空图与空集也对应。因此在非空顶点结果的总质量为正时，两个计算顺序给出同一份归一化集合证据。代价是无法再回答直达边的问题。

**研究练习二。** 能否只保存每条边的出现概率？在固定顶点集上设两条边为 $e_1,e_2$。甲一半质量给两条边都有的图，一半给不含这两条边的图。乙一半给只含第一条边的图，一半给只含第二条边的图。两种分布中，每条边的出现概率均为 0.5。两条边同时出现的概率在甲中为 0.5，在乙中为 0。

```pycon
>>> first, second = ("A", "B"), ("B", "C")
>>> together = Evidence({Element(chain): 0.5, Element(Graph("ABC")): 0.5})
>>> apart = Evidence({Element(Graph("ABC", [edge])): 0.5 for edge in (first, second)})
>>> for source in (together, apart):
...     events = [{first}, {second}, {first, second}]
...     print([sum(w for g, w in source.items() if edges <= g.value.edges) for edges in events])
[0.5, 0.5, 0.5]
[0.5, 0.5, 0]

```

这段计算把每张图视作一个完整候选，事件是“候选图含有指定边”。如果记录来自只检查了部分路段的扫描器，该怎样理解缺少的边？

## 13.4　研究练习三　没查过一条边，能断言它不存在吗 {#partial-graphs}

13.3 末尾留下的问题是缺的边该读成不存在还是没查过，这一节把它写成框架里的一条约束。仍然固定 A、B、C，只允许上面两条边出现。第一台扫描器确认 A→B，对 B→C 未做检查。先列出与它的记录相容的完整网络。只有 A→B 的图和两条边都有的 `chain` 都符合要求。若扫描器还明确报告 B→C 不存在，就只剩第一张图。

```pycon
>>> from dstz import bel, pl, ds_rule
>>> from dstz.evpiece import conflict_mass
>>> only_first = Graph("ABC", [first])
>>> only_second = Graph("ABC", [second])
>>> unchecked = Evidence({Element({only_first, chain}): 1.0})
>>> absent = Evidence({Element({only_first}): 1.0})
>>> has_second = Element({only_second, chain})
>>> [(float(bel(has_second, m)), float(pl(has_second, m))) for m in (unchecked, absent)]
[(0.0, 1.0), (0.0, 0.0)]

```

未检查 B→C 时，两个候选网络中只有 `chain` 含这条边。焦元与 `has_second` 相交，却没有完全包含在该事件中，因此下界为 0、上界为 1。明确排除 B→C 后，焦元与事件的交集为空，上下界都为 0。

第二台扫描器只确认 B→C。它与前一种记录相容，与后一种完全冲突。直接把两台扫描器画出的边取交，会得到三个孤立顶点。

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

这里用了两层集合。`Element(graph)` 把一张图当作模式，图交回答“共同画出了什么”。外层框架的原子是完整网络；`Element({graph1, graph2})` 是包含两张相容网络的焦元，集合交回答两份约束共同允许哪些网络。后一种是本练习构造的有限模型。固定顶点集上若 $d$ 条边的任意有无组合都允许出现，候选网络就有 $2^d$ 张。试着改用“已确认边”和“已排除边”两个集合记录约束。合并时确认边取并集、排除边取并集；只要某条边同时落在确认集与排除集里，就没有相容网络。给定额外的连通性或无环约束时，还要检验是否存在满足约束的整张图。

**把图带回决策。** 如果扫描器丢掉的是消息来源编号，两张图可能各自代表一种完整的转发关系。先在每张图里辨认独立来源，再给两种情形的成本加权。试着算出[什么时候值得换车](lab.md#uncertain-source)。

要看同一条链怎样存成矩阵，可以做[排列编码](ranking.md#adjacency)。要给图上的开关逐项赋值，可以做[图特征与模式推理](patterns.md)。

留下的问题有两类。一是规模：13.4 的候选网络最多 $2^d$ 张，边数一多就枚举不全；抽样可近似焦元配对（第 18 单元），但候选网络的表示与采样需另行规定。二是合并的可逆性：两份证据合并后想撤回其中一条，要从结果反推原来那条，这由第 14 单元的规范分解接手。

## 13.5　相关资源 {#resources}

13.2 末尾说的第三种解释按可达而非直达读边，这里换成现成算法核对。用 [NetworkX 的传递闭包](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html)比较直达与可达。先对 A → B → C 取闭包再删除 B，然后交换两步的次序。哪种做法会留下 A → C？

## 13.6　参考文献（References） {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[下一单元　规范分解、内部冲突与证据撤回](decomposition.md) · [学习路线](index.md)
