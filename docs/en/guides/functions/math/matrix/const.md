# Construct transformation matrices

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Extend the transform for one atom to the entire frame {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · View principle and parameters](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

When you have a base matrix for a single atom, pass the number of atoms in
the frame as `n`. The example extends `QFRM` to two atoms, producing four
rows and four columns; the second row selects subsets 1 and 3. When you only
need the standard commonality function matrix, use `get_qfrm` directly.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## See which masses get added together under conjunction {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · View principle and parameters](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Start by inspecting the matrix for one atom. The two 1s in the first row add
the masses of the empty set and the singleton; the second row takes only the
singleton. To perform conjunction in `matrix_rule`, pass the matrix matching
the number of atoms in the frame.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Check whether subset sums used for disjunction include the empty set {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · View principle and parameters](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

When you need to verify disjunction term by term, generate the matrix with
`get_bfrm`. In the example, the first row takes only the empty-set mass, and
the second row adds the two entries. If you want the belief function, which
excludes the empty set, use `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
