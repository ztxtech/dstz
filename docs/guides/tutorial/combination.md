---
title: Dempster–Shafer 证据融合规则与 Python 算例
description: 用雷达和地面站的预报手算冲突质量 0.18，再用 DSTZ 比较合取、Dempster 归一化和析取规则，观察高冲突怎样改变融合结果。
image: assets/intersection.png
---

# 4　两条消息如何合并

回到天气预报。雷达有 0.6 的质量给雨，地面站有 0.3 给晴。各自的其余质量留给全集。先假设两个来源各自生成候选集的过程独立，使用相同的时间、地点和天气定义。两个候选集都可靠时，真实天气必须同时落在两者之内。

## 4.1　把一次组合拆成三步 {#_1}

第一步，按独立性把行列质量相乘。第二步，交集决定这份乘积放在哪里。写 $B$ 和 $C$ 表示两个候选集，$A$ 表示它们相交后的结果。

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

| 雷达与地面站 | 晴，0.3 | 全集，0.7 |
| --- | --- | --- |
| 雨，0.6 | 空集，0.18 | 雨，0.42 |
| 全集，0.4 | 晴，0.12 | 全集，0.28 |

[![Four intersections have masses 0.18, 0.42, 0.12 and 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

行高表示雷达给出的质量，列宽表示地面站给出的质量。左上角的面积就是冲突质量 $0.6\times0.3=0.18$。

第三步才涉及如何处理冲突。记 $K=m_{\cap}(\varnothing)$。若以双方相容为条件，保留总质量 $1-K$，将其缩放到 1。这是归一化的 Dempster 规则，要求 $K<1$。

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

最后一行改用析取。只知道至少一个候选集包含真值时，取两者的并集就能覆盖真值。四个格子的并集结果恰好全是全集。合取、归一化和析取回答的三个问题，分别是双方共同允许什么、相容条件下还剩什么、至少一方可靠时能排除什么。[Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　少数共同项为何会占满结果 {#_2}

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

这两个 1% 相乘，只留下万分之一。归一化的 1 表示**在这万分之一中，全部指向 c**。实际应用里若报告只留下 1，读者就看不到前面舍掉了多少。把相容质量和归一化输出一起保存，可以回查框架是否漏项，两个来源是否针对同一个对象。[Zadeh 的讨论](https://doi.org/10.1142/9789814261302_0033) · [Smets 对冲突情形的分析](https://doi.org/10.1016/j.inffus.2006.04.003)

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

**解答。** 完全冲突时分母为零。给分母加一个很小的数也造不出一对相容焦元。若 a 与 b 在业务上可以同时成立，应先检查把它们写成互斥原子的建模决定。

从[合取用法](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule)进入 [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)，找出逐对相乘和同键累加两步。再看 [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)。DSTZ 直接加总非空质量，在冲突接近 1 时可以减少减法造成的精度损失。

## 4.4　相关资源 {#resources}

[BFTA 2025 第 3 讲 · 合并信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用同一张配对表比较合取和析取，找出两种规则开始分歧的格子。

## 4.5　参考文献（References） {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[下一单元　冲突、可靠性与重复来源](conflict.md) · [学习路线](index.md)
