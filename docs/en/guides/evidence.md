---
title: Computing Belief Bel, Plausibility Pl, and Pignistic Probability BetP in Python
description: A weather station gives 0.42 support to rain—why can the upper bound reach 0.82? Compute and plot the belief interval with DSTZ, then compare fusion results when two forecasts conflict.
image: assets/rain-bounds.png
---

# Reading evidence from one forecast

Suppose tomorrow has only two possibilities: rain or no rain. The weather station gives 0.42 support to rain, 0.18 to no rain, and another 0.40 that can only be said to belong to one of the two cases. How should this last part be used?

## Keep the undecided part first

The set of all possible cases is called the **frame of discernment**, written Ω. Each set that receives positive mass is called a **focal element**. Writing `m(Ω) = 0.40` retains the undecided part separately. Splitting it equally between the two weather outcomes is an optional step that can be taken later when making a decision.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` accumulates only mass that fully supports rain, giving 0.42. `Pl` also counts the 0.40 that does not rule out rain, giving 0.82. The pignistic probability `BetP` splits that 0.40 equally, adding 0.20 to rain. Here `BetP` happens to lie at the midpoint of the interval, which need not hold with three or more atoms.

[![Rain has belief 0.42, plausibility 0.82 and pignistic probability 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

Install the plotting extra with `python -m pip install -e '.[plot]'`, then run the line below.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![The top panel shows the three focal-element masses; the bottom panel shows line segments from Bel to Pl, with diamonds for BetP.](evidence.png)

Use `figure.savefig("forecast.svg")` to export a vector graphic; the suffix can also be changed to `.pdf` or `.png`. When a conjunctive result containing conflict is passed in, the figure shows the empty-set mass and omits BetP. `Evidence` values are floats; write `1.0` for certain evidence.

## Where does mass go when two forecasts conflict {#forecast-conflict}

Take two other sources. The radar gives mass 0.6 to rain, the ground station gives mass 0.3 to no rain, and both give their remaining mass to the full set. Pairwise intersection has only four terms.

[![The area of each cell equals the product of the two source masses.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| Radar | Ground station | Intersection | Mass product |
| --- | --- | --- | ---: |
| Rain | No rain | Empty set | 0.18 |
| Rain | Ω | Rain | 0.42 |
| Ω | No rain | No rain | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- The Dempster rule divides the nonempty masses by 0.82. Under complete conflict there is no mass to normalize, and the function raises `ValueError`.
- Yager assigns the conflicting 0.18 to the full set. If the frame also includes snow, pass `frame={"rain", "dry", "snow"}` explicitly.
- Dubois–Prade assigns each conflicting pair to the union of those two focal elements. Even when the frame includes snow, this conflicting pair still goes only to `{rain, dry}`.
- Two-source PCR5 splits 0.18 into 0.12 and 0.06 in the ratio 0.6 to 0.3 and adds them back to the two sides respectively.

If each report has thousands of focal elements, must all pairs still be listed? [Smets's matrix method and fast combination](matrix.md) uses the same forecast to show how intersection can be rewritten as elementwise multiplication and how the 0.18 conflict is recovered from the result.

## What if the two forecasts actually come from the same radar

When the same message is forwarded twice, fusing it as independent evidence inflates support for rain from 0.6 to 0.84. Cautious conjunction first decomposes the evidence into simple support factors, then takes the smaller weight of each factor. Fusing the same input again leaves the result unchanged.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

Here the weight 0.4 represents the mass this factor leaves at the full set. In general, canonical weights can exceed 1. The current implementation requires both sides to share the same frame and both full-set masses to be strictly positive. Cautious conjunction retains empty-set conflict.

## Change the frame

If the forecast knows only the weather and has not observed wind force, pair each weather atom with every wind level. This is called **vacuous extension**. Projecting back onto the weather coordinate recovers the original distribution.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

In the product frame, `Element({("rain", "calm")})` denotes a set consisting of one pair atom. Writing `Element(("rain", "calm"))` directly denotes an ordered permutation, which has a different meaning.

## When only likelihoods are at hand

Suppose the conditional likelihood of the same observation is 0.6 on a rainy day and 0.3 on a clear day. The generalized Bayes theorem gives the rain singleton unnormalized mass `0.6 × (1 − 0.3) = 0.42`, and the empty set mass `0.4 × 0.7 = 0.28`. After retaining nonempty terms and normalizing, the rain singleton mass is `0.42 / 0.72`.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

The exact method enumerates all combinations of uncertain hypotheses. For a large frame, sampling can be used directly. By default only nonempty sets are sampled; passing `normalize=False` also counts the empty set in the frequencies. Fixing `seed` reproduces a sampling run but does not eliminate sampling error.

## Integration and fusion of interval observations {#interval-evidence}

Suppose the forecast gives a range of possible precipitation $[l,r]$ in millimeters. The left and right endpoints themselves are also uncertain. Let $f(l,r)$ be the joint density of the two endpoints, in units of per square millimeter. Over the triangle $0\leq l\leq r\leq 1$, the constant density 2 integrates to exactly 1.

For a target range $[a,b]$, belief `bel` accumulates intervals lying entirely inside it. The formula below assumes the target lies within the support.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

Plausibility `pl` accumulates intervals that intersect the target, and commonality `q` accumulates intervals that cover the whole target. Under the same forecast model, two independent observations can be viewed as taking one endpoint pair each from the triangle. Fusion takes the intersection of the two intervals.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

For two observations, `1/3` of the mass falls on the empty intersection. By default normalization is over nonempty intersections only, and `conflict` records the conflict mass before normalization. Under complete conflict, pass `normalize=False` to inspect the raw result.

Now add a third independent observation. The three intervals share a common intersection if and only if all three left endpoints come before all three right endpoints; the probability of equal endpoints is zero. Ordering the six endpoints from smallest to largest, the probability that the first three come from different observations is $(4/5)(2/4)=2/5$. To obtain the total conflict of three observations, keep the raw masses at every step.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

The last line first normalizes the nonempty result of the first two observations. When the third is added, the conditional compatibility probability is $(2/5)/(2/3)=3/5$, and the conflict at this step is $2/5$.

This uses [Smets's belief functions on the real line](https://doi.org/10.1016/j.ijar.2005.04.001). `IntervalEvidence` applies to smooth endpoint densities on a finite range. Concentrated mass at a point or along the whole diagonal requires separate modeling. Numerical integration starts with two panels per dimension by default, compares estimates from the 7-point Gauss and 15-point Kronrod formulas, and bisects when the gap is large. A narrow peak may still fall between sample points; increase the initial number of panels with `panels` to check whether the result is stable.

When working with timestamps, subtract a common starting instant first and express endpoints as elapsed seconds. The integrator partitions in local coordinates. If adding the start back rounds the offset, it linearly interpolates the density at neighboring floating-point coordinates. If a peak is narrower than the spacing between adjacent floating-point numbers, it is hard for the callback to describe that peak.

Next, you can learn about [focal-element structure and numerical backends](structure.md), or use this forecast to [infer road conditions](network.md).
