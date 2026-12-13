# 15　从样本推断参数

有两台分拣机。旧机把包裹送到 A 的概率是 0.25，新机是 0.75。今天只开了一台。你看到第一件去了 A，能给“今天开的是新机”多少支持？

## 15.1　从观测反推相容的机器 {#_1}

用同一个均匀随机数 $U\in\{1,2,3,4\}$ 描述两台机器可能的输出。旧机只在 $U=1$ 时送往 A，新机在 $U=1,2,3$ 时都送往 A。观察到 A 后，逐个列出哪些机器能在给定的 $U$ 下产生这次观测。

| 抽到的数 | 旧机 | 新机 | 与观测相容的参数 |
| --- | --- | --- | --- |
| 1 | A | A | 旧、新 |
| 2、3 | B | A | 新 |
| 4 | B | B | 空集 |

[![Draw 1 allows both machines, draws 2 and 3 allow only the new machine, and draw 4 is incompatible with A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

$U=4$ 时两台机器都送往 B，因此排除这一行。其余三个数原本等概率，以相容集合非空为条件，每个数的权重为 $(1/4)/(3/4)=1/3$。其中 2 和 3 只允许新机，故 $\operatorname{Bel}(\{新\})=2/3$。三个数都允许新机，故 $\operatorname{Pl}(\{新\})=1$。选集的[第 2 章](https://doi.org/10.1007/978-3-540-44792-4_2)、[第 10 章](https://doi.org/10.1007/978-3-540-44792-4_10)和[第 30 章](https://doi.org/10.1007/978-3-540-44792-4_30)讨论了从样本推断参数的问题。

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

如果旧机改为只在抽到 4 时送往 A，观察到 A 后，每个数都只对应一台机器。再考虑两台机器各用一个独立随机数的模型。16 个等可能数对中，只有旧机送往 A 的有 $1\times1=1$ 对，只有新机送往 A 的有 $3\times3=9$ 对，两台都送往 A 的有 $1\times3=3$ 对。排除两台都送往 B 的 3 对后，三种非空集合的质量依次为 $1/13$、$9/13$、$3/13$。`generalized_bayes` 使用这一独立入选模型。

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

三种模型中，旧机和新机送往 A 的概率始终是 0.25 和 0.75。两台机器同时满足观测的概率却随潜在输出的联合分布而变，嵌套时为 $1/4$，互斥时为 0，独立时为 $3/16$。上面每行的第三个数是两台都满足观测的概率除以至少一台满足观测的概率。[广义贝叶斯定理](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3　加入先验，再看第二件 {#_2}

开机日志给出的先验概率为旧机 0.8、新机 0.2。先验的焦元都是单点，与观测焦元相交时，只有包含该机器的焦元才保留这个单点。因此归一化前，每台机器的质量等于先验概率乘以它的 Pl。第一种模型中，旧机和新机的 Pl 分别为 $1/3$ 和 1，恰好是各自似然除以共同的相容概率 $3/4$。归一化时这个公因子约去，新机的后验概率为

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

若两件包裹由同一台机器处理，且给定机器后两次抽数独立，第二件仍去 A 就使新机与旧机的后验赔率从 $3:4$ 变为 $9:4$。新机的后验概率随之升至 $9/13$。

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**练习。** 若第二件去了 B，第一张表中哪些数与观测相容？2 和 3 只允许旧机，4 允许两台机器，因此第二份证据分别给旧机和全集 $2/3$ 和 $1/3$。两台机器产生先 A 后 B 的概率都是 $3/16$，后验应回到先验。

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
