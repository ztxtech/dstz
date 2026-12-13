# 预测下一时刻

[`dstz.evpiece.markov` 的 API](../../../api/evpiece/markov.md)

## 预测当前状态不确定时的下一步 {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · 查看原理和参数](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

已知当前状态是 a 或 b，但无法区分时，把它们写进同一焦元，并分别提供转移表。
例中 a 确定转到 x，b 确定转到 y，所以包含 x 和 y 的集合获得 1.0。
继续预测时，下一张转移表需同时覆盖 x 和 y。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
