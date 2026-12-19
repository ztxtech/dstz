# Построение матриц преобразований

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Расширить преобразование одного атома на всю рамку {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · Принцип и параметры](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

Когда есть базовая матрица для одного атома, передайте число атомов рамки в `n`. В примере `QFRM` расширяется до двух атомов и даёт матрицу четыре на четыре; вторая строка выбирает подмножества с номерами 1 и 3.
Если нужна только стандартная матрица функции общности, можно сразу использовать `get_qfrm`.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## Понять, какие массы складываются при конъюнкции {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · Принцип и параметры](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Начните проверять матрицу с одного атома. Две единицы в первой строке сложат массы пустого и одноэлементного множеств,
а вторая строка берёт только одноэлементное множество. Чтобы выполнить конъюнкцию в `matrix_rule`, передайте матрицу, соответствующую числу атомов рамки.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Проверить, включает ли сумма по подмножествам для дизъюнкции пустое множество {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · Принцип и параметры](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

Когда дизъюнкцию нужно сверить по членам, постройте матрицу с помощью `get_bfrm`. В примере первая строка берёт только массу пустого множества,
а вторая складывает две позиции. Если нужна функция доверия без пустого множества, используйте `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
