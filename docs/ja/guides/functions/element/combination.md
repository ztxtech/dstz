# 集合と部分集合を生成する

[`dstz.element.combination` の API](../../../api/element/combination.md)

## スカラーと単点集合の記録を統合する {#usage-dstz.element.combination.focal_set}

[`focal_set` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination.focal_set)

データ源によっては同じ色を文字列または単元素集合として書くので、質量を集計する前に表現を統一するとよい。
例は red がその色だけを含む集合になることを確かめる。
順列に出会ったときは、順序を捨てるかどうかを先に決め、それから明示的に変換する。

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## 区別すべき候補と同時に成り立つ事象とを分ける {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination.ternary_features)

命題の順序を固定し、焦点要素ごとに頂点特徴を生成する。A と B が同時に成り立つと分かっているなら、両方に直接 1 を与える。
下の記録は A と B がなお区別を要し、C が既に排除されたことを表す。

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## 完全な三値真理値表を構成する {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

まず命題の順序を固定し、各行の符号を命題に一対一で対応付ける。
二つの検査では九つの記録が得られ、両方検出・両方排除・およびいずれかの検査が半真の場合をすべて含む。

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## 最大エントロピー分布で各焦点要素がいくつの状態を含むか確かめる {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

枠組みの大きさを固定し、位置ごとに −1 を排除して、0 と 1 に対応する原子を残す。
原子が二つなら等質量の符号は五つあり、そのうち三つが同じ二元素集合に射影される。

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## 小規模な手計算用の文字ラベルを用意する {#usage-dstz.element.combination.simple_space}

[`simple_space` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination.simple_space)

三つの排他仮説を演算するときは、仮説の数を渡せば書きやすいラベルが得られる。
例は表示前に並べ替えており、元の集合に固定の順序はない。
ベクトルの添字に使うときは、この並べ替え済みの順序を保存する。

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## 空集合を含む候補事象を列挙する {#usage-dstz.element.combination.powerset}

[`powerset` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination.powerset)

組み合わせが生む衝突を確かめるときは、二つの原子を同じ枠組みに入れ、空集合の選択肢を有効にする。
例の四項目は順に、空集合、A のみ、両方からなる集合、B のみを表す。
先頭が空タプルと表示されるのは並べ替えの都合であり、実際の焦点要素は集合を保持している。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 部分集合の要素が二重に包まれていないか調べる {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · 仕組みと引数を見る](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

手で作った原子とユーティリティが生成した要素を混ぜて使うときは、部分集合を構成する前の中間値を確認するとよい。
例では A が一層分の包装を失い、B はそのまま保たれるので、後に構築する集合を生のラベルと直接比較できる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
