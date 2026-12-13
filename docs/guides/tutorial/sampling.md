# 18　近似计算与高冲突抽样

一份报告有一万个焦元，两份逐对相交就要检查一亿对。如果只想估计冲突比例，可以每次按各自的质量独立抽一个焦元，记录它们的交集。先拿[第 14 单元](decomposition.md)的四格表校验。

## 18.1　从交集频率估计冲突 {#_1}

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

空集这一格是 10000 次独立的 0、1 观测的平均值。真实冲突 $K=0.3$ 时，标准差为 $\sqrt{K(1-K)/10000}\approx0.00458$。本次偏差 0.0054 约为 1.18 个标准差。按同样方式抽样，若想把标准差减半，需要四倍样本量。固定种子方便复查这一行结果。

## 18.2　一百次都冲突，能判定完全冲突吗 {#_2}

左边只支持 A，右边以 0.999 支持 B，以 0.001 保留全集。一百次都碰到 B 的概率高达 $0.999^{100}$。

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

这批样本没有一次能用来估计非空交集的条件分布。若只要归一化结果，可以先抽左焦元 $X$，再从右边与它相交的候选中按相对质量抽取。每一对要乘以筛选前的相容概率 $\operatorname{Pl}_2(X)$。本题每次抽到 A，右边只有全集可选，每次权重都是 0.001。

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**试着交换左右。** 这次先抽到 B 的概率是 0.999，B 与另一侧的 A 完全不相交。即使开启条件抽样，也可能一次都用不上。精确合取满足交换律，抽样效率却受抽取顺序影响。可在[条件抽样源码](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)中找出跳过不相容左焦元的位置。

## 18.3　只知道各假设的入选概率 {#_3}

[广义贝叶斯构造](possibility.md)给两个假设独立的入选机会 0.6 和 0.3。至少一个入选的概率为 $1-0.4\times0.7=0.72$，只有 A 入选的条件概率为 $0.42/0.72$。这里抽的是一个随机集合里的成员。

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

如果每项都只有 0.01 的入选机会，先算一遍全不入选的概率，再决定需要多少次抽样。[Smets 的广义贝叶斯定理](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [抽样用法](../functions/evpiece/sampling.md)

## 18.4　相关资源 {#resources}

[BFTA 2025 第 10 讲 · 信念函数的近似计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。固定抽样预算，记录冲突升高时还剩多少个有效样本。

## 18.5　参考文献（References） {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[下一单元　连续证据与区间交叠](continuous.md) · [学习路线](index.md)
