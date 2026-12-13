---
title: 连续证据理论 · 随机区间的积分、冲突与融合
description: 从两个随机端点构造闭区间，在端点平面上计算区间落入、相交和覆盖的概率，再用 Python 验证两台独立仪器的冲突质量为何是三分之一。
image: assets/intervals.png
---

# 19　连续证据与区间交叠

一次测量只给出一个区间。把两次独立的 $[0,1]$ 均匀抽样中较小的记为 $L$，较大的记为 $R$，单位为毫米。每次抽到的闭区间 $[L,R]$ 就是一个焦元。两个数的次序可以互换，因此端点在 $0\le l\le r\le1$ 上的联合密度是 2，域外为 0。三角形面积为 1/2，积分恰好为 1。

## 19.1　完全落入、碰到、覆盖 {#_1}

要判断尺寸是否在 $[a,b]$ 内，先在端点平面上划出三块区域。取 $0\le a\le b\le1$，积分变量为左端点 $l$ 和右端点 $r$。

| 问题 | 条件 | 本例结果 |
| --- | --- | --- |
| 整段都在里面，Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| 至少有一点相交，Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| 覆盖整个目标，Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

例如 $Q$ 在矩形上积分，$\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$。Pl 从 1 中扣掉完全偏左和完全偏右的两个三角形。换成其他密度时，区域相同，积分值会变。[Smets 2005，式 (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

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

把目标收缩成中点，仍有一半的区间跨过它，但恰好缩成这个点的区间概率为零。若仪器会按固定概率输出精确点，这部分概率集中在对角线上，需要单独计入。这里的二维光滑密度只描述连续部分。

## 19.2　两台独立仪器何时冲突 {#_2}

假定两台仪器约束同一个量，端点对独立且服从上面的模型。交集的两个端点是较大的左端点、较小的右端点。四个数从小到大排好后，第一台占哪两个位置共有六种等可能选择。只有占最前两个或最后两个位置时两区间分离，所以冲突质量为 $2/6$。刚好接触也算相交，在这里概率为零。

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

两段都覆盖中点，交集才覆盖它。原始质量是 $0.5^2$，再除以相容概率 $2/3$ 得 0.375。**变式。** 把中点换成 $x$，归一化后的单点 Pl 就是 $[2x(1-x)]^2/(2/3)$。用偏离中心的位置检查它。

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
