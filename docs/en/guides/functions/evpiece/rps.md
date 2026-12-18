# Compute support and rankings for permutation evidence

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Sum the mass of candidate groups after ignoring order {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

Two rankings only swap A and B; after merging, all mass falls on the same set.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Quantify the effect of an inversion on a ranking {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B followed by A and A followed by B share all members, so the support
plausibility is 1. The relative order of the two rankings conflicts, so the
order-consistency plausibility is 0. Mass contributes to the latter only when
the common members are non-empty and the projections on both sides agree.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Compare the orders on both sides and check the conflict mass {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

By default, combine in left order and normalize over non-empty events. Pass
`normalize=False` to read the conflict from the empty-tuple key.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Estimate a ranking distribution from multiple rounds of scores {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Pass repeated scores from one judge for each candidate. In the example, A
and B have fixed scores while C has only one score, so every sample ranks A
followed by B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Combine score sources with different coverage {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

List the `sample_rankings` results of each source in input order. In the
example, both sides have stable scores, and the source covering all
candidates scores higher. Their only common candidate is A, so only A is
kept in the end.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Obtain candidate probabilities from opposing rankings {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

A ranked first has mass 0.6 and ranked second has mass 0.4. Distributing
with weights 0.7 and 0.3 gives 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Verify that a distribution can be used for probability calculations {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

After passing in the evidence, the function checks each permutation, the
empty-event mass, and the total mass one by one.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Check the proportion assigned to each rank {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · View principle and parameters](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

In a two-item ranking, the first position directly receives the given
preference proportion. A single-item ranking always receives all the mass.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
