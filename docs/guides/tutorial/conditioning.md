# 3　得知一个事件以后

第 2 单元的质量、两个界与公共函数可以互相换算，但换算只在同一份证据内部进行，记录本身不随新消息改变。本章处理加入一条断言之后的情形：框架为 $\{甲,乙,丙\}$，原质量把 0.2 给 {甲}、0.3 给 {乙}、0.5 给 {甲, 丙}，消息断言 $E=\{甲,乙\}$。同一条消息有两种读法：一种把每条记录的候选集收紧，甲的信任度变为 0.7；另一种只筛选相容的样本，甲的条件概率落在区间 $[0.4,0.7]$。两种结果都仍是合法的质量函数或概率区间，本章要把两条路径各自的计算写出来，并说明它们各自要求的条件。

### 此前的局限

第 2 单元给出的是静态关系：质量、Bel/Pl 与公共函数互相可逆，三者描述同一份证据，没有任何一项随消息改变。消息到达后怎样改表，此前没有规定；只删去不相容的焦元并按比例归一化，会漏掉“每条记录与消息求交”这一步。$E=\{甲,乙\}$ 时三个焦元都与消息相交，只删除不改表，甲的支持仍是 0.2，而逐条求交后 $\{甲,丙\}$ 缩到 $\{甲\}$，甲的支持是 0.7；消息收紧成“在甲”时，占 0.3 的 $\{乙\}$ 整条剔除，余下 0.7 缩放到 1，只删除会把甲的支持读成 $0.2/0.7\approx0.29$。

第二种缺口在消息的读法。第一种读法把消息当作对候选集的约束，第二种读法把消息当作筛选；若消息只是筛选已经送达的包裹，第三类记录里原来送到丙的部分要退出分母，甲的概率给出 $[0.4,0.7]$ 而不是 0.7。只拿到一张表和一个事件，无法判断该用哪一种。更新规则要把两种读法分开写出，并各自给出成立条件，否则同一张表可以给出两个都说得通的数。

### 本单元的洞察

第一种读法把消息写成 $E$ 上的单位质量，与原件作合取后归一化，即 Dempster 条件化。对查询事件 $A$，交集 $B\cap E$ 落在 $A$ 内等价于原焦元 $B$ 落在 $A\cup E^c$ 内；完全落在 $E^c$ 内的焦元与 $E$ 相交后变为空集，必须扣除，分母则是与 $E$ 相交的总质量，即 $\operatorname{Pl}(E)$，这条式子只用原表的三个量。本例中三个焦元都与 $E$ 相交，分母是 1，第三类记录的候选集从 {甲, 丙} 缩到 {甲}，其质量仍为 0.5，甲的质量为 $0.2+0.5=0.7$。

第二种读法不动质量，只把样本限定在 $E$ 之内。设第三类记录中分给甲的量为 $x$，它可以在 0 到 0.5 之间取值，条件概率为 $(0.2+x)/(0.5+x)$，两端给出 0.4 与 0.7。Fagin 与 Halpern 的条件信念取这组条件概率的下确界，若 $\operatorname{Bel}(E)>0$，下界可由原表的闭式计算，本例分母为 $0.2+0.3$。

两条路径都不把消息当成改变质量的新证据，而是当成已知成立的条件。差别在条件施加于候选集还是施加于记录的产生过程：前者保留相容记录之间的相对权重，后者允许观察之后各类记录的占比发生变化。读法一与读法二算的是两个不同的量，因此不能把两者的中间结果混成一步。

### 边界与代价

成立条件按读法分开。第一种读法要求 $\operatorname{Pl}(E)>0$，第二种只在 $\operatorname{Bel}(E)>0$ 时能用原表直接算。两者都继承合并规则对可靠性的要求，而这里的消息同样出自一次观测，也会出错。被剔除的质量是 $1-\operatorname{Pl}(E)$，在第一种读法里只通过分母留下影响，本身不进入结果，因此单看结果无法判断剔除了多少质量。

框架细分之后还要另加假设。3.3 把甲站拆成两个柜子，收到站级消息时一号柜的界是 $[0,0.7]$，收到确认在甲的短信后变为 $[0,1]$，只有另加等分假设，两个阶段才分别得到 0.35 与 0.5。细分与粗化本身可逆，界不会自动分配到更细的集合上。留下的是消息本身的地位：下一单元合并的正是两条都会出错的来源。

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

留下的问题正是这条消息：这里把它当成绝对成立的一条证据，实际中它也来自观测，也会错。下一章要合并的正是两条都会出错的来源。

## 3.4　相关资源 {#resources}

[BFTA 2025 第 6 讲 · 不精确概率](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。先对每个相容概率做条件化，再找出条件概率的最小值和最大值。

## 3.5　参考文献（References） {#references}

1. Ronald Fagin, Joseph Y. Halpern (2013). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *arXiv*, 1304.1119.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[下一单元　两条消息如何合并](combination.md) · [学习路线](index.md)
