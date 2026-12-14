# 18　近似计算与高冲突抽样

两份报告各有一万个焦元，逐对求交要检查一亿对。八个焦元时是六十四对，可以列在纸上逐行相乘；配对数随焦元数平方增长，焦元翻一倍，配对就翻四倍。前十七个单元的算法都给出精确值，每一步能手算核对，代价就落在这一层配对上。

停下来的原因不在规则。$m_{\cap}(S)$ 由所有交集等于 $S$ 的配对相加得到，交集不同的配对不能合并，跳过一对就少一项；读出任何一个集合的质量，都要把全部配对过一遍。

冲突质量 $K$ 要另外算：它只来自交集为空的那部分配对。冲突越稀有，同样一万次抽样里抽到的次数越少，$K$ 的样本均值相对误差按 $1/\sqrt{K}$ 放大；$K$ 接近 1 时方向反过来，交集非空的配对成了稀有事件，本章算例里一百次抽样全为空集的概率是 0.9048，归一化要用的条件频率就没有样本可用。

这两处缺口要求新方法在给定精度内估计合并结果、说清误差与样本量的关系，并在冲突极稀有时不必靠加大样本量硬碰。本章按各自的质量分布独立抽一对焦元，记录交集并累加；冲突罕见时改用重要性抽样，先抽定一侧，再从另一侧与它相交的焦元中抽取，用相容质量把权重乘回去。代价是随机误差：种子一换，0.2946 这样的数就会动，下面的核对都带容差。

## 18.1　从交集频率估计冲突 {#_1}

一亿对无法逐对遍历，这里把它换成有限次独立抽样，每次按质量分配各抽一个焦元，用[第 14 单元](decomposition.md)的四格表检验这种抽样方法。向量依次记录空集、A、B、AB 的质量。只有左侧抽到 A、右侧抽到 B 才会冲突，概率为 $0.6\times0.5=0.3$。A 与全集相交得到 A，概率也为 0.3。左侧抽到全集时，交集由右侧决定，B 和 AB 各得 $0.4\times0.5=0.2$。

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

每次交集为空记 1，否则记 0。10000 次独立抽样中有 2946 次冲突，样本均值 $\hat K=0.2946$。单次指示变量的方差为 $K(1-K)$，因此样本均值的标准差为 $\sqrt{K(1-K)/10000}\approx0.00458$。这次估计比精确值低 0.0054，约为 1.18 个标准差。若想把标准差减半，需要四倍样本量。固定种子可以复现本次估计。

## 18.2　一百次都冲突，能判定完全冲突吗 {#_2}

归一化的分母是交集非空的那部分样本，一旦一个都抽不到，条件频率就无从计算，这里先算清这种情形有多常见。左侧只支持 A，右侧给 B 的质量为 0.999，给全集的质量为 0.001。只有右侧抽到全集时交集才非空。因此，即使存在相容的焦元对，连续一百次冲突的概率仍为 $0.999^{100}\approx0.9048$。

[![With conflict probability 0.999 per draw, all 100 draws conflict with probability 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

归一化要求以交集非空为条件。这批样本的非空计数为零，无法计算条件频率。可以先按 $m_1$ 抽左焦元 $X$，再从右侧与 $X$ 相交的焦元中抽取 $Y$。候选的总质量为 $\operatorname{Pl}_2(X)$，故每个候选的抽取概率变为 $m_2(Y)/\operatorname{Pl}_2(X)$。

为恢复原来各对焦元的相对权重，每次给交集累加 $\operatorname{Pl}_2(X)$，最后除以累计总权重。若 $\operatorname{Pl}_2(X)=0$，跳过本次抽样。本例中 $X$ 恒为 A，右侧只有全集可选。100 次抽样给 A 累加 $100\times0.001=0.1$，占总权重的 100%。

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**为什么要乘回相容质量？** 设左侧对 A、B 两个单点各分配 0.5，右侧分别分配 0.9、0.1。给定左侧单点后，右侧只能抽取同一个单点。若只统计次数，A 和 B 的频率都趋近于 0.5。乘回相容质量后，二者每次抽样的期望贡献分别为 $0.5\times0.9=0.45$ 和 $0.5\times0.1=0.05$。归一化后得到 0.9 和 0.1，与精确计算一致。

**回到高冲突例子，交换左右后会怎样？** 先抽到 B 的概率为 0.999，此时另一侧只有 A，相容概率为零。100 次抽样全部被跳过的概率仍约为 0.9048。此时累计权重为零，归一化没有定义，函数会抛出 `ValueError`。本例的精确相容质量仍为 0.001。精确合取满足交换律，条件抽样的效率却与先抽哪一侧有关。可在[条件抽样源码](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)中找出跳过不相容左焦元的位置。

## 18.3　只知道各假设的入选概率 {#_3}

空集还会以另一种方式消耗样本：入选概率都很小时，独立抽到的多半是空集。要从入选概率估计单点集的质量，先得让每次抽样都落在非空集合上。[广义贝叶斯构造](possibility.md)假定 A、B 分别以 0.6、0.3 的概率独立入选同一个随机集合。至少一个入选的概率为 $1-0.4\times0.7=0.72$。只有 A 入选的概率为 $0.6\times0.7=0.42$，以集合非空为条件，单点集 A 的质量为 $0.42/0.72\approx0.5833$。

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` 默认直接生成非空集合。本例先以 $0.6/0.72$ 的概率选入 A。若 A 已入选，B 仍以 0.3 的概率入选。若 A 未入选，B 必须入选。两项入选概率都降到 0.01 时，独立抽取会以 $0.99^2=0.9801$ 的概率得到空集，直接按条件抽取仍能每次得到非空集合。[Smets 的广义贝叶斯定理](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [抽样用法](../functions/evpiece/sampling.md)

本章把逐对求交换成有限次抽样：交集的频率给出合并结果，冲突接近 1 时改用重要性抽样，用相容质量把非空交集抽出来，再把权重乘回去。代价是随机误差，样本量加到四倍标准差才减半，种子与样本量都得写进结论。焦元个数的问题还留着：一万个焦元能逐个编号、按质量抽取，区间焦元没有有限个编号，抽样分布本身要先定义。下一单元处理连续证据与区间交叠。

## 18.4　相关资源 {#resources}

[BFTA 2025 第 10 讲 · 信念函数的近似计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。固定抽样预算，记录冲突升高时还剩多少个有效样本。

## 18.5　参考文献（References） {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[下一单元　连续证据与区间交叠](continuous.md) · [学习路线](index.md)
