# 信念関数 Bel と妥当性関数 Pl を計算する

[`dstz.math.func` の API](../../../api/math/func.md)

## 候補クラスが得られる支持の上限を見積もる {#usage-dstz.math.func.pl}

[`pl` · 仕組みと引数を見る](../../../api/math/func.md#dstz.math.func.pl)

候補クラスを選別するときは、残すクラスだけを集合にまとめ、それと整合する質量がどれだけあるかを見ます。例では 0.4 の質量が A だけを支持し、残りの 0.6 は A と B の間で未決なので、B が得られるのは最大 0.6 です。B をすでに明示的に支持している割合を見るには、同じ集合について信念関数を照会します。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## 複数の候補クラスを同時に残す証拠を探す {#usage-dstz.math.func.q}

[`q` · 仕組みと引数を見る](../../../api/math/func.md#dstz.math.func.q)

A と B を同時に許す証拠がどれだけあるかを知りたいときは、両方を同じ照会集合に入れます。最初の例では両クラスを覆う焦点要素だけが条件を満たすので、0.6 が得られます。2 番目の例では空集合で照会するとすべての空でない焦点要素が加算され、0.75 が得られます。残りの 0.25 はすでに空集合へ割り当てられた質量です。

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

## 1 つのクラスがすでに得た明示的な支持を確認する {#usage-dstz.math.func.bel}

[`bel` · 仕組みと引数を見る](../../../api/math/func.md#dstz.math.func.bel)

意思決定で少なくとも半分の質量が A を明示的に支持することを求めるなら、照会集合には A だけを入れます。例では 0.6 の質量が B も許すため、明示的に A に帰せるのは 0.4 だけで、まだ意思決定の要件を満たしません。その場合は 2 つの候補クラスを残し、さらなる証拠を待つことができます。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
