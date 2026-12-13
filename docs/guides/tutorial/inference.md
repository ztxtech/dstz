# 15　从样本推断参数

有两台分拣机。旧机把包裹送到 A 的概率是 0.25，新机是 0.75。今天只开了一台。你看到第一件去了 A，能给“今天开的是新机”多少支持？

## 15.1　把观测倒过来读 {#_1}

两台机器都从 1 到 4 等概率抽一个数。旧机只在抽到 1 时送 A，新机抽到 1、2、3 都送 A。既然看见 A，就逐个问每个数还允许哪台机器。

| 抽到的数 | 旧机 | 新机 | 与观测相容的参数 |
| --- | --- | --- | --- |
| 1 | A | A | 旧、新 |
| 2、3 | B | A | 新 |
| 4 | B | B | 空集 |

[![Draw 1 allows both machines, draws 2 and 3 allow only the new machine, and draw 4 is incompatible with A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

把三个非空结果等权保留，两个只支持新机，一个仍容许两台。这个构造先规定机器如何使用随机数，然后求解与数据相容的参数。选集的[第 2 章](https://doi.org/10.1007/978-3-540-44792-4_2)、[第 10 章](https://doi.org/10.1007/978-3-540-44792-4_10)和[第 30 章](https://doi.org/10.1007/978-3-540-44792-4_30)可以带着这张表对读。

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2　同一个似然，换一个生成机制 {#coupling}

让旧机改成只在抽到 4 时送 A。两台各自送往 A 的概率完全照旧，但这次每个数都能唯一决定机器。若分别独立抽两台机器的随机数，16 个等可能数对中，还有 3 对能让两台都送 A，3 对让两台都送 B。用广义贝叶斯的乘积构造核算第三行。

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

三行都使用似然 $(0.25,0.75)$。第一行共享且嵌套，第二行互斥，第三行独立。观测只能告诉我们开机的那台去了哪里。要给两台都可能的情形分质量，还需说明怎样联系两台机器在同一次试验中的潜在输出。[广义贝叶斯定理](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3　加入先验，再看第二件 {#_2}

现在查开机日志，旧机、新机的先验概率是 0.8、0.2。用第一种构造合并，两个单点按各自的 Pl 加权。新机的概率为 $0.2\times0.75/(0.8\times0.25+0.2\times0.75)=3/7$。第二件仍去 A，若给定机器后两次抽数独立，似然比再乘 3。

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**练习。** 若第二件去了 B，就把第一张表里的 A 和 B 互换来筛选。旧机与新机产生先 A 后 B 的概率都是 $3/16$，后验应回到先验。这个检验能发现把两个观测都当作 A 的错误。

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

若问题换成“下一件去哪里”，候选答案就变成站点。对照[计数预测](possibility.md)和[样本到质量的实现](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)，检查输出的键究竟是哪一类对象。

## 15.4　相关资源 {#resources}

[BFTA 2025 第 5 讲 · 统计推断与信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用本章两台机器的例子，写出观测给定后还可能出现的参数集合。

## 15.5　参考文献（References） {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[下一单元　提示模型、认知逻辑与审计](hints.md) · [学习路线](index.md)
