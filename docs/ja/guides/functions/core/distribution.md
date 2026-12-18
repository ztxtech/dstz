# 質量関数を作成・更新する

[`dstz.core.distribution` の API](../../../api/core/distribution.md)

## 単一カテゴリと候補群に質量を記録する {#usage-dstz.core.distribution.Evidence}

[`Evidence` · 仕組みと引数を見る](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

天気予報は雨を直接支持する場合もあれば、晴雨のうちどちらかであることだけを確定する場合もある。二つの質量をそれぞれ単点集合と候補集合に記録すると、例では総質量 1 の二つの記録が得られる。証拠を結合する前に、各重みが非負かどうかも確認する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## 既存の写像から証拠分布を構築する {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · 仕組みと引数を見る](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

複数の判断を一度に取り込むときは、まず焦点要素を要素で包み、重みを浮動小数点数に整える。例の 1 は記録が一つであることを表す。正規化されているか確認するには、全重みの和も別に計算する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## 既存の重みを一件ずつ書き込む、または更新する {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · 仕組みと引数を見る](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

センサーの結果を一つずつ読むときは、先に空の分布を作り、同じ焦点要素の表現で一件ずつ代入できる。例では 1.0 が読み戻され、この質量が保存されたことが分かる。同じキーへ再代入すると古い値は上書きされるので、累積するなら先に元の値を取り出す。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## ラベルによって既存の記録の重みを探す {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · 仕組みと引数を見る](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

照会には書き込みと同じラベル型を使う。最初に作ったキーオブジェクトを保持する必要はない。例では文字列 A を包み直しても 1.0 を読み取れる。欠けた焦点要素を 0 とみなすなら、キーの型を確認してから既定値付きの get を使う。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
