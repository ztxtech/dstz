# Represent and combine continuous evidence with intervals

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Describe a measurement range with an endpoint distribution {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

If each measurement gives only a range, first determine the lower and upper limits of all possible endpoints, then use a function to describe the density of endpoint pairs. The example restricts the endpoints to `[0, 1]`; the left endpoint cannot exceed the right endpoint, so the feasible region has area `0.5` and the uniform density should be `2`.
`bel(0, 0.5)` returns `0.25`, meaning that one quarter of the intervals lie wholly in the left half.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Adjust the integration accuracy of a smooth density {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

First compute with the default `panels=2`, then double the number of panels and compare whether the query results of interest are stable.
Each panel estimates error with Gauss–Kronrod and refines adaptively. Construction checks only sampled points and the three vertices, so narrow peaks or local negative values may escape detection.
The example changes the support to `[0, 2]`; the feasible area for endpoint pairs becomes `2`, and a constant density of `0.5` gives total mass `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Distinguish density from interval mass {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

When checking a custom density function, pass an endpoint pair. The example returns `2.0` at `(0.2, 0.8)`.
A density can exceed 1 while the probability of any single endpoint pair is still zero. To obtain mass within a range, use `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Compute mass wholly inside the target range {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

Use `bel` when the entire measurement range must lie within an allowed interval. The example queries `[-1, 0.5]`; endpoints can only lie in `[0, 1]`, so the effective range is `[0, 0.5]`. The returned `0.25` counts only intervals with both endpoints inside this range; intervals crossing `0.5` are excluded.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Compute mass sharing at least one point with the query {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

To ask whether a measurement range may contain a value, pass that value as both query endpoints. In the example half of the intervals cover `0.5`, so `pl(0.5, 0.5)` returns `0.5`.
For the same data, `bel(0.5, 0.5)` is zero because a continuous density has no mass concentrated at that point.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Query the mass that contains the entire target interval {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

Use `q` when one measurement must accommodate every value from `0.25` to `0.75`. The left endpoint can only lie in `[0, 0.25]`, and the right endpoint only in `[0.75, 1]`.
In the example the density is `2`, so qualifying intervals account for `2 × 0.25 × 0.25 = 0.125`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Check the conflict proportion after fusion {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Two independent sources with the same endpoint distribution can use the same distribution object to demonstrate fusion. In the example one third of interval pairs do not intersect. With `normalize=False`, nonempty mass over the full support is about `0.666667`.
After the default normalization that value is `1.0`, while `conflict` still shows the conflict before normalization. Under high conflict, floating-point precision can make `conflict` appear as `1.0`. Combine commonalities and derivatives level by level, using the larger panel count of the two sources.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Check interval data types {#usage-dstz.evpiece.continuous._finite}

[`_finite` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

When troubleshooting endpoint or density errors, check the input values separately first. The example converts the integer `2` to `2.0`.
If the input is a Boolean flag or infinity, return to the original record to determine why.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Integrate over one endpoint {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

When debugging endpoint integration, first check the bounds with a univariate function that can be evaluated by hand. The example integrates `x` from 0 to 1; the return value `0.5` equals the area of the triangle bounded by the line and the horizontal axis.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Check the density at integration nodes {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

The integrator has already established the left-right endpoint order, so only the value returned by the callback needs to be checked.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Handle small intervals far from zero {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Suppose the origin is a very large timestamp. If low-order bits are rounded away when adding a measurement offset, recover linear variation from densities at adjacent coordinates. Partition the grid along the diagonal from lower left to upper right so samples always satisfy left endpoint ≤ right endpoint. For densities with high curvature, first convert timestamps to seconds relative to the starting point.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Integrate over the left endpoint of the intersection {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

Use `a` as the local origin. The length of the integration interval is given directly by the endpoint difference; add the origin back only when passing the interval to the density function. This preserves distances between panel nodes even when `a` is large.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Verify the mass of a narrow query interval {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

Integrate the first group directly to avoid subtracting two nearly equal commonalities. In the example, fix the left endpoint at `0.25` and integrate the right endpoint from `0.25` to `0.75`, obtaining boundary density `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Verify local density after repeated fusion {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Choose endpoints within the intersection support and use `density` to read the last entry. The unnormalized density of two uniform sources is $16x(1-y)$, which equals 1 at $(0.25,0.75)$.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Check a singleton query {#usage-dstz.evpiece.continuous._interval}

[`_interval` · View principle and parameters](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

For a singleton query, pass the same value as both endpoints. In the example both `1` values become `1.0`, and the interval remains valid. An order error is raised only when the left endpoint exceeds the right endpoint.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
