# Build and merge directed graphs

[`dstz.element.graph` API](../../../api/element/graph.md)

## Record relations between candidates with directed edges {#usage-dstz.element.graph.Graph}

[`Graph` · View principle and parameters](../../../api/element/graph.md#dstz.element.graph.Graph)

If an observation includes both precedence relations and candidates with no connecting edge, collect all vertices and the known directed edges separately.
In the example there is only one edge, yet all three vertices are in the graph.
After wrapping the graph as an element, mass can be assigned to the entire graph.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## Check whether vertices without edges are preserved {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · View principle and parameters](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

Before building a graph from an edge list, prepare a complete vertex list, especially listing nodes that do not appear in the edge list.
The example connects only a to b; checking the vertex set still returns `True`, showing that c was also stored.
The `features` argument can also record a judgment for each vertex separately. In the second graph, A has value `0`,
B has value `0.25`, and C is not recorded. Reading A returns `0`, which is distinguishable from missing C.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## Turn operational steps into adjacent dependencies {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · View principle and parameters](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

When the step order is known, pass distinct step names in execution order.
The example confirms that a followed by b is equivalent to one edge directed from a to b.
For step names containing multiple characters, pass a list to avoid splitting them into individual characters.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## Find directions that agree in two workflows {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · View principle and parameters](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

Normalize step names before comparing workflows, then intersect the two graphs.
In the example both sides contain a and b, but their connecting directions are reversed, so the result equals the edgeless graph containing only those two vertices.
Check the vertex set to determine whether there are no common steps at all.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## Collect steps appearing in multiple records {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · View principle and parameters](../../../api/element/graph.md#dstz.element.graph.Graph.union)

When organizing two partial workflows, put the vertices and edges observed by each into separate graphs, then take their union.
Both isolated vertices are preserved in the example, and the result equals the graph containing only a and b.
Inferring precedence relations still requires additional evidence to add edges.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Compare different judgments for the same vertex in two graphs {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · View principle and parameters](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

Pass a rule for handling values from both sides when calling graph intersection or union. A value appearing on only one side is retained directly,
and a vertex with no assigned value on either side remains missing.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
