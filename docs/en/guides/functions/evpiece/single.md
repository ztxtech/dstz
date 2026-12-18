# Discounting and probability conversion

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Distribute support for compound events to individual categories {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

When you need to compute an expected payoff for each category, you can first divide the mass of each compound focal element equally among its members.
In the first example, A already has 0.4 and receives another 0.3, so A and B get 0.7 and 0.3, respectively.
The second example first removes 0.8 of conflict; A accounts for 1.0 of the remainder, and the report should state how much conflict was removed alongside the result.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Organize the categories that have appeared in existing reports {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

When importing data, first check whether compound categories are represented as sets. In the example, the set gives two categories, A and B, while the string AB gives only one category. If the business catalog also has categories that have never appeared, operations that later need the full frame should use the business catalog directly.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Reduce singleton support according to how trustworthy the source is {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

If you decide to retain 80% of a source's support, set the reliability to 0.8 and check that the full set contains all possible categories.
In the example, A drops from 0.6 to 0.48; the full set's original mass is scaled and then 0.2 is added, giving 0.52.
The added portion represents uncertainty about the category and cannot be counted entirely toward B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## See how much compatible support each category receives {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

To filter out categories already excluded by the reports, inspect the singleton plausibility one by one.
In the example, the report supports only red, and querying with a singleton set containing red returns 1.0.
If several categories appear together in the same focal element, their readings can all be high at once; do not add them directly as a total probability.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Allocate probability in proportion to each category's compatible support {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

When you want each member of a compound focal element to contribute its full support first, compute the singleton plausibilities and then normalize them together.
In the example, A has plausibility 1 and B has 0.5, so the probability of A is about 0.667.
Use a key wrapping the scalar A when looking up a value; this differs from the set key used to query the contour function.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Compare the transformed weights of focal elements of different sizes {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

When singleton and compound focal elements have the same mass and you want to highlight focal elements whose support is more concentrated after spreading it over the number of subsets, choose an exponent greater than 1.
In the example, the two focal elements each originally account for half; with exponent 2, the singleton A accounts for 0.75 and the compound focal element for 0.25.
The 0.75 here is still focal-element mass; a probability transformation is still needed to get class probabilities.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Compute the plausibility of a proposition from ternary records {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · View principle and parameters](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Each record uses the same set of vertices and assigns true, false, or half-true to each one. First project these records to sets, then use `pl` to accumulate the mass intersecting the target. Neither of the two rows below excludes A.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
