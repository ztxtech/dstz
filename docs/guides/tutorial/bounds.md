# 1　从多值映射到上下概率

概率测度对每个事件指定一个数。气象记录不提供这种数：42% 的记录确定下雨，18% 确定无雨，余下 40% 来自上一代分辨率较低的仪器，只把结果限定在 $\{雨,晴\}$ 内。把三类记录压成一个测度，必须先替那 40% 指定雨天比例。取 0.5 得 $0.42\times1+0.18\times0+0.40\times0.5=0.62$（1.2 节记作 $t=0.5$ 的均分），取 1 得 $0.82$，取 0 得 $0.42$，三个值都与记录相容。

本章以 Dempster 的多值映射为出发点：记录类型的概率转移到它所指向的候选集上，得到质量函数；事件的下界与上界分别由落在其内和与其相交的质量给出。

### 此前的局限

单值测度不能表示“未定”。记录只说明结果位于某个集合内，集合内部的分布没有依据，任何单值都在替这部分作决定，而 $0.62$ 与 $0.82$ 之间没有记录能够区分。由此产生两个后果。其一，同一个 50% 可以来自不同的信息：确定晴雨各半与候选集平分都给 0.5，前者的相容区间为 $[0.5,0.5]$，后者为 $[0,1]$，单值测度无法区分，学习路线页开篇两站的对照即为此。其二，两个来源的记录各压成一个数之后，合并只能对这些数作运算，原始分辨率不再可查；这一缺口要到第 4 单元合并时才暴露。

若只给每个事件的界而不保留产生它的质量表，界能说明未定的范围，但不同事件的界能否同时达到无从判断（1.3 节以三个候选地点给出两个上界不能同时取到的情形），两个来源的界之间也没有共同的求和对象。

### 本单元的洞察

把概率从记录类型转移到候选集上并不引入新的总量：映射 $\Gamma$ 把每条记录指向一组相容结果，$P$ 随记录转移到 $\Gamma(s)$ 上，得到质量函数 $m$。核对的单位因此是候选集而不是原子；记录本来只承诺到集合，任何落到原子的再分配都会添上记录没有给出的信息。质量只落在候选集上，事件 $A$ 的下界因此只统计完全落在 $A$ 内的质量，上界统计与 $A$ 相交的质量；两个界都是对同一张表求和，不需要在 $A$ 内部另作分配。未定由此成为表中的一个项，可逐项核对，也可与其他来源的表合并。

### 边界与代价

候选集必须含住真实结果，1.2 节的两个界以此为条件，漏掉则两者都失效；辨识框架 $\Omega$ 须事先给定，缺失的原子只能表现为空集上的质量（第 5 单元）；两个界描述相容取值的范围，不含重复抽样模型，不能按置信区间读，1.5 节以 90% 覆盖率作对照。两个界还只回答单个事件，1.2 节先把两个界读出来，1.3 节再检验它们能否同时达到。

## 1.1　从记录的概率得到集合的质量 {#_1}

分辨率不足的记录给出的是一组相容的天气，不是一个结果，这份信息要先有对象承接。用 $S$ 表示记录类型的集合，$P$ 表示抽到各类型的概率。用 $\Omega=\{雨,晴\}$ 表示天气的**辨识框架**，其中“晴”在这个例子里代表所有无雨情况。一个原子代表一种互斥的结果。映射 $\Gamma$ 把每种记录指向一组相容的天气。

| 记录 $s$ | 概率 $P(s)$ | 候选集 $\Gamma(s)$ | 一定下雨 | 可能下雨 |
| --- | ---: | --- | --- | --- |
| 看见雨滴 | 0.42 | {雨} | 是 | 是 |
| 确认无雨 | 0.18 | {晴} | 否 | 否 |
| 分辨率不足 | 0.40 | {雨, 晴} | 否 | 是 |

一个记录类型可以对应多个天气结果，因此称 $\Gamma$ 为**多值映射**。随机抽取记录 $s$ 时，$\Gamma(s)$ 是一个随机集合。将所有映到同一集合 $B$ 的记录类型的概率相加，得到**基本概率分配**（basic probability assignment，BPA），也叫质量函数 $m$。

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

质量为正的集合叫**焦元**。这里的候选集都非空，故 $m(\varnothing)=0$，所有质量之和为 1。计算 $m(\Omega)$ 时，只有第三行的候选集恰好等于全集，得到 0.40。计算事件“天气在全集内”的总支持时，三行的候选集都包含在全集中，得到 1。

## 1.2　从表里读出两个界 {#_2}

质量落到候选集上之后，还要回答“支持到什么程度”这个提问。给定事件 $A\subseteq\Omega$，哪些记录可以确认 $A$ 发生？只要候选集完全落在 $A$ 内，其中任何一种结果都能使 $A$ 成立。对这些焦元的质量求和，得到信任度（belief）。若只要求 $A$ 可能发生，则候选集与 $A$ 有交集即可。对后一类焦元的质量求和，得到似然度（plausibility，也译作可然度）。

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

第三行的真实天气若全是晴，雨天只占 0.42。若全是雨，就占 0.82。把第三行中实际下雨的比例记为 $t\in[0,1]$，每一个相容的雨天概率都能写成 $0.42+0.40t$。区间描述的是选取真实天气的自由度，来自记录的分辨率。若想给抽样误差作置信区间，还需要一个重复抽样模型。

