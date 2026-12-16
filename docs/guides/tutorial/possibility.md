# 7　可能性、似然与计数

!!! abstract "本章要点"
    - **问题**：给定一列单点似然 1、0.6、0.2，能否恢复产生它的质量表。
    - **引导**：单点似然相加为什么会重复计数？要消掉重复，焦元之间需要满足什么关系？嵌套之后，一个非空事件的似然由其中哪个数决定？空集又怎样约定？
    - **做法**：嵌套焦元取最大值，模糊描述先按解释取最大再按解释概率加权；另有乘积与计数构造（7.1 至 7.4）。
    - **边界**：支持散在交叉焦元上时，轮廓只给出一段区间。

**本章结构**

```mermaid
mindmap
  root((可能性、似然与计数))
    7.1 嵌套焦元
      相合信念函数
      取最大值
      降序差分还原
    7.2 随机模糊集
      先按解释取最大再按解释概率加权
      保留隶属度
    7.3 广义贝叶斯
      乘积构造
      空集质量
    7.4 样本计数
      先验强度 s
      预测区间
```

### 前文回顾

第 1 至第 6 单元处理的对象主要是一张已经给定的质量表（及其变式：开放世界、D 数与复质量），或由记录经多值映射汇总出的焦元与质量。查询事件时，把完全落在事件内的焦元质量相加得到下界 $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$，把与事件相交的焦元质量相加得到上界 $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$。第 1 单元的降雨记录给 $\{雨\}$、$\{晴\}$、$\{雨,晴\}$ 的质量 0.42、0.18、0.40，于是 $\operatorname{Bel}(雨)=0.42$、$\operatorname{Pl}(雨)=0.82$。第 2 单元用反演由界还原整张质量表，第 4 单元按交集合并两张表，第 6 单元的 BetP 把非空焦元质量均分给所含原子，再除以非空总量。

此前的运算都以一张完整质量表为输入。实际输入常常只有每个单点的似然 $\pi(x)=\operatorname{Pl}(\{x\})$，它把所有含 $x$ 的焦元质量加在一起，不记录这些质量分别落在哪个焦元上；同一列单点值 1、0.6、0.2 可配出无穷多张质量表，后文的嵌套、交叉、乘积三张表给出 $\{b,c\}$ 的似然 0.6、0.8、0.68，由轮廓反过来还原质量表缺少条件。单点值又怎样从统计似然、模糊描述或样本计数得到，此前也没有定义。

### 此前的局限

- **只对表运算**：第 1 至第 6 单元的 Bel 与 Pl 对表求和；只有轮廓时没有输入，而轮廓不足以确定那张表。
- **重复计数**：轮廓不记质量落在哪个焦元，把 0.6 与 0.2 相加得 0.8，嵌套表只给 0.6；加法在结构上无法自校。
- **来历未定**：统计似然可乘任意正数（7.3）；计数只定到一段范围（7.4）；模糊描述在每个解释下各给一行隶属度（7.2）。

### 本单元的洞察

- **嵌套免去重复**：焦元依次包含前一个时，$\operatorname{Pl}(A)$ 等于 $A$ 中最大的单点值（7.1 节）。
- **还原算法**：单点值降序排列逐个相减，差值即前 $i$ 个原子所成集合的质量，末项后补零。
- **取最大值的原因**：嵌套时，从最小的相交焦元取原子 $x$，此后每个与 $A$ 相交的焦元都含 $x$，故 $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$。
- **模糊描述**：先在每种解释内取最大隶属度，再按解释的概率求和，加的是各解释下的最大值（7.2 节）。
- **必然性测度**：$N(A)=1-\Pi(A^c)$，由补集算出。

!!! important "核心公式"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    适用于嵌套（相合）信念函数（7.1）；随机模糊集的 Pl 是各解释下最大隶属度按解释概率加权（7.2）。

### 边界与代价

- **相合是前提**：同一列 1、0.6、0.2 可配出无穷多张表；例如后文的嵌套、交叉、乘积三张表，$\{b,c\}$ 的似然是 0.6、0.8、0.68，只夹在 0.6 与 0.8 之间：下界由 $\max(0.6,0.2)=0.6$ 给出，上界由次可加性 $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ 给出（7.1、7.3）。
- **模糊焦元**：每种解释下先取最大隶属度，再按解释概率加权；做乘积交还要保留原来的隶属度（7.2 节）。
- **广义贝叶斯**：各假设是否入选相互独立，输入须是概率；连续密度可能超过 1，先定观测事件与条件概率（7.3）。
- **计数构造**：须给定先验强度 $s$，区间随 $s$ 变化（7.4）。
- **后续**：本章只处理单个变量（辨识框架）上的证据；多个属性各带权重与来源可靠性时，质量表怎样组织，留给第 8 单元。

!!! warning "容易走偏"
    把 b 与 c 的单点值 0.6 与 0.2 相加得 0.8，嵌套表只给 0.6，差的 0.2 是全集计了两次。

