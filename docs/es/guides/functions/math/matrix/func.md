# Encontrar átomos por índice

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Convertir un índice de vector en candidatos {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · Ver principio y parámetros](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

Al depurar un vector de masa, primero extrae los índices de las entradas no nulas. En el ejemplo, `5` corresponde a las posiciones `0` y `2`; si el marco es `['A', 'B', 'C']`, esa entrada pertenece al conjunto `{'A', 'C'}`. Para reconstruir toda la distribución, pasa directamente el vector y el marco original a `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
