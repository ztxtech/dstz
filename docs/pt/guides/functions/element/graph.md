# Construir e fundir grafos dirigidos

[`dstz.element.graph` API](../../../api/element/graph.md)

## Registar relações entre candidatos com arestas dirigidas {#usage-dstz.element.graph.Graph}

[`Graph` · Ver princípio e parâmetros](../../../api/element/graph.md#dstz.element.graph.Graph)

Se a observação incluir ao mesmo tempo relações de precedência e candidatos sem ligação, recolha separadamente todos os vértices e as arestas dirigidas conhecidas.
No exemplo há apenas uma aresta, mas os três vértices estão no grafo.
Depois de envolver o grafo num elemento, pode atribuir-se massa ao grafo inteiro.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## Verificar se se conservam os vértices sem arestas {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · Ver princípio e parâmetros](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

Antes de construir um grafo a partir da lista de arestas, prepare a lista completa de vértices, sobretudo os nós que não aparecem na lista de arestas.
No exemplo só se liga a a b, mas a verificação do conjunto de vértices devolve `True`, mostrando que c também foi conservado.
Também se podem registar julgamentos dos vértices com `features`. Na segunda construção, A tem o valor `0`,
B tem o valor `0.25` e C não tem registo. Ler A devolve `0`, o que se distingue de C ausente.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## Converter passos de uma operação em dependências entre passos adjacentes {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · Ver princípio e parâmetros](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

Quando a ordem dos passos é conhecida, passe os nomes dos passos, distintos entre si, pela ordem de execução.
O exemplo confirma que a antes de b equivale a uma aresta de a para b.
Quando os nomes dos passos têm vários caracteres, passe-os numa lista para evitar a divisão por caracteres.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## Encontrar as direções concordantes em dois fluxos de trabalho {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · Ver princípio e parâmetros](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

Antes de comparar os fluxos de trabalho, unifique os nomes dos passos e intersecte depois os dois grafos.
No exemplo, ambos os lados têm a e b, mas com sentidos de ligação opostos, por isso o resultado é igual ao grafo sem arestas com apenas dois vértices.
Para saber se não há nenhum passo comum, verifique o conjunto de vértices.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## Reunir os passos que aparecem em vários registos {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · Ver princípio e parâmetros](../../../api/element/graph.md#dstz.element.graph.Graph.union)

Ao organizar dois fluxos locais, coloque os vértices e arestas observados por cada um em grafos diferentes e tome depois a união.
No exemplo, os dois vértices isolados são conservados e o resultado é igual ao grafo com apenas a e b.
Se também for preciso inferir relações de precedência, são necessárias evidências adicionais para completar as arestas.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar julgamentos diferentes de dois grafos sobre o mesmo vértice {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · Ver princípio e parâmetros](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

Ao chamar a interseção ou a união de grafos, passe uma regra para tratar os valores dos dois lados. Valores que aparecem apenas uma vez são conservados diretamente,
e os vértices que nenhum dos lados valorizou continuam por omissão.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