[![The unresolved mass spans the interval from 0.42 to 0.82. Splitting it evenly gives 0.62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

图中的 BetP 对应 $t=0.5$，即把分辨率不足的记录平分给雨天和无雨天。

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

代码把分辨率不足的记录拆成两种，分别占 0.25 和 0.15。它们指向相同的集合，所以先累加。若直接把相同的键写两次，Python 字典只会保留最后一次赋值。

## 1.3　不同事件的概率能否同时达到上界 {#_3}

两个界各自读得出，不代表能同时取到。换成三个候选地点。只知道包裹在甲或乙的概率质量为 0.6，在乙或丙的为 0.4。甲的上界是 0.6，乙的上界是 1。它们可以同时达到各自的上界吗？

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**解答。** 若甲的概率达到 0.6，焦元 {甲, 乙} 的全部质量就分给了甲。此时乙只能从 {乙, 丙} 获得至多 0.4。两个上界依赖于同一份质量的不同分配方式，无法同时达到。所有满足 $P(A)\geq\operatorname{Bel}(A)$（对每个事件 $A$ 都成立）的概率分布构成**可信集**（credal set）。

## 1.4　把相容概率画成一个区域 {#credal-set}

上界不能同时达到，说明这些界背后的相容概率不止一个。把第一份质量中分到甲的部分记为 $x$，第二份中分到丙的部分记为 $z$。按甲、乙、丙的顺序，分配结果为

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

只画横轴 $x$ 和纵轴 $z$ 时，这是一个矩形。把乙的概率也写出来，四个顶点都在三个概率之和为 1 的平面上。试着把每个焦元的整份质量交给其中一个地点，列出这四种极端分配。

[![The four corners show the extreme allocations to A, B and C. At the top right, B receives zero.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

为什么只看四个顶点就够了？事件概率是坐标的线性函数，内部每个点都可以写成四个顶点的加权平均。再试一次，把送到甲、乙、丙的费用依次定为 2、5、1。期望费用是 $5-3x-4z$，最小值 1.6，最大值 5。只算每个地点的上下界，很容易误把三个下界同时代入，得到一份总概率为零的分配。[Cuzzolin，信念函数的几何表示](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　选读　什么时候能谈 90% 的覆盖率 {#calibration}

回看降雨记录。0.42 与 0.82 是同一事件的两个概率界。它们给出的是相容取值的范围，不含重复抽样的模型。要给一个未知参数画区间，还得说明重复测量时数据怎么变。试读 Martin 和 Liu 的高斯例子。设测量值 $X$ 服从均值为 $\theta$、方差为 1 的正态分布，观测到 $x=5$。用 $\Phi$ 表示标准正态分布函数。

在真实参数处，$U=\Phi(X-\theta)$ 在 0 到 1 上均匀分布。另抽一个独立均匀数 $V$，用以 0.5 为中心、半径为 $|V-0.5|$ 的随机区间去覆盖未知的 $U$。把候选值 $t$ 代入，区间包含 $\Phi(x-t)$ 的概率就是它的单点 Pl。[原文式 (2.7)、(2.12)、(3.4)](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

保留 Pl 大于 0.1 的候选，就得到上面两个端点之间的开区间。为什么覆盖率恰好是 90%？在真实参数处，条件化简为 $0.05<U<0.95$，重复测量落入这段的概率为 0.9。这里的两个端点用的是测量值的单位，90% 描述重复构造的区间覆盖固定参数的频率。

## 1.6　原文与实现 {#_4}

两个界其实出自同一个构造。Dempster 从已有概率空间和多值映射推导上下概率。Shafer 用集合上的质量直接描述证据支持，并讨论怎样合并来自不同来源的证据。Nguyen 把随机集与信念函数的关系单独拿出来研究。对照着读，先圈出每篇文章中承载概率的对象，再找出集合从何而来。[Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen，选集第 5 章](https://doi.org/10.1007/978-3-540-44792-4_5)

打开 [bel 的实现](../../api/math/func.md#dstz.math.func.bel)，找到 `focal.issubset(hypothesis)`。再读 [pl 的实现](../../api/math/func.md#dstz.math.func.pl)，看 `isdisjoint` 怎样筛掉不相交的集合。用[天气图](../evidence.md)核对两个端点。

Bel 与 Pl 都是对子集的累积和，读的方向是单向的：给定质量能算出两个界，要从界里取出某个集合自己分到多少，得把累积反过来做。下一单元把这个累积反过来，从 Bel 与 Pl 解出各个焦元的质量。

## 1.7　相关资源 {#resources}

四个顶点的手算只在两个变量时可行，变量一多就要交给求解器。用 [SciPy 的线性规划求解器](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html)复核运费的上下界。取变量 $(x,z)$，设 `bounds=[(0, 0.6), (0, 0.4)]`，目标系数为 `[-3, -4]`，给最小值加回常数 5。求最大值时把目标系数取反，再用 5 减去求得的最小值。

## 1.8　参考文献（References） {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[下一单元　从信任度反推质量](transforms.md) · [学习路线](index.md)
