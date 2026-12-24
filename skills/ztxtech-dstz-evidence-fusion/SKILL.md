---
name: ztxtech-dstz-evidence-fusion
description: Fuse DSTZ evidence with explicit frame, mass, conflict, and source-dependence checks. Use for Bel/Pl analysis, choosing a fusion rule, or moving between sparse Evidence objects and array backends.
license: MIT
---

# DSTZ evidence fusion workflow

Use this workflow when combining finite-frame Dempster–Shafer evidence with DSTZ. Keep the original mass assignments available while measuring bounds and conflict; a decision transform or conflict rule changes what the masses mean.

## 1. Define the frame and focal elements

1. Write down one frame `Ω`: the mutually exclusive, exhaustive atomic possibilities for the question. Use the same atom labels and meanings in every source.
2. Represent each focal element as a nonempty subset of `Ω`. A mass on a multi-atom subset means the source supports that subset without resolving its members. The full frame `Ω` is the ignorance focal element; keep its mass rather than distributing it prematurely.
3. Store sparse focal masses in `Evidence`, whose keys are `Element` objects and values are Python floats. Construct masses with floats such as `1.0`; `Evidence` checks key/value types but does not itself guarantee finite, nonnegative, or normalized masses.
4. Before fusion, check every mass is finite and nonnegative. For a closed-world source, also check total mass is 1 (within an appropriate floating-point tolerance) and the empty-set mass is zero. Confirm each nonempty focal is a subset of the declared frame. Do not silently renormalize invalid input: find out whether missing mass means ignorance or whether excess mass is an import error.

## 2. Read the evidence before deciding

Compute `Bel` and `Pl` on the original evidence before applying a decision transformation:

```python
from dstz import bel, pl

lower = bel(query, evidence)  # mass fully contained in query
upper = pl(query, evidence)  # mass whose focal set intersects query
```

The interval `[Bel(A), Pl(A)]` shows support and remaining possibility for proposition `A`. Only after recording the bounds should you use a transformation such as `pignistic_probability_transformation` or `plausibility_transformation` to rank singleton decisions. A transformed probability answers a decision question and does not preserve the original focal uncertainty.

## 3. Check source dependence and measure conflict

Ask whether reports are conditionally independent evidence about the same question. Copies, forwarded reports, and reports derived from a shared upstream observation are dependent; do not count them as independent inputs to ordinary conjunctive fusion. Align frames and validate the closed-world constraints, then measure conflict before selecting a way to handle it:

```python
from dstz.evpiece import conflict_mass

K = conflict_mass(first, second)
```

`K` is the empty-set mass of the unnormalized pairwise conjunctive combination. It measures incompatible mass under the chosen frame and independence model; it does not by itself establish that sources are truly independent or that disagreement is meaningful. If `K == 1`, `ds_rule` has no nonempty mass to normalize and raises `ValueError`.

## 4. Choose the rule by its conflict interpretation

Choose after inspecting `K`, the source relationship, and what the application means by unresolved disagreement:

- `conjunctive_rule(first, second)`: use for independent sources when you want the raw intersections and the conflict retained on the empty set. This is useful for auditing or for applying an explicit policy later.
- `ds_rule(first, second)`: use for independent, closed-world sources when conditioning on the non-conflicting mass is justified. It removes empty-set mass and normalizes the rest; this can strongly amplify a small compatible remainder.
- `yager_rule(first, second, frame=Ω)`: use when conflicting mass should express renewed ignorance over the complete frame. Pass the full frame explicitly if it contains atoms absent from both reports.
- `dubois_prade_rule(first, second)`: use when each conflicting pair should preserve the union of the two claims, while compatible pairs still go to their intersection. This keeps each disagreement local to the candidates involved.
- `pcr5_rule(first, second)`: use for two sources when each conflicting product should be redistributed to the two original focal elements in proportion to their masses.
- `pcr6_rule(first, second, third, ...)`: use for three or more sources when conflict should be redistributed among all focal elements participating in each conflict. Pass all sources at once; sequential pairwise fusion can produce a different result. For exactly two sources it agrees with PCR5.
- `cautious_rule(first, second)`: consider when sources may reuse or partially share information. It decomposes compatible evidence on the same frame and takes the smaller canonical weight for each simple support factor, so repeated evidence does not strengthen that shared factor. DSTZ requires both inputs to have positive full-frame mass (`m(Ω) > 0`) and the same frame. It preserves empty-set conflict. Forwarded or dependent reports are not independent; when these conditions apply, use cautious combination or remove duplicates before ordinary independent fusion. Do not treat cautious fusion as a generic fix for every dependence structure.

These rules encode different assumptions, so do not choose one only because its output looks convenient. Record the selected rule and why its interpretation matches the application. For PCR6, preserve the source grouping: conflict redistribution depends on which reports participate together.

## 5. Keep sparse evidence and array calculations distinct

Use `Evidence` for sparse mappings from focal sets to scalar masses and for set-based operations such as `bel`, `pl`, and the fusion rules above. For dense calculations over a fixed frame, encode masses as subset-indexed arrays with `mass_vector` and decode with `from_mass_vector`; array length grows as `2**len(Ω)`. DSTZ's array backend can use NumPy, Torch, or JAX through `use_backend`. Keep tensors in the array path for batched computation or autodiff, and convert to `Evidence` when a sparse, interpretable mass mapping is needed. Do not pass array tensors where a fusion function expects an `Evidence` object.

## Runnable example

This two-source example computes bounds before fusion, measures conflict, then applies three distinct conflict policies. Expected output is shown in comments.

```python
from dstz import Element, Evidence, bel, pl
from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule, conflict_mass

rain = Element({"rain"})
dry = Element({"dry"})
frame = {"rain", "dry"}
omega = Element(frame)

forecast = Evidence({rain: 0.42, dry: 0.18, omega: 0.40})
print(round(bel(rain, forecast), 2), round(pl(rain, forecast), 2))
# 0.42 0.82

radar = Evidence({rain: 0.6, omega: 0.4})
station = Evidence({dry: 0.3, omega: 0.7})
print(round(conflict_mass(radar, station), 2))
# 0.18

raw = conjunctive_rule(radar, station)
print(round(raw[Element(set())], 2))
# 0.18
print([round(ds_rule(radar, station)[key], 4) for key in (rain, dry, omega)])
# [0.5122, 0.1463, 0.3415]
print([round(yager_rule(radar, station, frame=frame)[key], 2)
       for key in (rain, dry, omega)])
# [0.42, 0.12, 0.46]
print([round(pcr5_rule(radar, station)[key], 2) for key in (rain, dry, omega)])
# [0.54, 0.18, 0.28]
```

The compatible intersections are the same in each result; only the 0.18 conflict is handled differently. Yager sends it to `Ω`, DS removes it and normalizes, and PCR5 redistributes it to the two conflicting singleton claims.

## References in this repository

- `docs/guides/evidence.md` for Bel, Pl, decision transforms, and a two-source conflict example.
- `docs/guides/tutorial/conflict.md` for conflict interpretation, rule trade-offs, PCR6 grouping, and dependence/duplicate-source cautions.
- `dstz/evpiece/dual.py`, `dstz/evpiece/fusion.py`, and `dstz/evpiece/decomposition.py` for the implemented rule contracts and validation.
