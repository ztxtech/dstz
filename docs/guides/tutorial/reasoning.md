# 8　多属性评价与置信规则库（BRB）

给一家快递公司评级。时效和服务各有一份调查，各报“好”与“一般”的份额。前七章能把两份报告合成一张表：把各真子集的质量乘以可靠概率，扣下的部分转给全集，再按 Dempster 规则逐对求交，结果仍是质量函数，全集那一份装着说不清的部分。

这一步在这里走不通。时效更重要，权重 0.6；这次时效数据来自抽查，可靠性 0.8（与表里好评份额的 0.8 同值不同义）。权重是业务方对属性的偏好，作用在属性之间；可靠性刻画这份数据有多可信，只作用在单个来源的焦元上。把 0.6 与 0.8 乘成一个系数，0.48 既能由 $0.6\times0.8$ 得到，也能由 $0.8\times0.6$ 得到；这一列的数一旦变化，就分不清是抽样变差还是业务方调低了优先级。Dempster 规则不认识权重，折扣也不区分属性。

新流程要把两件事分开结算。可靠度先单独处理，把一份报告削弱成它实际承诺的部分。权重只在跨属性汇总时起作用，写法要能复算，不能藏在某个乘数里。汇总结果仍是质量函数，读者才能继续用 Bel 与 Pl 读还剩多少支持没定。

本章先按可靠度折扣，把真子集的质量乘以 $r$，减少的部分转给全集；再按权重在属性之间汇总，得到置信规则库式的评价。代价是这两个参数都不由数据给出。权重如何进入汇总是约定而非定理，折扣后直接合并与 ER 加权汇总的输出空间不同，选哪种要另给理由。折扣系数与权重也不能从数据反推，本章只说明它们各自的位置。

| 来源 | 好 | 一般 | 权重 $w$ | 可靠性 $r$ |
| --- | ---: | ---: | ---: | ---: |
| 时效 | 0.8 | 0.2 | 0.6 | 0.8 |
| 服务 | 0.3 | 0.7 | 0.4 | 0.5 |

## 8.1　先算可靠性折扣 {#_1}

先结算可靠度这一列，因为折扣逐焦元进行，与属性权重作用的对象不同。可靠性折扣把各真子集的质量乘以 $r$，将减少的质量转给全集，表示这部分支持无法区分等级。按“好、一般、全集”的顺序，时效报告折扣后为 $(0.64,0.16,0.20)$，服务报告为 $(0.15,0.35,0.50)$。假设两份报告可作为对同一评级的独立证据，按 Dempster 规则组合。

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

两份报告支持相反等级时产生冲突，质量为 $K=0.64\times0.35+0.16\times0.15=0.248$。只有两边都保留全集，交集才是全集。因此归一化后全集质量为 $0.20\times0.50/(1-K)\approx0.1330$。这一步只使用了可靠性，下一节再引入属性权重。

## 8.2　手算 Yang 与 Xu 的 ER 规则 {#yang-xu-er}

上一节算出的 0.133 与两个权重无关，表格里的 0.6 和 0.4 要到属性之间才起作用；ER 规则写的就是这种作用，并把可靠度的残余写成 $(1-r_i)$ 的系数。取 2013 年论文中两份独立证据、评价只给单级且各行完整的特例。ER 是 evidential reasoning 的缩写。第 $i$ 份报告给等级 $j$ 的支持记作 $p_{ji}$，加权支持记作 $v_{ji}=w_i p_{ji}$。在这个特例中，共同指向同一等级的乘积，以及只保留一方时的两项贡献，构成未归一化得分。

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

