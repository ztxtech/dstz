# 候補の順序を保つ

[`dstz.element.permutation` の API](../../../api/element/permutation.md)

## 二つの候補のすべての非空順位を列挙する {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · 仕組みと引数を見る](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

一方だけを選ぶ場合と二つとも選ぶ場合を同時に考えるなら、二つの候補を渡し、既定の設定のままにする。
例は四つの結果を列挙し、A が先の場合と B が先の場合は別々に数える。
衝突も表す必要があるなら、空順列の選択肢を有効にする。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## 主名簿の順序で共通候補を絞る {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · 仕組みと引数を見る](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

順位を保つ必要がある名簿を左に置き、もう一方の名簿は絞り込みだけに使う。
第一例では 3 が 2 より前のままで、第二例では二つの 1 が右側に含まれないためどちらも削除される。
二つの名簿を入れ替えると、残る順序が変わる場合がある。

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## 二つの順位を統合し並列項目を見つける {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · 仕組みと引数を見る](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

二つの順位を何度も読む必要があるので、まず一度しか反復できないイテレータをタプルに変換する。
第一例では c の統合位置が b より前なので、結果は一つだけである。
第二例では a と b が並列になり、二つの単項候補が得られる。質量を配分するときは二つの結果を考慮する。

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 順列展開前のラベル順序を確認する {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · 仕組みと引数を見る](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

順位にラップされた要素と生のラベルが混在するとき、順列構築子に渡すメンバーがすでに展開されているか確認する。
例は B、A を読み出し、第一項がラップを外しても前に残ることを示す。
入力がすでに集合なら、そこから最初の順位を復元できない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### 並列位置から生じる複数の結果を追う {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · 仕組みと引数を見る](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

順序符号交をデバッグするとき、完全に逆の色の順位を二つ使うと内部のまとめの段階を起こせる。
赤と青はどちらも位置符号 1 に入り、同じ組から毎回一色だけを選ぶので、外側の呼び出しは二つの単項タプルを得る。
この段階は関数の内部で起きるが、返される候補順序からまとめの効果を確認できる。

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
