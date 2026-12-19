# Usar operadores de padrões para fundir evidência e inferir classificações

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Fundir um grupo de relatórios pela ordem das fontes {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

Mapeie primeiro todas as fontes para o mesmo espaço de acontecimentos. Com a interseção de conjuntos, B no exemplo entra em conflito com A,
pelo que toda a massa restante vai para A. O operador não precisa de ser comutativo nem associativo; o terceiro relatório
é combinado com o resultado já normalizado dos dois primeiros.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Escolher uma regra de decisão para o mesmo resultado de fusão {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

Para evidência de conjuntos, decide por predefinição pela probabilidade de aposta máxima; o exemplo usa `criterion` para mudar para a crença máxima.
Para evidência de grafos de ordenação, passe `ranking_pattern` e `ranking_decision` separadamente.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Descobrir quais candidatos um valor observado consegue distinguir {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Cada item tem como limites o seu mínimo e máximo. No exemplo abaixo, a pontuação 2 aparece duas vezes e ambas
atingem A e B ao mesmo tempo, pelo que o grupo formado pelos dois acumula duas vezes. Os valores que atingem todos os itens são ignorados segundo o algoritmo 2.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Converter vários conjuntos de pontuações numa ordem parcial com massas {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

Os três grupos singulares do exemplo geram a mesma cadeia, acumulando 7 vezes. As 2 vezes em que A e B se combinam
dão duas arestas que apontam ambas para C. Pode usar `score_interval_counts` para ver primeiro as frequências de cada grupo.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Fundir ordenações com divergências de direção {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

Duas figuras apoiam A antes de B e uma figura apoia a direção inversa; contadas em conjunto, ficam as arestas de A para B.
Em `pattern_fusion` passam-se apenas dois grafos de cada vez, e cada ronda devolve um grafo simples, pelo que as votações anteriores se reiniciam.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Extrair ordenações locais suportadas pela evidência {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

Se A e B estão ambos antes de C mas não é possível comparar A e B, o exemplo conserva os dois caminhos.
Quando vários grafos são ótimos em simultâneo, chame primeiro `ranking_pattern` em conjunto; os itens isolados não dão ordenação.
Também para um único grafo vencedor se filtra por origem e destino, evitando que arestas partilhadas por caminhos diferentes formem atalhos.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Distinguir um grafo sem arestas de um grafo vazio {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

Se o grafo ainda tiver vértices, a fusão genérica conserva-o. O escalar 0 também é um acontecimento válido.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Excluir acontecimentos de massa nula antes da fusão ou da decisão {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Verifique primeiro toda a distribuição, para que a entrada inválida não seja cancelada mais tarde ao acumular produtos.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Encontrar o último passo dos caminhos mais longos empatados {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Propaga as distâncias pela ordem topológica. Se um vértice puder ser alcançado por várias rotas de igual comprimento, conserva todos os predecessores ótimos.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Remover atalhos que atravessam itens intermédios {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · Ver princípio e parâmetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

Se já existe um caminho de A para B e de B para C, a aresta direta para C é removida. Calcule primeiro a distância máxima
a partir de cada origem pela ordem topológica e depois percorra de trás para a frente a partir do destino, evitando enumerar todos os caminhos.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
