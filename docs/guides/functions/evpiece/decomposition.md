# 处理重复来源

[`dstz.evpiece.decomposition` 的 API](../../../api/evpiece/decomposition.md)

## 拆出单条证据中的简单支持因子 {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · 查看原理和参数](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

需要比较两个来源在同一命题上的支持时，先选定公共框架并检查全集质量为正。
例中 A 的规范权重是 0.25，对应因子给 A 的支持是 0.75。
保存分解结果时还要保存框架，单看返回的键会漏掉 B。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## 用保存的权重恢复原始质量分配 {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · 查看原理和参数](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

读取分解结果时，把原来的完整框架一起传回。例中空权重表把 1.0 全给全集，
表示没有偏向任何单个类别。再加入 A 的权重 0.25 后，A 单独得到 0.75，
可用这个例子检查存储时是否误把支持质量写成了权重。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## 合并可能重复引用同一观测的报告 {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · 查看原理和参数](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

两份报告可能沿用同一条观测时，先检查它们在同一全集上都保留了正质量。
示例把同一份报告传入两次，结果与原报告相等，因此比较结果为 True。
若还要据此决策，先检查合取结果是否保留了空集质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
