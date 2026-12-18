# 集合・順列・グラフの証拠を統合する

[`dstz.evpiece.dual` の API](../../../api/evpiece/dual.md)

## 独自の集合演算で 2 つの報告を組み合わせる {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

2 つの集合を処理するルールが既にあるときは、毎回ちょうど 1 つの結果を返すことを先に確かめる。
例では A だけを支持する同じ報告同士の和集合を取ると元の報告と等しくなるので、出力は True になる。
演算が空集合を返し得る場合は、後でその質量の扱いを別に決める必要がある。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## 2 つの独立な報告の相容れる部分で判断する {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

先に 2 つの報告のクラスを揃え、互いに排他的な質量がどれだけあるか確認する。
例では A と B の直接の衝突が 0.4 で、残りの 0.6 を分母に使うため、
A 単独の支持は 0.4 から約 0.667 に変わる。衝突も分析したい場合は、
先に正規化しない合接結果を保持する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## 少なくとも 1 つの情報源が支持する可能なクラスを保持する {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

2 つの報告のうち少なくとも 1 つが信頼できるとだけ分かっているときは、
候補集合の各組について和集合を取れる。例では両側に等しい重みの単一要素が 2 つずつあり、
4 つの組のそれぞれが 0.25 を占める。両側とも B を選んだときだけ単一要素 B が残る。
残りの 3 項は複合事象のままなので、各項の全質量をどちらか一方のクラスに計上してはならない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## 報告を統合するときに矛盾の占める割合を保持する {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

2 つの観測が一致するか比べるときは、すべての共通部分を保持し、まず出力の空集合を確認する。
例では 2 つの報告がそれぞれ A と B に半分ずつの質量を与えるので、この組が 0.25 の衝突を生み、
残り 3 項はそれぞれ 0.25 になる。衝突を排除して判断するには、
その後で非空部分を正規化する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## 2 つの関係グラフが共通して支持する構造を取り出す {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

先に節点の識別子と辺の向きを揃える。既定のグラフ交差は両側に共通する頂点と辺を保持する。
例では 2 つのグラフがどちらも頂点 a だけで辺をもたないため、組み合わせ結果は元のグラフに等しく、
True を返す。共通頂点をもたない場合にどれだけの質量が落ちるかも知りたいときは、
正規化をオフにする。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## 最初の順位で双方に共通する選択肢を絞り込む {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

信頼できる順位を左に置き、右は選抜リストだけを提供する。
例では 1 が除かれ、3 は 2 より前のままなので、唯一残った順列が 1.0 を得る。
右側の順序を使うと、2 つの選択肢の順位が入れ替わる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## 古いリストで選択肢を絞り込み、新しい順位を採用する {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

古いリストを左に、最新の順位を右に置き、各順位を順序付きタプルで表す。
例では 2 つのリストの要素は同じで順序が逆なので、結果は右の順位に等しくなり、比較は True になる。
古い順位を残したい場合は左交規則を使う。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## 2 つの順位で順序が互いに矛盾する選択肢を扱う {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

2 つの順位の両方を並べ替えに参加させるときは、タプルで元の位置を保持する。
第 1 例は要素を示すためだけに並べ替えており、b と c を含む結果が約 0.783 を占める。
実際の順序はタプルから直接読む必要がある。
第 2 例は 2 つの順位がちょうど逆なので、a と b の位置コードが同じになり、
それぞれが 1 つの候補を形成して 0.5 ずつ質量を分ける。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 組み合わせ結果から衝突を差し引き再配分する {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · 仕組みと引数を見る](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

元の衝突量を分析用に残したい場合は、先に空キーの質量を記録し、焦点要素の型に合う空キーを渡す。
例では 0.75 を除くと A だけが残り、元の 0.25 は 1.0 に正規化される。
この操作は渡された表を直接変更するので、後から元の衝突量を読み出すことはできない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
