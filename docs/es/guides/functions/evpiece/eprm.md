# Usar operadores de patrones para fusionar evidencia e inferir ordenaciones

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Fusionar un grupo de informes en el orden de las fuentes {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

Asigne primero todas las fuentes al mismo espacio de eventos. Con intersección de conjuntos, B del ejemplo entra en conflicto con A,
así que toda la masa restante pasa a A. El operador no necesita ser conmutativo ni asociativo; el tercer informe
se combina con el resultado ya normalizado de los dos primeros.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Elegir una regla de decisión para el mismo resultado fusionado {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

Para evidencia de conjuntos, la decisión predeterminada usa la máxima probabilidad pignística; el ejemplo usa `criterion` para cambiar a máxima creencia.
Para evidencia de grafos de ordenación, pase `ranking_pattern` y `ranking_decision` respectivamente.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Averiguar qué candidatos puede distinguir una observación {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Cada elemento usa su propio mínimo y máximo como límites del intervalo. En el ejemplo siguiente, la puntuación 2 aparece dos veces y ambas apariciones
alcanzan a A y B a la vez, así que el grupo formado por los dos acumula dos. Los valores que alcanzan todos los elementos se omiten según el algoritmo 2.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Convertir varios conjuntos de puntuaciones en un orden parcial con masa {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

En el ejemplo, los tres grupos singulares generan la misma cadena, que acumula 7. La fusión de A y B aporta 2
y produce dos aristas que apuntan a C. Puede inspeccionar primero las frecuencias de los grupos con `score_interval_counts`.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Fusionar ordenaciones que discrepan en la dirección {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

Si dos grafos apoyan que A va antes que B y uno apoya la dirección inversa, al contarlos juntos se conserva la arista de A a B.
En `pattern_fusion` solo se pasan dos grafos cada vez y cada ronda produce un grafo simple, por lo que los votos de rondas anteriores se ponen a cero.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Extraer las ordenaciones locales respaldadas por la evidencia {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

Si A y B preceden a C pero no se pueden comparar entre sí, el ejemplo conserva dos caminos.
Cuando varios grafos empatan como óptimos, llame primero a `ranking_pattern` con todos ellos; los elementos aislados no aportan ordenación.
Para un único grafo ganador también se filtran los caminos por inicio y fin, evitando que aristas compartidas de caminos distintos formen un atajo.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Distinguir un grafo sin aristas de un grafo vacío {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

Si el grafo aún tiene vértices, la fusión genérica lo conserva. El escalar 0 también es un evento válido.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Excluir eventos de masa cero antes de la fusión o de la decisión {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Compruebe primero toda la distribución, para que una entrada inválida no se cancele después al acumular productos.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Encontrar el último paso de caminos más largos empatados {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Propagación de distancias en orden topológico. Si un vértice puede alcanzarse por varias rutas de igual longitud, se conservan todos los predecesores óptimos.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Eliminar atajos que saltan elementos intermedios {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · Ver principio y parámetros](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

Si ya existe un camino A → B → C, se elimina la arista directa hacia C. Primero se calcula la distancia máxima desde cada inicio
en orden topológico y luego se retrocede desde los finales, evitando enumerar todos los caminos.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
