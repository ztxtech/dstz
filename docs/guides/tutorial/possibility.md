# 7　可能性、似然与计数

一个分类器只保存了三个单点的似然度（Pl），分别为 1、0.6、0.2。还能知道它给了 {b,c} 多少支持吗？先检查有没有理由认为所有焦元都能像套盒一样嵌起来。

## 7.1　嵌套焦元与可能性 {#_1}

设三个非空焦元依次是 {a}、{a,b}、{a,b,c}。每个集合都包含前一个，这样的信念函数叫相合信念函数（consonant belief function）。记 $\pi(x)=\operatorname{Pl}(\{x\})$。在这个有限归一化框架内，任意非空事件 $A$ 的似然度等于其中最大单点值，信任度由补集给出。约定空集的可能性为零。

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

这里 $\Pi$ 叫可能性测度，$N$ 叫必然性测度。要让 c 达到 0.2，全集必须拿到 0.2。b 还差 0.4，给 {a,b}。余下 0.4 给 a。一般地，按单点值从大到小排列，用相邻高度差给相应的嵌套集合分配质量。[Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois 与 Prade，选集第 14 章](https://doi.org/10.1007/978-3-540-44792-4_14)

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

第二份证据里，b 和 c 在不同的焦元里获得支持。查询并集时，它们可以分别贡献 0.6 和 0.2。单点轮廓相同，联合结构已经变了。这里从轮廓反求质量依靠嵌套假设。

## 7.2　一条模糊描述有两种读法 {#random-fuzzy}

一条旧记录只剩下“靠近起点”几个字。路线可能从 a 出发，也可能从 c 出发，两种解释各占一半。按 a、b、c 的顺序，两种解释下的“靠近”程度分别为 $(1,0.6,0.2)$ 和 $(0.2,0.6,1)$。这里 0.5 描述随机选中哪一种解释，0.6 描述 b 对“靠近”的隶属程度。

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

最后用普通集合再算一次。把两行分别按高度差拆成嵌套质量，每份乘 0.5，再把同名集合相加，得到 `mixture`。这个转换保留了对普通事件的 Bel 和 Pl。若接下来要把两个模糊焦元做乘积交，还要保留原来的隶属度。试着把两行逐点相乘，得到 $(0.2,0.36,0.2)$。原文式 (48) 用最大值 0.36 调整这对焦元的权重。对照[蒙特卡洛组合](https://doi.org/10.1007/978-3-032-41960-6_3)，思考为何只检查交集非空会丢掉信息。

## 7.3　有似然时怎样生成集合 {#_2}

统计似然 $L(x)$ 表示在各假设下观察到这份数据的相对支持，通常允许乘以公共正数。把它除以最大值，可以按上面的高度差构造嵌套焦元。另一种模型从逐假设的条件观测概率 $p_x$ 出发，用 Smets 的广义贝叶斯构造。下式把“选入”和“落选”按乘积展开。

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

这一次 b 或 c 至少一个入选的概率是 $1-(1-0.6)(1-0.2)=0.68$。三个模型的单点轮廓完全一致，给 {b,c} 的 Pl 则是 0.6、0.8、0.68。再把三个输入同时减半，最大值归一化后的轮廓照旧，乘积模型却多出 0.315 的空集质量。输入必须有明确的数值尺度。连续密度值甚至可能超过 1，传入该接口前要先确定观测事件及其条件概率。[Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Denœux 的随机模糊集与统计推断](https://arxiv.org/abs/2004.11638)

## 7.4　有样本计数时 {#_3}

从袋里有放回地摸了两次，都是红球。已知袋里允许有红球和蓝球。Walley 的不精确 Dirichlet 模型让先验类别比例在单纯形里变化，固定先验强度 $s$。设观测数为 $n$，其中红球有 $n_r$ 个。下一次摸到红球的预测概率范围为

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

**变式。** 如果删去零计数的蓝球，答案会怎样？只剩一个原子时，红球就是全集，区间收缩到 $[1,1]$。最后一行的逆 BetP 根据相邻概率差构造一份嵌套质量。也可以直接把 0.75、0.25 分给两个单点，得到同一 BetP。是否有记录支持蓝球这个候选，要回到原始采样过程判断。[Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois、Prade 与 Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

对照[条件似然输入示例](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes)与 [generalized_bayes 源码](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)，找出每个假设如何令候选表分成两支。再比较 [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) 和 [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) 怎样确定全集质量。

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
