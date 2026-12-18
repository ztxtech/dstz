# 区間で連続証拠を表現・融合する

[`dstz.evpiece.continuous` の API](../../../api/evpiece/continuous.md)

## 端点分布で測定範囲を記述する {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

各測定が範囲だけを与えるなら、まず可能な端点すべての上下限を決め、次にさまざまな端点対の密度を関数で記述する。例では端点を `[0, 1]` に制限する。左端は右端を超えられないので、選べる領域の面積は `0.5` であり、一様密度には `2` を与える。
`bel(0, 0.5)` は `0.25` を返し、区間の四分の一が左半分に完全に収まることを表す。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## 滑らかな密度の積分精度を調整する {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

まず既定の `panels=2` で計算し、次に分割数を倍にして、関心のある問い合わせ結果が安定しているか比べる。
各区間は Gauss–Kronrod で誤差を見積もり、適応的に細分する。構築時には標本点と三つの頂点だけを確認するため、狭い峰や局所的な負の値を見逃すことがある。
例では支持領域を `[0, 2]` に変え、端点対の選択可能な面積を `2` にする。定数密度 `0.5` なら総質量は `1` になる。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## 密度と区間質量を区別する {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

独自の密度関数を確認するときは、端点の組を渡す。例では `(0.2, 0.8)` で `2.0` を返す。
密度は 1 を超えても、一つの端点対の確率はゼロのままである。ある範囲に落ちる質量を求めるには `bel` を使う。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## 対象範囲に完全に収まる質量を計算する {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

測定範囲全体が許された区間内になければならないときは `bel` を使う。例では `[-1, 0.5]` を問い合わせる。端点は `[0, 1]` にしか置けないので、有効範囲は `[0, 0.5]` である。返される `0.25` は左右の端点がともにこの範囲にある区間だけを数え、`0.5` をまたぐ区間は含めない。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## 問い合わせと少なくとも一点を共有する質量を計算する {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

測定範囲がある値を含みうるかを知りたいときは、その値を問い合わせの両端点に渡す。例では区間の半分が `0.5` を覆うので、`pl(0.5, 0.5)` は `0.5` を返す。
同じデータで `bel(0.5, 0.5)` は 0 である。連続密度にはその一点に集中した質量がないからである。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## 対象区間全体を含む質量を問い合わせる {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

一回の測定が `0.25` から `0.75` までのすべての値を含まなければならないときは `q` を使う。
左端点は `[0, 0.25]`、右端点は `[0.75, 1]` にしか置けない。例では密度が `2` なので、条件を満たす区間は `2 × 0.25 × 0.25 = 0.125` を占める。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## 融合後の衝突割合を確認する {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

二つの独立な情報源が同じ端点分布を持つなら、同じ分布オブジェクトを使って融合を例示できる。例では区間対の三分の一が交差しない。`normalize=False` のとき、支持領域全体の非空質量は約 `0.666667` である。
既定の正規化後は `1.0` になるが、`conflict` で正規化前の衝突を確認できる。高衝突では浮動小数点精度の影響で、`conflict` が `1.0` と表示されることがある。共通度関数と導関数を段ごとにまとめ、分割数には二つの情報源の大きい方を取る。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 区間データの型を確認する {#usage-dstz.evpiece.continuous._finite}

[`_finite` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

端点や密度のエラーを調べるときは、まず読み込んだ値を単独で確認する。例では整数 `2` を `2.0` に変換する。
入力がブール値の印や無限大なら、元の記録に戻って原因を調べる。

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### 単一の端点について積分する {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

端点積分をデバッグするときは、まず手計算できる一変数関数で上下界を確認する。例では `x` を 0 から 1 まで積分し、戻り値 `0.5` は直線と横軸が囲む三角形の面積に等しい。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### 積分節点で密度を確認する {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

積分器はすでに左右の端点順序を決めているため、コールバックが返す数値だけを確認する。

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### ゼロから遠い小区間を扱う {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

原点を非常に大きなタイムスタンプと考える。測定オフセットを加えるときに下位ビットが丸められるなら、隣接する座標の密度から線形変化を復元する。左下から右上への対角線に沿って格子を分け、標本が常に左端点 ≤ 右端点を満たすようにする。曲率が大きい密度では、先にタイムスタンプを始点からの秒に変換する。

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### 交差の左端点について積分する {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

`a` を局所原点とする。積分区間の長さは端点の差から直接与え、密度関数に渡すときだけ原点を加え戻す。こうすれば `a` が大きくても、分割節点の間隔を保てる。

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### 狭い問い合わせ区間の質量を確認する {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

第一組を直接積分し、ほぼ等しい二つの共通度関数の値を引くことを避ける。例では左端点を `0.25` に固定し、右端点を `0.25` から `0.75` まで積分して、境界密度 `1` を得る。

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### 複数回の融合後の局所密度を確認する {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

交差の支持領域内で端点を選び、`density` で最後の項を読む。二つの一様情報源の未正規化密度は $16x(1-y)$ で、$(0.25,0.75)$ において 1 になる。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### 単一点の問い合わせを確認する {#usage-dstz.evpiece.continuous._interval}

[`_interval` · 仕組みと引数を見る](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

単一点の問い合わせでは、同じ値を両端点に渡す。例では二つの `1` がどちらも `1.0` に変換され、区間は有効なままである。順序エラーになるのは、左端点が右端点より大きいときだけである。

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
