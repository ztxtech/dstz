# 14　规范分解、内部冲突与证据撤回

系统只存了一张合并后的质量表。现在发现其中一条消息已经过期，能把它撤回来吗？先用两份已知报告做一次实验，再盖住原件，只看结果能反推出什么。

## 14.1　两份简单支持合在一起 {#_1}

包裹在 A、B 两个站之一。第一位分拣员给 A 的支持为 0.6，其余留给全集。第二位给 B 的支持为 0.5，其余也留给全集。各自只点名一个真子集，这样的报告叫**简单支持函数**。用 $w$ 记留给全集的质量，两个因子的 $w$ 分别为 0.4 和 0.5。

[![The two supports assign 0.30 to conflict, 0.30 to A, 0.20 to B and 0.20 to the full frame.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

四格依次是空集、A、B、全集。例如 A 只来自第一人点名 A、第二人保留全集，质量为 $0.6\times0.5$。空集来自两人各自点名不同站点，质量也恰好是 0.3。

## 14.2　合取与析取的分解方向 {#dual}

若两条消息只有一条可靠，却不知道是哪一条，可以考察取并集的析取规则。把刚才的两个简单支持逐个取补集，全集就变成空集。新因子只把质量给一个真子集和空集。按德摩根律，先合取再取补，等于分别取补再析取。保留空集项才能验证这件事。

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

二元框架的补集对应下标 0 与 3、1 与 2 互换。要找这张析取表的因子，可以先按补集重新排列，做下一节的合取分解，再把因子的集合取补。这里要求原析取表的空集质量为正，它恰好变成合取表的全集质量。[Smets 的析取规则](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3　盖住原件，反推因子 {#_2}

换到[公共函数](transforms.md)坐标。这里采用含空集质量的超集和，$Q(\varnothing)=1$。两份报告都容许某个集合时，交集才容许它，所以独立合取让公共函数逐项相乘。

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

为什么 A 的因子用 $Q(A)$ 作分母？在全集与 A 两个坐标上，支持 B 的因子都贡献 0.5，相除就消掉了它。支持 A 的因子在两处分别贡献 0.4 和 1，所以 $w(A)=Q(\Omega)/Q(A)=0.2/0.5$。同理 $w(B)=0.2/0.4$。权重为 1 的因子把全部质量留给全集，返回表可省略它。

一般情况下，先对乘积取对数，再用超集 Möbius 反演把每个因子的贡献分开。对每个真子集 $S$ 有

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

固定框架后，$m(\Omega)>0$ 保证每个对数有定义。若只给 A、B 两个单点分配质量，$Q(\Omega)=0$，这套有限权重算法就到了边界。对照 [canonical_weights 源码](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)里的 `log` 和 `inverse=True`。[Denœux，非独立证据的组合](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4　归一化以后，内部冲突去了哪里 {#internal}

现在系统只保留了归一化结果。它把 0.3 的空集项去掉，其余三格同时除以 0.7。先猜哪几个比值还相同。

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

非空坐标同时缩放，A、B 的比值保留下来。空集坐标仍为 1，于是分解多出一个广义因子 $w(\varnothing)=1/0.7$。若把它单独写成普通报告，空集就要分到负数。这个大于 1 的权重在重建时负责缩放，截断它会把原来的冲突重新带回来。

对这里由两个普通简单支持经正交和构造的可分离支持函数，内部冲突权重为 $-\ln(1-K)$，其中 $K=0.3$ 来自构造它的两个因子。拿最终报告与自身再次独立合取，会得到另一个数。读[选集第 15 章 Zhang](https://doi.org/10.1007/978-3-540-44792-4_15)时，留意把这个定义推广到一般支持函数需要什么条件。

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5　没有空集质量，权重也能大于 1 吗 {#1}

加入站点 C，把质量三等分给 AB、AC、ABC。所有焦元都含 A，彼此相交。试着只用支持 AB 和 AC 的普通因子来解释它。只要两边同时点名各自的集合，就会有质量落到单点 A，但原表给 A 的质量为零。

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

代入反演式得 $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$。两个普通因子合取后会给 A 留下 $1/4$，广义因子把另外三项各从 $1/4$ 放大到 $1/3$，恰好消去 A 上的质量。这个例子里，大于 1 的权重直接出现在非空子集上。

## 14.6　撤回已知报告，再试一份副本 {#_3}

保留原始合取时，可以逐项除以已知报告的公共函数，然后反演。第二人的全集质量为 0.5，所有除数都为正。若他坚持 B，原来支持 A 的部分与空集上的部分都会落进空集，仅凭结果就分不开了。

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

谨慎合取对同一因子取较小权重，已有的 0.4 再遇到 0.4 仍是 0.4。独立合取则把原来仅支持 B 的 0.2 再拿出六成转给空集。**能否根据分解找出真实发件人？** 两个各留 $\sqrt{0.4}$ 给全集的同向报告，合取后也会留下 0.4。要定位哪条记录过期，仍得查来源编号。

## 14.7　相关资源 {#resources}

[BFTA 2025 第 3 讲 · 合并信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用同一份报告的两份副本比较谨慎合取和独立合取。

## 14.8　参考文献（References） {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[撤回的矩阵实现](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [下一单元　从样本推断参数](inference.md) · [学习路线](index.md)
