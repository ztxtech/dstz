---
title: Deng 熵的公式与 Python 计算 · 证据理论中的不确定性
description: 用同一组焦元计算 Shannon 熵、加权 Hartley 非特异性和 Deng 熵，比较三种度量怎样看待候选集合的大小，推导最大熵分布。
image: assets/entropy.png
---

# 12　不确定性与信息量

把质量全部交给 {甲,乙}，和给甲乙各一半，哪个更不确定？先说清楚要猜的东西。若猜下一次会看到哪个焦元，第一种每次都相同。若问看到焦元后还有几个原子可选，第一种又总是剩两个。

## 两个不同的随机问题

假设焦元非空，质量归一化。对数以 2 为底，单位为 bit。只对正质量焦元求和。把焦元标签本身看成一次抽样的结果，Shannon 熵度量标签的分散程度。

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

加权 Hartley 非特异性则计算得到一个焦元后，区分其中候选所需的对数规模。

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

第一列和第二列恰好把两份证据排成相反的顺序。若下游只关心“我还需要排查几个候选”，第二列更直接。[Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois 与 Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![Shannon entropy and nonspecificity rank the pair and the two singletons in opposite orders.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 把内部结构放进公式

一个大小为 $k$ 的集合有 $2^k-1$ 个非空子集。Deng 熵把这个数放入信息量定义。以 $g(A)$ 表示选定的内部状态数，把下面这个式子展开，就能看到刚才的 Shannon 项和一项平均对数规模。

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

取 $g(A)=2^{|A|}-1$，两个原子就有三个状态。对无重复原子的有序事件，若计入所有非空部分排列，长度为 $k$ 的事件给出 $\sum_{j=1}^k k!/(k-j)!$ 个状态。甲、乙、甲乙、乙甲共四个，因而是 2 bit。这个选择体现度量怎样看待焦元内部的结构。[Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Chen 与 Deng 的排列集熵](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 为什么最大熵时每个焦元的质量不同

固定允许出现的有限焦元族和正数 $g(A)$。记 $Z=\sum_A g(A)$，令 $p_g(A)=g(A)/Z$。将 $g(A)=Zp_g(A)$ 代回，得到

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

这里的 KL 散度以 2 为底，非负，且仅在两分布相同时为零。因此最大值是 $\log_2 Z$，最优质量正比于状态数。两原子集合的权重为 1、1、3，排列的权重为 1、1、4、4。上面两行输出正好分别除以 5 和 10。[最大排列集熵](https://arxiv.org/abs/2203.11941) · [Zhan 等关于广义信息熵和信息维数的研究](https://doi.org/10.1016/j.chaos.2024.114976)

## 一个焦元的熵和整个框架的上限 {#maximum}

三个原子组成一个焦元，质量为 1。这个焦元有 7 个非空子集，Deng 熵为 $\log_2 7$。如果允许把质量分给框架里的任意非空子集，上限还能提高多少？

| 焦元大小 | 集合个数 × 每个集合的状态数 | 排列个数 × 每个排列的状态数 |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| 合计 | 19 | 117 |

集合一列还可以换个方法数。选定焦元 $A$，再从里面选一个非空的 $B$。每个原子有三种去处，在 $A$ 外、在 $A$ 内且在 $B$ 外、在 $B$ 内。扣掉 $B$ 为空的情况，得到 $3^n-2^n$。若依次编码成 $-1,1,0$，就能看出为什么[最大 Deng 熵的三值编码](../structure.md)每行至少有一个 0。这个限制来自此处的计数问题，记录日常观测时仍可保留全真或全假的判断。

比较三种算法。先给表里的合计取对数，再只传原子数求上限，最后生成达到上限的分布，逐项算熵。

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

只用一个三元集合会比上限少约 1.44 bit。对照 [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) 和 [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)，看哪一个用幂的差，哪一个按长度递推。若实际只能出现表中一部分焦元，就要用允许的那些焦元重新计算 $Z$。

## 信息量方差和温度变换 {#temperature}

A 与 AB 各有一半质量。按非空子集数平摊，A 的单位质量是 $1/2$，AB 的是 $1/6$。把两者各取负对数，信息量相差 $\log_2 3$ 比特。等权时，信息量方差正好是这个差的平方除以四。

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

这个接口把单位质量取 $t$ 次幂，乘回各自的子集数，再归一化。$t=0$ 时，四个内部选择等权，信息量方差降到零。若想恢复前面整个二元框架的最大熵分布，还缺一个键 B。试着把它以正质量加入输入再取零次幂。[温度变换论文](https://doi.org/10.1016/j.physa.2026.131662) · [信息量方差源码](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 练习　先求最大熵再忘掉次序，会得到什么 {#forget-order}

回到两个原子。把前面 `ordered_max` 中的每个排列转成集合。两个次序转成同一个集合时，先把它们的质量相加，再计算 Deng 熵。你预计结果会等于 `unordered_max` 的熵吗？

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**解答。** 两个次序各有四种内部状态，合并后双元素集合占了 $8/10$。直接按集合计数时，它只占 $3/5$。相差的 0.1320 bit 正是投影分布相对集合最优分布的 KL 散度。要把这套思路推到图，需要先规定顶点标签是否区分、边是否有方向、同构图是否合并。不同规定会改变 $g(A)$。

从[信息量用法](../functions/math/stat/moment.md)到 [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) 与 [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)，比较内部状态计数。再读 [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)，找出事件生成器怎样决定权重。

[下一单元　从集合到排列与图集](graphset.md) · [学习路线](index.md)
