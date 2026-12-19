# Construir distribuciones de máxima entropía

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Construir una referencia de máxima entropía con reglas de eventos personalizadas {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · Ver principio y parámetros](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

Elige primero el espacio de átomos y decide después si los eventos distinguen el orden. El ejemplo genera dos conjuntos de un elemento y un conjunto compuesto con el conjunto potencia, tres eventos candidatos en total.
Cada conjunto de un elemento tiene un estado interno y el compuesto tiene tres, así que las masas son 0.2, 0.2 y 0.6 en ese orden.
Si solo se quiere restringir el rango de conteo de los estados internos, se puede pasar una función de filtrado; los eventos candidatos se conservan igualmente.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Calcular la cota superior de la entropía de Deng para un marco de discernimiento pequeño {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · Ver principio y parámetros](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

Para juzgar cuánto le falta a la entropía de Deng de una distribución para llegar a la cota superior, construye primero la referencia con el mismo número de átomos y calcula después la entropía de la referencia con deng_entropy.
Con dos átomos, el conjunto total contiene tres subconjuntos no vacíos, así que recibe una masa de 0.6 y los dos conjuntos de un elemento se reparten el 0.4 restante.
Con cero átomos se devuelve un mapa vacío; antes de comparar hay que confirmar que el marco tiene categorías disponibles.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Establecer una referencia de máxima entropía para eventos con orden {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · Ver principio y parámetros](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

Al comparar la entropía de permutaciones de un resultado de ordenación, genera la distribución de referencia según el número de átomos que pueden participar en la ordenación.
En el ejemplo, A antes de B y B antes de A ocupan 0.4 cada uno, y las dos permutaciones de un solo elemento ocupan 0.1 cada una.
Conserva el orden de la tupla al calcular la entropía de permutaciones; convertirlas en conjuntos combina los órdenes inversos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
