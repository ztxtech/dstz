# Sets, permutations, graphs, and numerical backends

Given the same three atoms A, B, and C, a set can express which members are present, a permutation can also express their order, and a graph can express branching and convergence. First determine what each focal element means, then choose the operation between focal elements, and finally decide how to handle an empty result.

## Each focal element has its own truth table

Two sensors monitor three switches, A, B, and C. The first record knows only that one of A and B is on; the second record confirms that both A and B are on. Both records rule out C. Writing only the switches involved as `{A, B}` would erase the distinction between the two records.

[![The “A or B” row has features (0, 0, −1) and mass 0.2. The “A and B” row has features (+1, +1, −1) and mass 0.8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

Under the balanced ternary convention in Section 2.4 of [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913), `−1` means false, `0` means half-true, and `1` means true. When all that is known is that a judgment has not reached `1`, it still has two possibilities, `0` and `−1`. The following example places the unresolved state from Table 2 and the simultaneous-occurrence state from equation (14) side by side.

| Record | A | B | C | Mass assigned to the whole record |
| --- | ---: | ---: | ---: | ---: |
| A, B unresolved | 0 | 0 | −1 | 0.2 |
| A, B both on | 1 | 1 | −1 | 0.8 |

In a random graph set, each row is one graph. The same vertex set is used here, while `features` records this row’s judgments. Changing the value at any vertex allows mass to be assigned to that graph independently. Vertices without observations may omit their features, whereas an explicit `0` has its own meaning.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` converts set-valued focal elements according to the transferable belief model (TBM). The member of a singleton focal element receives `1`, each member of a multi-element focal element receives `0`, and the remaining propositions in the frame receive `−1`. To express “simultaneous occurrence,” give the row directly as in `both`.

The first row of equation (14) in the paper also leaves C as half-true, with code `(0, 0, 0)`. Projecting that row and the second row onto sets shows that the mass `0.2` is assigned to `{A, B, C}`.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

Graph intersection determines which vertices and edges are retained. How two judgments on a common vertex are combined is specified by `feature_rule`. For this example only, the rule takes the smaller of the two judgments. Intersecting the first and second records leaves intermediate values for A and B. `graph_rule` sums the masses of identical results.

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

The operation receives a vertex, a left value, and a right value, so different vertices may have different rules. To choose rules by focal element, read the `features` of both graphs inside the `operation` passed to `graph_rule`, then call graph intersection or union. If both sides provide different values and no rule is specified, `ValueError` is raised. When only one side provides a value, that value is kept if the vertex remains in the result.

Floating-point features can record continuous measurements. If the observation itself is an interval whose lower and upper endpoints are both uncertain, integrate densities over [interval focal elements](evidence.md#interval-evidence).

### Computing likelihood from ternary records

In Table 5 of the paper, A and B indicate the detection of cracks and coating defects, respectively. Both fields of each detection record use `1`, `−1`, and `0` to mean detected, ruled out, and pending. Each row has its own probability. To compute the likelihood of a crack, collect the fields whose values are `0` or `1` in each row into a set, then sum probabilities for identical sets.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

The last three rows all retain A and B, for a total mass of `0.85`. Adding the `0.10` that retains only A gives `Pl(A) = 0.95`. This step combines three kinds of records into one set; when detecting versus pending status must be distinguished, the original `records` remain available.

The same batch of records can also be used to check the ternary prefix code in Table 6. Compute the average code length from each row’s occurrence probability, in ternary digits per record. Dividing Shannon entropy in bits by `log₂ 3` gives entropy in the same unit.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## Let focal elements determine how to intersect

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

Graph intersection retains common vertices and common edges. The first graph lacks the edge `A → C`, so only two isolated vertices remain after intersection. Left intersection of permutations, by contrast, filters out B and makes A and C adjacent in the result. This difference means the two kinds of intersection cannot be substituted for one another.

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

1. **How do two focal elements combine?** `combine_focals` passes the raw values of two focal elements to `operation`, obtaining one result for each pair. The example above uses `Graph.intersection` to compute graph intersection.
2. **How do two masses merge?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) multiplies the masses of each pair of focal elements, then sums the products for identical results. To change how masses are combined, write a separate mass-calculation function.

A pair of permutations may produce several candidate orders, and `wang_orthogonal_rule` divides the product of that pair’s masses equally among the candidates. `graph_rule` normalizes by default by the sum of masses of nonempty graphs; pass `normalize=False` to retain conflict. A graph with any vertices remaining is not empty.

## Representing permutations with adjacency matrices

Diagonal entries record which items appeared, while off-diagonal entries connect only adjacent pairs. If B is removed from `A → B → C`, the permutation still implies that A precedes C, so restricting it to A and C requires reconnecting the path.

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

Both permutations contain A and C, so the support-set plausibility is 1. Requiring their relative order to agree as well leaves only 0.7.
Given multiple sets of scores, use [sample_rankings, fuse_rankings, and rps_marginal](functions/evpiece/rps.md) to generate permutation evidence from observations, fuse it according to reliability, and then assign mass by position. Higher scores rank earlier here. [Cheng et al., Definitions 9–12 and Section 6.2](https://doi.org/10.1016/j.cja.2026.104569)

## Inferring order on a graph from score intervals

In the first group, the ranges for A and B overlap at 2; the second group separates them. `score_evidence` generates graph evidence from interval overlap. Here arrows point from lower scores to higher scores, and `ranking_decision` returns a path from low to high.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

To inspect the individual graphs and their masses before the decision, call `pattern_fusion([group1, group2], ranking_pattern)`.
It fuses pairs in the given order and divides by the total mass of nonempty events at each step. If there is complete conflict, it raises `ValueError`.
See [Pattern fusion and decision](functions/evpiece/eprm.md) and [Zhan et al., Section 3.5 and Algorithms 1–5](https://arxiv.org/abs/2402.13058v2) for the exact conventions.

## Extending random graph sets with NetworkX

In a random graph set (RGS), one graph is one focal element, and mass is assigned to the whole graph. Both `A → B → C` and `A → C` allow reaching C from A. To make fusion results preserve this shared reachability, simply pass to the `operation` of `graph_rule` a function that accepts two graphs and returns one graph.

The optional NetworkX dependency for this example can be installed with `python -m pip install networkx`. Add all vertices to the directed graph before adding edges so that isolated vertices and edge directions are preserved. Use [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) to add edges between reachable vertex pairs; `reflexive=None` prevents self-loops.

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

The three columns give the raw masses of the graph `A → C` with one edge, the graph with only isolated vertices A and C, and the empty graph, respectively.

In the first row, arrows mean direct connections. The edge is retained only when direct routes from both sources intersect, giving mass `0.4 × 0.75 = 0.30`. Intersecting the chain with the direct route leaves only two isolated vertices, giving `0.6 × 0.75 = 0.45`. In the second row, arrows mean reachability, and paths through B also count, so the mass of `A → C` is `0.30 + 0.45 = 0.75`.

The graph containing only D shares no vertices with either graph in the first piece of evidence, so both conflict masses are `0.25`. Try replacing D with A and rerun the example. Both conflict masses then become zero, and `reachable.get(Element(Graph({"A"})), 0.0)` reads `0.25` for the graph containing only vertex A.

To retain the reachability supported by either source, first change A in the second piece of evidence back to D in the original example, then replace `intersection` with `union` in `common_reachability`.

## Drawing connection relations

`plot_focals` accepts permutation evidence or graph evidence. Each focal element gets its own subplot, ordered by mass. In the first graph below, there are edges in both directions between A and B, and D is isolated. The last focal element has no vertices and retains conflict 0.1.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![Three graph focal elements with masses 0.55, 0.35, and 0.1, representing a four-vertex graph, a chain, and the empty graph, respectively.](structured.png)

Save it with `drawing.savefig("graphs.svg")`. Short labels are used here for small graphs; complex networks are better displayed in groups.

## When arrays are worth using

If each piece of evidence has only a few focal elements, prefer sparse `Evidence`. If a whole batch of vectors is available with the last dimension ordered by binary subsets, you can use the fast Möbius transform. In the frame `["A", "B"]`, indices 0, 1, 2, and 3 represent the empty set, A, B, and the full set, respectively. Both vectors must use the same atom order.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

Replace the name in `use_backend("numpy")` with `torch` or `jax` to switch backends. Calls can be nested, and the original setting is restored after leaving the block. Leading dimensions of `combine_vectors` can be broadcast, while the last-axis length must match. The array interface preserves computation graphs; after converting back to sparse `Evidence`, Python floats are used.

The `commonality` mode of `powerset_transform` computes superset sums, while `implicability` computes subset sums. Both retain the empty-set entry, so its zeroth entry is the total mass for `commonality` and the conflict for `implicability`. The legacy scalar query `dstz.q` excludes empty-set mass, and `q(∅)` is the sum of nonempty masses. Mixing these two definitions will make the inverse transform lose conflict.

`belief_transform` computes Bel or Pl in batches. Neither directly records empty-set mass; when inverting, the conflict is recovered by subtracting the full-set value from the known total mass. The default total mass is 1; pass `total_mass` when working with unnormalized data.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

The fast transforms process each bit once, requiring `O(n 2ⁿ)` operations and `O(2ⁿ)` storage per vector. A double-precision vector for 20 atoms occupies 8 MiB, while an explicit square matrix requires 8 TiB. Actual computation also creates intermediate arrays and gradients. With many atoms, `monte_carlo_conjunctive` can estimate intersection frequencies; under extremely high conflict, finite sampling may fail to hit any compatible pairs.

## The same mass, different numbers of internal states

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

When the mass is concentrated on one focal element, Shannon entropy computed over mass categories is 0. This focal element contains two atoms, and nonspecificity is 1 bit. Deng entropy counts three nonempty subsets, while RPS entropy counts four nonempty permutations. The two give `log₂ 3` and `log₂ 4`, respectively.

`ternary_codes` produces the complete ternary space from equation (18), including all-false and all-true. When computing maximum Deng entropy, Tables 3 and 4 of the paper enumerate only codes containing at least one half-true position. For $n$ propositions there are $3^n-2^n$ such codes, each with equal mass.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

Collect the atoms with values `0` or `1` in each row into a set. With two atoms, the last three rows all correspond to `{A, B}`, so this set receives `3/5`, while the two singleton sets each receive `1/5`. To check equation (15) from the codes, project each row’s equally divided mass onto sets, then compute Deng entropy.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### How to compute the entropy upper bound from only the number of atoms

If only an upper bound is needed, pass the number of atoms in the frame directly. `max_deng_entropy` computes the number of states with $3^n-2^n$ from equation (15). `max_rps_entropy` counts by permutation length; both functions avoid the cost of enumerating focal elements.

Before comparing measured entropy with an upper bound, unify the representation of focal elements and merge mass assigned to the same focal element. For example, if `Element("A")` and `Element({"A"})` both represent singleton set A and each has mass `0.5`, passing both keys directly to `deng_entropy` produces 1 bit. After merging, A has mass `1.0` and entropy 0 bit. Singletons in permutations should also be unified as `Element(("A",))`.

For example, when A, B, and C may appear in any order, the three singleton permutations each have 1 internal state, the six two-element permutations each have 4, and the six three-element permutations each have 15. The total is $3\times1+6\times4+6\times15=117$, and the corresponding maximum RPS entropy is $\log_2 117$ bit. [Maximum Entropy of Random Permutation Set, equation (19) and Table 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

To inspect how much mass each focal element receives, call `max_deng_entropy_distribution` or `max_rps_entropy_distribution` from `dstz.math.stat.distribution` on a small frame.

The next chapter explains [how to train evidential models](learning.md).
