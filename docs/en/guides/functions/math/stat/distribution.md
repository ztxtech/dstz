# Construct maximum-entropy distributions

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Build a maximum-entropy baseline under custom event rules {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · View principle and parameters](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

First choose the atomic space, then decide whether events distinguish order.
The example uses the power set to generate two singletons and one composite,
for three candidate events in total. Each singleton has one internal state
and the composite has three, so the masses are 0.2, 0.2, and 0.6 in order.
If you only want to restrict the counting range of internal states, you can
pass a filter function; candidate events are still retained.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Compute the Deng entropy upper bound for a small frame of discernment {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · View principle and parameters](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

To judge how far a distribution's Deng entropy is from the upper bound,
first construct the baseline with the same number of atoms, then compute the
baseline's entropy with deng_entropy. With two atoms, the full set contains
three non-empty subsets, so it receives mass 0.6, and the two singletons
split the remaining 0.4. With zero atoms the mapping is empty; confirm that
the frame has selectable classes before comparing.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Establish a maximum-entropy reference for events with an order {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · View principle and parameters](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

When comparing the permutation entropy of a ranking result, generate a
reference distribution according to the number of atoms that can participate
in ranking. In the example, A before B and B before A each receive 0.4, and
the two single-element permutations each receive 0.1. Keep tuple order when
computing permutation entropy; converting to sets merges reversed orders.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
