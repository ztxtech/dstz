---
title: Dempster–Shafer 证据融合规则与 Python 算例
description: 用雷达和地面站的预报手算冲突质量 0.18，再用 DSTZ 比较合取、Dempster 归一化和析取规则，观察高冲突怎样改变融合结果。
image: assets/intersection.png
---

# 4　两条消息如何合并

雷达为下雨分配了 0.6 的质量，地面站为无雨分配了 0.3 的质量。两个来源各自将剩余质量留给全集。合并这两份预报后，有多少质量支持下雨？两份预报须针对相同的时间、地点和天气定义。先假设两个来源独立生成候选集，计算所有可能的配对。再检查每一对候选集能否同时包含真实天气。独立性用于筛选前的配对，筛选后保留的组合可能相互依赖。

## 4.1　把一次组合拆成三步 {#_1}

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

借用 Zadeh 反例的结构。甲把 0.99 给 a、0.01 给 c，乙把 0.99 给 b、0.01 给 c。只有 c 与 c 相容。先预测归一化的结果，再运行下面的两行查询。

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

## 4.4　相关资源 {#resources}

[BFTA 2025 第 3 讲 · 合并信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用同一张配对表比较合取和析取，找出两种规则开始分歧的格子。

## 4.5　参考文献（References） {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[下一单元　冲突、可靠性与重复来源](conflict.md) · [学习路线](index.md)
