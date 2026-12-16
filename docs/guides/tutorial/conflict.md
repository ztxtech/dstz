# 5　冲突、可靠性与重复来源

!!! abstract "本章要点"
    - **问题**：配对后的空集质量 0.18 表示什么，能否称为冲突；来源重复或框架不完备时同一张表怎样读。
    - **引导**：空集质量有几种去向，各自会把冲突带到哪里？空集大小、两份证据赌徒概率分布（BetP 向量）之间的距离与 Jousselme 距离，各自量的是什么？能否只凭其中一个数判定存在冲突？同一份记录转发两遍时，为什么不能按独立来源计入？
    - **做法**：比较空集质量的四种去向，用 Liu 的 BetP 距离 $\operatorname{difBetP}$ 与 Jousselme 距离分别度量，重复来源在 $m(\Omega)>0$ 时用谨慎合取去重。
    - **边界**：冲突度量与处置分开；分配依赖来源分组，折扣系数由外部给定；Dempster 归一化规则在 $K=1$ 时无定义，保留空集或改用其他处置规则仍可计算。

**本章结构**

```mermaid
mindmap
  root((冲突、可靠性与重复来源))
    5.1 四种去向
      留空集与转全集
      给并集与按比例分回
    5.2 合并顺序
      逐对合并改变分配
      多来源一次传入
    5.3-5.5 并存、开放框架与相位
      可并存时冲突不是争议
      空集表示框架未列全
      复数质量的和与模要分开
    5.6-5.7 去重与折扣
      谨慎合取取较小权重
      重复输入不放大
      折扣不能替代去重
```

### 前文回顾

第 4 单元把两份报告的候选集逐对相乘，再按交集把乘积汇总：雷达给雨 0.6、全集 0.4，地面站给晴 0.3、全集 0.7，四对乘积中交集为空的一对给出 $K=0.6\times0.3=0.18$，其余三对按交集归入雨 0.42、晴 0.12、全集 0.28。相容条件下把非空项除以 $1-K=0.82$，雨的质量变为 $0.42/0.82\approx0.5122$。第 4 单元还用析取规则把交集换成并集，本例只得到全集 1。

第 4 单元只演示了两种处理空集质量的做法：未归一化合取把它留在空集，Dempster 规则把空集项从分子中排除，并以非空总质量 $1-K$ 为分母。$0.18$ 本身代表什么、能否算作冲突、除了这两种还有哪些安置方式，此前都没有回答；配对相乘要求独立抽取，重复来源与可靠性的影响同样没有位置。本章先比较空集质量的四种去向，再处理这些来源问题。

### 此前的局限

- **冲突含义与去向未定**：第 4 单元只演示归一化除掉与未归一化留在空集两种做法；配对后空集 0.18 代表什么、能否称为冲突，转全集、给并集、按比例分回又何时使用，此前都没有依据。
- **独立性与重复来源**：配对相乘只在来源独立时成立；两台设备读同一份记录会把同一份支持数两遍，a 与 b 各 0.5 时 Jousselme 距离（以及后文的 $\operatorname{difBetP}$）为零而配对冲突为 $2\times0.5\times0.5=0.5$。
- **归一化放大断言**：甲给 a 0.99、c 0.01，乙给 b 0.99、c 0.01，相容质量 $1-K=0.0001$，归一化后 $m(\{c\})=1$；$K=1$ 时分母为零，规则没有定义（4.2、4.3）。

