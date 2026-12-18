# 証拠によるクラスタリング

[`dstz.clustering` の API](../../api/clustering.md)

## 二つのクラスタ中心のちょうど中間に落ちる標本を見つける {#usage-dstz.clustering.ECMResult}

[`ECMResult` · 仕組みと引数を見る](../../api/clustering.md#dstz.clustering.ECMResult)

クラスタリングが収束したことをまず確認し、次にクラスタ部分集合ごとに各行の質量を見る。
下の例の中央の標本は二つの中心の平均位置にちょうど落ちており、最終列が 1 である。これは質量のすべてがこの二つのクラスタからなる集合に与えられたことを表す。
このような曖昧な帰属を残したいときは、統合列も併せて保存する。最初の二つの単一クラスタ列の最大値だけを取ってはならない。

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## 既知の二つの中心でクラスタリングの割り当てを確認する {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · 仕組みと引数を見る](../../api/clustering.md#dstz.clustering.evidential_cmeans)

まず標本と初期中心を一行一点・一列一特徴の行列に整理し、特徴の尺度に応じて外れ値距離を選ぶ。
例では二つの標本がそれぞれ一つの中心と一致するので、各行は対応する単一クラスタにだけ質量 1 を持つ。
最初の更新で変位はなく、目的関数値は零、収束フラグは真である。実データで空集合の質量が大きければ、外れ値距離が小さすぎないか確認するとよい。

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
