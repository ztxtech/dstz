# Combine set, permutation, and graph evidence

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Combine two reports with a custom set operation {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

When you already have a rule that processes two sets, first confirm that it
returns exactly one result each time. In the example, taking the union of
the same report that supports only A with itself yields the original report,
so the output is True. If the operation can produce the empty set, decide
separately later how to handle its mass.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Make decisions on the compatible part of two independent reports {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

First align the classes in the two reports, then check how much mass is
mutually exclusive. In the example, the direct conflict between A and B is
0.4, and the remaining 0.6 is used as the denominator, so the individual
support for A changes from 0.4 to about 0.667. To analyze conflict as well,
keep the unnormalized conjunctive result first.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Keep possible classes supported by at least one source {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

When you only know that at least one of the two reports is reliable, you can
take the union of each pair of candidate sets. In the example, both sides
have two equally weighted singletons, so each of the four pairings has mass
0.25, and only choosing B on both sides leaves the singleton B. The other
three outcomes remain composite events; do not assign the full mass of an
item to one of its classes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Keep the share of contradiction when combining reports {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

When comparing whether two observations agree, keep all intersections and
first inspect the empty set in the output. In the example, the two reports
each assign half their mass to A and B, so this pair contributes 0.25 of
conflict, and each of the other three outcomes gets 0.25. To exclude
conflict and make a decision, normalize the non-empty part afterward.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Extract structure supported by two relational graphs {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

First align node identifiers and edge directions; by default, graph
intersection keeps vertices and edges shared by both sides. In the example,
both graphs contain only vertex a with no edges, and the combination still
equals the original graph, so it returns True. To also learn how much mass
falls on pairs with no common vertices, turn normalization off.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Filter the options shared by both sides using the first ranking {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Put the trusted ranking on the left; the right side only supplies the
selection list. In the example, 1 is removed and 3 still ranks before 2, so
the only surviving permutation receives 1.0. If you use the right-side
order instead, the two options swap ranks.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Filter options with an old list while keeping the new ranking {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Put the old list on the left and the latest ranking on the right, with each
ranking represented as an ordered tuple. In the example, both lists contain
the same members in reverse order, so the result equals the right ranking
and the comparison is True. To keep the old ranking, use the left-intersection
rule instead.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Handle options whose orders contradict each other in two rankings {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

When both rankings must participate in ordering, keep the original
positions in tuples. The first example sorts elements only to display the
members; results containing b and c account for about 0.783, and you should
read the actual order directly from the tuples. In the second example, the
two rankings are exact reverses, so a and b have the same position code,
each forms one candidate, and they split the mass at 0.5 each.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Remove conflict from a combination result and redistribute the mass {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · View principle and parameters](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

When you need to keep the original conflict amount for analysis, first
record the mass of the empty key and then pass an empty key matching the
focal-element type. In the example, removing 0.75 leaves only A, so the
original 0.25 normalizes to 1.0. This operation modifies the input table in
place; the original conflict amount can no longer be read from it afterward.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
