# 証拠から意思決定する

[`dstz.evpiece.decision` の API](../../../api/evpiece/decision.md)

## 同点の候補から拒否すべきかを判断する {#usage-dstz.evpiece.decision.decide}

[`decide` · 仕組みと引数を見る](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

1 つのクラスだけを選ぶときは、まず既定の基準が一意の答えを出すか確認します。例では質量のすべてが A と B からなる集合にあり、均等に分けると両者が同点になります。集合の先頭要素を取ると同点の情報を失います。拒否の選択肢を保つには `bel_reject` を使えます。2 つ目の例では A の 0.4 がその補集合の 0.6 より低いため空集合が返り、この標本を確認に回せます。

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

## 分類確率から入れ子集合の証拠を復元する {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · 仕組みと引数を見る](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

分類器の出力する確率を得たら、まずクラスが互いに排他で確率和が 1 か確認します。例では A と B の確率がそれぞれ 0.75 と 0.25 で、両方を含む集合が 0.5 を得て、残る 0.5 は A だけに与えられます。再び BetP を求めると元の確率を確認できますが、同じ確率は別の質量配分からも生じます。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
