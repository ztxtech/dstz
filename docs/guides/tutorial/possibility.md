# 7　可能性、似然与计数

分类器对 a、b、c 三个类别给出 1、0.6、0.2，这是三个单点的似然度。本章处理的问题是：给定这样一列轮廓，能否恢复出产生它的质量表，任意事件的似然如何直接计算，以及反过来怎样由轮廓造出各层质量。

把 b 与 c 的单点值 0.6 与 0.2 相加，得 $\{b,c\}$ 的似然 0.8，这一算法默认没有哪个焦元同时含 b 与 c；同一列数也能由嵌套质量表产生，此时 $\{b,c\}$ 的似然为 0.6，差出的 0.2 正是全集被加了两次。本章的结论是：焦元嵌套时轮廓与那张嵌套表一一对应，任意事件的似然等于其中最大的单点值；支持分散在交叉焦元上时，轮廓只给出一段区间。

### 此前的局限

第 1 至第 6 单元都建在一张质量表上：Bel 与 Pl 是对表求和，合并与条件化在表上做运算，决策再取一次赌徒概率。手边只有轮廓、又不知道焦元怎样嵌套时，这些运算都没有输入，而轮廓本身不足以确定那张表。

差别出在重复计数。轮廓只记录每个单点被多少质量覆盖，不记录这些质量是否落在同一个焦元上，把 b 与 c 的两个单点值相加便把同时含 b 与 c 的焦元计了两次：同一列 1、0.6、0.2 对 $\{b,c\}$ 给出 0.8，嵌套表给出 0.6。加法在结构上无法自校，因为轮廓中看不出有几个焦元跨越两个原子。

单点值本身的来历也被默认给定。似然可以乘以任意正数，尺度未定时无法直接当作质量；只有样本计数时，单点值只能定到一段范围；一条模糊描述给出的是每个解释下的一整行隶属度，并非现成的焦元清单（7.2、7.3、7.4）。

### 本单元的洞察

限定焦元的包含关系之后，重复计数消失。设三个非空焦元依次为 $\{a\}$、$\{a,b\}$、$\{a,b,c\}$，每个都包含前一个，这样的信念函数称为相合信念函数。取第一个与 $A$ 相交的焦元，并在交集中取一个原子 $x$，由于嵌套，此后与 $A$ 相交的焦元恰好是含 $x$ 的那些，$\operatorname{Pl}(A)$ 因此等于 $A$ 中最大的单点值（7.1 节）。取最大值而非求和，其原因在于交集只由第一个焦元决定；由此得到的 $\max_{x\in A}\pi(x)$ 即可能性测度，由补集算出的量即必然性测度。

同一嵌套还给出还原算法：把单点值按降序排列，逐个减去下一个值，所得差值就是前 $i$ 个原子所成集合的质量，末项之后补零。轮廓与嵌套表因此互相唯一确定。对模糊描述，改为按解释加权：先在每种解释内取最大隶属度，再按解释的概率求和，求和的不是单点值本身，而是各解释下的最大值（7.2 节）。

### 边界与代价

一一对应以相合为前提。支持一旦分散在交叉焦元上，同一列 1、0.6、0.2 可以配出三张表，$\{b,c\}$ 的似然分别是 0.6、0.8、0.68，轮廓只把该值夹在 0.6 与 0.8 之间，取哪一点要看额外信息（7.1、7.3）。

其余构造各有前提。模糊隶属度要按解释的概率加权，若两个模糊焦元要做乘积交，还须保留原来的隶属度；广义贝叶斯要求各假设是否入选相互独立，输入必须是概率，连续密度可能超过 1，要先确定观测事件及其条件概率（7.3）；计数构造要求给定先验强度 $s$，区间随 $s$ 变化（7.4）。

本章处理单个命题上的证据。多个属性各自带权重与来源可靠性时，质量表怎样组织，留给第 8 单元。

## 7.1　嵌套焦元与可能性 {#_1}

单点值相加会重复计算同时含多个原子的焦元，要消除这份重复，得先限定焦元之间的包含关系。设三个非空焦元依次是 {a}、{a,b}、{a,b,c}。每个集合都包含前一个，这样的信念函数叫相合信念函数（consonant belief function）。记 $\pi(x)=\operatorname{Pl}(\{x\})$。在这个有限归一化框架内，任意非空事件 $A$ 的似然度等于其中最大单点值，信任度由补集给出。约定空集的可能性为零。

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

这里 $\Pi$ 叫可能性测度，$N$ 叫必然性测度。为什么可以取最大值？按从小到大的顺序，找到第一个与 $A$ 相交的焦元，任选交集中的原子 $x$。此后每个焦元都包含 $x$，所以与 $A$ 相交的焦元恰好是包含 $x$ 的焦元。它们的质量之和既是 $\operatorname{Pl}(A)$，也是 $\pi(x)$。

