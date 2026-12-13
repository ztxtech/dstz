# 用置信规则库推断等级分布

[`dstz.evpiece.brb` 的 API](../../../api/evpiece/brb.md)

## 将测量值换成对各档的匹配度 {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · 查看原理和参数](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

每个属性使用自己的升序参考值。例中 70 位于 60 与 100 之间，
对中档和高档的匹配度分别是 0.75 和 0.25。按规则前件选择对应列。

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## 检查当前输入激活了哪些规则 {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · 查看原理和参数](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

每行是一条规则，每列是输入对该规则某个前件的匹配度。
例中第二条规则的权重减半，激活比例从 3 比 2 变为 3 比 1。

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## 从多条置信规则推断等级分布 {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · 查看原理和参数](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

规则按行对齐，后件各列按同一等级顺序填写。例中两条规则激活程度相同，
第一条有一半置信度未分配。输出最后一项是合并后仍未分给任何等级的份额。

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
