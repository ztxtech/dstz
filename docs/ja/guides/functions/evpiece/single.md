# 割引と確率変換

[`dstz.evpiece.single` の API](../../../api/evpiece/single.md)

## 複合事象への支持を個別のカテゴリに配分する {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

各カテゴリの期待利得を計算したいときは、複合焦点要素の質量をまず構成要素に均等に分ければよい。
第一の例では A が既に 0.4 を持ち、さらに 0.3 が配分されるので、A と B はそれぞれ 0.7 と 0.3 を得る。
第二の例では 0.8 の衝突を先に除外し、A が残りの 1.0 を占める。結果を報告するときは、除外した衝突の量も併せて示す。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## 既存の報告に現れたカテゴリを整理する {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

データを取り込むときは、複合カテゴリが集合で表されているかをまず確認する。例では集合が A と B の二つのカテゴリを与えるのに対し、文字列 AB は一つのカテゴリしか与えない。業務カタログに未出現のカテゴリもあるなら、後に完全な枠組みを必要とする演算では業務カタログを直接使うべきである。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## 情報源の信頼できる度合いに応じて単点支持を下げる {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

ある情報源の支持の八割を残すと決めたなら、信頼性を 0.8 にし、全体集合が可能なすべてのカテゴリを含むか確認する。
例では A が 0.6 から 0.48 に下がり、全体集合は元の質量を縮小した後に 0.2 が加わって 0.52 になる。
加わった部分はカテゴリがまだ確定しないことを表し、すべてを B に算入することはできない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## 各カテゴリがどれだけ両立的な支持を得ているかを見る {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

報告によって既に排除されたカテゴリをふるい落としたいなら、単点の妥当性を一つずつ見ればよい。
例の報告は赤のみを支持しており、red を含む単点集合で問い合わせると 1.0 が返る。
複数のカテゴリが同じ焦点要素に現れると、複数の読み値が同時に高くなり得る。それらを直接足して全体の確率としてはならない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## 各カテゴリの両立的な支持の比に応じて確率を配分する {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

複合焦点要素の各構成要素にまず完全な支持を寄与させたいときは、単点の妥当性を計算してからまとめて正規化すればよい。
例では A の妥当性が 1、B が 0.5 なので、A の確率は約 0.667 になる。
値を引くときはスカラー A を包んだキーを使う。輪郭関数を問い合わせる際の集合キーとは異なる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## 大きさの異なる焦点要素の変換後の重みを比較する {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

単点と複合の焦点要素が同じ質量を持ち、部分集合の数に応じて均した後に支持がより集中する焦点要素を際立たせたいなら、1 より大きい指数を選ぶ。
例では二つの焦点要素がもともと半分ずつを占め、指数 2 では単点 A が 0.75、複合焦点要素が 0.25 を占める。
ここでの 0.75 は依然として焦点要素の質量であり、カテゴリ確率を得るにはさらに確率変換が必要である。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## 三値記録から一つの命題の妥当性関数を計算する {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · 仕組みと引数を見る](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

各記録は同じ頂点集合を使い、頂点ごとに真・偽・半真を与える。まずこれらの記録を集合に射影し、次に `pl` で目標と交わる質量を積み上げる。下の二行はいずれも A を排除していない。

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
