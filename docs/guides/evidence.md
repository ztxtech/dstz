---
title: 用 Python 计算信任函数 Bel、似然函数 Pl 与赌徒概率 BetP
description: 气象站给下雨的支持度是 0.42，为什么上界能到 0.82？用 DSTZ 计算并画出信任区间，再比较两份预报冲突时的融合结果。
image: assets/rain-bounds.png
---

# 从一份预报读懂证据

假设明天只有两种可能，下雨或不下雨。气象站把 0.42 的支持给了下雨，0.18 给了不下雨，还有 0.40 只能确定属于这两种情况之一。最后这部分应该怎么用？

## 先保留还分不清的部分

把所有可能情况组成的集合叫作**辨识框架**，记为 Ω。每个得到正质量的集合叫作**焦元**。写 `m(Ω) = 0.40`，就把还分不清的部分单独保留了。把它平均分给两种天气是后面做决定时可以选择的一步。

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` 只累计完全支持下雨的质量，得到 0.42。`Pl` 还会把没有排除下雨的 0.40 算进去，得到 0.82。赌徒概率 `BetP` 平分那 0.40，给下雨增加 0.20。这里 `BetP` 恰在区间中点，换成三个以上的原子就未必如此。

[![Rain has belief 0.42, plausibility 0.82 and pignistic probability 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

安装绘图扩展 `python -m pip install -e '.[plot]'`，然后执行下面一行。

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![上图展示三份焦元质量，下图的线段从 Bel 到 Pl，菱形是 BetP。](evidence.png)

用 `figure.savefig("forecast.svg")` 导出矢量图，也可以把后缀换成 `.pdf` 或 `.png`。传入含冲突的合取结果时，图会显示空集质量并省去 BetP。`Evidence` 的值用浮点数表示，确定证据请写 `1.0`。

## 两份预报冲突时，质量去哪了 {#forecast-conflict}

另取两个来源。雷达支持下雨的质量为 0.6，地面站支持不下雨的质量为 0.3，双方剩下的质量都给全集。逐对求交只有四项。

[![The area of each cell equals the product of the two source masses.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| 雷达 | 地面站 | 交集 | 质量乘积 |
| --- | --- | --- | ---: |
| 下雨 | 不下雨 | 空集 | 0.18 |
| 下雨 | Ω | 下雨 | 0.42 |
| Ω | 不下雨 | 不下雨 | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- Dempster 规则把非空质量除以 0.82。完全冲突时没有可归一化的质量，函数抛出 `ValueError`。
- Yager 把冲突的 0.18 交给全集。如果框架还包括雪，需要显式传入 `frame={"rain", "dry", "snow"}`。
- Dubois–Prade 把每一对冲突交给那两个焦元的并集。框架有雪时，这对冲突依然只给 `{rain, dry}`。
- 二源 PCR5 按 0.6 与 0.3 的比例，把 0.18 分为 0.12 与 0.06，分别加回双方。

如果每份报告都有上千个焦元，还要把所有配对列出来吗？[Smets 的矩阵法与快速组合](matrix.md)用同一份预报演示怎样把求交改写成逐元素乘法，并从结果中还原这 0.18 的冲突。

## 如果两份预报其实来自同一台雷达

同一条消息被转发两遍时，直接按独立证据融合会把对下雨的支持从 0.6 放大到 0.84。谨慎合取先将证据分解为简单支持因子，再取每个因子的较小权重。同一份输入重复融合，结果保持不变。

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

这里的权重 0.4 表示这个因子留给全集的质量。一般情况下，规范权重可以超过 1。当前实现要求双方在同一框架下，且全集质量都严格大于零。谨慎合取保留空集冲突。

## 换一个框架

如果预报只知道天气，尚未观测风力，就把每个天气原子与所有风力等级配对。这称为**空延拓**。再投影回天气坐标，就能恢复原分布。

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

在积框架中，`Element({("rain", "calm")})` 表示由一个二元组原子组成的集合。直接写 `Element(("rain", "calm"))` 表示有顺序的排列，意义不同。

## 手头只有似然时

假设同一条观测在雨天和晴天的条件似然分别是 0.6 和 0.3。广义贝叶斯定理给雨天单点的未归一化质量是 `0.6 × (1 − 0.3) = 0.42`，给空集的质量是 `0.4 × 0.7 = 0.28`。保留非空项并归一化后，雨天单点的质量是 `0.42 / 0.72`。

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

精确方法会枚举所有不确定假设的组合。框架较大时，可以直接抽样。默认只抽非空集合，传 `normalize=False` 会把空集也计入频率。固定 `seed` 可复现一次抽样，不能消除抽样误差。

## 区间观测的积分和融合 {#interval-evidence}

假设预报给出一段可能的降水量 $[l,r]$，单位是毫米。左、右端点本身也有不确定性。用 $f(l,r)$ 表示两个端点的联合密度，单位是每平方毫米。在 $0\leq l\leq r\leq 1$ 的三角形上，常数密度 2 的积分恰好为 1。

对于目标范围 $[a,b]$，信任度 `bel` 累计完全落在其中的区间。下式假设目标位于支持域内。

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

似然度 `pl` 累计与目标有交点的区间，共同度 `q` 累计覆盖整个目标的区间。相同的预报模型下，两次独立观测可以看作分别从三角形中取一个端点对。融合时取两个区间的交集。

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

两次观测有 `1/3` 的质量落在空交集上。默认只对非空交集归一化，`conflict` 记录本次归一化前的冲突量。完全冲突时可传 `normalize=False` 查看原始结果。

再加入第三次独立观测。三个区间有公共交集，当且仅当三个左端点都排在三个右端点之前，端点相等的概率为零。把六个端点从小到大排列，前三位来自不同观测的概率为 $(4/5)(2/4)=2/5$。要得到三次观测的总冲突，每一步都保留原始质量。

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

最后一行先对前两次的非空结果归一化。第三次加入时，相容的条件概率为 $(2/5)/(2/3)=3/5$，这一步的冲突为 $2/5$。

这里采用 [Smets 的实轴信任函数](https://doi.org/10.1016/j.ijar.2005.04.001)。`IntervalEvidence` 适用于有限范围内的光滑端点密度。单点或整条对角线上的集中质量需要另外建模。数值积分默认每维从两段开始，比较 7 点 Gauss 和 15 点 Kronrod 公式的估计，差距较大时对半细分。窄峰仍可能落在采样点之间，可增大初始分段数 `panels` 检查结果是否稳定。

处理时间戳时，建议先减去共同的起始时刻，用经过的秒数表示端点。积分器在局部坐标上分段。若加回起点时偏移量被舍入，它会用相邻浮点坐标处的密度做线性插值。若一个峰比相邻浮点数的间距还窄，回调函数就很难描述这个峰。

接下来可以了解[焦元结构和数值后端](structure.md)，或用这份预报[推断路面状况](network.md)。
