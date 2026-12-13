# 从证据做决策

[`dstz.evpiece.decision` 的 API](../../../api/evpiece/decision.md)

## 从并列候选中判断是否应当拒判 {#usage-dstz.evpiece.decision.decide}

[`decide` · 查看原理和参数](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

只能选一个类别时，先看默认准则是否给出唯一答案。例中全部质量都在
A 和 B 组成的集合上，两者均分后并列，取集合第一项会丢掉平局信息。
若要保留拒判选项，可用 `bel_reject`，第二例中 A 的 0.4 低于其补集的 0.6，
所以返回空集合，可将这条样本送去复核。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## 把分类概率还原成嵌套集合证据 {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · 查看原理和参数](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

拿到分类器输出的概率后，先核对类别是否互斥、概率总和是否为 1。
例中 A 和 B 的概率分别为 0.75 和 0.25，两者组成的集合得到 0.5，
余下 0.5 单独给 A。再做 BetP 可以核对原概率，但相同概率也可能来自其他质量分配。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
