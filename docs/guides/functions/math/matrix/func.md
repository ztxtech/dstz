# 从下标找原子

[`dstz.math.matrix.func` 的 API](../../../../api/math/matrix/func.md)

## 把向量下标还原成候选项 {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · 查看原理和参数](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

调试质量向量时，先取出非零项的下标。示例中 `5` 对应位置 `0` 和 `2`，
如果框架是 `['A', 'B', 'C']`，这项就属于集合 `{'A', 'C'}`。
若要还原整个分布，直接把向量和原框架交给 `from_mass_vector`。

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
