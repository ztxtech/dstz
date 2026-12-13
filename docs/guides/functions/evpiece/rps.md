# 计算排列证据的支持度与排名

[`dstz.evpiece.rps` 的 API](../../../api/evpiece/rps.md)

## 忽略次序后合计候选组的质量 {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

两份排名只交换了 A 和 B 的位置，合并后全部质量落在同一集合上。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## 量化逆序对一份排名的影响 {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B、A 和 A、B 共享所有成员，支持似然为 1。两份排名的相对顺序冲突，
顺序一致似然为 0。只有共同成员非空且两侧投影一致时，质量才计入后者。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## 比较两侧顺序并检查冲突质量 {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

默认按左序组合并对非空事件归一化。传 `normalize=False` 可从空元组键读出冲突。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## 从多次打分估计一份排名分布 {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

传入一位评委给各候选的重复评分。示例中 A、B 得分固定，C 只有一次评分，
所以所有样本的排名均为 A、B。

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## 合并覆盖范围不同的评分来源 {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

将各来源的 `sample_rankings` 结果按输入顺序列出。示例中两方评分都稳定，
覆盖全部候选的来源得分更高。共同候选只有 A，最终只保留 A。

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## 从相反的排名得到候选概率 {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

A 排第一的质量为 0.6，排第二的质量为 0.4。按 0.7、0.3 分配得到 0.54。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 核实分布可用于概率计算 {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

将证据传入后，函数逐项核对排列、空事件质量与总质量。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### 核对每个名次分到的比例 {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · 查看原理和参数](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

两项排名中，首位直接取得给定的偏好比例。单项排名始终得到全部质量。

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
