# 构造变换矩阵

[`dstz.math.matrix.const` 的 API](../../../../api/math/matrix/const.md)

## 从单个原子的变换扩展到整个框架 {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · 查看原理和参数](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

手头有处理一个原子的基矩阵时，把框架中的原子数传给 `n`。示例将 `QFRM`
扩展到两个原子，得到四行四列，第二行选中第 1 和第 3 号子集。
只需要标准公共函数矩阵时可直接使用 `get_qfrm`。

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## 看清合取时哪些质量会加在一起 {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · 查看原理和参数](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

从一个原子开始检查矩阵。第一行的两个 1 会累加空集和单元素集合的质量，
第二行只取单元素集合。要在 `matrix_rule` 中做合取，传入与框架原子数相对应的矩阵。

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## 检查析取用的子集和是否包含空集 {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · 查看原理和参数](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

需要逐项复核析取时，用 `get_bfrm` 生成矩阵。示例中第一行只取空集质量，
第二行将两个位置相加。若你要的是排除空集的信任函数，请使用 `belief_transform`。

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
