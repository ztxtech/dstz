# Handle duplicate sources

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Extract simple support factors from a single body of evidence {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · View principle and parameters](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

When comparing the support two sources give to the same proposition, first choose a common frame and check that the mass on the full set is positive.
In the example, the canonical weight of A is 0.25, corresponding to a factor that gives A support 0.75.
When storing the decomposition result, store the frame as well; looking only at the returned keys would miss B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Restore the original mass assignment from saved weights {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · View principle and parameters](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

When reading a decomposition result, pass the original complete frame along with it. In the example, an empty weight table gives 1.0 entirely to the full set,
meaning there is no bias toward any single category. Adding A's weight 0.25 gives A alone 0.75;
this example can check whether storage mistakenly recorded support mass as weights.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Combine reports that may cite the same observation more than once {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · View principle and parameters](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

When two reports may reuse the same observation, first check that both retain positive mass on the same full set.
The example passes the same report twice, and the result equals the original report, so the comparison is True.
If this result is to guide a decision, first check whether the conjunctive result retains empty-set mass.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
