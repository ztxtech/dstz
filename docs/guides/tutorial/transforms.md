# 2　质量、公共函数与反演

已知每个事件的信任度，如何恢复各焦元的质量？以二元框架 $\Omega=\{a,b\}$ 为例，先求直接分配给全集的质量。

| 事件 | 质量 $m$ | 信任度 Bel | 似然度 Pl | 公共函数 $Q$ |
| --- | ---: | ---: | ---: | ---: |
| 空集 | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

全集的信任度 1 已经包含了两个单点的质量，所以 $m(\Omega)=1-0.4-0.1=0.5$。对任意有限框架，都可以按集合大小递增的顺序计算。从 $\operatorname{Bel}(A)$ 中扣除所有非空真子集的质量，余下的就是 $m(A)$。这个过程叫 **Möbius 反演**。在空集质量为零时，展开递推得到

$$
m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).
$$

这里 $|A|$ 是集合中原子的个数。对于三个原子，先用全集信任度减去三个二元子集的信任度。每个单点都被减了两次，所以要加回来一次。

## 2.1　把子集换成超集 {#_1}

公共函数（commonality）问的是“有多少质量给了完整包含 $A$ 的候选集”。用 $B$ 代表参与求和的焦元。

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

问单点时，“相交”和“包含”相同。问两个原子时，Pl 要求至少出现一个，$Q$ 要求全部出现。对独立来源作未归一化合取，两个候选集的交包含 $A$，恰好等价于双方各自包含 $A$。于是两个公共函数可以逐项相乘，再做一次反演。

[![Bel sums over subsets of {a}. Q sums over supersets of {a}. The two sums are 0.4 and 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

向量下标按二进制排列。最低位表示 a，第二位表示 b，所以下标 3 表示全集。最后一行精确计算两份同分布、相互独立的证据的合取。以单点 a 为例，交集包含 a 的质量为 $0.9^2=0.81$，扣除交集为全集的 $0.5^2=0.25$，得到 $0.56$。两种互斥的单点配对各贡献 $0.4\times0.1$，因此空集质量为 0.08。若两条消息有同一来源，参见[重复证据](conflict.md)。

## 2.2　热身　一个事件的 Pl 和公共函数能相差多少 {#pl}

设三个原子按 a、b、c 排列，两个焦元 {a,b} 和 {a,c} 的质量分别为 0.3 和 0.7。令 $A=\{b,c\}$。对每个焦元 $B$，依次检查 $B\subseteq A$、$B\cap A\ne\varnothing$ 和 $B\supseteq A$，据此计算 Bel、Pl 和 $Q$。

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**解答。** 两个焦元都包含事件 $A$ 以外的 a，所以 $\operatorname{Bel}(A)=0$。它们分别通过 b 和 c 与 $A$ 相交，所以 $\operatorname{Pl}(A)=0.3+0.7=1$。两个焦元都缺少 $A$ 的一个成员，所以 $Q(A)=0$。本例中 Pl 与 $Q$ 的差达到最大值 1。

再加一条消息，全部质量交给 {b,c}。试着分别做合取和析取。前者保留交集，后者保留并集。两集合的并集落在某个集合里，恰好要求两边都落在里面，所以析取时相乘的是子集和（`implicability`）。

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

第一行的两项分别给了 b、c。第二行无论从哪个焦元出发，取并集都得到全集。若把 `extra` 的质量改到单点 b，合取后有多少落到空集？只有 {a,c} 与它不相交，所以冲突是 0.7。

## 2.3　复算 Smets 的两张组合矩阵 {#smets-table}

采用 [Smets 矩阵论文](https://doi.org/10.1016/S0888-613X%2802%2900066-X)的原始数据。对照[作者稿第 10 节表 10](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18)中的两张矩阵。合取矩阵 $S$ 的最后一列与析取矩阵 $G$ 的第一列相同。按行号递增的顺序将这一列存入 `published`，作为第一份证据的质量向量。八个位置依次是空集、a、b、ab、c、ac、bc、abc，其中 bc 简记集合 {b,c}。

为什么读这两列？矩阵的第 $j$ 列给出第二份证据把全部质量放在第 $j$ 个集合时的组合结果。任何集合与全集取交、与空集取并，都得到它自身。用单位矩阵的八行依次充当第二份证据，就能一次算出八组结果。数组接口每行输出一组，转置后就能对照原文逐列看。

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**手算第七列。** 下标 6 对应 bc。合取后留在 bc 上的质量来自 bc 和 abc，共 $0.13+0.02=0.15$，等于 $Q(bc)$。析取后留在 bc 上的质量来自空集、b、c、bc，共 $0.10+0.20+0.27+0.13=0.70$。去掉空集的 0.10 才得到 $\operatorname{Bel}(bc)=0.60$。与 bc 相交的质量还要算上 ab、ac 和 abc，所以 $\operatorname{Pl}(bc)=0.85$。

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

最后两个检查把刚才对 bc 的推理用到了所有集合上。继续看原文表 11、12，或对照[矩阵法与快速组合](../matrix.md)和 [combine_vectors 源码](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)，找出合取和析取选择不同变换方向的那一行。

## 2.4　反过来检验一张表 {#_2}

设甲、乙、丙三个单点的下界都是零，任意两个合在一起的下界都是 0.6，全集下界是 1。这张表随集合增大而单调。它能由非负质量生成吗？

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**解答。** 三个二元集合各需 0.6，全集只剩 $1-3\times0.6=-0.8$。单调性不足以保证表格能由质量函数表示。在有限框架上，端点正确且 Möbius 系数全非负，才得到归一化信念函数。可以进一步把单点下界改为 0.2，此时每个二元集合还要独占 0.2，全集仍差 0.2。

## 2.5　含空集的两种约定 {#_3}

向量接口的 `powerset_transform` 保留所有项，所以 $Q(\varnothing)$ 等于总质量。DSTZ 的稀疏 [q](../../api/math/func.md#dstz.math.func.q) 只累加非空焦元。下例中两者相差的正是冲突。`belief_transform` 会利用给定的总质量恢复空集项。

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

从 [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) 追到 [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)。每一轮只处理一个二进制位，正向相加，反向相减。$n$ 个原子需要 $O(n2^n)$ 次运算，仍要存 $2^n$ 个数。焦元很少时可直接遍历稀疏表。[Chateauneuf 与 Jaffray，选集第 19 章](https://doi.org/10.1007/978-3-540-44792-4_19) · [快速变换原文](https://arxiv.org/abs/1304.1122)

## 2.6　相关资源 {#resources}

[BFAS 软件目录](https://www.bfasociety.org/#software)列出了多种信念函数实现。用其中的 TBM 工具箱复算表 10 前，先对齐空集位置、子集顺序和行列方向。

## 2.7　参考文献（References） {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (2013). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *arXiv*, 1304.1122.

[下一单元　得知一个事件以后](conditioning.md) · [学习路线](index.md)
