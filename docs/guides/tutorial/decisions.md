# 6　从信念到行动

如何根据降雨预报决定是否带伞？设带伞的固定成本为 6。不带伞时，遇雨损失 10，无雨损失 0。若降雨概率为 $p$，不带伞的期望损失为 $10p$。令 $10p=6$，得到决策阈值 0.6。降雨概率高于该值时带伞更合算，低于该值时不带伞更合算。

[![At a rain probability of 0.6 the expected loss is 6 for either choice.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

## 6.1　Smets 与 Kennes 的两个层次 {#smets-kennes}

可转移信念模型（Transferable Belief Model，TBM）把判断分为两个层次。在**信念层**保留支持及其转移，可以让空集承载质量。在**决策层**需要对具体选项计价，才把每个非空焦元的质量均分给其中的原子。这给出赌徒概率 BetP。固定决策框架，假设总质量为 1，空集质量小于 1。对原子 $x$ 有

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

换回第一单元的单站记录。现在雨天的概率可在 0.42 到 0.82 之间取值。不带伞的期望损失就在 4.2 到 8.2 之间。决策者可以选不同的准则。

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

把雨细化成小雨和大雨，两种情况下不带伞的损失均为 10。先在二元框架平分再看雨的总概率，和先细化再平分相同吗？

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**解答。** 原来全集质量的一半给雨，现在三分之二给两种雨，合计 $0.42+0.40\times2/3$。确定决策原子后再谈等分，才能复现同一个数值。

对照[BetP 用法](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation)、[分摊源码](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)与[候选决策源码](../../api/evpiece/decision.md#dstz.evpiece.decision.decide)。注意 `bel_reject` 返回空集合表示拒判，并列则保留多个候选。

## 6.4　相关资源 {#resources}

[BFTA 2025 第 8 讲 · 不确定性下的决策](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。把讲义里的决策准则用到带伞问题，逐步提高带伞成本，观察行动何时改变。

## 6.5　参考文献（References） {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[下一单元　可能性、似然与计数](possibility.md) · [学习路线](index.md)
