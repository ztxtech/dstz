# 3　得知一个事件以后

一批包裹分送到甲、乙、丙三个站点。20% 的记录能确定送到甲，30% 确定送到乙，另外 50% 只知道送到甲或丙。现在得知一个包裹在甲或乙。它在甲的概率有多大？

要回答这个问题，先确定新消息的含义。如果新消息约束每条记录的候选站点，就要更新候选集。如果从已送达的包裹中筛选出实际在甲或乙的包裹，就要更新样本比例。以下两种计算的差别集中在去向未定的 50% 上。

## 3.1　做法一　收紧每条记录的候选集 {#_1}

把新证据写成 $m_E(E)=1$，其中 $E=\{甲,乙\}$。令原候选集与 $E$ 求交。相容的记录保留，完全不相容的记录剔除，其余质量按比例归一化。这称为 Dempster 条件化。对查询事件 $A$，要求 $\operatorname{Pl}(E)>0$。

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

这里 $E^c$ 是 $E$ 在框架中的补集。公式的分子如何得到？交集 $B\cap E$ 落在 $A$ 内，等价于原焦元 $B$ 落在 $A\cup E^c$ 内。其中完全落在 $E^c$ 内的焦元与 $E$ 相交后变为空集，必须扣除。分母则是所有与 $E$ 相交的焦元的总质量。

本例中三个原焦元都与 $E$ 相交，分母是 1。第三类记录的候选集从 {甲, 丙} 缩小到 {甲}，其质量仍为 0.5。因此甲的质量为 $0.2+0.5=0.7$。

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2　做法二　筛选已经送达的包裹 {#_2}

如果包裹已送达，物流系统只是筛选“实际在甲或乙”的样本，第三类记录里原来送达丙的部分会被筛走。设第三类记录中分给甲的质量为 $x$，它可以在 0 到 0.5 之间取值。已在甲或乙的总质量为 $0.5+x$。

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

将分式写成 $1-0.3/(0.5+x)$，可见它随 $x$ 增大而增大。若第三类包裹全部送达丙，筛选后只剩前两类，甲占 $0.2/0.5=0.4$。若全部送达甲，三类都保留，甲占 0.7。由此得到区间 $[0.4,0.7]$。Fagin 和 Halpern 研究的条件信念取这组条件概率的下确界。若 $\operatorname{Bel}(E)>0$，下界可以直接用原表计算。

[![Conditioning each probability gives a rising curve from 0.4 to 0.7. Intersecting every record gives 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

在本例中，分母是 $0.2+0.3$。前一种做法让新增约束作用于候选集，保留相容记录之间的相对权重。后一种做法允许观察到事件 $E$ 后各类记录的占比发生变化。记录是怎样产生的，会决定用哪一种解释。[Fagin 与 Halpern，定理 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray，选集第 22 章](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3　变式　先拆分站点 {#_3}

把甲站拆成两个柜子，乙站只有一个柜子。沿用做法一的结果，先只知道包裹到了甲或乙。此时能否给甲站的每个柜子分到 0.35？如果又收到短信确认包裹到了甲站，答案会怎样变？

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**解答。** 收到短信前，甲的 0.7 给了两个柜子的并集，一号柜的界是 $[0,0.7]$。收到短信后，乙被排除，两个柜子的并集得到 1，一号柜的界变为 $[0,1]$。若另加等分假设，两个阶段分到一号柜的数值分别为 0.35 和 0.5。确定站点的消息仍然允许两个柜子中的任何一个。

先看[按事件更新的调用](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning)，再看 [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) 怎样构造单位质量并调用 `ds_rule`。第二种做法在本页直接枚举端点。框架变换见 [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)。

## 3.4　相关资源 {#resources}

[BFTA 2025 第 6 讲 · 不精确概率](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。先对每个相容概率做条件化，再找出条件概率的最小值和最大值。

## 3.5　参考文献（References） {#references}

1. Ronald Fagin, Joseph Y. Halpern (2013). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *arXiv*, 1304.1119.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[下一单元　两条消息如何合并](combination.md) · [学习路线](index.md)
