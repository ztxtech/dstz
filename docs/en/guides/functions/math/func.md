# Compute belief and plausibility bounds

[`dstz.math.func` API](../../../api/math/func.md)

## Estimate the upper bound on support a candidate class can receive {#usage-dstz.math.func.pl}

[`pl` · View principle and parameters](../../../api/math/func.md#dstz.math.func.pl)

When screening candidate classes, put the classes to retain in a set and inspect how much mass is compatible with it. In the example, 0.4 of the mass supports only A, while the other 0.6 remains undecided between A and B, so B can receive at most 0.6. To inspect the share already explicitly supporting B, query belief for the same set.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Find evidence that still permits several candidate classes simultaneously {#usage-dstz.math.func.q}

[`q` · View principle and parameters](../../../api/math/func.md#dstz.math.func.q)

To find how much evidence still allows both A and B, put both in the same query set. In the first example, only the focal element covering both classes qualifies, giving 0.6. In the second example, querying the empty set accumulates all nonempty focal elements and gives 0.75; the remaining 0.25 is mass already assigned to the empty set.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## Verify the explicit support already received by a single class {#usage-dstz.math.func.bel}

[`bel` · View principle and parameters](../../../api/math/func.md#dstz.math.func.bel)

If a decision requires at least half the mass to explicitly support A, put only A in the query set. In the example, 0.6 of the mass also allows B, so only 0.4 can be attributed explicitly to A, which does not yet meet the decision requirement. At that point, both candidate classes can be retained while waiting for more evidence.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
