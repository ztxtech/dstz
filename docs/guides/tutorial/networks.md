# 9　多变量传播与状态预测

天气影响路面，路面影响速度。只想知道速度时，要不要把三个变量的所有取值列成一张表？各取三个值，联合框架就有 27 个原子、$2^{27}$ 个可分配质量的子集，约 $1.34\times10^{8}$ 个位置。前八章的质量表都架在一个框架上：一个变量、几个互斥取值，合并就是两张表求交；这个前提在真实问题里先不成立。

没人拿得出整张联合表：气象站只报出雨 0.8，路面约束只规定湿路慢行，没有来源能给出 27 个原子上的质量分布。硬拼是把局部约束扩展到全部变量再求交，结果最多要落在 $2^{27}$ 个坐标上；两份这样的表再逐对配对，配对数是焦元数的平方，最坏到 $1.8\times10^{16}$ 量级。而局部知识只说得出自己涉及哪几个变量。

绕开联合表读出速度，至少要满足三条：局部约束分开存放，每块只声明自己涉及的变量；问速度时只沿涉及它的那块算；消去顺序不改读数，且这一条得说清成立条件。

本章把每条关系写成一串允许行：连接只保留共享变量取值一致的行，消去变量就是删列并合并重复行，不同焦元投影成同一集合时质量相加。9.1 三张表才 2 个焦元、2 行、3 行，联合表没造出来，读数仍是 $m(\{慢\})=0.8$、$m(\{快,慢\})=0.2$。代价是：提前消去天气要求后面的关系不再引用它；整张表拿质量 1 是说约束成立，分行给质量则额外规定了行间支持；顺序不改结果，但改中间表的大小。质量从哪来，留待第 10 章。

## 9.1　按共享变量连接关系表 {#_1}

要避免造出三变量联合表，先得换一种表示：把每条关系写成一个由允许行组成的集合，只声明它涉及哪几个变量。第一条允许（雨，湿）、（晴，干），第二条允许（湿，慢）、（干，慢）、（干，快）。一整张关系表得到质量 1，表示知道这条约束。若给每行单独分质量，就额外规定了行之间的相对支持。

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

连接两张表时，只合并共享变量取值相同的行。消去变量时，删除对应列，将同一焦元内的重复行合并。若不同焦元投影成同一集合，则将质量相加。

先把预报与第一张关系表按天气连接，消去天气。质量 0.8 对应湿路，质量 0.2 对应干、湿两种路面。再按路面连接第二张表，消去路面。湿路只允许慢行，故 $m(\{慢\})=0.8$。干、湿两种路面合起来允许快和慢，故 $m(\{快,慢\})=0.2$。提前消去天气之所以成立，是因为后面的速度关系只需要知道路面。若还有一条约束同时引用天气和车速，就得等所有涉及天气的项一起处理。

Shenoy 与 Shafer 把这类局部计算归结到组合、边缘化及其相容条件。消元次序会改变中间表的大小。最坏情况下仍可能出现很大的联合表。[传播公理，选集第 20 章](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　从结果反查证据 {#_2}

9.1 只把关系表推到了速度这一侧。反过来的提问是能否从观测倒推天气。在同一时刻又观测到速度快，关系表中只有干路允许快，所以只能是晴天。这条消息同时排除了原来支持下雨的 0.8。先看冲突，再看条件结果。

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

原先支持雨天的焦元没有相容行，质量 0.8 全部转入空集。剩下的 0.2 只与晴天相容，归一化后晴天的质量为 $0.2/(1-0.8)=1$。这个结论取决于“湿路只能慢行”这条硬约束。真实车辆在湿路也可能快行时，应允许这一行出现。若两条关系来自同一批训练记录，还要单独考虑来源依赖。

## 9.3　下一时刻的候选集 {#_3}

9.1 与 9.2 的两个方向都停在同一个时刻。跨到下一个时刻，要问的从“哪些行相容”变成“今天的这些候选状态各自允许什么明天”，而候选集里未必只有一个状态。设今天下雨，明天可能雨也可能晴，各占一半。今天晴则明天必晴。若今天的候选集是 $\{雨,晴\}$，两种起始状态都可能成立，预测时要保留任一状态允许的后继。`markov_predict` 用析取规则将各状态的后继集合取并集，按转移质量的乘积加权。本例中晴天必转晴，雨天转雨时并集为 $\{雨,晴\}$，雨天转晴时并集为 $\{晴\}$。

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

今天只支持雨的 0.8 分别给明天的雨、晴各贡献 0.4。今天未决的 0.2 分别给明天的晴和全集各贡献 0.1。因此三项质量依次为 0.4、0.5 和 0.1。

**为什么转移质量可以相乘？** `markov_predict` 假定给定当前焦元后，为其中各个可能状态独立抽取后继集合。设当前焦元含两个状态，每个状态都以相同概率转到 x 或 y。独立抽取时，四种等概率组合中有两种产生不同后继，并集为 {x, y} 的概率为 $2/4=0.5$。若两个状态共用一次抽签，抽中 x 就都转到 x，抽中 y 就都转到 y，这个概率就变为 0。两种模型的单行转移概率相同，联合转移机制不同。

**变式。** 如果先对今天的预报做 BetP，再按普通概率转移，会得到什么？今天雨的概率 0.9，明天雨的概率 0.45。此例中先预测再做 BetP 也得到 0.45。换成三个可能的当前状态，均在同一个焦元中，其中两个必到 x、一个必到 y。先平分就给 x 三分之二，先取后继并集再平分只给 x 一半。取并集时，两个状态产生的相同后继 x 只保留一次。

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

本章把一张联合表换成了分开存放的关系表，给出连接、消去与质量汇总三条规则，并用一条三变量链和一次倒查把它们走通。留下三件事：消去顺序只说明了前提，换顺序后中间表的大小差多少，得在 9.4 的练习里算；关系表把每条约束当成硬约束，行与行之间的置信度、两份关系是否出自同一批记录，这里都没有处理；质量本身从哪来，一律当已知。最后一件是第 10 章接过去的问题：只有样本，没有专家给表。

## 9.4　相关资源 {#resources}

[BFTA 2025 第 4 讲 · 图模型与局部计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。给三变量链换一个消元顺序，记录两次计算中最大的中间表。

## 9.5　参考文献（References） {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[下一单元　近邻、原型与聚类](learning.md) · [学习路线](index.md)
