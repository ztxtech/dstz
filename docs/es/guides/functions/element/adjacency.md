# Codificar y recuperar permutaciones con matrices de adyacencia

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Registrar una ordenación parcial en un marco fijo {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

Todas las ordenaciones comparten el mismo orden de filas y columnas. En el ejemplo, B precede a A, así que la fila dos, columna uno es 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Restaurar una ordenación a partir de una matriz de adyacencia {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Pase las etiquetas en el orden de filas y columnas usado al codificar. Si la matriz tiene un solo nodo activo, la decodificación da una permutación de un elemento.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Filtrar codificaciones de permutación no válidas {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

En el ejemplo ambos elementos aparecen pero no están conectados, así que no se puede determinar su orden. Cuando se necesita el motivo concreto, llame directamente a la función de decodificación.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Eliminar candidatos intermedios de una ordenación {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

Tras seleccionar el primer y el tercer elemento, la nueva matriz los conecta directamente en la fila uno, columna tres.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Distinguir misma pertenencia de mismo orden {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

En el ejemplo ambos miembros aparecen en la ordenación original, pero en orden inverso. Pase `ordered=False` para comprobar solo la pertenencia.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Decidir qué ordenación siguen los candidatos comunes {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

El lado izquierdo pone A antes que C y el derecho invierte el orden. La intersección por la derecha da C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comprobar las etiquetas de una permutación {#usage-dstz.element.adjacency._labels}

[`_labels` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Pase un elemento focal de permutación a esta función para leer su orden original. El marco se comprueba con las mismas reglas.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Leer las entradas brutas de una matriz discreta {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · Ver principio y parámetros](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Compruebe primero los valores brutos antes de extraer las aristas, para evitar redondear valores fraccionarios y clasificar erróneamente un camino como válido.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
