# 3　得知一个事件以后

一批包裹分送到甲、乙、丙三个站点，送完之后才知道手上这个在甲或乙。20% 的记录能确定送到甲，30% 确定送到乙，另外 50% 只知道送到甲或丙。此前得到的是静态关系：质量、Bel/Pl 与公共函数互相可逆，记录不更新，数就不变。消息一到，表里有一部分不能原样再用。

先分清它改的是每条记录的候选集，还是样本的筛选范围。若它约束每条记录能承诺的范围，第三类就从 {甲, 丙} 收成 {甲}，0.5 整个记到甲名下；若它只是筛选已送达的包裹，第三类里送到丙的部分被挑走，分母跟着变小。同一张表，前者给 0.7，后者给 0.4 到 0.7，两者问的不是一件事。

省事的做法是删掉不相容的焦元，其余按比例归一化。本例三个焦元都与消息相交，一条也删不掉，$\operatorname{Pl}(E)$ 恰好是 1，归一化没有改动质量；消息收紧成“在甲”，占 0.3 的 {乙} 整条剔除，余下 0.7 缩放到 1，甲的支持从 0.2 变成 $0.2/0.7\approx0.29$，而 {甲,丙} 那 0.5 里有多少落在甲，仍然没有交代。改成逐条与消息求交，甲的信任度才到 1，代价是被剔掉的 0.3 在结果里同样看不出来：剩多少都缩放到 1，输出读不出冲突有多大。两种做法都预设这条消息绝对成立，而它同样出自一次观测。

更新规则要满足：冲突留下痕迹而不是被抹平，结果仍是合法质量函数，两个读法不能混成一步。做法一把消息写成 $E$ 上的单位质量与原件合并；做法二不动质量，只在相容样本上取条件概率的下确界。两种读法的分歧出在 0.5 那一类记录上，边界是 $\operatorname{Pl}(E)>0$，并继承合并规则对可靠性的要求。下面按两个读法各算一遍，再看拆站前后的界。

## 3.1　做法一　收紧每条记录的候选集 {#_1}

第一种读法把消息当作对候选集的限制：它约束的是每条记录还能承诺多大范围。把新证据写成 $m_E(E)=1$，其中 $E=\{甲,乙\}$。令原候选集与 $E$ 求交。相容的记录保留，完全不相容的记录剔除，其余质量按比例归一化。这称为 Dempster 条件化。对查询事件 $A$，要求 $\operatorname{Pl}(E)>0$。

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

第一种读法把那 0.5 整块记到甲名下；按筛选样本的读法，这一块里送到丙的部分要退出分母，甲的概率不再是一个定值。如果包裹已送达，物流系统只是筛选“实际在甲或乙”的样本，第三类记录里原来送达丙的部分会被筛走。设第三类记录中分给甲的质量为 $x$，它可以在 0 到 0.5 之间取值。已在甲或乙的总质量为 $0.5+x$。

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

做法一给的是甲站整体上的一个数，落到柜子这一层时界怎么跟着走，还要单独交代。把甲站拆成两个柜子，乙站只有一个柜子。沿用做法一的结果，先只知道包裹到了甲或乙。此时能否给甲站的每个柜子分到 0.35？如果又收到短信确认包裹到了甲站，答案会怎样变？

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

本章把条件化拆成两个读法：一个收窄候选集，一个筛样本，分歧出在 0.5 那一类记录上。Dempster 条件化的分母是 $\operatorname{Pl}(E)$，它必须大于 0；规则本身又继承了合并规则对可靠性的要求。留下的问题正是这条消息：这里把它当成绝对成立的一条证据，实际中它也来自观测，也会错。下一章要合并的正是两份都会出错的来源。

## 3.4　相关资源 {#resources}

[BFTA 2025 第 6 讲 · 不精确概率](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。先对每个相容概率做条件化，再找出条件概率的最小值和最大值。

## 3.5　参考文献（References） {#references}

1. Ronald Fagin, Joseph Y. Halpern (2013). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *arXiv*, 1304.1119.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[下一单元　两条消息如何合并](combination.md) · [学习路线](index.md)
