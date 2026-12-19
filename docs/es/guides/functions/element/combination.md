# Generar conjuntos y subconjuntos

[`dstz.element.combination` API](../../../api/element/combination.md)

## Unificar registros que usan escalares y conjuntos unitarios {#usage-dstz.element.combination.focal_set}

[`focal_set` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination.focal_set)

Distintas fuentes de datos pueden escribir el mismo color como cadena o como conjunto unitario; unifica la representación antes de agregar la masa.
El ejemplo confirma que red se convierte en un conjunto con un solo color.
Si aparece una permutación, decide primero si se descarta el orden y convierte después de forma explícita.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## Distinguir candidatos pendientes de resolver de eventos que se cumplen a la vez {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination.ternary_features)

Fija el orden de las proposiciones y genera las características de vértices elemento focal a elemento focal. Si se sabe que A y B se cumplen a la vez, asigna 1 a ambos directamente.
El registro siguiente indica que A y B aún están por resolver, mientras que C ya está excluido.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## Construir una tabla de verdad ternaria completa {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

Fija primero el orden de las proposiciones y empareja después cada fila codificada con las proposiciones una a una. Dos comprobaciones dan nueve registros, incluidos ambos detectados, ambos excluidos y los casos en que alguna comprobación resulta semiverdadera.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## Comprobar cuántos estados contiene cada elemento focal en la distribución de máxima entropía {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

Fija el tamaño del marco y, posición por posición, excluye −1 y conserva los átomos correspondientes a 0 y 1.
Con dos átomos hay cinco códigos de igual masa, tres de los cuales se proyectan al mismo conjunto de dos elementos.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## Preparar etiquetas de letras para cálculos manuales pequeños {#usage-dstz.element.combination.simple_space}

[`simple_space` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination.simple_space)

Al trabajar con tres hipótesis mutuamente excluyentes, basta pasar el número de hipótesis para obtener etiquetas fáciles de escribir.
El ejemplo ordena antes de mostrar A, B, C; el conjunto original no tiene orden fijo.
Si se usan como índices de vectores, guarda este orden ya ordenado.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## Enumerar los eventos candidatos, incluido el conjunto vacío {#usage-dstz.element.combination.powerset}

[`powerset` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination.powerset)

Al comprobar el conflicto producido por una combinación, coloca dos átomos en el mismo marco y activa la opción del conjunto vacío.
En el ejemplo, las cuatro entradas son, en orden, el conjunto vacío, solo A, el conjunto formado por ambos y solo B.
La primera entrada se muestra como tupla vacía solo para ordenar; el elemento focal sigue guardando un conjunto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Diagnosticar el envoltorio repetido de los miembros de un subconjunto {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · Ver principio y parámetros](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

Cuando se mezclan átomos creados a mano con elementos generados por las utilidades, conviene revisar los valores intermedios antes de formar los subconjuntos.
En el ejemplo, A pierde una capa de envoltorio y B se conserva tal cual, de modo que el conjunto construido después puede compararse directamente con las etiquetas originales.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