本例只有全集含 c，故全集质量为 0.2。含 b 的焦元还包括 $\{a,b\}$，它的质量为 $0.6-0.2=0.4$。同理，$\{a\}$ 的质量为 $1-0.6=0.4$。一般地，按单点值降序排列，以第 $i$ 个值减去下一个值，所得差值就是前 $i$ 个原子组成的集合的质量。末项之后补零，相邻值相等时差值为零。[Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois 与 Prade，选集第 14 章](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Column heights give plausibilities 1, 0.6 and 0.2. The three layers have masses 0.4, 0.4 and 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

横着看，每种颜色代表一个焦元，色带厚度表示质量。竖着看，把经过同一列的色带厚度加起来，就得到该原子的 Pl。

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = (Element(set(key)) for key in ("a", "ab", "ac", "abc"))
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element(set("bc")), source), 2))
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

两种解释分别在 a、c 处达到最大值 1。先逐点平均会使两个端点的值都降到 0.6。把两行分别按高度差拆成嵌套质量，每份乘 0.5，再合并相同集合，就得到 `mixture`。其中只有两个单点 $\{a\}$、$\{c\}$ 包含于事件 $A$，故 $\operatorname{Bel}(A)=0.2+0.2=0.4$。五个焦元都与 $A$ 相交，故 $\operatorname{Pl}(A)=1$。这个转换保留了对普通事件的 Bel 和 Pl。若接下来要把两个模糊焦元做乘积交，还要保留原来的隶属度。试着把两行逐点相乘，得到 $(0.2,0.36,0.2)$。原文式 (48) 用最大值 0.36 调整这对焦元的权重。对照[蒙特卡洛组合](https://doi.org/10.1007/978-3-032-41960-6_3)，思考为何只检查交集非空会丢掉信息。

## 7.3　有似然时怎样生成集合 {#_2}

差分能把嵌套轮廓还原成质量，但轮廓本身可能只是每个假设的相对支持，这时连集合都还没有。统计似然 $L(x)$ 表示在各假设下观察到这份数据的相对支持，通常允许乘以公共正数。把它除以最大值，可以按上面的高度差构造嵌套焦元。另一种模型从逐假设的条件观测概率 $p_x$ 出发，用 Smets 的广义贝叶斯构造。在这个模型中，各假设是否进入随机集合相互独立。要使结果恰好是 $B$，其中每个假设都须入选，集合外的假设都须落选。

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element(set("bc")), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

例如，恰好选入 a 和 b 的质量为 $1\times0.6\times(1-0.2)=0.48$。b 或 c 至少一个入选的概率是 $1-(1-0.6)(1-0.2)=0.68$。嵌套、交叉、乘积三种构造的单点轮廓完全一致，给 {b,c} 的 Pl 则是 0.6、0.8、0.68。再把三个输入同时减半，最大值归一化后的轮廓照旧，乘积模型中三个假设全部落选的概率为 $0.5\times0.7\times0.9=0.315$，这就是保留的空集质量。输入必须有明确的数值尺度。连续密度值甚至可能超过 1，传入该接口前要先确定观测事件及其条件概率。[Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Denœux 的随机模糊集与统计推断](https://arxiv.org/abs/2004.11638)

## 7.4　有样本计数时 {#_3}

前面的构造都要求单点的数值已经给定，只有样本计数时，这些数本身只能定到一段范围。从袋里有放回地摸了两次，都是红球。已知袋里允许有红球和蓝球。Walley 的不精确 Dirichlet 模型让先验类别比例在单纯形里变化，固定先验强度 $s$。设观测数为 $n$，其中红球有 $n_r$ 个。下一次摸到红球的预测概率范围为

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

设先验中红球的比例为 $t$，预测概率为 $(n_r+st)/(n+s)$。让 $t$ 从 0 变到 1 就得到上述上下界。本例把 $2/(2+2)=0.5$ 分给红球单点，其余 0.5 留给全集。计算 BetP 时红球再分得全集质量的一半，结果为 0.75。

**变式。** 如果删去零计数的蓝球，答案会怎样？只剩一个原子时，红球就是全集，区间收缩到 $[1,1]$。最后一行的逆 BetP 根据相邻概率差构造一份嵌套质量。也可以直接把 0.75、0.25 分给两个单点，得到同一 BetP。本例已知袋中可能有蓝球，两次抽样均未见蓝球仍应保留这个候选。[Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois、Prade 与 Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

对照[条件似然输入示例](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes)与 [generalized_bayes 源码](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)，找出每个假设如何令候选表分成两支。再比较 [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) 和 [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) 怎样确定全集质量。

不嵌套时，同一列 1、0.6、0.2 可以配出三张质量表，$\{b,c\}$ 的似然分别是 0.6、0.8、0.68，轮廓只保住 0.6 到 0.8 这一段，不唯一决定那张表。单个命题上的证据到此处理完；多个属性各自带权重与来源可靠性时，质量表怎么组织，留给第 8 单元。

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