[![The two off-diagonal outcomes each contribute 0.25 to the conflict.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` 量的是未归一化合取（两表按配对乘积求和）中交集为空的质量；是否满足独立性需另行判断。Jousselme 距离先比较两份质量向量，再用交并比给重叠的焦元计入相似度。Weiru Liu 同时考察两个量：空集质量和两份证据赌徒概率（BetP，第 6 单元定义）分布之间的距离

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

其中 $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$；只有两者都超过给定阈值时才判为冲突。本例的两份 BetP 分布相同，$\operatorname{difBetP}=0$，这里另外计算的 Jousselme 距离也为零。作为对照，4.1 的雷达与地面站 BetP 分别为雨 0.8/晴 0.2 与雨 0.35/晴 0.65，$\operatorname{difBetP}=0.45$，而 $K=0.18$；两个数看的是不同侧面。[Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme、Grenier 与 Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### 本单元的洞察

- **空集质量可安置**：5.1 以支持互斥单点、交集为空的两份证据比较四种去向：未归一化合取留空集，Yager 给全集，Dubois–Prade 给并集，PCR5 按比例分回。
- **c 的 Pl 只在 Yager 为 1**：其余三种为 0；冲突度量与处置分开，处置单独改变结论。
- **独立性另处理**：转发与复制破坏独立性，Denœux 的谨慎合取先分解到同一组简单支持因子，同一因子取较小权重，重复输入不放大（5.6）。
- **三层分工**：度量、去重与折扣各归其位，不能由单一系数承担。

!!! important "关键结论"
    三者定义不同：同一对报告 $K=0.5$，而两份 BetP 分布的距离与 Jousselme 距离均为 0。

### 边界与代价

- **同一框架**：空集质量与 $\operatorname{difBetP}$ 都须在同一框架上计算；重复来源下空集质量会被放大，两个赌徒概率分布相同、$\operatorname{difBetP}=0$ 时，$K=0.5$ 只是配对输出，按 Liu 2006 不构成冲突。
- **一次给定全部来源**：PCR6 与逐对 PCR5 结果不同，三份来源的分组会改写冲突回到哪一方（5.2）。
- **谨慎合取条件**：分解要求同框架且全集质量严格为正，规范权重可能大于 1，直接作概率解释只适用于普通简单支持因子（5.6）。
- **折扣与空集**：折扣系数没有从数据推出；空集还可能意味着框架没列全（5.4 节），归一化该除哪个总量，6.1 节按非空总量给出 BetP 并保留原始表供查冲突。
- **交出边界**：本单元交出界、去向与判据，行动排序留给第 6 单元。

!!! warning "容易走偏"
    同一份记录转发两遍时，a 与 b 各 0.5 的配对冲突 $K=0.5$ 只反映 a、b 互斥及重复计数，不能当作两个独立来源的冲突；这个例子 $m(\Omega)=0$，本实现不能直接做规范分解，这种证据只能保留一份或换专用规则。若用折扣使 $m(\Omega)>0$，必须声明它改变了证据并报出参数，不能称为中性比较。

## 5.1　一份冲突，四种去向 {#_1}

把冲突质量安置到某个集合上，先取一个最极端的例子。设框架有 a、b、c 三个互斥原子。两份证据分别断言 a 和 b。两个焦元的交集为空，冲突质量为 1。比较下列四种规则，判断哪一种会使 c 仍有可能成立。

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| 规则 | 对这对冲突的解释 | 换成部分冲突时 |
| --- | --- | --- |
| 未归一化合取 | 明记两者无法同时成立 | 空集累加所有冲突乘积 |
| Yager | 收回判断，全集内均待定 | 把合计的冲突交给显式全集 |
| Dubois–Prade 混合规则 | 至少保留冲突双方提到的候选 | 每对冲突分别进各自的并集，相容对仍求交 |
| PCR5 | 双方争议的质量回到双方 | 若两项质量为 $x,y>0$，乘积 $xy$ 中有 $x^2y/(x+y)$ 回到第一项 |

在这四种结果中，只有 Yager 规则把冲突分配给含 c 的全集，因此 c 的 Pl 为 1。Dubois–Prade 规则把这对冲突分配给 {a,b}，因此 c 的 Pl 为 0。

析取会对**所有**配对取并集。把一方换成 {a,b}，另一方仍为 {a}，就能看出析取和 Dubois–Prade 混合规则的区别。多来源 PCR6 要一次传入所有来源，中途先分一次冲突可能改变结果。[Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois 与 Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　一次合并与逐对合并为何产生不同结果 {#redistribution}

冲突分回双方时，分回多少取决于参与冲突的来源有几个，而合并的先后会改写这个数目。三个独立来源分别将全部质量分配给 a、a、b。PCR6 将冲突乘积按各来源参与冲突的质量比例分配。三项质量均为 1，每个来源分得 $1/3$，其中两项对应 a，合计为 $2/3$。若先合并支持 a 的两份报告，中间结果只保留 a 的质量 1，无法体现原来的来源数。再与 b 合并时，两方各分得 $1/2$。两源 PCR6 与 PCR5 等价，因此下面用两次 PCR5 演示逐对合并。

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

后四行改用相容的 a 和 ab。取交留下 a，取并保留 ab，平均相当于等概率选一份报告。Florea 对称权重在零冲突时给出交，冲突升高时提高并集的比重；规则按 $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$ 加权交与并。把第二份改成一半支持 b、一半留给 ab，冲突为 0.5，此时 a 的质量为 $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$。[Florea 等](https://doi.org/10.1016/j.inffus.2008.08.007) · [权重约定](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

最后一行比较两份各只有一个焦元的报告。此时距离的平方是 1 减去交并比。a 与 ab 的交并比为一半，a 与 b 的交并比为零。两个不同集合只要有共同成员，就能在距离中体现出来。

## 5.3　如果两个描述可以同时成立 {#overlap}

以上四种去向都默认 a 与 b 互斥。若两个描述本来可以并存，交集为空这个前提就不成立，冲突质量也不指向真实争议。把 a 和 b 换成“易碎”和“需冷藏”。两个传感器各确认其中一项。这时，交集为空这个判断还成立吗？

Dezert 与 Smarandache 的 DSmT 从命题出发，允许保留交与并构成的表达式。自由模型保留两项的交，混合模型可根据领域约束排除某些情形。读原文时，先找出模型中哪些交集被规定为空，再看组合规则。[DSmT 导论](https://arxiv.org/abs/0903.0279) 下面的例子先把命题细化为互斥的包装状态，再在细化框架上用普通集合交与 Dempster 规则计算；DSmT 自由/混合模型的组合公式不在本页展开。

在这个小例子里，可以按四种互斥的包装状态来理解：三种有支持，第四种“两者都没有”被两台传感器同时排除、质量为零。每个原子都是一份完整描述，两个传感器各自留下其中两种。这样就能用普通集合运算做对照。

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

第四种状态“两者都没有”没有出现在代码的框架里，相当于质量为零。若业务规则确实禁止“两者兼有”，删去这一状态，冲突就回到 1。例子里改变结果的是允许出现的状态。前面的 PCR5 则在给定框架下分配已经产生的冲突。

## 5.4　候选可能漏列时，空集表示什么 {#open-world}

空集里的质量还有另一种来历：不是判为不可能，而是框架没有列到。两位分拣员都在 a、b 中选站点，实际还有一个尚未登记的站点。考虑两张总量为 1 的表。第一张只有一个来源，它给框架外的可能性留了 0.2。第二张来自两个闭世界来源，一人只支持 a，另一人给 b 分配 0.2，其余保留。合取后能分清这两种来历吗？

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

在[广义证据理论](https://doi.org/10.1007/s10489-015-0661-2)的开放世界解释下，第一张表的空集项表达框架不完备。第二张表的 0.2 可追溯到互斥报告。两张表的正质量项相同，处理方式却取决于采集过程。若已经确认一个额外站点 c，可以显式扩展框架，给它分配这一项，再查询“在 a 或 b”的上界。本例只比较表示和语义。`conflict_mass` 与 Jousselme 距离要求闭世界输入；要在开放世界表上算这两个量，需先扩展框架或另行处理空集项。[第 6 单元](decisions.md)在保留空集项的表上按非空总量归一化算 BetP，并另列分母取 1 的 0.56 作对照。

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　D 数怎样保留尚未分配的份额 {#d-numbers}

两组评委在同一张百分制评分表上给出 60 分和 90 分。甲组给两档的支持分别是 0.4 和 0.4，还有 0.2 未分配。乙组给两档各 0.5。只对已经给出的支持求加权平均，两组都是 75 分。还能从这个均分看出哪一组保留了意见吗？

[D 数原文](https://arxiv.org/abs/1405.3175v1)的定义 9 允许总量小于 1，候选描述也可以重叠。这里取式 (16) 的数值单点情形，令空集项为零。式 (17) 的积分表示是 $I(D)=\sum_i b_i v_i$，其中 $b_i$ 是分数，$v_i$ 是该分数的支持量。

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

三列依次是未分配份额、积分值和按已分配份额计算的均分。甲组的积分值比乙组的 75 分少 15 分，这只是与乙组比较的算术关系，也恰好等于 $0.2\times75$；未分配份额本身没有给出分数。保留前两列，才能区分“全体给 60 分”和“只分配了八成支持，已分配部分平均 75 分”。

## 5.5　质量本身带相位时 {#complex}

前面各节都默认质量是实数，可以逐项相加。[复数信念分配](https://doi.org/10.1007/s10489-019-01617-y)把质量写成带幅值和相位的复数。用 Python 的复数构造一个二元例子，空集质量为零，两个单点的虚部互相抵消。检查“先求和再取模”和“先取模再求和”。

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

两个复数质量的模都小于 1，但它们的模之和为 $1.4142>1$，不能把模直接当概率相加。换成两个实数 0.5 再试，相位差消失，两种次序就一致了。这里用 Python 演算复数质量的约束。DSTZ 的 `Evidence` 保存实数质量。[傅里叶变换](spectral.md#fourier)里出现的复数则来自给实质量乘上频率因子。

## 5.6　转发一次会增加多少信任 {#_2}

重复来源在这里露出后果：合取要求两份报告独立，转发与复制恰好破坏这一条。新报告给 a 分配 0.6，其余留给全集。若两个独立来源都这样报告，只有两次都留在全集才无法确认 a，因此明确支持 a 的质量为 $1-0.4^2=0.84$。若只是同一条消息转发了两遍，来源记录已经足够让我们去重。

来源可能部分重叠时，Denœux 的谨慎合取先把双方分解到同一组简单支持因子。对这个例子，只需要一个因子。该因子给全集质量 $w=0.4$、给 $\{a\}$ 质量 $1-w=0.6$。独立合取会把两个权重相乘，谨慎合取对同一因子取较小权重。重复输入同一个权重时，取最小值仍是它自己。

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

最后一行演示可靠性折扣。设来源可靠的概率为 0.8，来源不可靠时只支持全集。折扣后 a 的质量为 $0.8\times0.6=0.48$，全集的质量为 $0.8\times0.4+0.2=0.52$。折扣描述单个来源的可靠性。谨慎合取处理多个来源的信息重叠。一般规范权重可能大于 1，直接作概率解释只适用于普通简单支持因子。DSTZ 当前分解要求同框架且全集质量严格为正。[Denœux 的非独立来源组合](https://doi.org/10.1016/j.artint.2007.05.008)

要从一份合取结果里反求多个简单支持，继续做[规范分解、内部冲突与证据撤回](decomposition.md)。

## 5.7　变式　对副本做可靠性折扣能否替代去重 {#_3}

把原件与可靠性取 0.8 的副本当作独立来源合取，能否代替去重？

**解答。** 折扣处理可靠性，去重处理重复，两件事不能互换。若把原件与可靠性取 0.8 的副本当作独立来源进行合取，a 的质量为 $1-0.4\times0.52=0.792$，仍高于原件的 0.6。查看[如何折扣](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting)和[谨慎合取源码](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)，分别找出可靠性乘法和权重取小的位置。回到 4.1 的雷达 0.6 与地面站 0.3，冲突 0.18 按双方质量比例分回，雨得 $0.18\times0.6/0.9=0.12$、晴得 0.06；加上相容项后分别为 0.54、0.18，全集仍为 0.28。[PCR5 源码](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

这些结果都还不能用来排序行动：Yager 规则下 c 的 Pl 为 1，PCR5 分回的是质量而不是取舍，折扣系数还要外部给定。第 6 单元从这些界出发，转成可比较的数。

## 5.8　相关资源 {#resources}

[BFTA 2025 第 2 讲 · 度量不一致性](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用本章两份完全相同的报告，逐项检查哪些指标为零、哪些不为零，并解释差异。

## 5.9　参考文献（References） {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[下一单元　从信念到行动](decisions.md) · [学习路线](index.md)
