# Calcular soporte y ordenaciones para evidencia de permutaciones

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Sumar la masa de los grupos candidatos después de ignorar el orden {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

Dos clasificaciones solo intercambian la posición de A y B; tras combinarlas, toda la masa cae en el mismo conjunto.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Cuantificar el efecto de una inversión sobre una clasificación {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B seguido de A y A seguido de B comparten todos los miembros, así que la plausibilidad de soporte es 1. Las dos clasificaciones tienen un orden relativo en conflicto,
y la plausibilidad de coherencia de orden es 0. La masa solo cuenta para esta última cuando los miembros comunes no están vacíos y las proyecciones de ambos lados coinciden.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Comparar el orden de ambos lados y comprobar la masa de conflicto {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

Por defecto combina en orden izquierdo y normaliza sobre los eventos no vacíos. Con `normalize=False` se puede leer el conflicto en la clave de tupla vacía.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Estimar una distribución de clasificaciones a partir de varias rondas de puntuaciones {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Pasa las puntuaciones repetidas de un evaluador para cada candidato. En el ejemplo, A y B tienen puntuaciones fijas y C solo tiene una,
así que todas las muestras clasifican a A seguido de B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Combinar fuentes de puntuaciones con coberturas distintas {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Enumera los resultados de `sample_rankings` de cada fuente en el orden de entrada. En el ejemplo, ambas partes tienen puntuaciones estables
y la fuente que cubre todos los candidatos obtiene una puntuación mayor. Su único candidato común es A, así que al final solo se conserva A.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Obtener probabilidades de candidatos a partir de clasificaciones opuestas {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

A clasificado en primer lugar tiene masa 0.6 y en segundo lugar masa 0.4. Al repartir con pesos 0.7 y 0.3 se obtiene 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Verificar que una distribución se puede usar en cálculos de probabilidad {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

Tras pasar la evidencia, la función comprueba uno por uno las permutaciones, la masa del evento vacío y la masa total.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Comprobar la proporción que recibe cada posición {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · Ver principio y parámetros](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

En una clasificación de dos elementos, la primera posición recibe directamente la proporción de preferencia dada. La clasificación de un solo elemento siempre recibe toda la masa.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
