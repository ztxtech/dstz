# 衝突の比較と処理

[`dstz.evpiece.fusion` の API](../../../api/evpiece/fusion.md)

## 2 つの情報源が完全に相互排他的か確認する {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

正規化された組み合わせを選ぶ前に、クラスの符号化を揃えて衝突量を計算する。
例では一方がクラス 1 だけを、もう一方がクラス 2 だけを認めるので、1.0 を返すことは
相容れる質量が残らないことを表す。このとき正規化合接には使える分母がなくなるので、
観測を見直すか、衝突を保持する規則を明示的に選ぶ。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## 調和できない判断をすべての候補に戻す {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

報告が矛盾したときにすべてのクラスを再検討したい場合は、2 つの報告がどちらも挙げていない
クラスも含めた完全な枠を渡す。例ではクラス 1 と 2 が完全に衝突するので、
1、2、3 を含む全体集合が 1.0 を得る。枠を省略すると、クラス 3 は結果に現れない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## 意見の相違を衝突が起きた候補の間に限定する {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

2 つの報告がどちらも候補範囲を狭められるが具体的なクラスで食い違うときは、
その組の報告が挙げるすべての選択肢を保持できる。例ではクラス 1 と 2 が相互排他的なので、
それらからなる集合が 1.0 を得る。品目にもクラス 3 がある場合でも、
この組の衝突がクラス 3 を候補に持ち込むことはない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## 2 つの報告の衝突を元の支持度に応じて分け直す {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

争いのある質量を元の判断に戻したいときは、各情報源が各焦点要素に与えた元の質量を保持する。
例では両側がそれぞれ別のクラスを 1.0 で支持し、双方の重みが等しいので、
クラス 1 が 0.5 を得て、残りの半分がクラス 2 に渡る。
3 つ以上の情報源が同時に参加する場合は、多情報源の規則にまとめて渡す。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## 互いに衝突する複数の分類報告を一度に処理する {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

数えたい情報源をすべてまとめて渡し、2 つずつ融合して配分結果が変わるのを避ける。
例では 2 つの報告がクラス 1 だけを、もう 1 つがクラス 2 だけを支持するので、
前者が 3 分の 2 を得て、比較は True になる。同じ報告を 2 回渡すとそれも 2 回数えられるので、
使う前に重複した記録を確認する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## 衝突の程度に応じて交差と和集合の重みを調整する {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

報告が一致するときは共通の判断を保持し、相違が大きいときは候補範囲を広げたい場合に
この規則を使える。例では 2 つの報告が完全に衝突し、交差部分の重みが 0 に下がって、
クラス 1 と 2 の和集合が 1.0 を得る。下流で単一のクラスを選ばなければならない場合は、
別に判断基準を選ぶ必要がある。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## 複数の分類報告に対して等重み平均の基準を作る {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

各報告のクラスを揃えた後、各情報源を 1 回ずつ渡す。ある情報源にない焦点要素は 0 と数える。
例では 1 つの報告だけを渡すので、クラス 1 の質量は 1.0 のままで、キーの書き方を
確認できる。クラス 2 だけを支持する報告をさらに加えると、2 つのクラスがそれぞれ半分を占める。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## 複合クラスを含む 2 つの報告の違いを測る {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

2 つの手法の出力を比較するときは、複合の焦点要素を保持し、クラスの識別子を統一する。
そうすれば重なりのある集合が類似性を反映する。例では同じ報告との距離が 0.0 になり、
整合性の確認に使える。複数の報告を比べるときは、距離の小さい順に並べて、
参照報告に最も近い結果を見つけられる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## 確定した条件で候補集合を狭める {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

新しい情報を確実な事実として扱えるときだけ、それを条件事象にする。
例では元の報告が 1 または 2 を許し、確定事象が 1 になると、単一要素 1 の質量が 1.0 になる。
条件が正の質量をもつどの焦点要素とも交差しない場合は、条件の情報源を見直す。
直接の正規化はできない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 融合の前に閉世界証拠の形式を確認する {#usage-dstz.evpiece.fusion._closed}

[`_closed` · 仕組みと引数を見る](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

分類報告を取り込むときは、可能なクラスがすべて枠内にあり、空集合に正の質量がないことを
先に確かめる。例ではスカラー 1 で入力し、単一要素集合で参照しても 1.0 を読み出せる。
元の報告が空集合に質量を割り当てている場合は、その質量が何を表すか先に明らかにしてから、
閉世界の規則を採用するか決める。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
