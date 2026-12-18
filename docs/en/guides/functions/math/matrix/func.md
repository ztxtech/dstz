# Find atoms by index

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Decode a vector index into candidate items {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · View principle and parameters](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

When debugging a mass vector, first extract the indices of nonzero entries. In the example, `5` corresponds to positions `0` and `2`; if the frame is `['A', 'B', 'C']`, that entry belongs to the set `{'A', 'C'}`. To decode the entire distribution, pass the vector and original frame directly to `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
