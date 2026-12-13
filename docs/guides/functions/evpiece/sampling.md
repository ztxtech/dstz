# 从观测生成或抽样证据

[`dstz.evpiece.sampling` 的 API](../../../api/evpiece/sampling.md)

## 用观测的条件似然推算各集合质量 {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

为每个假设填写观测在该假设下的似然，各项不用加到 1。
例中甲必选，乙有 0.2 的机会加入，因此只有甲的集合得到 0.8。
第二例关闭归一化后能读到空集的 0.75，适合检查所有假设都落选的可能性。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## 在非空事件很少时直接抽取有效样本 {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

只关心至少一个假设成立的情况时，保留默认归一化设置，并记录样本数和种子。
示例中甲的原始似然极小，但它是唯一可能入选的假设，十次有效抽样都得到甲，
所以条件频率为 1.0。要估计所有假设都落选的频率，应关闭归一化。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## 按目标比例生成一批焦元样本 {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

研究随机波动时用独立抽样，制作小批量演示数据时可按次数分配。
第一例只有甲，抽到的集合与预期相同，所以输出 True。
第二例给甲四分之三的质量，四个名额中恰有三个分给甲，随机种子只影响这一批的排列。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## 用有限次抽样估计两份报告的交集 {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

想同时估计冲突比例时，使用默认的独立抽样并保留空集。
例中两份报告都只支持甲，两对样本的交集都是甲，所以经验质量为 1.0。
若相容样本很少且只需归一化结果，可同时开启归一化和重要性抽样。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## 从少量观测中保留尚未确定的质量 {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

先把所有可能的类别写入计数表，即使某个类别还没有出现。
示例中观测到两次降雨、零次干燥，先验强度取 2，因此降雨得到 0.5，
余下的 0.5 留在全集。若删掉干燥这一项，降雨就会和全集合并，结果变成 1.0。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 检查外部表格中的似然数值 {#usage-dstz.evpiece.sampling._probability}

[`_probability` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

在抽样前先确认输入是零到一之间的数值，百分数应先除以一百。
例中整数 1 转成浮点数 1.0，表示必然入选。布尔标记即使看起来等同于 1，
也要先确认其含义，不能直接作为概率传入。

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### 找出哪些假设需要随机抽取 {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

先把每个假设及其条件似然列一次，再决定是否只关心非空结果。
例中甲必选、乙不可能入选，所以第一项只有甲，第二项是空列表，
后续无须再抽取其他假设。若所有似然都为零，只有保留空集时才能继续。

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### 核对抽样候选与权重是否对应 {#usage-dstz.evpiece.sampling._population}

[`_population` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

抽样结果异常时，检查每个正质量焦元和权重是否出现在两个列表的相同位置。
例中只有甲一个候选，第二个列表只含 1.0，所有抽样都应命中甲。
如果要重排候选，应把对应权重一起移动。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### 为一次抽样实验准备独立随机数源 {#usage-dstz.evpiece.sampling._generator}

[`_generator` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

探索性试验可让系统自动初始化种子，复现实验则应固定整数种子和候选顺序。
例中 True 表明已经得到独立生成器，还没有抽出样本。
一轮实验内连续取样应复用这个生成器，每次用同一种子重建会重放开头的序列。

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### 检查条件抽样中每次命中的贡献 {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · 查看原理和参数](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

对一批已经抽出的左焦元，准备右侧的候选和对应权重，只从相容项中选择。
示例两侧都只有红色，相容质量为 1.0，所以一次命中的加权次数也是 1.0。
若右侧只有部分质量与左侧相容，每次命中的贡献就会小于 1，最后还要统一归一化。

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
