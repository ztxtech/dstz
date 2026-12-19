# Manejar fuentes duplicadas

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Extraer factores de apoyo simple de una sola pieza de evidencia {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · Ver principio y parámetros](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

Cuando se quiere comparar el apoyo que dos fuentes dan a una misma proposición, elige primero un marco común y comprueba que la masa del conjunto total es positiva.
En el ejemplo, el peso canónico de A es 0.25, correspondiente a un factor que da a A un apoyo de 0.75.
Al guardar el resultado de la descomposición hay que guardar también el marco; mirar solo las claves devueltas omitiría a B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Restaurar la asignación de masa original a partir de pesos guardados {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · Ver principio y parámetros](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

Al leer un resultado de descomposición, pasa junto con él el marco completo original. En el ejemplo, una tabla de pesos vacía da 1.0 por entero al conjunto total,
lo que significa que no hay sesgo hacia ninguna categoría individual. Al añadir el peso 0.25 de A, A obtiene por sí solo 0.75;
este ejemplo sirve para comprobar si al guardar se escribió por error la masa de apoyo como peso.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Combinar informes que pueden citar la misma observación más de una vez {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · Ver principio y parámetros](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

Cuando dos informes pueden reutilizar la misma observación, comprueba primero que ambos conservan masa positiva sobre el mismo conjunto total.
El ejemplo pasa dos veces el mismo informe y el resultado es igual al informe original, así que la comparación da True.
Si además se va a decidir con este resultado, comprueba primero si el resultado de la conjunción conserva masa en el conjunto vacío.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