## 7.1　嵌套焦元与可能性 {#_1}

单点值相加会重复计算同时含多个原子的焦元，要消除这份重复，得先限定焦元之间的包含关系。设三个非空焦元依次是 {a}、{a,b}、{a,b,c}。每个集合都包含前一个，这样的信念函数叫相合信念函数（consonant belief function）。记 $\pi(x)=\operatorname{Pl}(\{x\})$。在这个有限归一化框架内，任意非空事件 $A$ 的似然度等于其中最大单点值，信任度由补集给出。约定 $\Pi(\varnothing)=0$，于是 $N(\Omega)=1$。

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

这里 $\Pi$ 叫可能性测度，$N$ 叫必然性测度。若 $A\ne\varnothing$ 但 $A$ 中所有单点值都为零，则 $\Pi(A)=0$；$A=\varnothing$ 按约定 $\Pi(\varnothing)=0$。为什么可以取最大值？按包含关系从小到大排列嵌套焦元，找到第一个与 $A$ 相交的焦元，任选交集中的原子 $x$。从该焦元起（含该焦元）的每个焦元都包含 $x$，所以与 $A$ 相交的焦元恰好是包含 $x$ 的焦元；一方面它们的质量之和等于 $\operatorname{Pl}(A)$，另一方面包含 $x$ 的焦元质量之和就是 $\pi(x)$，因此 $\Pi(A)=\pi(x)$。又因为 $x\in A$，且对任意 $y\in A$ 有 $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$，所以 $\pi(x)=\max_{y\in A}\pi(y)$。

