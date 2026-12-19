# Inferir distribuciones de grados con una base de reglas de creencia

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Convertir un valor medido en grados de coincidencia para cada nivel {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · Ver principio y parámetros](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Cada atributo usa sus propios valores de referencia en orden ascendente. En el ejemplo, 70 está entre 60 y 100,
con grados de coincidencia de 0.75 y 0.25 para los niveles medio y alto, respectivamente. Elige la columna correspondiente según el antecedente de la regla.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Comprobar qué reglas activa la entrada actual {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · Ver principio y parámetros](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Cada fila es una regla y cada columna es el grado de coincidencia de una entrada con un antecedente de esa regla.
En el ejemplo, el peso de la segunda regla se reduce a la mitad y la proporción de activación pasa de 3 a 2 a 3 a 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Inferir una distribución de grados a partir de varias reglas de creencia {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · Ver principio y parámetros](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Las reglas se alinean por filas y las columnas del consecuente se rellenan en el mismo orden de grados. En el ejemplo, las dos reglas tienen la misma activación
y la mitad de la creencia de la primera regla no está asignada. La última entrada de la salida es la parte que sigue sin asignarse a ningún grado tras la combinación.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
