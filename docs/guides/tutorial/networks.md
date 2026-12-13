# 9　多变量传播与状态预测

天气、路面、通行速度三个变量之间有两条关系。假设雨天路湿，晴天路干。湿路只能慢行，干路上可以快也可以慢。已知气象站给雨 0.8，另外 0.2 留在全集。只问通行速度，需要列出所有天气、路面、速度的三元组吗？

## 9.1　先在共享变量上相接 {#_1}

把每条关系写成一个由允许行组成的集合。第一条允许（雨，湿）、（晴，干），第二条允许（湿，慢）、（干，慢）、（干，快）。一整张关系表得到质量 1，表示知道这条约束。若给每行单独分质量，就额外规定了行之间的相对支持。

[![A wet road allows only slow traffic. A dry road allows both slow and fast traffic.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

手算时先接天气和路面，再消去天气。0.8 的质量只剩湿，0.2 同时容许干和湿。接上速度关系，消去路面，就得到上述两个焦元。提前消去天气之所以成立，是因为后面的速度关系只需要知道路面。若还有一条约束同时引用天气和车速，就得等所有涉及天气的项一起处理。

Shenoy 与 Shafer 把这类局部计算归结到组合、边缘化及其相容条件。消元次序会改变中间表的大小。最坏情况下仍可能出现很大的联合表。[传播公理，选集第 20 章](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　从结果反查证据 {#_2}

在同一时刻又观测到速度快。关系表中只有干路允许快，所以只能是晴天。这条消息同时排除了原来支持下雨的 0.8。先看冲突，再看条件结果。

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

这个结论取决于“湿路只能慢行”这条硬约束。真实车辆在湿路也可能快行时，应允许这一行出现。若两条关系来自同一批训练记录，还要单独考虑来源依赖。

## 9.3　下一时刻的候选集 {#_3}

设今天下雨，明天可能雨也可能晴，各占一半。今天晴则明天必晴。若今天的候选集是 {雨, 晴}，DSTZ 会对各原子给出的后继作析取。雨转雨时，连同晴转晴，后继集合为 {雨, 晴}。雨转晴时，两条路都落到晴。

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

**变式。** 如果先对今天的预报做 BetP，再按普通概率转移，会得到什么？今天雨的概率 0.9，明天雨的概率 0.45。此例中先预测再做 BetP 也得到 0.45。换成三个可能的当前状态，均在同一个焦元中，其中两个必到 x、一个必到 y。先平分就给 x 三分之二，先取后继并集再平分只给 x 一半。

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

从[多变量示例](../network.md)进入 [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)，找 `_join` 保留哪些行、`_project` 如何合并同一结果。再读 [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) 对 `disjunctive_rule` 的调用。这里的图表示变量之间如何相接。[图集单元](graphset.md)会把整张图放进一个焦元，两者处理的对象各是什么？

## 9.4　相关资源 {#resources}

[BFTA 2025 第 4 讲 · 图模型与局部计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。给三变量链换一个消元顺序，记录两次计算中最大的中间表。

## 9.5　参考文献（References） {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[下一单元　近邻、原型与聚类](learning.md) · [学习路线](index.md)
