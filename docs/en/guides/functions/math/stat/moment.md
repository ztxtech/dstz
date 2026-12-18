# Compute entropy, information content, and moments

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Compute the weighted mean of squared information content {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

To give focal elements with high information content greater weight in the statistic, choose information content as the value function and set the order to 2. In the example, the three focal elements have information content 1, 2, and 2; weighting these squared bit values by mass gives 2.5. To examine fluctuations of information content around the mean, use information_var, which subtracts the mean first.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Measure uncertainty before candidate classes are distinguished {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

When a record can only establish that the class is one of A and B, place all the mass on the set containing both. This set has three nonempty subsets, so Deng entropy is about 1.585 bits even with only one focal element. Remove zero-mass placeholder entries beforehand; otherwise computing the information content of a single focal element raises an error.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Compute maximum Deng entropy directly from the number of atoms {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

To compare the entropy of a set-valued evidence item with its theoretical upper bound, pass the number of atoms in the entire frame. Three atoms correspond to 19 equally weighted states. If the optimal mass of each set is also needed, call `max_deng_entropy_distribution` on a small frame.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Compare how dispersed mass is among focal elements {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

If only the number of different options receiving mass and the evenness of their shares matter, treat each option as a key. In the following example, two singletons each receive half the mass, giving an entropy of 1 bit. If all the mass is instead placed on one set containing both classes, only one option remains and the entropy falls to zero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Quantify how many choices each evidence item still leaves {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

When an annotator can provide only a set of alternative labels, put those labels in the same set and keep the total mass of the group. In the example, all mass goes to a two-choice set, giving nonspecificity of 1 bit. If it is split between two singletons with half the mass each, every evidence item leaves only one choice and this measure becomes zero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Assess uncertainty in ordering evidence {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

When recording an ordering result, store the order in a tuple and assign masses to the opposing orders separately. In the example, all mass is placed on the tuple with A before B; these two atoms can form two one-element permutations and two full permutations. The four internal states correspond to 2 bits, and there is no need to split that one record into four entries manually.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Compute the entropy upper bound while preserving permutation order {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Enter the total number of atoms that may participate in an ordering. With three atoms, the internal state counts grouped by length total `3 × 1 + 6 × 4 + 6 × 15 = 117`. To inspect the optimal mass of each ordering, call `max_rps_entropy_distribution` on a small frame.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Check how widely the information content of different focal elements varies {#usage-dstz.math.stat.moment.information_var}

[`information_var` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

When comparing two distributions with similar mean information content, first confirm that each set of masses sums to 1, then compare their variances of information content. In the example, the three singletons have information content 1, 2, and 2 bits, each half a bit away from the weighted mean of 1.5, so the variance is 0.25 squared bits. An empty mapping also returns zero, so when seeing zero variance, first confirm that the input actually contains data.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Compare the information content of singleton and ordered events {#usage-dstz.math.stat.moment.information_content}

[`information_content` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

First decide which internal states to count, then pass the focal element's mass from the original distribution. With the same mass of 0.5, singleton A has only one internal state, giving information content of 1 bit. For ordered A and B, selecting the permutation generator gives four internal states and raises the information content to 3 bits; the default powerset undercounts one ordering.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Find focal elements whose information content exceeds the distribution mean {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

Take the focal element and corresponding mass from the same mass assignment, and retain the complete distribution to compute the mean. With a single singleton, the deviation is zero. In the second example, A has information content 1 bit, below the mean of 1.5, so the result is negative 0.5 bits. To select entries with above-average information content, retain the focal elements with positive deviation.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Check the input range for maximum entropy {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

Count the distinct atoms in the data before computing the upper bound. With one atom, one feasible state remains; an empty frame has no nonempty focal element to which positive mass can be assigned.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Inspect zero-mass entries skipped during entropy calculations {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

While debugging statistical functions, iterate over this internal generator to see which entries actually participate in the sum. In the example, A has mass zero and only B with mass 1 is produced; an empty mapping yields no items. To check the entire dataset, iterate to the end, since an illegal value in a later entry raises an error only when that entry is read.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Verify the internal state count of a permutation focal element {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · View principle and parameters](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Pass the number of distinct atoms in the focal element. Three atoms can form 3 one-element permutations, 6 two-element permutations, and 6 full permutations, for a total of 15.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
