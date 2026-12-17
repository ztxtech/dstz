---
title: Continuous Evidence Theory · Integration, Conflict, and Fusion of Random Intervals
description: Construct closed intervals from two random endpoints, compute on the endpoint plane the probabilities that an interval falls inside, intersects, or covers another interval, then use Python to verify why the conflict mass of two independent instruments is one third.
image: assets/intervals.png
---

# 19 Continuous evidence and interval overlap

!!! abstract "Key points of this chapter"
    - **Question**: When an instrument reports a closed interval $[l,r]$ with continuous endpoints, how is it represented and combined?
    - **Guidance**: When endpoints take continuous values, can focal elements still be listed one by one? Which region of the endpoint plane corresponds to an interval falling inside $[a,b]$, intersecting $[a,b]$, or covering $[a,b]$? How do the endpoints of two instruments compare with respect to conflict?
    - **Approach**: Sort to construct the density $f(l,r)=2$, integrate over three regions to get Bel, Pl, and Q, and sort four endpoints to compute conflict.
    - **Boundary**: The endpoint density must be given in advance, and conflict of $1/3$ requires the four raw endpoints to be continuous independent and identically distributed random variables (endpoints coincide with probability zero); if endpoints are restricted to a finite grid, the conclusion varies with grid density and converges to $1/3$ only as the grid becomes infinitely fine.

**Chapter structure**

```mermaid
mindmap
  root((Continuous Evidence and Interval Overlap))
    19.1 Intervals and three regions
      Density in the endpoint plane
      Containment, intersection, and coverage
    19.2 Two instruments in conflict
      Sorting four endpoints
      Grid refinement and the limit
    Boundaries and costs
      Density is an additional assumption
      Continuous focal elements have no finite index
```

### Review of earlier units

Unit 1 adds the masses of focal elements lying entirely inside an event to get the lower bound $\operatorname{Bel}$ and adds the masses of focal elements intersecting the event to get the upper bound $\operatorname{Pl}$; Unit 2's commonality function $Q(S)=\sum_{T\supseteq S}m(T)$ adds the masses of focal elements containing $S$. Unit 4 multiplies the focal elements of two reports pairwise and aggregates by intersection: the radar gives 0.6 to rain and 0.4 to the full set, the ground station gives 0.3 to clear and 0.7 to the full set, and the four products aggregate into 0.18 for the empty set, 0.42 for rain, 0.12 for clear, and 0.28 for the full set, then divide by $1-K=0.82$ under compatibility. Unit 18 uses Unit 14's four-cell table (left A 0.6, AB 0.4; right B 0.5, AB 0.5; exact $K=0.3$) to demonstrate replacing traversal with sampling: draw one focal element from each side according to mass and count intersections; among 10,000 samples, 2,946 conflicted, giving $\hat K=0.2946$.

All these computations require focal elements to be listed and indexed one by one: Bel, Pl, and Q are sums of finitely many focal-element masses, conjunction pairs focal elements from both sides, and sampling also draws focal elements one by one according to the mass distribution. When an instrument reports closed intervals with continuous endpoints, there are infinitely many focal elements, with no row numbers to index them by and no way to exhaust the pairings, so the lower bound, upper bound, and conflict mass cannot be read off by finitely many additions; how to define on the endpoint plane the probabilities of falling inside, intersecting, and covering, and what the conflict mass of two independent instruments should be, had not been covered before.

### Limitations of earlier units

- **Finite focal-element lists**: Focal elements in the previous eighteen units are all finite; with 10,000 on each side, pairings number about one hundred million, and the sampling in [Unit 18](sampling.md) is also limited to finite focal elements.
- **Uncountable intervals**: Intervals have no row numbers and cannot be listed item by item, pairings are infinitely many, and Bel cannot be read off by finitely many additions; there was also no rule for writing continuous readings as an endpoint density.
- **Continuous regions undefined**: Which region of the endpoint plane corresponds to an interval falling inside $[a,b]$, intersecting $[a,b]$, or covering $[a,b]$, and how to integrate over it, had not been defined before.

### Insights of this unit

