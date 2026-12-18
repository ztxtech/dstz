# 添字から原子を探す

[`dstz.math.matrix.func` の API](../../../../api/math/matrix/func.md)

## ベクトル添字を候補項目へ戻す {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · 仕組みと引数を見る](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

質量ベクトルをデバッグするときは、まず非ゼロ項の添字を取り出します。例では `5` が位置 `0` と `2` に対応し、フレームが `['A', 'B', 'C']` ならその項は集合 `{'A', 'C'}` に属します。分布全体を復元するには、ベクトルと元のフレームをそのまま `from_mass_vector` に渡します。

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
