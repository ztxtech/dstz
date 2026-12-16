# 3　得知一个事件以后

!!! abstract "本章要点"
    - **问题**：加入断言 $E=\{甲,乙\}$ 后，质量表怎样更新，两种读法各要求什么条件。
    - **引导**：加入断言后，候选集与样本各要怎样筛选？两种筛选对甲的支持会给出相同答案吗？
    - **做法**：读法一把候选集与 $E$ 求交再归一化，甲的信任度得 0.7；读法二只筛选相容样本，条件概率落在 $[0.4,0.7]$。
    - **边界**：读法一要求 $\operatorname{Pl}(E)>0$，读法二在 $\operatorname{Bel}(E)>0$（从而分母为正）时可用原表闭式算；消息本身也会出错。

**本章结构**

```mermaid
mindmap
  root((得知一个事件以后))
    3.1 收紧候选集
      与消息求交
      按 Pl E 归一化
    3.2 筛选样本
      只保留 E 内样本
      条件概率取区间
    3.3 先拆分站点
      一号柜界 0 到 0.7 变 0 到 1
      另加等分得 0.35 与 0.5
    边界与条件
      两种读法条件不同
      被剔除质量不入结果
```

### 前文回顾

第 1 单元把每条记录指向的候选集合当作承载支持量的对象：把完全落在事件内的焦元质量相加得到下界，把与事件相交的焦元质量相加得到上界。第 2 单元补上反方向：按集合大小递增，用下界 $\operatorname{Bel}$ 扣掉真子集的质量还原出 $m(A)$；同一页还定义了公共函数 $Q(A)=\sum_{B\supseteq A}m(B)$，把包含 $A$ 的焦元质量相加。这些换算只在同一张质量表内部进行，表本身不随消息改变。

第 1、2 单元给的都是给定证据内部的读数，没有交代观测到一件事发生以后这张表怎样重算。本章从 $m(\{甲\})=0.2$、$m(\{乙\})=0.3$、$m(\{甲,丙\})=0.5$ 出发，要在消息 $E=\{甲,乙\}$ 到达时分清两种读法：一种是收紧每条记录的候选集，另一种是筛掉不在事件内的样本。两者对前提的要求不同，对同一个事件的答案也不同。

### 此前的局限

- **静态关系**：第 2 单元的质量、Bel/Pl 与公共函数互相可逆，没有一项随消息改变。
- **只删除不够**：$E=\{甲,乙\}$ 时三个焦元都与消息相交，只删除不改表，甲的支持仍是 0.2；逐条求交后 $\{甲,丙\}$ 缩到 $\{甲\}$，支持为 0.7。
- **剔除后还要求交**：消息收紧到甲时，占 0.3 的 $\{乙\}$ 整条剔除，余下 0.7 归一化到 1；只剔除而不把 $\{甲,丙\}$ 与甲求交，甲的支持只有 $0.2/0.7\approx0.29$，求交后 $\{甲,丙\}$ 整块归甲，支持为 1。
- **读法未分**：消息只筛选已送达包裹时，第三类记录中送到丙的部分退出分母，甲的概率为 $[0.4,0.7]$ 而非 0.7。

### 本单元的洞察

- **Dempster 条件化**：消息写成 $E$ 上的单位质量，与原件合取后归一化，分母为 $\operatorname{Pl}(E)$。
- **等价改写**：$B\cap E$ 落在 $A$ 内等价于原焦元 $B$ 落在 $A\cup E^c$ 内；完全落在 $E^c$ 的焦元须扣除。
- **本例**：三个焦元都与 $E$ 相交，分母是 1，$\{甲,丙\}$ 缩到 $\{甲\}$，质量仍为 0.5，甲的质量为 $0.2+0.5=0.7$。
- **只筛选样本**：设第三类记录分给甲的量为 $x\in[0,0.5]$，条件概率 $(0.2+x)/(0.5+x)$ 两端为 0.4 与 0.7。
- **条件信念**：Fagin 与 Halpern 取这组条件概率的下确界，$\operatorname{Bel}(E)>0$（分母为正）时下界可由原表闭式计算，本例分母为 $0.2+0.3$。

!!! important "核心公式"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### 边界与代价

- **条件分开**：读法一要求 $\operatorname{Pl}(E)>0$；读法二用原表闭式算下界在 $\operatorname{Bel}(E)>0$（从而分母为正）时成立；本页代码按闭世界证据处理，要求 $m(\varnothing)=0$ 且总质量为 1。
- **消息也会出错**：两条路径都继承合并规则对可靠性的要求，断言本身出自一次观测。
- **剔除质量去向**：被剔除的质量是 $1-\operatorname{Pl}(E)$，读法一只通过分母留下影响，单看结果无法知道剔除了多少。
- **细分另加假设**：3.3 节拆甲站为两个柜子，一号柜的界从 $[0,0.7]$ 变为 $[0,1]$，只有另加等分假设才得到 0.35 与 0.5。

!!! warning "容易走偏"
    读法一要求 $\operatorname{Pl}(E)>0$，得 0.7；读法二筛选样本得条件概率范围 $[0.4,0.7]$，下确界（条件信念）为 0.4，用原表闭式算在 $\operatorname{Bel}(E)>0$（分母为正）时成立；条件不同，两者不能互相替换。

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

将分式写成 $1-0.3/(0.5+x)$，可见它随 $x$ 增大而增大。若第三类包裹全部送达丙，筛选后只剩前两类，甲占 $0.2/0.5=0.4$。若全部送达甲，三类都保留，甲占 0.7。由此得到区间 $[0.4,0.7]$。Fagin 和 Halpern 研究的条件信念取这组条件概率的下确界。若 $\operatorname{Bel}(E)>0$，分母保证为正，下界可以直接用原表计算。

[![Conditioning each probability gives a rising curve from 0.4 to 0.7. Intersecting every record gives 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

在本例中，分母是 $0.2+0.3$。前一种做法让新增约束作用于候选集，保留相容记录之间的相对权重。后一种做法对每个相容分布按 $E$ 条件化，剩余样本中甲的占比随 $x$ 变化。记录是怎样产生的，会决定用哪一种解释。[Fagin 与 Halpern，定理 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray，选集第 22 章](https://doi.org/10.1007/978-3-540-44792-4_22)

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

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[下一单元　两条消息如何合并](combination.md) · [学习路线](index.md)