- **Random interval**: Draw two numbers independently and uniformly from $[0,1]$; the smaller is $L$ and the larger is $R$, and the closed interval $[L,R]$ is the focal element.
- **Endpoint density**: For $l<r$, the raw pairs $(l,r)$ and $(r,l)$ sort to the same endpoint pair, so $f(l,r)=2$, with support $0\le l\le r\le1$ and area $1/2$.
- **Three regions** ($0\le a\le b\le1$): integrating over $a\le l\le r\le b$ gives $(b-a)^2$; over $l\le b,\ r\ge a$ gives $1-a^2-(1-b)^2$; over $l\le a,\ r\ge b$ gives $2a(1-b)$.
- **Conflict mass**: After sorting the four sampled values, the positions of the first instrument's readings form $\binom{4}{2}=6$ equally likely combinations; only the first two or the last two are separated, so the conflict is $2/6=1/3$.
- **Grid changes the result**: When endpoints are restricted to a finite grid, endpoints can coincide and touching counts as intersecting, so the conflict mass shifts with grid density (19.2).
- **Conditions**: Each instrument forms its interval by sorting two continuous i.i.d. raw readings; the two sources are mutually independent and use the same continuous distribution (making the four raw readings i.i.d.); then conflict is determined solely by the order structure and equals $1/3$. If an arbitrary continuous interval density is given instead (such as $f(l,r)=6(1-r)$), conflict may not be $1/3$ even if the two sources are i.i.d.

!!! important "Core formula"
    $$f(l,r)=2,\quad 0\le l\le r\le1;\qquad \operatorname{Bel}=(b-a)^2,\ \operatorname{Pl}=1-a^2-(1-b)^2,\ Q=2a(1-b),\quad 0\le a\le b\le1$$

### Boundaries and costs

- **The density is a choice**: Uniform is only this page's choice; if the instrument's endpoint distribution has another source, first derive the density from the reading model. When changing the density on the same support, the membership conditions of the regions in 19.1 stay the same and only the integrand changes; if the new density cannot be factored as $2g(l)g(r)$ (that is, it is not the sorted pair of two independent readings from the same continuous distribution), the conflict probability in 19.2 generally changes.
- **Exact point mass**: When the instrument reports exact points with positive probability, mass on the diagonal must be counted separately.
- **Singleton reading**: Under a model without exact point mass, for $a=b=0.5$, $\operatorname{Pl}=Q=0.5$ and the probability of falling entirely inside is zero.
- **Not a size distribution**: The density describes which intervals the instrument reports, not the distribution of sizes within an interval; confusing the two misreads Bel and Pl.
- **No finite indices for pairing**: Section 19.2 on this page derives only the conflict and singleton Pl for two independent observations from the same model; the fused density of a general continuous conjunction is given by the product of commonalities and mixed partial derivatives, as described in the implementation and API documentation, and is not derived here; to apply matrix or spectral methods from the finite frame, the endpoints must first be discretized.

!!! warning "Common pitfalls"
    With a grid as fine as 101 points, the conflict is still about 0.327 rather than $1/3$; counting touching as intersecting lowers the conflict, and only infinite refinement converges.

## 19.1 Containment, intersection, and coverage of intervals {#_1}

This page takes closed intervals reported by two instruments on the same quantity as focal elements. Each time, a single instrument draws two numbers independently and uniformly from $[0,1]$; the smaller is $L$ and the larger is $R$, and the interval $[L,R]$ is one report. The joint density of the endpoints is $f(l,r)=2$ ($0\le l\le r\le1$), the support triangle has area $1/2$, and integrating gives total mass 1.

Intervals cannot be enumerated item by item, but regions in the endpoint plane can be: to determine whether a reported interval lies entirely inside $[a,b]$, intersects $[a,b]$, or covers $[a,b]$, first delineate three regions. Take $0\le a\le b\le1$, with integration variables the left endpoint $l$ and right endpoint $r$.

| Question | Condition | Result |
| --- | --- | --- |
| Entirely inside, Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| At least one point in common, Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| Covers the whole target, Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

