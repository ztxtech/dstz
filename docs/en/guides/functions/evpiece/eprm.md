# Use pattern operators to fuse evidence and infer rankings

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Fuse a group of reports in source order {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

First map all sources to the same event space. With set intersection, B in the example conflicts with A,
so all remaining mass goes to A. The operator need not be commutative or associative; the third report
is combined with the already normalized result of the first two.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Choose a decision rule for the same fused result {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

For set evidence, the default decision uses maximum pignistic probability; the example uses `criterion` to switch to maximum belief.
For ranking-graph evidence, pass `ranking_pattern` and `ranking_decision` respectively.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Find out which candidates an observation can distinguish {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Each item uses its own minimum and maximum as its interval bounds. In the example below, score 2 occurs twice, and both occurrences
hit A and B at the same time, so the group consisting of the two accumulates twice. Values that hit all items are skipped per Algorithm 2.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Turn several sets of scores into a mass-bearing partial order {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

In the example, the three singleton groups generate the same chain, accumulating 7. Pooling A and B accounts for 2
and yields two edges both pointing to C. You can first inspect the group frequencies with `score_interval_counts`.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Merge rankings that disagree in direction {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

If two graphs support A before B and one supports the reverse direction, counting them together leaves the edge A to B.
In `pattern_fusion` only two graphs are passed at a time, and each round outputs a simple graph, so the vote counts of earlier rounds reset to zero.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Extract the local orders supported by evidence {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

If A and B both precede C but cannot be compared with each other, the example keeps two paths.
When several graphs are tied as optimal, first call `ranking_pattern` on them together; isolated items yield no order.
For a single winning graph, paths are also filtered by start and end, avoiding shared edges from different paths forming a shortcut.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Distinguish a graph with no edges from an empty graph {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

If the graph still has vertices, generic fusion keeps it. The scalar 0 is also a valid event.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Exclude zero-mass events before fusion or decision {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Check the whole distribution first, so that invalid input is not canceled out later while accumulating products.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Find the last step of tied longest paths {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Propagate distances in topological order. If a vertex can be reached along several equal-length routes, keep all optimal predecessors.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Remove shortcuts that jump across intermediate items {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · View principle and parameters](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

If a path A → B → C already exists, the direct edge to C is removed. First compute the maximum distance from each start
in topological order, then trace back from the ends, avoiding enumeration of all paths.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