本例取章首那列单点值 $\pi(a)=1$、$\pi(b)=0.6$、$\pi(c)=0.2$。只有全集含 c，故全集质量为 0.2。含 b 的焦元还包括 $\{a,b\}$，它的质量为 $0.6-0.2=0.4$。含 a 的焦元还有 $\{a,b\}$ 与全集，故 $\{a\}$ 的质量为 $1-0.6=0.4$。一般地，按单点值降序排列，以第 $i$ 个值减去下一个值，所得差值就是前 $i$ 个原子组成的集合的质量。末项之后补零，相邻值相等时差值为零。[Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois 与 Prade，选集第 14 章](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Column heights give plausibilities 1, 0.6 and 0.2. The three layers have masses 0.4, 0.4 and 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

横着看，每种颜色代表一个焦元，色带厚度表示质量。竖着看，把经过同一列的色带厚度加起来，就得到该原子的 Pl。

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

把 b 和 c 的单点似然度相加，会重复计算同时含有二者的焦元。第一份证据中，全集被计算了两次，因此并集的似然度为 $0.6+0.2-0.2=0.6$。第二份证据中，没有焦元同时含 b 和 c，并集的似然度为 $0.6+0.2=0.8$。单点轮廓无法说明有多少质量被重复计算。

## 7.2　一条模糊描述有两种读法 {#random-fuzzy}

最大值规则要求焦元嵌套，而一条模糊描述给出的是每个解释下的一整行隶属度，没有现成的焦元可用。一条旧记录只剩下“靠近起点”几个字。路线可能从 a 出发，也可能从 c 出发，两种解释各占一半。按 a、b、c 的顺序，两种解释下的“靠近”程度分别为 $(1,0.6,0.2)$ 和 $(0.2,0.6,1)$。这里 0.5 描述随机选中哪一种解释，0.6 描述 b 对“靠近”的隶属程度。

Denœux 的随机模糊集模型给每个模糊焦元 $F_i$ 分配质量 $m_i$。对普通非空事件 $A$，先在每种解释内求最大隶属度，再按解释的概率加权。[原文 v2，式 (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

取 $A=\{a,c\}$。两种解释下总有一个端点完全符合描述。若先把各点的隶属度取平均，再对端点取最大值，结果会差多少？

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

两种解释分别在 a、c 处达到最大值 1。先逐点平均会使两个端点的值都降到 0.6，与直接取最大值的 1.0 相差 0.4。把两行分别按隶属度降序排列（第二行为 c:1.0、b:0.6、a:0.2），再用相邻高度差构造嵌套质量，每份乘 0.5，合并相同集合，就得到 `mixture`。其中只有两个单点 $\{a\}$、$\{c\}$ 包含于事件 $A$，故 $\operatorname{Bel}(A)=0.2+0.2=0.4$。五个焦元都与 $A$ 相交，故 $\operatorname{Pl}(A)=1$。这个转换保留了对普通事件的 Bel 和 Pl：一般地，$\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$；本例两个解释下 $1-\max_{x\notin A}F_i(x)$ 都是 $0.4$，各乘 0.5 后相加得 $0.4$。若接下来要把两个模糊焦元做乘积交，还要保留原来的隶属度。试着把两行逐点相乘，得到 $(0.2,0.36,0.2)$。原文式 (48) 用最大值 0.36 调整这对焦元的权重。对照[蒙特卡洛组合](https://doi.org/10.1007/978-3-032-41960-6_3)，思考为何只检查交集非空会丢掉信息。

## 7.3　有似然时怎样生成集合 {#_2}

差分能把嵌套轮廓还原成质量，但轮廓本身可能只是每个假设的相对支持，这时连集合都还没有。统计似然 $L(x)$ 表示在各假设下观察到这份数据的相对支持，通常允许乘以公共正数。在最大似然为正时，把它除以最大值，可以按上面的高度差构造嵌套焦元。另一种模型从逐假设的条件观测概率 $p_x$ 出发，用 Smets 的广义贝叶斯构造。在这个模型中，各假设是否进入随机集合相互独立。要使结果恰好是 $B$，其中每个假设都须入选，集合外的假设都须落选。

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

例如，恰好选入 a 和 b 的质量为 $1\times0.6\times(1-0.2)=0.48$。b 或 c 至少一个入选的概率是 $1-(1-0.6)(1-0.2)=0.68$。嵌套、交叉、乘积三种构造的单点轮廓完全一致，给 {b,c} 的 Pl 则是 0.6、0.8、0.68。对似然解释，把三个输入同时减半后再按最大值归一化，轮廓仍为 $(1,0.6,0.2)$；但对乘积模型，$p_x$ 本身就是入选概率，取 $(0.5,0.3,0.1)$ 时三个假设全部落选的概率为 $0.5\times0.7\times0.9=0.315$，这就是保留的空集质量。若把 $(1,0.6,0.2)$ 直接送进乘积模型，空集质量为 0。输入必须有明确的数值尺度：先把连续密度在选定的观测事件上积分成条件概率再传入，不能把密度值直接当 $p_x$。[Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Denœux 的随机模糊集与统计推断](https://arxiv.org/abs/2004.11638)

## 7.4　有样本计数时 {#_3}

前面的构造都要求单点的数值已经给定，只有样本计数时，这些数本身只能定到一段范围。从袋里有放回地摸了两次，都是红球。已知袋里允许有红球和蓝球。Walley 的不精确 Dirichlet 模型让先验类别比例在单纯形里变化，固定先验强度 $s$。设观测数为 $n$，其中红球有 $n_r$ 个；把强度 $s$ 分配给红球 $st$、蓝球 $s(1-t)$，其中 $t\in[0,1]$ 是先验中红球的比例，则后验预测均值为 $(n_r+st)/(n+s)$。令 $t$ 从 0 变到 1，下一次摸到红球的预测概率范围为

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

这里把强度 $s$ 拆成红、蓝两类的先验强度（红球 $st$、蓝球 $s(1-t)$），所以后验预测均值为 $(n_r+st)/(n+s)$，令 $t$ 从 0 变到 1 就得到上述上下界。本例把 $2/(2+2)=0.5$ 分给红球单点，其余 0.5 留给全集。计算 BetP 时红球再分得全集质量的一半，结果为 0.75。

**变式。** 如果删去零计数的蓝球，答案会怎样？删去蓝球等于改变框架：只剩一个原子，先验比例只能是 1，区间收缩到 $[1,1]$；保留零计数类别才能保留 $[0.5,1]$ 的不确定性。`inverse_pignistic` 的逆 BetP 先按概率降序排列，再把第 $k$ 层相邻差值乘以 $k$ 作为该层集合的质量 $m(A_k)=k(p_k-p_{k+1})$，其中 $A_k$ 是概率最大的前 $k$ 个原子组成的集合、$p_{n+1}=0$；本例 $m(\{红\})=1\times(0.75-0.25)=0.5$，$m(\{红,蓝\})=2\times(0.25-0)=0.5$。也可以直接把 0.75、0.25 分给两个单点，得到同一 BetP，但 Bel/Pl 会改变，IDM 区间不再保留。本例已知袋中可能有蓝球，两次抽样均未见蓝球仍应保留这个候选。[Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois、Prade 与 Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

对照[条件似然输入示例](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes)与 [generalized_bayes 源码](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)，找出每个假设如何令候选表分成两支。再比较 [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) 和 [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) 怎样确定全集质量。

若不附加嵌套（相合）限制，同一列 1、0.6、0.2 可配出无穷多张质量表；例如嵌套、交叉、乘积三张表使 $\{b,c\}$ 的似然分别为 0.6、0.8、0.68，轮廓只保住 0.6 到 0.8 这一段，不唯一决定那张表。

## 7.5　相关资源 {#resources}

[BFTA 2025 第 7 讲 · 随机集与随机模糊集](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。对照本章的两行隶属度，分别计算先取最大值和先求平均的结果。

## 7.6　参考文献（References） {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[下一单元　多属性评价与规则库](reasoning.md) · [学习路线](index.md)
