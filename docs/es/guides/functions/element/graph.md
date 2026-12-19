# Construir y fusionar grafos dirigidos

[`dstz.element.graph` API](../../../api/element/graph.md)

## Registrar relaciones entre candidatos con aristas dirigidas {#usage-dstz.element.graph.Graph}

[`Graph` · Ver principio y parámetros](../../../api/element/graph.md#dstz.element.graph.Graph)

Si una observación incluye a la vez relaciones de precedencia y candidatos sin arista que los conecte, reúne por separado todos los vértices y las aristas dirigidas conocidas.
En el ejemplo solo hay una arista, pero los tres vértices están en el grafo.
Tras envolver el grafo como elemento, se puede asignar masa a todo el grafo.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## Comprobar si se conservan los vértices sin aristas {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · Ver principio y parámetros](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

Antes de construir un grafo a partir de una lista de aristas, prepara una lista completa de vértices, sobre todo si hay nodos que no aparecen en la lista de aristas.
El ejemplo solo conecta a con b; al comprobar el conjunto de vértices se obtiene `True`, lo que muestra que c también se guardó.
También se puede usar `features` para registrar el juicio de cada vértice por separado. En el segundo grafo, A tiene valor `0`,
B tiene valor `0.25` y C no está registrado. Leer A devuelve `0`, que se distingue de la ausencia de C.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## Convertir pasos de operación en dependencias adyacentes {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · Ver principio y parámetros](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

Cuando se conoce el orden de los pasos, pasa nombres de paso distintos en orden de ejecución.
El ejemplo confirma que primero a y luego b equivale a una arista dirigida de a a b.
Si los nombres de paso tienen varios caracteres, pásalos en una lista para evitar que se separen carácter por carácter.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## Encontrar direcciones coincidentes en dos flujos de trabajo {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · Ver principio y parámetros](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

Antes de comparar flujos de trabajo, unifica los nombres de paso y luego toma la intersección de los dos grafos.
En el ejemplo ambos lados tienen a y b, pero la dirección de conexión es opuesta, así que el resultado es igual al grafo sin aristas con solo esos dos vértices.
Para determinar si no hay ningún paso común, hay que comprobar el conjunto de vértices.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## Reunir los pasos que aparecen en varios registros {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · Ver principio y parámetros](../../../api/element/graph.md#dstz.element.graph.Graph.union)

Al organizar dos flujos de trabajo parciales, coloca en grafos distintos los vértices y aristas observados por cada uno y luego toma su unión.
En el ejemplo se conservan los dos vértices aislados, y el resultado es igual al grafo que contiene solo a y b.
Si además hay que inferir relaciones de precedencia, se necesitan evidencias adicionales para añadir aristas.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comparar juicios distintos sobre un mismo vértice en dos grafos {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · Ver principio y parámetros](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

Al llamar a la intersección o la unión de grafos, pasa una regla para tratar los valores de ambos lados. Un valor que aparece en un solo lado se conserva directamente,
y un vértice sin valor asignado en ninguno de los dos lados sigue ausente.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
