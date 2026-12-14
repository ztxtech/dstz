# 15　从样本推断参数

有两台分拣机。旧机把包裹送到 A 的概率是 0.25，新机是 0.75。今天只开了一台。你看到第一件去了 A，能给“今天开的是新机”多少支持？

前十四章的题目都先把数写好，规则选定后答案由算术决定。这里参数未知，只有一条观测。数频率的话，A 出现一次，“送往 A 的概率”就估成 1，而它只可能是 0.25 或 0.75；取最大似然也只挑出新机这一点，读不出新机被支持了多少、旧机还剩多少余地。

走贝叶斯要补一个先验，补多少直接决定答案：旧机先验取 0.8，后验是 $3/7$；两台各取一半，后验变成 $3/4$。同一条观测给出两个数，差别来自观测里没有的信息。样本只有一条时，估计总在替读者先挑一个先验。

需要的不是更高精度，而是一种不额外添权重的读法：只用观测筛掉装不下的情形，其余按机制自身的等可能性处理，并保留“哪些参数还活着”。

本章把一个共同的随机数当成机制，把“参数 → 观测”写成映射，只留与观测相容的参数，在相容集上分质量，Bel 与 Pl 由此读出；本例 Bel 为 $2/3$、Pl 为 1。代价在机制上：均匀四值决定哪几行相容，15.2 换一个生成机制，三个数就成了 $1/13$、$9/13$、$3/13$；读到的是区间而不是一个数，补上先验得到的数还可以落在区间之外。省掉的是先验那一步，均匀这一步仍是假设。

下面先建相容集，再看换机制改什么，最后与贝叶斯对照一次。

## 15.1　从观测反推相容的机器 {#_1}

回答这个问题，要把“多少支持”换成可以逐项核对的形式：哪些参数值能在同一次抽数下产出已经看到的观测。用同一个均匀随机数 $U\in\{1,2,3,4\}$ 描述两台机器可能的输出。旧机只在 $U=1$ 时送往 A，新机在 $U=1,2,3$ 时都送往 A。观察到 A 后，逐个列出哪些机器能在给定的 $U$ 下产生这次观测。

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

上面的 Bel 和 Pl 都由“一个随机数同时管两台机器”这条约定给出；约定一换，同一个似然会落成另一组质量。如果旧机改为只在抽到 4 时送往 A，观察到 A 后，每个数都只对应一台机器。再考虑两台机器各用一个独立随机数的模型。16 个等可能数对中，只有旧机送往 A 的有 $1\times1=1$ 对，只有新机送往 A 的有 $3\times3=9$ 对，两台都送往 A 的有 $1\times3=3$ 对。排除两台都送往 B 的 3 对后，三种非空集合的质量依次为 $1/13$、$9/13$、$3/13$。`generalized_bayes` 使用这一独立入选模型。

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

上面刻意没有用先验，能读出的只有观测自己允许的范围；要把它与后验放在一起比，得先把先验补上。开机日志给出的先验概率为旧机 0.8、新机 0.2。先验的焦元都是单点，与观测焦元相交时，只有包含该机器的焦元才保留这个单点。因此归一化前，每台机器的质量等于先验概率乘以它的 Pl。第一种模型中，旧机和新机的 Pl 分别为 $1/3$ 和 1，恰好是各自似然除以共同的相容概率 $3/4$。归一化时这个公因子约去，新机的后验概率为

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

本章只用一条观测，把“参数 → 观测”写成映射后留下相容的那一部分，Bel 与 Pl 给出 $[2/3,1]$ 这个区间而不是一个数；换一个生成机制，同样的 0.25 与 0.75 摊成 $1/13$、$9/13$、$3/13$；补上先验才收成 $3/7$，这个数落在区间之外，因为先验把旧机压到了 0.8，区间只承认观测允许的范围。还没回答的是观测这一头：这里默认的读数是真实去向，实际读数要经过仪器，屏幕可能停滞、可能只重复上一次的值，读数与状态之间还要再隔一层，那是下一章的入口。

## 15.4　相关资源 {#resources}

[BFTA 2025 第 5 讲 · 统计推断与信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用本章两台机器的例子，写出观测给定后还可能出现的参数集合。

## 15.5　参考文献（References） {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[下一单元　提示模型、认知逻辑与审计](hints.md) · [学习路线](index.md)
