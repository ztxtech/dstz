---
title: Dempster–Shafer 证据融合规则与 Python 算例
description: 用雷达和地面站的预报手算冲突质量 0.18，再用 DSTZ 比较合取、Dempster 归一化和析取规则，观察高冲突怎样改变融合结果。
image: assets/intersection.png
---

# 4　两条消息如何合并

第 3 单元的条件化只吸收一条约束，它把新消息当作绝对成立的证据，同一时刻只有一份报告在起作用。本章处理两份报告在同一框架上的合并：雷达把 0.6 给下雨、0.4 给全集，地面站把 0.3 给无雨、0.7 留给全集，要求一个二元运算，使结果仍是质量函数，且对调来源次序、分步合并都不改变结果。结论是合取规则的三步构造：配对质量在独立假设下相乘，按交集汇总，冲突质量 $K$ 单独处理，以双方相容为条件时除以 $1-K$。

### 此前的局限

此前的做法没有一项同时满足这些要求，各自停在不同的地方。算术平均把两个向量的对应位置取平均，得到雨 0.3、无雨 0.15、全集 0.55，它在每一步都不比较候选集，“两者同时成立”在结果里看不见。取更保守的一份，雨的似然度仍是 0.7，与只用地面站相同，雷达那 0.6 没有起作用。两个质量向量逐项相加，总和变成 2，不再是质量函数。逐条与消息求交只处理一份新约束，第二份报告进来之后没有对应的运算。

剩下的缺口在配对与冲突两处。合并要对候选集逐对比较，而配对本身要先定一个量；两份报告的候选集只有在各自独立抽取时，一对候选集同时出现的概率才能由各自的分配相乘得到，缺了这条假设，$m_1(B)m_2(C)$ 没有依据。逐对求交还把一部分配对算成空集，落在那里的质量不对应任何候选集，求交本身只把它算出来，不说明如何处理。

### 本单元的洞察

三步构造把“两者同时成立”写成集合运算。第一步给每对候选集定概率 $m_1(B)m_2(C)$，前提是两份报告针对同一时间、地点与天气定义，且各自独立抽取。第二步按交集汇总，因为同时满足两份报告的天气必须属于 $B\cap C$，而多对候选集可能产生同一个交集，配对质量相加得到 $m_{\cap}(A)$。第三步处理空集项：若以双方相容为条件，把非空项除以 $1-K$，其中 $K=m_{\cap}(\varnothing)$。

选交集而不选并集，对应两份报告都必须为真的读法；并集对应至少一方可靠的读法，四个格子的并集结果恰好全是全集。除以 $1-K$ 而非别的数，是因为相容条件下的总质量恰为 $1-K$，这样雨与晴的质量之比仍为 $0.42:0.12$，非空项之间的相对权重不变。三种输出于是分别回答三个问题：双方共同允许什么、相容条件下还剩什么、至少一方可靠时能排除什么。合取与归一化的区别只在第三步，析取则把第二步的交集换成并集；配对相乘与按结果汇总的做法相同。

### 边界与代价

独立性是额外加上的前提，它不在质量表里，也不由本章的定义推出；两份报告若来自同一传感器，配对相乘就把同一来源数了两遍。归一化要求 $K<1$。4.3 先删掉两份报告共有的小质量 c，剩下 a 与 b 一对，交集为空，冲突变成全部质量，$1-K=0$，Dempster 规则无法归一化；这一变式说明归一化放在配对之前还是之后会改变结论。若 a 与 b 在实际问题中可以同时成立，应重新定义框架。

$1-K$ 的大小也不进入结果。4.2 中两份报告各留 0.01 给 c，相容质量只有 $0.01^2=0.0001$，归一化后 $m_D(\{c\})=1$，报告这个结果时应同时给出 $1-K=0.0001$。冲突质量去哪里、重复来源与来源可靠性如何计入，留给下一单元。

## 4.1　把一次组合拆成三步 {#_1}

两份报告各自把质量分给若干候选集，一次配对由一台设备的候选集与另一台设备的候选集组成。要给“两者都成立”一个数值，先得给每个配对定概率，再决定哪些配对计入结果、剩下的质量如何处理。配对成立还有一个前提：两份报告针对同一时间、地点和天气定义。

