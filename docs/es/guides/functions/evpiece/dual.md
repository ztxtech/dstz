# Combinar evidencia de conjuntos, permutaciones y grafos

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Combinar dos informes con una operación de conjuntos personalizada {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

Cuando ya hay una regla que procesa dos conjuntos, comprueba primero que cada vez dé un solo resultado.
En el ejemplo se une consigo mismo el mismo informe que solo apoya a A; el resultado es igual al informe original, así que la salida es True.
Si la operación puede dar el conjunto vacío, después hay que decidir por separado qué hacer con su masa.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Decidir sobre la parte compatible de dos informes independientes {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

Alinea primero las clases de los dos informes y comprueba después cuánta masa es mutuamente excluyente.
En el ejemplo, el conflicto directo entre A y B ocupa 0.4 y el 0.6 restante sirve de denominador,
de modo que el apoyo individual de A pasa de 0.4 a aproximadamente 0.667. Si además hay que analizar el conflicto, conserva primero el resultado conjuntivo sin normalizar.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Conservar las clases posibles que apoya al menos una fuente {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

Cuando solo se sabe que al menos uno de los dos informes es fiable, se puede tomar la unión de cada par de conjuntos candidatos.
En el ejemplo, cada lado tiene dos puntos con igual peso; las cuatro combinaciones ocupan 0.25 cada una y solo cuando ambos lados eligen B queda el punto B.
Los otros tres términos siguen siendo eventos compuestos; no se puede asignar toda la masa de cada uno a una sola de las clases.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Conservar la parte de contradicción al combinar informes {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

Para comparar si dos observaciones coinciden, conserva todas las intersecciones y mira primero el conjunto vacío de la salida.
En el ejemplo, los dos informes dan 0.5 a A y 0.5 a B, respectivamente; este par aporta un conflicto de 0.25
y los otros tres términos valen 0.25 cada uno. Cuando haya que descartar el conflicto para decidir, normaliza la parte no vacía.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Extraer la estructura que comparten dos grafos de relaciones {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

Unifica primero los identificadores de nodos y la dirección de las aristas; por defecto la intersección de grafos conserva los vértices y aristas comunes a ambas partes.
En el ejemplo, los dos grafos solo tienen el vértice a y ninguna arista; el resultado de la combinación sigue siendo igual al grafo original, así que devuelve True.
Si además interesa saber cuánta masa de los dos informes cae en el caso sin vértices comunes, se puede desactivar la normalización.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Filtrar según la primera clasificación las opciones comunes a ambas partes {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Coloca la clasificación fiable a la izquierda; la derecha solo aporta la lista de admitidos.
En el ejemplo, 1 se descarta, 3 sigue por delante de 2 y la única permutación que se conserva obtiene 1.0.
Si se usa el orden de la derecha, el orden de las dos opciones se invierte.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Filtrar opciones con una lista antigua y conservar la clasificación nueva {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Coloca a la izquierda la lista antigua y a la derecha la clasificación más reciente, cada clasificación representada por una tupla ordenada.
En el ejemplo, las dos listas tienen los mismos miembros en orden inverso; el resultado es igual a la clasificación de la derecha, así que la comparación es True.
Si se quiere conservar la clasificación antigua, se usa la regla de intersección izquierda.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Tratar opciones cuyo orden entra en conflicto entre dos clasificaciones {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

Cuando las dos clasificaciones deben participar en la ordenación, se usan tuplas para conservar las posiciones originales. El primer ejemplo ordena para mostrar los miembros:
los resultados que contienen b y c ocupan aproximadamente 0.783; para ver el orden real hay que leer directamente la tupla.
En el segundo ejemplo las dos clasificaciones son exactamente inversas: a y b tienen el mismo código de posición, cada uno forma un candidato y se reparten 0.5.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Restar el conflicto de un resultado de combinación y redistribuir la masa {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · Ver principio y parámetros](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

Si hay que conservar el conflicto original para analizarlo, anota primero la masa de la clave vacía y luego pasa una clave vacía del mismo tipo que los elementos focales.
En el ejemplo, tras eliminar 0.75 solo queda A, y el 0.25 original se normaliza a 1.0.
Esta operación modifica directamente la tabla recibida; después ya no se puede leer de la tabla el conflicto original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
