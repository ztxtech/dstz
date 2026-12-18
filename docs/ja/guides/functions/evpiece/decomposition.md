# 重複する情報源を扱う

[`dstz.evpiece.decomposition` の API](../../../api/evpiece/decomposition.md)

## 単一の証拠から単純支持因子を取り出す {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · 仕組みと引数を見る](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

二つの情報源が同じ命題に与える支持を比較するときは、先に共通の枠組みを選び、全体集合質量が正であることを確かめる。
例では A の規範重みは 0.25 で、A への支持 0.75 を与える因子に対応する。
分解結果を保存するときは枠組みも一緒に保存する。返されたキーだけを見ると B を落とす。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## 保存した重みから元の質量割当を復元する {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · 仕組みと引数を見る](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

分解結果を読むときは、元の完全な枠組みも一緒に渡す。例では空の重み表が 1.0 をすべて全体集合に与え、
どの単一カテゴリにも偏りがないことを表す。A の重み 0.25 を加えると A 単独が 0.75 を得る。
この例で、保存時に支持質量を誤って重みとして書いていないかを確かめられる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## 同じ観測を重複して引用した可能性のある報告を合成する {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · 仕組みと引数を見る](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

二つの報告が同じ観測を使い回す可能性があるときは、どちらも同じ全体集合に正の質量を残しているか先に確認する。
例は同じ報告を二回渡し、結果が元の報告と等しいので比較は True になる。
この結果を意思決定に使うなら、合接結果が空集合の質量を残していないか先に確認する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
