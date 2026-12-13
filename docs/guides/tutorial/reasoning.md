# 8　多属性评价与规则库

给一家快递公司评级。时效和服务各有一份调查，最终要在“好”和“一般”之间给出评价。时效在业务里更重要，但这次时效数据来自抽查。**重要性**由评价目标决定，**可靠性**则取决于调查本身。把这两个数分开，才有办法区分“我重视时效”和“我相信这份时效报告”。

| 来源 | 好 | 一般 | 权重 $w$ | 可靠性 $r$ |
| --- | ---: | ---: | ---: | ---: |
| 时效 | 0.8 | 0.2 | 0.6 | 0.8 |
| 服务 | 0.3 | 0.7 | 0.4 | 0.5 |

## 先算可靠性折扣

如果只修正时效报告的可信程度，乘以 0.8 后，两个单点各剩 0.64、0.16，另有 0.20 留给全集。若服务可信度只有 0.5，就留一半给全集。对两份已折扣证据再用 Dempster 组合，仍可能给全集留下质量。

[![Reliability discounting leaves 0.20 uncommitted for speed and 0.50 for service.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

这里用到的数是两项可靠性。业务方还想给不同属性指定权重，就需要明确权重参与运算的位置。

## 手算 Yang 与 Xu 的 ER 规则

取 2013 年论文中两份独立证据、评价只给单级且各行完整的特例。ER 是 evidential reasoning 的缩写。第 $i$ 份报告给等级 $j$ 的支持记作 $p_{ji}$，加权支持记作 $v_{ji}=w_i p_{ji}$。在这个特例中，共同指向同一等级的乘积，以及只保留一方时的两项贡献，构成未归一化得分。

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

以“好”为例，时效和服务给出的加权支持分别是 0.48 和 0.12。代入得 $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$。对照原文推论 3 的式 (40) 计算两项得分，再按式 (29) 归一化。各等级共用的比例因子在相除时抵消。[Yang 与 Xu 2013，两源 ER 规则](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

这个 ER 特例只给评价等级分配最终支持。上一步的折扣组合还输出了全集，两者的输出空间有差别。若报告本身有“好或一般”这一项，要在一般公式里枚举焦元交集，并区分未给出评价的部分和可靠性残余。把前两列强制缩放到和为 1 会抹掉这条信息。

## 从评价表到规则库

一条信念规则可以写成“若时效快且服务响应及时，则评价为好 0.8、一般 0.2”。条件不完全匹配时，首先把测量值换成对各个前件的匹配程度，再结合属性权重和规则权重计算激活程度，最后合并被激活的后件分布。RIMER 在 2006 年给出了这类系统的推理方法。阅读时把“规则是否适用”和“规则成立时结论多确定”写成两列，前者影响激活，后者落在后件分布上。[Yang 等的 RIMER 论文](https://doi.org/10.1109/TSMCA.2005.851270)

### 两条规则如何分到激活权重 {#activation}

固定一个前件“时效”，两条规则分别对应快和慢。输入的匹配度为 0.6、0.4，规则权重分别为 1、0.5。单属性且相对属性权重为 1 时，把各自的乘积除以乘积之和，就得到激活权重。

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

第一条规则被激活的相对权重是 0.75。规则后件里“好”的支持仍为 0.8。若两条规则的匹配度同时为零，就需要补充能覆盖这个输入的规则，直接相除会遇到零分母。

**变式。** 让两份报告都完全可靠，权重保持正数。式中的前两项都变为零，分子分母里的公共权重乘积约掉。“好”的结果为 $0.24/(0.24+0.14)\approx0.6316$。这时恰好等于两份原始单点质量的归一化合取。若共同支持为零，分母也为零。

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

从[可靠性折扣调用](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting)到[折扣源码](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)，找出 `1 - alpha` 被放到了哪里。DSTZ 在这页承担折扣和合取计算。完整 ER 和 RIMER 的复现还需处理多来源递推、复合等级与规则激活。

[下一单元　多变量传播与状态预测](networks.md) · [学习路线](index.md)
