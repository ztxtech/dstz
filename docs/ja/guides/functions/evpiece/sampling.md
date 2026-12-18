# 観測から証拠を生成・サンプリングする

[`dstz.evpiece.sampling` の API](../../../api/evpiece/sampling.md)

## 観測の条件付き尤度から各集合の質量を求める {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

各仮説の下で観測される尤度を記入する。値の合計を 1 にする必要はない。
例では甲が必選で、乙が加わる機会は 0.2 なので、甲だけを含む集合が 0.8 を得る。
第 2 例で正規化を切ると空集合の 0.75 が読める。すべての仮説が落選する可能性を確認するのに適している。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## 空でない事象がまれなとき、有効な標本を直接抽出する {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

少なくとも 1 つの仮説が成り立つ場合だけに関心があるなら、既定の正規化設定を保ち、標本数とシードを記録する。
例の甲は元の尤度が極めて小さいが、選ばれ得る唯一の仮説なので、10 回の有効な抽出はすべて甲になり、
条件付き頻度は 1.0 になる。すべての仮説が落選する頻度を推定するには正規化を切る。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## 目標の比率で焦点要素の標本をまとめて作る {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

無作為な変動を調べるときは独立抽出を使い、小規模なデモ用データを作るときは回数割り当てを使う。
第 1 例は甲だけなので、抽出された集合は期待と一致し、出力は True になる。
第 2 例では甲に 4 分の 3 の質量があり、4 枠のうちちょうど 3 枠が甲に割り当てられる。乱数シードはこの一群の並びだけに影響する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## 有限回の抽出で 2 つの報告の交差を推定する {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

衝突の比率も同時に推定するなら、既定の独立抽出を使い、空集合を保つ。
例では両方の報告が甲だけを支持し、2 対の標本の交差はすべて甲なので、経験質量は 1.0 になる。
互換する標本が少なく、正規化後の結果だけが必要なら、正規化と重点抽出を同時に有効にする。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## 少数の観測から未確定の質量を残す {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

まだ現れていないカテゴリも含め、すべての可能なカテゴリを先に回数表へ書く。
例では雨を 2 回、乾燥を 0 回観測し、事前強度を 2 とするので、雨は 0.5 を得て、
残りの 0.5 は全体集合に残る。乾燥の項目を消すと、雨と全体集合が統合され、結果は 1.0 になる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 外部表の尤度値を確認する {#usage-dstz.evpiece.sampling._probability}

[`_probability` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

抽出前に、入力が 0 から 1 までの数値であることを確認し、百分率は先に 100 で割る。
例の整数 1 は浮動小数点数 1.0 になり、必ず選ばれることを表す。真偽値フラグは 1 と同じに見えても、
意味を先に確認する必要があり、確率として直接渡すことはできない。

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### どの仮説を無作為に抽選する必要があるか見つける {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

まず各仮説とその条件付き尤度を一度列挙し、そのあと空でない結果だけが必要かを決める。
例では甲が必選、乙は選ばれないので、第 1 項目は甲だけ、第 2 項目は空リストになり、
以降に他の仮説を抽選する必要はない。すべての尤度が 0 なら、空集合を保持する場合にだけ処理を続けられる。

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### 抽選候補と重みが対応しているか確認する {#usage-dstz.evpiece.sampling._population}

[`_population` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

抽出結果がおかしいとき、各正質量焦点要素とその重みが 2 つのリストの同じ位置に現れるか確認する。
例には候補が甲の 1 つだけであり、第 2 リストも 1.0 だけを含むので、どの抽出でも甲に当たる。
候補を並べ替えるなら、対応する重みも一緒に動かす。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### 1 回の抽出実験に独立した乱数源を用意する {#usage-dstz.evpiece.sampling._generator}

[`_generator` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

探索的な試行ではシステムにシードを自動初期化させてよいが、再現する実験では整数シードと候補順を固定する。
例の True は独立した生成器が得られたことを示し、まだ標本は抽出されていない。
1 回の実験で連続抽出するときはこの生成器を再利用する。同じシードで毎回作り直すと、列の先頭が再生される。

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### 条件付き抽出で各命中の寄与を確認する {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · 仕組みと引数を見る](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

すでに抽出した左焦点要素の一群に対し、右側の候補と対応する重みを用意し、互換する項目からだけ選ぶ。
例の両側には赤だけがあり、互換質量は 1.0 なので、1 回の命中の重み付き回数も 1.0 になる。
右側の質量の一部だけが左側と互換なら、各命中の寄与は 1 より小さくなり、最後に共通の正規化がなお必要である。

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