**第一步，计算每对候选集出现的概率。** 设雷达给出候选集 $B$，地面站给出候选集 $C$。在独立假设下，这一对候选集出现的概率为 $m_1(B)m_2(C)$。

**第二步，按交集汇总质量。** 同时满足两份报告的天气必须属于 $B\cap C$。多对候选集可能产生同一个交集 $A$，因此要把这些配对的质量相加。

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

| 雷达与地面站 | 晴，0.3 | 全集，0.7 |
| --- | --- | --- |
| 雨，0.6 | 空集，0.18 | 雨，0.42 |
| 全集，0.4 | 晴，0.12 | 全集，0.28 |

[![Four intersections have masses 0.18, 0.42, 0.12 and 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

行高表示雷达给出的质量，列宽表示地面站给出的质量。左上角的面积就是冲突质量 $0.6\times0.3=0.18$。

**第三步，确定如何处理冲突。** 记 $K=m_{\cap}(\varnothing)$。若以双方相容为条件，保留总质量 $1-K$，将其缩放到 1。这是归一化的 Dempster 规则，要求 $K<1$。

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

输出的四列依次对应空集、雨、晴和全集。第一行保留冲突 0.18。第二行将非空项除以 $0.82$，雨的质量从 $0.42$ 变为 $0.42/0.82\approx0.5122$。雨与晴的质量之比仍为 $0.42:0.12$，因此归一化保留了非空项之间的相对权重。

第三行采用析取规则。只知道至少一个候选集包含真值时，取两者的并集就能覆盖真值。四个格子的并集结果恰好全是全集。合取、归一化和析取回答的三个问题，分别是双方共同允许什么、相容条件下还剩什么、至少一方可靠时能排除什么。[Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　相容质量极小时，如何解释归一化结果 {#_2}

第三步把所有非空项除以 $1-K$，无论相容质量是 0.82 还是 0.0001，结果都还原成一个质量函数，$1-K$ 的大小在结果里看不出来。本节看 $1-K$ 极小的情形，借用 Zadeh 反例的结构。甲把 0.99 给 a、0.01 给 c，乙把 0.99 给 b、0.01 给 c。只有 c 与 c 相容。先预测归一化的结果，再运行下面的两行查询。

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

两份报告同时支持 c 的质量为 $0.01^2=0.0001$。归一化后 $m_D(\{c\})=1$，因为 c 是相容条件下唯一的候选。报告这个结果时应同时给出 $1-K=0.0001$。这样读者就能判断结论依赖的相容质量有多小，并据此检查辨识框架是否完备、两个来源是否在描述同一对象。[Zadeh 的讨论](https://doi.org/10.1142/9789814261302_0033) · [Smets 对冲突情形的分析](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　变式　如果两边都去掉 c {#c}

4.2 的归一化放在配对之后，冲突质量先算出来再被除掉。若在合并之前就把两份报告共有的小质量 c 当作噪声删掉，剩下的配对只有 a 与 b 这一对，交集为空，冲突变成全部质量，$1-K=0$，Dempster 规则无法归一化。这个变式用来说明归一化站在哪一步会影响结论。

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**解答。** 完全冲突时分母为零。若只给分母加一个正数，所有非空项的分子仍为零，归一化后的总质量也为零。若 a 与 b 在实际问题中可以同时成立，应重新定义框架，使其包含两者同时成立的状态。

从[合取用法](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule)进入 [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)，找出逐对相乘和同键累加两步。再看 [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)。DSTZ 直接加总非空质量，在冲突接近 1 时可以减少减法造成的精度损失。

$K$ 去了哪里、共用同一个传感器导致同一来源被数两遍怎么办、来源可靠性没有绝对保证时如何处理，留给下一单元。

## 4.4　相关资源 {#resources}

[BFTA 2025 第 3 讲 · 合并信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用同一张配对表比较合取和析取，找出两种规则开始分歧的格子。

## 4.5　参考文献（References） {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[下一单元　冲突、可靠性与重复来源](conflict.md) · [学习路线](index.md)
