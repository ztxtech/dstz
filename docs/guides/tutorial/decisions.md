# 6　从信念到行动

本章处理的问题是：已知一张质量表与若干候选行动，如何定出取舍。设带伞成本 6，不带伞遇雨损失 10、无雨损失 0，期望损失为 $10p$，令 $10p=6$ 得阈值 0.6：雨的预报高于 0.6 带伞，低于 0.6 不带伞。

从界直接读出行动会停在两处：单站记录的 Bel 与 Pl 是 0.42 和 0.82，阈值落在两者之间，两个行动各占区间的一端；空集质量留在表上时，归一化所除的总量改变雨的概率，从而改变行动。本章的结论是：决策需一层显式接口，把区间压成单值或保留为占优筛选，交代空集质量的去处，并与所用准则绑定。

[![At a rain probability of 0.6 the expected loss is 6 for either choice.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### 此前的局限

第 1 单元交出的界是两个数，端点代入即可看出它停在哪里：$p=0.42$ 时不带伞花 4.2，低于 6；$p=0.82$ 时花 8.2，高于 6。两个行动各占区间的一端，从区间本身读不出排序，界只能淘汰，不能定出唯一行动。

空集使问题更重。两路证据合取后空集占 0.18，雨的份额 0.56 是对含空集的总量算的，落在阈值下方；除以非空总量 0.82 得 0.6829，落在上方。同一份表因口径不同得出相反的行动。第 4 单元只给出归一化与保留空集两种去向；决策层的均分要不要再除以非空总量，此前没有规定。

第三处缺口在原子划分。雨拆成小雨与大雨之后，雨的总份额从 0.62 变成 0.6867，同一个行动的理由随划分而变，说明均分的对象事先并未确定。前两处由 6.1 的接口处理，第三处涉及原子如何划分，留到 6.3。

### 本单元的洞察

接口由一次概率变换提供。BetP 把每个非空焦元的质量均分给它所含的原子，再除以非空总量，于是同一份表得到一个可比较的单值：沿用第 4 单元的雷达与地面站数据，空集、雨、晴、全集依次为 0.18、0.42、0.12、0.28，雨得到 0.6829，落在阈值上方（6.1）。

均分是约定，不是从数据推出的结论。同一份单站记录，BetP 给 0.62；若把 Bel 的 0.42 直接当概率，行动落在另一侧，两数分居阈值两侧。变换的选择因此必须与准则一同说明：6.2 让三种准则使用同一份证据，BetP 下的期望损失与最坏情形的最小损失都选择带伞，只做占优淘汰的准则留下两个候选，不作唯一判断。单值给出答案，区间保留不可比，两者都是合法的输出。

### 边界与代价

BetP 的公式以三项假设为前提：决策框架固定、总质量为 1、空集质量小于 1，非空质量为零时无法定义（6.1）。空集质量的去处仍是一个决定，`normalize_conflict=True` 只表明采用非空总量，原始表照旧可查冲突。

均分的对象是原子，原子如何划分须在变换之前确定。先平分再细化与先细化再平分给出不同数值，0.62 与 0.6867 的差别即由此而来（6.3）。准则同样不被数据决定：带伞成本改为 7 时，BetP 一行翻转，最坏情形一行不变，两种准则对同一行动的估计相差 2 个损失单位（6.2）。

结论可能不是一个行动。拒判返回空集合，并列则保留多个候选（6.3）。

## 6.1　Smets 与 Kennes 的两个层次 {#smets-kennes}

前面的两处困难——端点读不出排序、空集去留能翻转结论——要靠一层专门的翻译来回答。可转移信念模型（Transferable Belief Model，TBM）把判断分为两个层次。在**信念层**保留支持及其转移，可以让空集承载质量。在**决策层**需要对具体选项计价，才把每个非空焦元的质量均分给其中的原子。这给出赌徒概率 BetP。固定决策框架，假设总质量为 1，空集质量小于 1。对原子 $x$ 有

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

沿用第 4 单元的雷达和地面站数据。合取后的空集、雨、晴、全集质量依次为 0.18、0.42、0.12、0.28。雨得到 $0.42+0.28/2=0.56$。非空部分共 0.82，因此决策概率约为 0.6829。

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> raw = Evidence({Element(set()): 0.18, rain: 0.42, dry: 0.12, sky: 0.28})
>>> round(bel(rain, raw) + pl(dry, raw), 2)
0.82
>>> p = betp(raw, normalize_conflict=True)[Element("雨")]
>>> round(p, 4), round(10 * p, 2), 6 < 10 * p
(0.6829, 6.83, True)

```

使用 DSTZ 的非空求和约定时，互补事件满足 $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$。`normalize_conflict=True` 在变换时使用非空总量，原始表仍可查询冲突。若非空质量为零，BetP 无法定义。[Smets 与 Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　不同决策准则怎样使用同一份证据 {#_1}

上一节的 0.6829 不只是一个数，里面已经装了一条准则；直接当成雨天的概率，等于把准则藏起来。换回第一单元的单站记录。现在雨天的概率可在 0.42 到 0.82 之间取值。不带伞的期望损失就在 4.2 到 8.2 之间。决策者可以选不同的准则。

| 准则 | 计算 | 行动 |
| --- | --- | --- |
| BetP 下的期望损失最小 | $10\times0.62=6.2$ | 带伞 |
| 最坏期望损失最小 | 8.2 与 6 比较 | 带伞 |
| 只淘汰在所有相容概率下都更差的行动 | 区间跨过 6 | 保留两种行动 |

若带伞的成本改为 7，第一行选择不带伞，第二行仍带伞。前者把全集的 0.40 平分，按 $p=0.62$ 计算损失。后者考虑不带伞时最不利的情况，按 $p=0.82$ 计算损失。两种准则对同一行动的估计相差 2 个损失单位。[Denœux 的决策综述](https://arxiv.org/abs/1808.05322) · [Yager，选集第 24 章](https://doi.org/10.1007/978-3-540-44792-4_24)

```pycon
>>> from dstz.evpiece import decide, plausibility_transformation
>>> station = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(betp(station)[Element("雨")], 3)
0.62
>>> round(plausibility_transformation(station)[Element("雨")], 3)
0.586
>>> decide(station) == {rain}
True
>>> uniform = Evidence({sky: 1.0})
>>> decide(uniform) == {rain, dry}
True

```

归一化单点 Pl 先给每个相容原子整个焦元的支持，再除以所有单点支持的和。对于雨，得到 $0.82/(0.82+0.58)\approx0.586$。在带伞成本为 6 时，按此概率计算的不带伞期望损失约为 5.86，应选择不带伞。BetP 给出的 6.2 则使带伞更合算。`decide` 选的是类别，携带雨伞的成本要由调用方另行计算。BetP 输出用标量键 `Element("雨")`，`decide` 返回的候选则用集合键。[Cobb 与 Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　变式　把雨拆成两种 {#_2}

均分发生在原子之间，原子怎么划，份额就怎么分，于是多出一个此前没交代的选择。把雨细化成小雨和大雨，两种情况下不带伞的损失均为 10。先在二元框架平分再看雨的总概率，和先细化再平分相同吗？

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**解答。** 原来全集质量的一半给雨，现在三分之二给两种雨，合计 $0.42+0.40\times2/3$。确定决策原子后再谈等分，才能复现同一个数值。

对照[BetP 用法](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation)、[分摊源码](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)与[候选决策源码](../../api/evpiece/decision.md#dstz.evpiece.decision.decide)。注意 `bel_reject` 返回空集合表示拒判，并列则保留多个候选。

结论必须连同准则和口径一起给出，否则同一份证据能读出相反的行动。下一单元接手更前面的一步：没有完整质量表、只有似然侧写时，判断还能不能重建。

## 6.4　相关资源 {#resources}

[BFTA 2025 第 8 讲 · 不确定性下的决策](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。把讲义里的决策准则用到带伞问题，逐步提高带伞成本，观察行动何时改变。

## 6.5　参考文献（References） {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[下一单元　可能性、似然与计数](possibility.md) · [学习路线](index.md)
