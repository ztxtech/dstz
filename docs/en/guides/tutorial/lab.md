# Comprehensive Experiment: A Forwarded Forecast

Tomorrow there is an outdoor delivery. Switching to a covered vehicle costs 7.5 additional cost units. An open vehicle loses 10 if it rains and 0 if it does not rain. The decision maker uses BetP to compute expected cost. A radar and a ground station each provide one observation, and a platform forwards the radar's raw record. If all three messages are treated as independent observations, how does that affect the vehicle choice?

[![Radar report R7 arrives twice, directly and through the platform. Station report S3 arrives once.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

This experiment has three checks of how repeated observations affect the decision.

1. Compute the conflict, the lower and upper bounds for rain, and the expected cost from two independent records.
2. If the push is counted as a third independent source, does the vehicle choice change?
3. Can the duplicate message be identified from the final mass vector alone?

## Step 1: First Fix the Sources and the Frame

Here the generation processes of the two original observations are treated as independent, and the frame is rain and clear. For each message, record the channel, original observation ID, and mass table in order. When deduplicating by original observation ID, first check whether the mass tables under the same ID agree.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## Step 2: Check the Result by a Different Computation Path

The sparse path intersects focal elements. The vector path arranges values by binary index and implements conjunction through multiplication of commonality functions. Each of the three combination functions here takes two inputs. `reduce` first combines the first two inputs, then merges the remaining observations one by one. In a term-by-term comparison, all four components, including the empty set, must be compared.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

The two vectors have the same length, but one must also check which weather outcome each position denotes. Keep the radar's order as rain, clear and change only the ground station's order to clear, rain, then recompute conjunction.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

After swapping the order, the ground station's 0.3 assigned to clear is interpreted as support for rain. The two terms that were originally mutually exclusive now point to the same outcome, and the conflict drops from 0.18 to 0. At this point the mass of rain is $1-0.4\times0.7=0.72$. This shows that vector operations require all sources to use the same atom order.

## Step 3: Trace the Message That Changes the Decision

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

When the same radar record is combined as two independent pieces of evidence, the mass of rain rises from 0.6 to $1-0.4^2=0.84$. After combining the ground station's observation as well, the conflict changes from 0.18 to 0.252. The unnormalized mass of rain is $0.84\times0.7=0.588$, and that of the full set is $0.16\times0.7=0.112$. BetP is $(0.588+0.112/2)/0.748$. Counting the same record one extra time pushes the expected cost across 7.5.

## Step 4: Read the Evidence Together with the Provenance Record

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

An edge in the graph here records “which original record produced which message.” Two genuinely independent instruments could also happen to report exactly the same numbers, and the final vector cannot distinguish these two cases. Deduplication relies on the observation identifier. If even the provenance relations are uncertain, you can assign mass to candidate provenance graphs as in the [graph-set experiment](graphset.md), but you must also explain separately how dependencies are handled under each graph.

## Variation: Another Radar Happens to Give the Same Values

The platform now transmits an independent observation from another radar, R8. Its masses happen to be identical to those of R7. Reusing the variables from the first four steps, predict the four components and the vehicle choice this time.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

This cost happens to equal the 8.61 computed in Step 3 when the duplicate was miscounted. The difference must be found in the collection records. R8 has its own measurement process, whereas forwarding R7 through the platform adds only one transmission channel. In practice, even when the identifiers differ, one must check whether two devices share upstream data.

## Advanced: When the Provenance Graph Is Also Uncertain, When to Switch Vehicles {#uncertain-source}

The platform has lost the observation identifier. The log permits only two interpretations: forwarding R7 or an independent R8. To make a decision, estimate the probability that the platform message comes from R8 and find the critical probability at which the vehicle choice changes.

Estimating the source probability requires additional collection records or a model. We first find the critical probability below. Use `provenance` above for the forwarding case and build another graph for R8. Take these two graphs to be mutually exclusive and exhaustive complete cases, with each graph's mass equal to the probability assigned to that case after reading the records. Under each graph, use the conditional expected costs computed earlier.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

Let $p$ be the probability of the R8 case. The expected cost of the open vehicle is $(1-p)C_2+pC_3$, where $C_2$ and $C_3$ come from two and three independent observations, respectively. Set this equal to 7.5 and use the unrounded costs to obtain the threshold.

[![The expected costs cross at a probability of 0.3767 that the platform has an independent observation.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

When $p$ equals the unrounded threshold exactly, the two vehicles have equal expected cost. The code above keeps the open vehicle when they tie.

**Interval decision.** If the logs can only constrain $p$ to $[0.3,0.4]$, this range crosses the threshold. Each vehicle is cheaper for part of the compatible probabilities. Under the [minimize worst-case expected loss](decisions.md) criterion, the worst cost of the open vehicle is about 7.54 while the covered vehicle is always 7.5, so choose the covered vehicle. If it is later confirmed that $p$ is at most 0.3, the open vehicle is cheaper throughout the interval.

This weights the costs under the two graphs and averages them. If one directly took the [intersection of the two graphs](graphset.md#partial-graphs), both edges pointing to the platform would disappear, leaving only shared records, and one could not read from it which cost should be used.

**Three things to check when reading the source.** [How conjunction accumulates](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [how vectors multiply and invert](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), and [how BetP handles the empty set](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). To examine other implementations from the literature, continue with [original papers and reproduction experiments](../../development/validation.md).

## Related Resources {#resources}

[BFTA 2025 Lecture 2 · Measuring Inconsistency](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Count the report forwarded by the platform once, then twice. Compare how the empty-set mass and the final action change.

## References {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[Read the research lineage by debate](traditions.md) · [Chapter-by-chapter guide to the classic collection](classics.md) · [Learning path](index.md)
