---
title: 连续证据理论 · 随机区间的积分、冲突与融合
description: 从两个随机端点构造闭区间，在端点平面上计算区间落入、相交和覆盖的概率，再用 Python 验证两台独立仪器的冲突质量为何是三分之一。
image: assets/intervals.png
---

# 19　连续证据与区间交叠

设仪器报告一个闭区间，端点单位为毫米。独立地从 $[0,1]$ 上的均匀分布抽取两个数，较小的记为 $L$，较大的记为 $R$。每次得到的闭区间 $[L,R]$ 就是一个焦元。对 $l<r$，原始抽样的 $(l,r)$ 和 $(r,l)$ 排序后得到同一对端点，因此可取联合密度 $f(l,r)=2$，支持域为 $0\le l\le r\le1$，域外密度为 0。支持域面积为 $1/2$，总概率为 1。这里的密度描述仪器报告哪些区间，区间内各个尺寸的概率分布仍未指定。

## 19.1　区间的包含、相交与覆盖 {#_1}

要判断尺寸是否在 $[a,b]$ 内，先在端点平面上划出三块区域。取 $0\le a\le b\le1$，积分变量为左端点 $l$ 和右端点 $r$。

| 问题 | 条件 | 本例结果 |
| --- | --- | --- |
| 整段都在里面，Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| 至少有一点相交，Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| 覆盖整个目标，Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

Bel 要求两次抽样都落在 $[a,b]$ 内，概率为 $(b-a)^2$。求 Pl 时，只有两个数都小于 $a$ 或都大于 $b$ 才不相交，故从 1 中扣除 $a^2$ 和 $(1-b)^2$。公共函数 $Q$ 要求左端点不超过 $a$、右端点不小于 $b$，在矩形上积分得到 $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$。换用其他端点密度时，仍在表中对应的区域上积分。[Smets 2005，式 (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![For the interval from 0.25 to 0.75 the three shaded regions yield Bel 0.25, Pl 0.875 and Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

图中取 $a=0.25$、$b=0.75$。横轴是左端点，纵轴是右端点。每个三角形内的密度都是 2，所以将深色部分的面积乘以 2 就得到图上的数值。

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

当 $a=b=0.5$ 时，相交和覆盖都要求区间包含中点，故 $\operatorname{Pl}=Q=0.5$。完全落入单点则要求 $L=R=0.5$，概率为零。目标扩大到 $[0,1]$ 时，每个区间都落在其中，只有 $L=0,R=1$ 才能覆盖它，故 $Q=0$。若仪器以正概率报告精确点，端点平面的对角线上就有概率质量，需要在二维密度积分之外单独计入。

## 19.2　两台独立仪器何时冲突 {#_2}

假定两台仪器约束同一个量，两对端点独立且服从上面的模型。令 $L_{\ast}=\max(L_1,L_2)$、$R_{\ast}=\min(R_1,R_2)$。若 $L_{\ast}\le R_{\ast}$，交集是闭区间 $[L_{\ast},R_{\ast}]$，否则发生冲突。刚好接触也算相交，在本模型中概率为零。

四个原始抽样值独立同分布，排序后第一台的两个数所占的位置有 $\binom{4}{2}=6$ 种等可能组合。只有占据前两位或后两位时两区间分离，所以冲突质量为 $2/6=1/3$。`raw.bel(0, 1)` 累加所有非空交集的质量，得到 $1-1/3=2/3$。

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

交集包含中点，当且仅当两个区间都包含中点。由独立性，归一化前的单点 Pl 为 $0.5^2=0.25$。包含中点已经保证交集非空，因此以交集非空为条件，只需除以相容概率 $2/3$，得到 0.375。

**变式。** 把中点换成 $x\in[0,1]$，单台仪器覆盖它的概率为 $2x(1-x)$。归一化后的单点 Pl 为 $[2x(1-x)]^2/(2/3)$。取 $x=0.25$ 检验这个结果。

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

若其中一次只是转发记录，交集仍是原区间，中点 Pl 仍为 0.5。继续看[第三台仪器的条件冲突](../evidence.md#interval-evidence)与[区间融合源码](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)。

## 19.3　相关资源 {#resources}

用 [SciPy 的二重积分](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html)核对公共函数。外层对左端点积分，内层对右端点积分。`dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` 得到 0.125。注意被积函数先接收内层变量 `r`。

## 19.4　参考文献（References） {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[下一单元　质量向量的两种频谱](spectral.md) · [学习路线](index.md)