以“好”为例，时效和服务给出的加权支持分别是 0.48 和 0.12。代入得 $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$。“一般”的加权支持为 0.12 和 0.28，得分为 $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$。按原文推论 3 的式 (40) 得到这两项得分后，再按式 (29) 除以总分 0.4712。各等级共用的比例因子在相除时抵消。[Yang 与 Xu 2013，两源 ER 规则](https://doi.org/10.1016/j.artint.2013.09.003)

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

**变式。** 让两份报告都完全可靠，权重保持正数。式中的前两项都变为零，分子分母里的公共权重乘积约掉。“好”的结果为 $0.24/(0.24+0.14)\approx0.6316$。这时恰好等于两份原始单点质量的归一化合取。若共同支持为零，分母也为零。

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　置信规则库怎样给出评价 {#brb}

8.2 的式子要求每个属性只给一个等级、后件各行完整，报告只写出一半时就要回到一般公式去枚举焦元交集。置信规则库（Belief Rule Base，BRB，也译作信念规则库）把这类汇总写成规则表，后件单独存放，允许一条规则同时支持多个结论。例如，专家认为配送快时，评价为“好”的置信度是 0.8，评价为“一般”的置信度是 0.2。把这样的规则放在一起，输入一份具体的时效记录，就可以用 RIMER 推断最终评价。先看这两条规则。

| 规则前件 | 规则权重 | 后件为好 | 后件为一般 |
| --- | ---: | ---: | ---: |
| 快 | 1 | 0.8 | 0.2 |
| 慢 | 0.5 | 0.1 | 0.9 |

把时效换算为 0 到 100 的分数，越高越快。取 0 和 100 为慢、快的参考值。60 分落在两者之间，线性插值得到慢 0.4、快 0.6。注意参考值按升序提供，规则表却把快放在第一行。

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　两条规则如何分到激活权重 {#activation}

固定一个前件“时效”，两条规则分别对应快和慢。输入的匹配度为 0.6、0.4，规则权重分别为 1、0.5。单属性且相对属性权重为 1 时，把各自的乘积除以乘积之和，就得到激活权重。

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

两条规则的强度分别为 $1\times0.6=0.6$ 和 $0.5\times0.4=0.2$。第一条的激活权重为 $0.6/0.8=0.75$，因此它给“好”分配的质量为 $0.75\times0.8=0.6$。若两条规则的匹配度同时为零，就需要补充能覆盖这个输入的规则，直接相除会遇到零分母。

若每条规则都要求多个条件同时成立，把第 $k$ 条规则的每个前件匹配度 $\alpha_{ki}$ 按属性权重 $\delta_i$ 取幂，再乘上规则权重 $\theta_k$。先算相对强度 $s_k$，再按所有规则的强度总和归一化。[Yang 等 2006，RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang 等 2007，式 (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

属性权重须非负，且至少一项为正。零权重属性不参与乘积，因此即使该属性的匹配度为零，规则仍可能激活。正权重属性只要有一项匹配度为零，整条规则的强度就为零。归一化还要求至少一条规则的强度为正。

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

为什么“好”得到了 0.6994？两条规则各自分给“好”“一般”和权重残余的质量分别为 $(0.6,0.15,0.25)$、$(0.025,0.225,0.75)$。两条规则都支持“好”，或一条支持“好”、另一条只保留权重残余时，交集都是“好”。将这三项相加得到 0.47125。同理，“一般”得到 0.2025。两条规则的后件都完整，未决量为零。归一化时排除冲突和双方都因权重保留的部分，分母为 $0.47125+0.2025=0.67375$。

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　后件只写了一半，剩下的支持去了哪里 {#incomplete}

把时效改成 50 分，两条规则改为等权。第一条只给“好”0.5，剩下的一半未决。第二条完全支持“一般”。这时需要区分两种留在全集上的量。

| 规则 | 好 | 一般 | 后件未决 | 因权重保留 |
| --- | ---: | ---: | ---: | ---: |
| 快 | 0.25 | 0 | 0.25 | 0.5 |
| 慢 | 0 | 0.5 | 0 | 0.5 |

交集为空的质量是 $0.25\times0.5=0.125$，两条规则都因权重保留的质量是 $0.5^2=0.25$。去掉这两项后，分母是 0.625。第一条规则的未决质量与第二条规则的权重残余相乘，仍有 $0.25\times0.5=0.125$ 无法确定等级。因此返回向量的最后一项为 $0.125/0.625=0.2$。

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**练习。** 再加入一个前件“服务响应及时”，两条规则都要求它成立。设它的匹配度为 1，属性权重是时效的两倍。时效的快、慢匹配度改成 0.2、0.8，两条规则等权。服务匹配度为 1，对两条规则的强度贡献相同。时效对应的指数为 0.5，激活比例从 1 比 4 变成 $\sqrt{0.2}/\sqrt{0.8}=1/2$。计算最终评价时，恢复使用 8.3.1 的完整后件 `beliefs`。

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　从订单评分反推后件 {#training}

现有三笔订单的实际评分。两笔快单得了 0.6、0.8，一笔慢单得了 0.2。把“一般”和“好”的效用依次取为 0 和 1，后件写成 $[1-p,p]$，预测评分就是 $p$。每笔订单只激活一条规则时，两条规则可以分开拟合。

快单的平方误差和为 $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$，在 $p=0.7$ 时最小。慢单只有一次观测，最优值为 0.2。用前向推理验算这两个后件，注意这里的等级顺序为“一般、好”。

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

这是 [Yang 等 2007，§III-B](https://doi.org/10.1109/TSMCA.2007.897606) 数值训练模型的一个特例。两条规则同时激活时，同一笔订单的误差会受两个后件影响。原文还允许在约束下调整规则权重和属性权重。

### 8.3.4　评分相同，逐等级的误差也相同吗 {#distribution-training}

把等级改成差、中、好，效用依次取 0、0.5、1。第一位顾客只给中评，另一组顾客有一半给差评、一半给好评。如果规则对两者都预测中评，平均分和逐等级误差会给出怎样的反馈？

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

只记录评分时，两次预测的误差都是零。记录等级分布时，中评这一项的平方误差从 0 变为 1。[Yang 等 2007，§III-C、D](https://doi.org/10.1109/TSMCA.2007.897606) 分别讨论分布输出和混合输出的训练。如果第一笔只有评分、第二笔有分布，就可以分别计算第一笔的评分误差和第二笔的三个等级误差。这个练习算出了优化目标的组成项，如何权衡不同目标见原文式 (13)–(22)。

### 8.3.5　两层规则如何传递判断 {#hierarchical}

第一层根据时效给出“一般、好”的分布，第二层据此预测顾客是否会再次下单。令第二层的两条规则分别对应“一般”和“好”，它们给出的复购置信度分别为 0.1 和 0.9。比较两种输入方式，先保留第一层的完整判断，再只保留得分最高的等级。

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

第一层给出 $(0.3,0.7)$，两条等权的上层规则以此作为激活权重。复购的未归一化质量为 $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$，不复购为 0.1489，归一化后复购置信度约为 0.759。第二次计算只保留“好”，因此“一般”对应的规则失去了原有的 0.3 激活权重。如果训练数据只有复购结果，可以根据顶层预测误差一起调整两层参数。[Yang 等 2007，§IV 式 (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) 讨论这种联合训练。上例固定参数，演示逐层传递。

### 8.3.6　新订单到来时，需要增加规则吗 {#online}

如果一条新记录与已有前件完全相同，增加一条重复规则会怎样？沿用上面学到的后件，给快单加一个副本，比较一笔处在快慢中间的订单。

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

复制后，三条规则各占三分之一，快单的总激活权重从一半升至三分之二。“好”的置信度随之从 0.4370 升至 0.5413，尽管副本没有提供新的评价信息。[Zhou 等 2010](https://doi.org/10.1016/j.eswa.2009.07.067) 在 §4 中用统计效用判断规则的增删，并逐笔更新参数。以式 (9) 为例，假设两条规则在历史订单上的未归一化匹配强度之和分别为 8 和 2，后件的平均评分为 0.7 和 0.2。把每条规则的评分乘以其累计强度占比，就得到各自的贡献。

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

如果今后慢单占比上升，第二条规则的贡献也会增加。试把强度改成 `[2, 8]`，再看两条规则的贡献排序。完整的在线更新还要检查新增规则的条件和剪枝阈值。

### 8.3.7　什么时候需要扩展置信规则库 {#extended}

上面的传统 BRB 每个前件指定一个参考等级。若历史订单的记录为“快 0.7、慢 0.3”，只保留匹配度最高的“快”会损失“慢”所占的 0.3。扩展置信规则库（EBRB）允许在规则前件保存分布。下面两条历史记录选出的最大项相同，保留整行才能看出它们的差异。[Liu 等 2013，扩展规则的表示与生成](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

这一步只比较前件表示。当前 [BRB 接口](../functions/evpiece/brb.md)处理完整输入、共享属性权重的合取规则和单等级置信度，可保留后件未决量。沿 [brb_inference 源码](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) 看 `unknown` 和 `unused` 分别如何递推。若要从样本学习权重或生成带分布的规则，继续读[参数训练与扩展规则论文](papers.md#rule-papers)。

这两个参数都不是数据能给的，训练只反推后件，权重与折扣系数要靠业务方和调查设计者指定。还有一处没有处理：属性在这里是并列的，真实评价里上一个属性的输出常常是下一个属性的输入，变量一多，联合质量表要枚举的焦元组合随变量数指数增长。第 9 单元处理这种拼接。

## 8.4　相关资源 {#resources}

本章的算例都只有两三个属性、几条规则，规模一大就要换实现和外部对照复核。[BFTA 2025 第 3 讲](https://www.bfasociety.org/BFTA2025/index.html#programme)介绍信念函数的组合。用本章两条完整评价做对照，先把权重和可靠性都设为 1，再单独降低一个权重。

## 8.5　参考文献（References） {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[下一单元　多变量传播与状态预测](networks.md) · [学习路线](index.md)
