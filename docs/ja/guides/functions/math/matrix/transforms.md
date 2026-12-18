# 質量ベクトルをバッチ処理する

[`dstz.math.matrix.transforms` の API](../../../../api/math/matrix/transforms.md)

## 焦点要素の辞書をバッチ計算できるベクトルへ変える {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · 仕組みと引数を見る](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

複数の記録をまとめる前に、すべての記録へ同じ原子一覧を固定する。例では青を赤より前に置くので、赤だけを支持する質量は添字 `2` に現れる。次の記録に青だけが現れても、同じ一覧を使う。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## バッチ演算から一つの標本の焦点要素を読む {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · 仕組みと引数を見る](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

バッチから一行を選び、符号化時の原子順で復元する。例では最初の項 `0.25` が空集合質量として保たれる。`1e-14` が丸め誤差だと確認できているなら、`atol=1e-12` で除ける。訓練では微分を終えてから復号する。

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## 一つの候補について支持の上界と下界を計算する {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · 仕組みと引数を見る](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

同じベクトルでまず既定の `belief` を計算し、次に `plausibility` を選ぶ。例の添字 `1` は最初の原子に対応し、明示的な支持は `0.5`、なお支持し得る質量も数えると `0.75` になる。質量を復元するには `inverse=True` とし、総質量が 1 でなければ `total_mass` を渡す。

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## 大きな行列を作らずにバッチで和を取る {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · 仕組みと引数を見る](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

各標本の質量を最終次元に置く。与えた集合を含む焦点要素を知りたいときは `commonality`、その集合の内側に落ちる焦点要素だけを数えるときは `implicability` を選ぶ。二つ目の例は往復変換で `[0.25, 0.75]` を復元する。反転では順方向に使った `domain` を引き継ぐ。

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## 二組のモデルが与える質量ベクトルを一度にまとめる {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · 仕組みと引数を見る](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

両側の最終次元は同じ部分集合順を使う必要がある。例では二つのモデルがそれぞれ最初と二番目の原子だけを選ぶ。既定の合接は質量を添字 `0` に置き、完全な衝突を表す。`disjunctive` に変えると質量は最後の項へ移り、二つの原子がどちらも候補として残ることを表す。バッチ入力では各行を同じ方法で読む。

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