Bel requires both draws to fall inside $[a,b]$, with probability $(b-a)^2$. For Pl, the intervals are disjoint only when both numbers are less than $a$ or both are greater than $b$, so subtract $a^2$ and $(1-b)^2$ from 1. The commonality function $Q$ requires the left endpoint not to exceed $a$ and the right endpoint to be at least $b$; integrating over the rectangle gives $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$. With other endpoint densities, integrate over the corresponding region in the table in the same way. [Smets 2005, Eqs. (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![For the interval from 0.25 to 0.75 the three shaded regions yield Bel 0.25, Pl 0.875 and Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

The figure takes $a=0.25$ and $b=0.75$. The horizontal axis is the left endpoint and the vertical axis is the right endpoint. Inside the support triangle the density is uniformly 2, so multiplying the area of each dark region by 2 gives the values shown.

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

When $a=b=0.5$, both intersection and coverage require the interval to contain the midpoint, so $\operatorname{Pl}=Q=0.5$. Falling entirely inside a single point requires $L=R=0.5$, which has probability zero. When the target is expanded to $[0,1]$, every interval lies inside it; within the support $[0,1]$, only $L=0,R=1$ covers it, an event of probability zero, so $Q=0$. If the instrument reports exact points with positive probability, there is probability mass on the diagonal of the endpoint plane, which must be counted separately from the two-dimensional density integral.

## 19.2 When two independent instruments conflict {#_2}

The three regions above only answer where one instrument's readings fall. When two readings are combined, conflict arises from the two intervals being disjoint, so two pairs of endpoints must be drawn at once. Assume each instrument independently produces readings according to the model in 19.1 (the two sources are identically distributed and mutually independent). Let $L_{\ast}=\max(L_1,L_2)$ and $R_{\ast}=\min(R_1,R_2)$. If $L_{\ast}\le R_{\ast}$, the intersection is the closed interval $[L_{\ast},R_{\ast}]$; otherwise conflict occurs. Exact touching also counts as intersecting, and has probability zero in this model.

The four raw sampled values are i.i.d.; after sorting, the two positions occupied by the first instrument form $\binom{4}{2}=6$ equally likely combinations. The two intervals are disjoint only when the first instrument occupies the first two or the last two positions, so the conflict mass is $2/6=1/3$. Restrict endpoints to $n$ equally spaced grid points (indexed $0,\ldots,n-1$); each instrument independently draws two endpoints from these $n$ points with replacement (allowing the two endpoints of one instrument to coincide), then sorts them, with touching still counting as intersecting. Among the ordered draws, those with maximum index $k$ number $(k+1)^2-k^2=2k+1$; the other interval's two ordered draws both strictly greater than $k$ number $(n-1-k)^2$; the factor 2 accounts for the two sources swapping above and below, so after sorting the four endpoints the conflict probability is $\frac{2}{n^4}\sum_{k=0}^{n-1}(2k+1)(n-1-k)^2$. For $n=11$ this is $370/1331\approx0.278$, for $n=101$ about 0.327, for $n=1001$ about 0.333, and it reaches $1/3$ only in the infinitely fine limit. `raw.bel(0, 1)` sums the masses of all nonempty intersections, giving $1-1/3=2/3$. Passing the same `sensor` object twice here only means two independent instruments share the same density; it does not mean one reading was forwarded twice. The implementation multiplies them as two independent sources.

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

The intersection contains the midpoint if and only if both intervals contain the midpoint. By independence, the singleton Pl before normalization is $0.5^2=0.25$. Containing the midpoint already guarantees a nonempty intersection, so conditioning on nonempty intersection only requires dividing by the compatibility probability $2/3$, giving 0.375.

**Variant.** Replace the midpoint with $x\in[0,1]$; the probability that a single instrument covers it is $2x(1-x)$. The normalized singleton Pl is $[2x(1-x)]^2/(2/3)$; it is 0 at the endpoints $x=0,1$ and $0.375$ at the midpoint $x=0.5$. Test this result with $x=0.25$.

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

If one reading is merely a forwarded copy of the first, the two records are completely dependent and do not constitute an independent second source; the intersection is then the original interval, and a single instrument has $\operatorname{Pl}(0.5)=0.5$, so the independent `combine` formula must not be applied (it would give 0.375); see duplicate sources in Unit 5. Continue with [conditional conflict for a third instrument](../evidence.md#interval-evidence) and the [interval fusion source](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine).

What remains unresolved is the structure of combination: the intersection of continuous focal elements is still an interval, and Section 19.2 on this page derives only the conflict and singleton Pl for two independent observations from the same model; the fused density of a general continuous conjunction is given by the product of commonalities and mixed partial derivatives, with no finite indices available, and is not derived here; to apply matrix or spectral methods from the finite frame, the endpoints must first be discretized.

## 19.3 Related resources {#resources}

Check the commonality function with [SciPy's double integral](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html). The outer integral is over the left endpoint and the inner integral over the right endpoint. `dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` gives 0.125. Note that the integrand receives the inner variable `r` first.

## 19.4 References {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[Next unit: Two spectra of mass vectors](spectral.md) · [Learning path](index.md)
