# 順列証拠の支持度と順位を計算する

[`dstz.evpiece.rps` の API](../../../api/evpiece/rps.md)

## 順序を無視して候補グループの質量を合計する {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

2 つの順位が A と B の位置を入れ替えただけなら、統合後はすべての質量が同じ集合に落ちる。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## 逆順が 1 つの順位に与える影響を定量化する {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B、A と A、B はすべての要素を共有しているので支持の妥当性は 1 になる。
2 つの順位の相対順序が衝突しているので、順序一致の妥当性は 0 になる。
共通要素が空でなく、両側の射影が一致するときだけ、質量が後者に数えられる。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## 両側の順序を比較し、衝突質量を確認する {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

既定では左の順序で組み合わせ、非空事象について正規化する。
`normalize=False` を渡すと、空タプルのキーから衝突を読み出せる。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## 複数回の採点から順位分布を推定する {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

1 人の評者が各候補に付けた反復スコアを渡す。例では A と B のスコアは固定で、
C は 1 回しか採点されないので、すべての標本の順位は A、B になる。

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## カバレッジの異なるスコア情報源を統合する {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

各情報源の `sample_rankings` の結果を入力順に並べる。例では両方のスコアが安定しており、
すべての候補を覆う情報源の得点が高い。共通の候補は A だけなので、最終的に A だけが残る。

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## 反対向きの順位から候補確率を得る {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

A が 1 位の質量は 0.6、2 位の質量は 0.4 である。重み 0.7 と 0.3 で配分すると 0.54 になる。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 分布を確率計算に使えるか確かめる {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

証拠を渡すと、関数は順列、空事象の質量、全質量を 1 項ずつ確認する。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### 各順位に割り当てられる割合を確認する {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · 仕組みと引数を見る](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

2 項目の順位では、先頭が与えられた選好の割合を直接得る。1 項目の順位は常に全質量を得る。

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
