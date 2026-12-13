# 计算支持度的上下界

[`dstz.math.func` 的 API](../../../api/math/func.md)

## 估计候选类别能获得的支持上限 {#usage-dstz.math.func.pl}

[`pl` · 查看原理和参数](../../../api/math/func.md#dstz.math.func.pl)

筛选候选类别时，把想保留的类别单独组成集合，查看还有多少质量与它相容。
例中有 0.4 的质量只支持 A，其余 0.6 在 A 和 B 之间尚未确定，所以 B 最多能获得 0.6。
若要看已经明确支持 B 的份额，再对同一集合查询信任度。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## 查找同时保留多个候选类别的证据 {#usage-dstz.math.func.q}

[`q` · 查看原理和参数](../../../api/math/func.md#dstz.math.func.q)

想知道有多少证据仍同时容许 A 和 B，就把两者放进同一个查询集合。
第一个例子里只有覆盖两类的焦元符合条件，因此得到 0.6。
第二个例子用空集查询所有非空焦元，得到 0.75，余下的 0.25 是已分给空集的质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## 核对单个类别已获得的明确支持 {#usage-dstz.math.func.bel}

[`bel` · 查看原理和参数](../../../api/math/func.md#dstz.math.func.bel)

若决策要求至少有一半质量明确支持 A，就只把 A 放进查询集合。
例中有 0.6 的质量也允许 B，能明确归给 A 的只有 0.4，尚未达到决策要求。
此时可以保留两个候选类别，等待更多证据。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
