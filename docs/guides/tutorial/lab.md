# 综合实验　一次被转发的预报

明天有一次户外配送。改用有顶棚的车辆需多花 7.5 个成本单位。敞篷车遇雨会损失 10，无雨损失 0。决策者用 BetP 计算期望成本。雷达和地面站各提供一条观测，平台又转发了雷达的原始记录。若将三条消息都当作独立观测，会怎样影响车辆选择？

[![Radar report R7 arrives twice, directly and through the platform. Station report S3 arrives once.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

本实验分三项检验重复观测对决策的影响。

1. 用两条独立记录求出冲突、雨天的上下界和预期成本。
2. 若把推送算成第三个独立来源，车辆选择会改变吗？
3. 只看最终的质量向量，能查出哪条消息是副本吗？

## 第一步　先固定来源和框架

这里把两条原始观测的生成过程看作独立，框架是雨和晴。每条消息依次记录渠道、原始观测编号和质量表。按原始观测编号去重时，先检查同一编号下的质量表是否一致。

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## 第二步　换一条计算路径检查结果

稀疏路径按焦元求交。向量路径按二进制下标排列，通过公共函数的乘法实现合取。这里的三个组合函数每次接收两份输入。`reduce` 先合并前两份，再依次合入余下的观测。逐项对照时，包括空集在内的四个分量都要比较。

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

两个向量的长度相同，还需要核对每一位代表的天气。保持雷达的顺序为雨、晴，仅将地面站的顺序改为晴、雨，重新计算合取。

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

交换顺序后，地面站为晴分配的 0.3 被解释为支持雨。原先互斥的两项现在指向同一个结果，冲突从 0.18 降为 0。此时雨的质量为 $1-0.4\times0.7=0.72$。这说明向量运算要求各来源采用相同的原子顺序。

## 第三步　追查改变决策的那一条消息

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

将同一条雷达记录作为两份独立证据合并时，雨的质量从 0.6 增至 $1-0.4^2=0.84$。再合并地面站的观测，冲突从 0.18 变成 0.252。雨的未归一化质量为 $0.84\times0.7=0.588$，全集为 $0.16\times0.7=0.112$。BetP 为 $(0.588+0.112/2)/0.748$。同一条记录多计一次，就让期望成本跨过了 7.5。

## 第四步　把证据和来源记录一起读

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

图的边在这里记录“哪条原始记录产生了哪条消息”。两台真正独立的仪器也可能碰巧报告一模一样的数字，最终向量无法区分这两种情形。去重依据来自观测标识。若连来源关系本身也不确定，可以像[图集实验](graphset.md)一样给候选来源图分配质量，还需另外说明在每张图下怎样处理依赖。

## 变式　另一台雷达恰好给出相同的数值

现在平台传来的是另一台雷达 R8 的独立观测。它给出的质量恰好与 R7 相同。沿用前四步的变量，预测这次的四个分量和车辆选择。

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

这次的成本恰好等于第三步误计副本时算出的 8.61。区别要回到采集记录里找。R8 有自己的测量过程，平台转发 R7 时只多了一个传输渠道。现实中即使编号不同，也要核对两台设备是否共用上游数据。

## 进阶　来源图也有不确定性时，何时换车 {#uncertain-source}

平台丢失了观测编号。日志只允许两种解释，一种是转发 R7，另一种是独立的 R8。要做出决策，需要估计平台消息来自 R8 的概率，并求出使车辆选择发生变化的临界概率。

估计来源概率需要额外的采集记录或模型。以下先求临界概率。用上面的 `provenance` 表示转发情形，另建一张图表示 R8。约定这两张图是互斥且穷尽的完整情形，各自的质量就是看完记录后分给该情形的概率。每张图下都沿用前面算好的条件预期成本。

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

以 $p$ 记 R8 情形的概率。敞篷车的预期成本是 $(1-p)C_2+pC_3$，其中 $C_2$ 和 $C_3$ 分别由两次、三次独立观测得到。令它等于 7.5，用未舍入的成本求出临界点。

[![The expected costs cross at a probability of 0.3767 that the platform has an independent observation.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

当 $p$ 恰好等于未舍入的临界值时，两种车的预期成本相同。上面的代码在相等时沿用敞篷车。

**区间决策。** 如果日志只能把 $p$ 限定在 $[0.3,0.4]$，这个范围跨过了临界点。两辆车各自在一部分相容概率下更便宜。若采用[最坏期望损失最小](decisions.md)的准则，敞篷车的最坏成本约为 7.54，带顶棚始终是 7.5，于是选带顶棚。若接下来能确认 $p$ 至多为 0.3，整个区间内敞篷车都更便宜。

这里对两张图下的成本做加权平均。若直接求两张[图的交集](graphset.md#partial-graphs)，两条指向平台的边都会消失，只剩共同记录，无法从中读出该用哪一个成本。

**读源码时核对三件事。** [合取如何累加](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)、[向量如何相乘并反演](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)、[BetP 怎样处理空集](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)。要复查其他研究的实现，可以从[原始论文与复现实验](../../development/validation.md)继续。

## 相关资源 {#resources}

[BFTA 2025 第 2 讲 · 度量不一致性](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。把平台转发的报告算一次、再算两次。比较空集质量与最终行动的变化。

## 参考文献（References） {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[按争论读研究脉络](traditions.md) · [经典选集逐章导读](classics.md) · [学习路线](index.md)
