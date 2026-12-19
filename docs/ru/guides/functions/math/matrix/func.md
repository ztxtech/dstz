# Поиск атомов по индексу

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Восстановление элементов-кандидатов по индексу вектора {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · Принцип и параметры](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

При отладке вектора масс сначала извлекаются индексы ненулевых элементов. В примере `5` соответствует позициям `0` и `2`; если рамка равна `['A', 'B', 'C']`, этот элемент принадлежит множеству `{'A', 'C'}`. Чтобы восстановить всё распределение, передайте вектор и исходную рамку прямо в `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
