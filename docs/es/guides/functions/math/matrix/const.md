# Construir matrices de transformación

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Extender la transformación de un solo átomo a todo el marco {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · Ver principio y parámetros](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

Cuando se tiene una matriz base que procesa un solo átomo, se pasa a `n` el número de átomos del marco. El ejemplo extiende `QFRM`
a dos átomos y obtiene cuatro filas y cuatro columnas; la segunda fila selecciona los subconjuntos 1 y 3.
Si solo se necesita la matriz estándar de la función de comunalidad, se puede usar directamente `get_qfrm`.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## Ver qué masas se suman al hacer la conjunción {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · Ver principio y parámetros](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Empieza comprobando la matriz de un solo átomo. Los dos 1 de la primera fila suman la masa del conjunto vacío y la del conjunto de un elemento;
la segunda fila toma solo el conjunto de un elemento. Para hacer la conjunción en `matrix_rule`, pasa la matriz que corresponde al número de átomos del marco.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Comprobar si la suma de subconjuntos usada para la disyuntiva incluye el conjunto vacío {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · Ver principio y parámetros](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

Cuando haya que verificar la disyuntiva término a término, genera la matriz con `get_bfrm`. En el ejemplo, la primera fila toma solo la masa del conjunto vacío
y la segunda suma las dos posiciones. Si se necesita la función de creencia, que excluye el conjunto vacío, se usa `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
