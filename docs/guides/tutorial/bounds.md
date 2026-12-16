# 1　从多值映射到上下概率

!!! abstract "本章要点"
    - **问题**：记录只限定候选集，怎样由集合上的质量读出事件的下界与上界。
    - **引导**：候选集整个落在 A 内，或只是与 A 相交，分别对应 A 的哪个界？只知道这些界，能判断不同事件的上界能否同时达到吗？
    - **做法**：概率随 $\Gamma$ 转移到候选集，下界取完全落在事件内的质量，上界取相交质量。
    - **边界**：候选集须含真值，框架须先给定；两个界不是 1.5 节的 90% 置信区间。

**本章结构**

```mermaid
mindmap
  root((从多值映射到上下概率))
    1.1 多值映射
      记录指向候选集
      焦元与质量函数
    1.2 两个界
      Bel 求子集
      Pl 求相交
    1.3 上界同时取到
      同一份质量分配
    1.4 相容概率区域
      四顶点
      线性函数
    边界与代价
      候选集须含真值
      不含重复抽样
```

### 前文回顾

学习路线页开篇比较两座气象站的降雨预报，两站都报 50%。普通概率把每条记录压成一个数：记录写成一行，每行数值之和为 1，三个数依次是明确支持下雨、明确支持无雨、只能说两者都有可能，其中最后一列平分给下雨和无雨。甲站的三个数依次是 0.5、0.5、0，得 $0.5+0/2=0.5$；乙站是 0、0、1，得 $0+1/2=0.5$。把最后一列全部划给无雨，得到降雨概率的下界，全部划给下雨，得到上界：甲站的两个端点重合为 $[0.5,0.5]$，乙站为 $[0,1]$。

这样一个数保住了那次均分的结果，丢掉的是记录能分辨到哪一层，也就是这份证据的分辨率。两个 50% 之间，哪一份更可靠、两份一致是互相印证还是恰好均分到同一个数，在这个数里都没有位置。本章先把支持量放到候选集合上，再回答一个观测为什么可以支持整个集合，以及怎样从集合上的质量读出事件的下界与上界。

### 此前的局限

- **未定只能均分**：42% 确定下雨、18% 确定无雨、40% 只限定在 $\{雨,晴\}$，把这份未定按 0.5 均分得 $0.42\times1+0.18\times0+0.40\times0.5=0.62$（1.2 节）；把未定质量全部分给雨得 0.82，全部分给晴得 0.42，普通概率只留下 0.62 这一个数。
- **同一个 50%**：晴雨各半与候选集平分都给 0.5，相容区间为 $[0.5,0.5]$ 与 $[0,1]$（学习路线页开篇两站的对照）。
- **分辨率不可查**：两来源各压成一个数，合并只能对数值运算，缺口到第 4 单元暴露。
- **同时达到看不出来**：只比较若干事件各自的上下界而不查焦元结构，分不出这些界能否由同一份质量分配同时取到；1.3 节甲的上界 0.6 与乙的上界 1 不能同时达到，两个来源的支持量也不能直接相加。

### 本单元的洞察

- **质量落在候选集**：$\Gamma$ 把记录指向相容结果，$P$ 随记录转移到 $\Gamma(s)$，不引入新总量。
- **按候选集核对**：记录只承诺到集合，落到原子的再分配会添记录没有的信息。
- **两个界同一张表**：下界统计落在 $A$ 内的质量，上界统计与 $A$ 相交的质量。

!!! important "核心公式"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### 边界与代价

- **候选集须含真值**：1.1–1.2 节两个界以此为条件，漏掉则都失效。
- **框架先给定**：缺失原子只能表现为空集上的质量（第 5 单元）。
- **不是置信区间**：两个界不含重复抽样模型，1.5 节以 90% 覆盖率作对照。
- **只回答单个事件**：1.2 节先读出界，1.3 节再检验能否同时达到。

!!! warning "容易走偏"
    把 0.62 当成唯一概率会抹去 $[0.42,0.82]$ 的范围；漏掉候选集外的真实结果，两个界同时失效。

## 1.1　从记录的概率得到集合的质量 {#_1}

分辨率不足的记录给出的是一组相容的天气，不是一个结果，这份信息要先有对象承接。记录只说真值落在该集合中，没有说更偏向哪个原子；若把质量分到单个原子上，就添加了记录没有的分辨率。用 $S$ 表示记录类型的集合，$P$ 表示抽到各类型的概率。用 $\Omega=\{雨,晴\}$ 表示天气的**辨识框架**，其中“晴”在这个例子里代表所有无雨情况。一个原子代表一种互斥的结果。映射 $\Gamma$ 把每种记录指向一组相容的天气。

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

若把这 0.40 全部划给晴，雨天概率为 0.42；全部划给雨，则为 0.82。把这份未定质量中实际下雨的比例记为 $t\in[0,1]$，每一个相容的雨天概率都能写成 $0.42+0.40t$。区间描述的是选取真实天气的自由度，来自记录的分辨率。若想给抽样误差作置信区间，还需要一个重复抽样模型。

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
