# Combine and retract evidence with matrices

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Verify a combination rule with a custom matrix {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

Pass the matrix's atom order unchanged to `fod`. The example uses `get_qfrm(2)` to verify conjunction: first read the conflict `0.75` and the `0.25` left for `A`, then put the result first and set `mul=False` to retract the second piece of evidence. The second piece of evidence retains `0.25` for the full set, so every superset sum is positive and the first piece of evidence can be recovered after retraction. If it supports only `B`, conjunction cannot distinguish whether the first piece of evidence supports `A` or the empty set. When `0/0` occurs, only a candidate solution can be obtained.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Retain disagreement between two devices {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

When two devices independently assess the same target, you can first compute conjunction and inspect how much evidence contradicts the other. In the example, the first supports only `A`, while the second assigns `0.75` to `B` and leaves the remainder open to `A` or `B`. The `0.75` on the empty set in the result is conflict, and the mass left for `A` is `0.25`. If you need further normalization by non-empty mass, consider `dstz.ds_rule`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Retract a device from a conjunctive result {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

When a device needs recalibration, you can first remove the evidence it previously contributed. Pass the conjunctive result that retains conflict as `ev1`, and the original device's evidence as `ev2`. The example recovers mass `1.0` on `A` for the other device. Here `ev2` assigns `0.25` to the full set, so every superset sum is nonzero. If a superset sum is zero, multiple pieces of evidence may produce the same result even when conflict is retained. If only a normalized result was saved, the original amount of conflict has already been lost. In either case, recomputing from the raw data is preferable.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Aggregate candidates supported by at least one device {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

When you only know that at least one device is reliable but cannot tell which one, you can retain the candidates offered by both. In the example, the first chooses only `A`, while the second chooses `B` or allows both. After combination, the mass on `{'A', 'B'}` is `1.0`, meaning that the two candidates cannot yet be distinguished; you cannot infer that they each have probability one half.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Recover the other piece of evidence from a union of candidates {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

When the original assignment of one source and the disjunctive result of both sources are known, pass them in the order "result, known source". In the example, the known source has empty-set mass `0.25`, preserving the information needed to distinguish the other piece of evidence, so mass `1.0` on `A` can be recovered. If the subset sums of the known source contain zero, it is best to retain the original records as well.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Troubleshoot zero components in inverse combination {#usage-dstz.math.matrix.dual._combine}

[`_combine` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

When debugging `matrix_rule`, first inspect the two transformed arrays. Put the combined values on the left and the known factor on the right, and pass `False`. In the example, the first term evaluates to `0.5`, while both numbers in the second term are zero, so the returned zero is only a candidate value. To work with the original evidence, call the corresponding inverse combination function directly.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Determine whether an inversion result is a valid mass assignment {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

When inspecting an inversion result, pass the original atom order. In the example, the two positions represent the empty set and `{'A'}`, respectively, and the returned distribution retains only the latter with mass `1.0`. If a negative value exceeds the tolerance, go back and check the matrix and known factor; taking absolute values would change the mass assignment.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Check which transform a combination rule uses {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · View principle and parameters](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

When debugging a standard rule, first use evidence supporting only `A` as a self-check. Conjunction uses `commonality` and passes `True`; both inputs are known to be `A`, so the result should remain unchanged. For production data, call `conjunctive_rule` or `disjunctive_rule` directly and let them select the transform.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
