# Conservar el orden de los candidatos

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## Enumerar todas las clasificaciones no vacías de dos candidatos {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · Ver principio y parámetros](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

Cuando haya que considerar a la vez los casos de elegir solo uno y de elegir dos, pasa dos candidatos y conserva la configuración predeterminada.
El ejemplo enumera cuatro resultados, en los que A primero y B primero cuentan como casos distintos.
Si además hay que representar conflicto, se puede activar la opción de permutación vacía.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Filtrar los candidatos comunes según el orden de la lista principal {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · Ver principio y parámetros](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Coloca a la izquierda la lista cuyo orden hay que conservar; la otra lista solo sirve para filtrar.
En el primer ejemplo, 3 sigue antes que 2; en el segundo, los dos 1 se eliminan porque el lado derecho no los incluye.
Si se intercambian las dos listas, el orden conservado puede cambiar.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Combinar dos clasificaciones e identificar elementos empatados {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · Ver principio y parámetros](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

Ambas clasificaciones deben leerse repetidamente, así que convierte primero los iteradores de un solo uso en tuplas.
En el primer ejemplo, la posición combinada de c es anterior a la de b, por lo que solo hay un resultado.
En el segundo, a y b empatan y se obtienen dos candidatos de un solo elemento; al repartir la masa hay que considerar ambos resultados.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comprobar el orden de las etiquetas antes de expandir las permutaciones {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · Ver principio y parámetros](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

Cuando una clasificación mezcla elementos envueltos y etiquetas originales, comprueba si los miembros que se pasan al constructor de permutaciones ya están desempaquetados.
El ejemplo lee B, A, lo que indica que el primer elemento sigue delante tras quitar el envoltorio.
Si la entrada ya es un conjunto, no es posible recuperar a partir de ella la clasificación original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Rastrear los múltiples resultados que produce un empate de posición {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · Ver principio y parámetros](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

Al depurar la intersección por código de orden, puedes usar dos clasificaciones de colores completamente inversas para activar el paso interno de agrupación.
Rojo y azul caen ambos en el código de posición 1; como el mismo grupo elige un solo color cada vez, la llamada externa obtiene dos tuplas de un solo elemento.
Este paso ocurre dentro de la función; puedes comprobar el efecto de agrupación a partir de los órdenes candidatos devueltos.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
