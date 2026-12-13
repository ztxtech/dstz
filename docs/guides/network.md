# 多变量推理与状态预测

## 从降雨证据推断路面状况

气象站给“下雨”分配了 0.8 的质量，剩余 0.2 只说明可能下雨，也可能无雨。
在这个简化场景里，雨天路面湿，无雨时路面干。把这两种允许的情况放在同一个焦元中，
表示只知道这条关系，尚未选定其中一种情况。

[![Rain implies a wet road. No rain implies a dry road.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

单变量用原子集合，多变量用元组集合。每行的列顺序与该因子的变量名一致，
输出按查询顺序排列。同名变量必须使用相同的取值约定。每份证据的质量总和为一。

## 检查冲突

如果路面传感器断定路面干燥，它与气象站明确支持下雨的那部分证据冲突。
先用 `normalize=False` 查看空集质量，再决定是否采用归一化结果。

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

归一化后的 1.0 只反映剩余的 0.2。所有分量的冲突都会计入空集，包括与查询变量
不相连的分量。完全冲突时只能查看未归一化结果，默认调用会抛出 `ValueError`。

只将适合做合取的有限集合证据放在一起。重复使用同一来源会重复计入证据。密集网络里的中间关系可能很大，因子顺序会影响计算量。极小的质量乘积可能超出浮点表示范围。只需要归一化结果时，直接调用默认模式，它在对数域中计算。

## 预测下一时刻

假设今天下雨时，明天仍下雨的质量为 0.75，转晴的质量为 0.25。今天晴时，明天一定晴。今天的预报有 0.2 留给了两种天气，怎样算出这部分明天的去向？

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

明确支持今天下雨的 0.8 分给明天的雨和晴，各得 0.6 和 0.2。今天分不清的 0.2 要把两种状态的后继取并集。其中 0.05 的两条转移都指向晴，剩下 0.15 仍分不清。这样就得到 0.6、0.25 和 0.15。

`markov_predict` 适用于给定每个状态的后继证据、各转移独立的情形。若已知的是多个变量间允许的联合取值，用 [infer_marginal](../api/evpiece/network.md) 直接描述这些约束。
