# 変換行列を構築する

[`dstz.math.matrix.const` の API](../../../../api/math/matrix/const.md)

## 1 原子の変換を枠全体に拡張する {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · 仕組みと引数を見る](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

1 原子を処理する基底行列があるときは、枠内の原子数を `n` に渡す。例では `QFRM` を
2 原子に拡張し、4 行 4 列を得る。2 行目は 1 番目と 3 番目の部分集合を選ぶ。
標準の共通度関数行列だけが必要なら `get_qfrm` を直接使える。

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## 合接のときにどの質量が加算されるか確認する {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · 仕組みと引数を見る](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

1 原子で行列から確認する。1 行目の 2 つの 1 は空集合と単一要素集合の質量を累積し、
2 行目は単一要素集合だけを取る。`matrix_rule` で合接を行うには、
枠の原子数に対応する行列を渡す。

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## 選言に使う部分集合和が空集合を含むか確認する {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · 仕組みと引数を見る](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

選言を 1 項ずつ確認する必要があるときは、`get_bfrm` で行列を生成する。
例では 1 行目が空集合の質量だけを取り、2 行目が 2 つの位置を足し合わせる。
空集合を除いた信念関数が必要なら `belief_transform` を使う。

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
