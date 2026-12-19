# Trouver les atomes par indice

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Restaurer un indice de vecteur en candidats {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · Voir le principe et les paramètres](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

Lors du débogage d'un vecteur de masse, extrayez d'abord les indices des entrées non nulles. Dans l'exemple, `5` correspond aux positions `0` et `2` ;
si le cadre est `['A', 'B', 'C']`, cette entrée appartient à l'ensemble `{'A', 'C'}`.
Pour restaurer toute la distribution, passez directement le vecteur et le cadre d'origine à `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
