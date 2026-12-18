# Compare and handle conflict

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Check whether two sources are completely mutually exclusive {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Before choosing a normalized combination, align the class encodings and
compute the conflict mass. In the example, one source only accepts class 1
and the other only class 2; returning 1.0 means no compatible mass remains.
The normalized conjunction then has no usable denominator, so recheck the
observations or explicitly choose a rule that preserves conflict.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Return irreconcilable judgments to all candidates {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

If you want to reconsider all classes when reports contradict each other,
pass the complete frame, including classes that neither report mentions. In
the example, classes 1 and 2 completely conflict, so the full set
containing 1, 2, and 3 receives 1.0. If you omit the frame, class 3 does not
appear in the result.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Confine disagreement to the candidates involved in the conflict {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

When both reports can narrow the candidate range but disagree on the
specific class, you can keep all options proposed by that pair of reports.
In the example, classes 1 and 2 are mutually exclusive, so the set formed by
them receives 1.0. Even if class 3 also exists in the catalog, this
conflicting pair does not bring it into the candidates.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Return the conflict of two reports according to their original support {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

When you want disputed mass to return to the original judgments, keep the
original mass each source gave to each focal element. In the example, the
two sides each support a different class with mass 1.0 and have equal
weight, so class 1 receives 0.5 and the other half goes to class 2. If three
or more sources participate together, pass them to the multi-source rule at
once.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Process multiple conflicting classification reports at once {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Pass all sources you want to include together to avoid changing the
apportionment by fusing pairwise. In the example, two reports only support
class 1 and another only supports class 2, so the former receives two
thirds and the comparison is True. Passing the same report twice also
counts it twice, so check for duplicate records before use.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Adjust the weights of intersection and union according to conflict {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Use this rule when you want to keep common judgments for consistent reports
and widen the candidate range when disagreement is large. In the example,
the two reports completely conflict, the intersection weight drops to zero,
and the union of classes 1 and 2 receives 1.0. If downstream processing must
select a single class, you still need a separate decision criterion.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Establish an equal-weight average baseline for multiple classification reports {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

After aligning the classes across reports, pass each source once; a focal
element missing from a source counts as zero. The example passes only one
report, so class 1 keeps mass 1.0, which is useful for checking key
spellings. If you also add a report that only supports class 2, the two
classes each receive half.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Measure the difference between two reports that contain composite classes {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

When comparing the outputs of two methods, keep composite focal elements and
unify class identifiers so overlapping sets reflect their similarity. In the
example, the distance between a report and itself is 0.0, which serves as a
consistency check. To compare multiple reports, sort by distance from
smallest to largest to find the result closest to a reference report.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Narrow the candidate set with a confirmed condition {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Treat new information as a conditioning event only when it can be taken as a
certain fact. In the example, the original report allows 1 or 2; after the
confirmed event is 1, the singleton 1 gets mass 1.0. If the condition does
not intersect any positive-mass focal element, recheck the source of the
condition; normalization is not directly possible.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Check the format of closed-world evidence before fusion {#usage-dstz.evpiece.fusion._closed}

[`_closed` · View principle and parameters](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

When importing a classification report, first confirm that all possible
classes are inside the frame and that the empty set has no positive mass. In
the example, input uses the scalar 1 and the query uses the singleton set,
yet 1.0 is still read. If the original report assigns mass to the empty set,
first clarify what that mass represents before deciding whether to apply
closed-world rules.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
