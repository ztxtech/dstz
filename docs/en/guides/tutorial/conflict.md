# 5　Conflict, Reliability, and Repeated Sources

!!! abstract "Chapter Highlights"
    - **Question**: What does an empty-set mass of 0.18 in the paired result mean, and can it be called conflict? How should the same table be read when sources are duplicated or the frame is incomplete?
    - **Guiding questions**: Where can empty-set mass go, and where does each destination take the conflict? What do empty-set mass, the distance between two pignistic probability distributions (BetP vectors), and the Jousselme distance each measure? Can the presence of conflict be determined from just one of these numbers? Why can the same record forwarded twice not be counted as independent sources?
    - **Approach**: Compare four destinations for empty-set mass, measure the two pieces of evidence with Liu's $\operatorname{difBetP}$ and the Jousselme distance, and deduplicate repeated sources with cautious conjunction when $m(\Omega)>0$.
    - **Limits**: Measuring and handling conflict are separate tasks; distribution depends on source grouping, and discount factors are supplied externally. Dempster's normalization rule is undefined when $K=1$, but retaining the empty set or using another handling rule still permits computation.

**Chapter structure**

```mermaid
mindmap
  root((Conflict, Reliability, and Repeated Sources))
    5.1 Four destinations
      Empty set and full set
      Union and proportional redistribution
    5.2 Order of combination
      Pairwise combination changes the allocation
      Merge multiple sources at once
    5.3-5.5 Coexistence, an open frame, and phase
      Conflict is not disagreement when claims can coexist
      Empty-set mass can mean the frame is incomplete
      Keep complex-mass sums and moduli separate
    5.6-5.7 Deduplication and discounting
      Cautious conjunction takes the smaller weight
      Repeated input does not amplify
      Discounting cannot replace deduplication
```

### Review of Previous Material

Unit 4 multiplied the candidate sets of two reports pairwise and grouped the products by intersection. The radar gave rain 0.6 and the full set 0.4, while the ground station gave clear 0.3 and the full set 0.7. Of the four pairwise products, the pair whose intersection was empty yielded $K=0.6\times0.3=0.18$; the other three were assigned by intersection to rain 0.42, clear 0.12, and the full set 0.28. Under the compatibility condition, the non-empty terms were divided by $1-K=0.82$, so the mass of rain became $0.42/0.82\approx0.5122$. Unit 4 also replaced intersection with union through the disjunctive rule, obtaining only the full set with mass 1 in this example.

Unit 4 demonstrated only two ways to handle empty-set mass: unnormalized conjunction leaves it in the empty set, while Dempster's rule excludes the empty-set term from the numerator and uses the total non-empty mass $1-K$ as the denominator. It did not answer what $0.18$ itself represents, whether it counts as conflict, or what other placements exist; likewise, pairwise multiplication requires independent draws, leaving no place for repeated sources or reliability. This chapter first compares four destinations for empty-set mass and then addresses these source issues.

### Limitations of Previous Material

- **Conflict meaning and destination unresolved**: Unit 4 demonstrated only normalization that removes the empty set and unnormalization that leaves it there. It provided no basis for what an empty-set mass of 0.18 after pairing means, whether it can be called conflict, or when to move it to the full set, give it to the union, or redistribute it proportionally.
- **Independence and repeated sources**: Pairwise multiplication holds only for independent sources. Two devices reading the same record count the same support twice. When a and b each have mass 0.5, the Jousselme distance (and the $\operatorname{difBetP}$ discussed later) is zero, while the pairwise conflict is $2\times0.5\times0.5=0.5$.
- **Normalization amplifies assertions**: A assigns 0.99 to a and 0.01 to c, while B assigns 0.99 to b and 0.01 to c. The compatible mass is $1-K=0.0001$, and normalization gives $m(\{c\})=1$; when $K=1$, the denominator is zero and the rule is undefined (4.2, 4.3).

[![The two off-diagonal outcomes each contribute 0.25 to the conflict.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` measures the mass with an empty intersection in unnormalized conjunction, that is, the sum of pairwise products from the two tables; whether independence holds must be checked separately. The Jousselme distance first compares two mass vectors and then uses the intersection-over-union ratio to assign similarity to overlapping focal elements. Weiru Liu considers both quantities together: empty-set mass and the distance between the pignistic probability distributions (BetP, defined in Unit 6) of two pieces of evidence,

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

where $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$; conflict is declared only when both exceed a given threshold. In this example the two BetP distributions are identical, so $\operatorname{difBetP}=0$; the Jousselme distance computed separately here is also zero. By contrast, the radar and ground station in 4.1 have BetP distributions of rain 0.8/clear 0.2 and rain 0.35/clear 0.65, respectively, giving $\operatorname{difBetP}=0.45$ while $K=0.18$. The two numbers measure different aspects. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier, and Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### Insights from This Unit

- **Empty-set mass can be placed**: Section 5.1 compares four destinations using two pieces of evidence that support mutually exclusive singletons and whose intersection is empty: unnormalized conjunction retains it in the empty set, Yager assigns it to the full set, Dubois–Prade assigns it to the union, and PCR5 redistributes it proportionally.
- **The Pl of c is 1 only under Yager**: Under the other three rules it is 0. Measuring conflict is separate from handling it, and handling changes the conclusion by itself.
- **Independence must be handled separately**: Forwarding and copying destroy independence. Denœux's cautious conjunction first decomposes both sources onto the same simple support functions and takes the smaller weight for each shared factor, so repeated input does not amplify (5.6).
- **Three separate layers**: Measurement, deduplication, and discounting each have their own role and cannot be replaced by a single coefficient.

!!! important "Key Conclusion"
    The three notions are defined differently: for the same pair of reports, $K=0.5$, while the distance between the two BetP distributions and the Jousselme distance are both 0.

### Boundaries and Costs

- **Same frame**: Empty-set mass and $\operatorname{difBetP}$ must both be computed on the same frame. With repeated sources, empty-set mass is amplified: the two pignistic probability distributions are identical and $\operatorname{difBetP}=0$, while $K=0.5$ is only the output of pairwise combination and does not constitute conflict under Liu 2006.
- **All sources supplied at once**: PCR6 and repeated pairwise PCR5 give different results. With three sources, their grouping changes which party the conflict returns to (5.2).
- **Conditions for cautious conjunction**: Decomposition requires the same frame and a strictly positive mass on the full set. Canonical weights may exceed 1, and direct probabilistic interpretation applies only to ordinary simple support functions (5.6).
- **Discounting and the empty set**: Discount factors are not inferred from the data. An empty set may also mean that the frame omits possibilities (Section 5.4); what total to divide by during normalization is addressed in Section 6.1, which computes BetP using the non-empty total while retaining the original table for conflict inspection.
- **Handoff boundary**: This unit supplies bounds, destinations, and diagnostic criteria; action ranking is left to Unit 6.

!!! warning "Common Pitfall"
    When the same record is forwarded twice, the pairwise conflict $K=0.5$ for a and b each with mass 0.5 reflects only the mutual exclusivity of a and b together with duplicate counting; it cannot be treated as conflict between two independent sources. Here $m(\Omega)=0$, so this implementation cannot directly perform canonical decomposition; such evidence must retain only one copy or use a dedicated rule. If discounting is used to make $m(\Omega)>0$, it must be stated that this changes the evidence and the parameters must be reported; it cannot be called a neutral comparison.

## 5.1　One Conflict, Four Destinations {#_1}

To place conflict mass onto a set, start with an extreme example. Let the frame have three mutually exclusive atoms, a, b, and c. Two pieces of evidence assert a and b, respectively. Their focal elements have an empty intersection, and the conflict mass is 1. Compare the following four rules to determine which preserves the possibility of c.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| Rule | Interpretation of this pair's conflict | With partial conflict |
| --- | --- | --- |
| Unnormalized conjunction | Explicitly records that the two cannot hold simultaneously | The empty set accumulates all products of conflicting masses |
| Yager | Withdraws the judgment, leaving everything in the full set unresolved | Assigns the combined conflict to the explicit full set |
| Dubois–Prade mixed rule | At least preserves the candidates mentioned by the conflicting parties | Each conflicting pair goes to its union separately, while compatible pairs still intersect |
| PCR5 | Returns the contested mass proportionally to both parties | If the two masses are $x,y>0$, $x^2y/(x+y)$ of the product $xy$ returns to the first term |

Of these four results, only Yager's rule assigns the conflict to the full set containing c, so c has Pl 1. The Dubois–Prade rule assigns this conflict to {a,b}, so c has Pl 0.

Disjunction takes the union of **all** pairs. Replacing one side with {a,b} while keeping the other at {a} reveals the difference between disjunction and the Dubois–Prade mixed rule. Multi-source PCR6 requires all sources to be supplied at once; distributing conflict once midway can change the result. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois and Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　Why One-Time and Pairwise Combination Differ {#redistribution}

When conflict is returned to both parties, how much each receives depends on how many sources participate in the conflict, and the order of combination changes that number. Three independent sources allocate all their mass to a, a, and b, respectively. PCR6 redistributes conflict products in proportion to each source's mass participating in the conflict. All three masses are 1, so each source receives $1/3$; two of them correspond to a, for a total of $2/3$. If the two reports supporting a are combined first, the intermediate result retains only mass 1 on a and can no longer reflect the original number of sources. Combining it with b then gives each side $1/2$. Two-source PCR6 is equivalent to PCR5, so two applications of PCR5 below demonstrate pairwise combination.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

The last four lines instead use the compatible a and ab. Intersection retains a, union retains ab, and the mean is equivalent to selecting one report with equal probability. With zero conflict, Florea's symmetric weighting returns the intersection; as conflict rises, it gives more weight to the union. The rule weights intersection and union as $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$. Changing the second report so that half supports b and half goes to ab gives conflict 0.5, and the mass of a becomes $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$. [Florea et al.](https://doi.org/10.1016/j.inffus.2008.08.007) · [weight conventions](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

The last line compares two reports each having only one focal element. The squared distance is then 1 minus the intersection-over-union ratio. The intersection-over-union ratio of a and ab is one half, while that of a and b is zero. Any two distinct sets with a common member can make that overlap visible in the distance.

## 5.3　When Two Descriptions Can Hold Simultaneously {#overlap}

All four destinations above assume that a and b are mutually exclusive. If the two descriptions can coexist, the premise that their intersection is empty does not hold, and conflict mass does not indicate genuine disagreement. Replace a and b with “fragile” and “requires refrigeration.” Two sensors each confirm one of them. Does the judgment that their intersection is empty still hold?

Dezert and Smarandache's DSmT starts from propositions and allows expressions built from intersection and union. The free model retains the intersection of the two items, while the hybrid model can exclude some cases according to domain constraints. When reading the original work, first identify which intersections the model declares empty, then examine the combination rule. [Introduction to DSmT](https://arxiv.org/abs/0903.0279) The example below first refines the propositions into mutually exclusive packaging states, then uses ordinary set intersection and Dempster's rule on the refined frame; the combination formulas for the DSmT free and hybrid models are not developed on this page.

In this small example, we can understand the situation through four mutually exclusive packaging states: three have support, and the fourth, “neither,” is excluded by both sensors and has mass zero. Each atom is a complete description, and the two sensors each leave two of them. This allows a comparison using ordinary set operations.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

The fourth state, “neither,” does not appear in the code's frame, which is equivalent to giving it mass zero. If a business rule truly prohibits “both,” remove that state and the conflict returns to 1. What changes the result in this example is which states are allowed to occur. PCR5 above, by contrast, distributes conflict that has already arisen within a given frame.

## 5.4　What Empty-Set Mass Means When Candidates May Be Omitted {#open-world}

Mass in the empty set has another possible origin: it may mean not that something is impossible, but that the frame fails to list it. Both sorters choose a station from a and b, but there is actually another station not yet registered. Consider two tables with total mass 1. The first comes from a single source and reserves 0.2 for a possibility outside the frame. The second comes from two closed-world sources: one supports only a, and the other assigns 0.2 to b and retains the rest. Can conjunction distinguish these two origins?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

Under the open-world interpretation of [generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2), the empty-set entry in the first table expresses an incomplete frame. The 0.2 in the second table can be traced to mutually exclusive reports. The two tables have the same positive-mass entries, yet the interpretation depends on the collection process. If an additional station c has been confirmed, the frame can be extended explicitly, this entry assigned to c, and the upper bound for “at a or b” queried. This example compares only representation and semantics. `conflict_mass` and the Jousselme distance require closed-world input; to compute these two quantities on an open-world table, first extend the frame or handle the empty-set entry separately. [Unit 6](decisions.md) computes BetP on a table that retains the empty-set entry by normalizing over the non-empty total, and separately lists 0.56 using denominator 1 for comparison.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　How D Numbers Retain Unallocated Shares {#d-numbers}

Two panels of judges rate on the same 100-point scale and give scores of 60 and 90. Panel A assigns support 0.4 to each score and leaves 0.2 unallocated. Panel B assigns 0.5 to each. Taking a weighted average only of the support values already given yields 75 for both panels. Can this mean reveal which panel retained an opinion?

Definition 9 of the [original D-number paper](https://arxiv.org/abs/1405.3175v1) allows totals below 1 and allows candidate descriptions to overlap. Here we take the scalar-point case of equation (16), with the empty-set entry set to zero. The integral representation in equation (17) is $I(D)=\sum_i b_i v_i$, where $b_i$ is the score and $v_i$ is the support allocated to that score.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

The three columns are the unallocated share, the integral value, and the mean computed over allocated shares. Panel A's integral value is 15 points below Panel B's 75. This is only an arithmetic comparison with Panel B and happens to equal $0.2\times75$; the unallocated share itself assigns no score. Keeping the first two columns is necessary to distinguish “everyone gives 60” from “only 80% support is allocated, averaging 75 over the allocated portion.”

## 5.5　When Mass Itself Has Phase {#complex}

The previous sections all assume that mass is real and can be added entry by entry. In [complex belief assignment](https://doi.org/10.1007/s10489-019-01617-y), mass is a complex number with magnitude and phase. Construct a two-element example using Python complex numbers, with empty-set mass zero and the imaginary parts of the two singletons cancelling each other. Compare “sum first, then take the modulus” with “take the modulus first, then sum.”

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

Both complex masses have magnitude less than 1, but the sum of their magnitudes is $1.4142>1$, so magnitudes cannot be added directly as probabilities. Replace them with two real masses of 0.5, and the phase difference disappears, making the two orders agree. Python is used here to work through the constraints on complex mass. DSTZ's `Evidence` stores real masses. The complex numbers appearing in the [Fourier transform](spectral.md#fourier) come from multiplying real masses by frequency factors.

## 5.6　How Much Trust Does One Forward Add {#_2}

This is where repeated sources reveal their consequences: conjunction requires the two reports to be independent, and forwarding or copying breaks exactly this condition. A new report assigns 0.6 to a and leaves the rest to the full set. If two independent sources both report this, a remains unconfirmed only when both leave the judgment to the full set, so the mass explicitly supporting a is $1-0.4^2=0.84$. If it is merely the same message forwarded twice, the source record already gives us enough information to deduplicate it.

When sources may partially overlap, Denœux's cautious conjunction first decomposes both sides onto the same simple support functions. For this example, only one factor is needed. That factor gives the full set mass $w=0.4$ and $\{a\}$ mass $1-w=0.6$. Independent conjunction multiplies the two weights, while cautious conjunction takes the smaller weight for the same factor. When the same weight is input repeatedly, the minimum is still that weight itself.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

The last line demonstrates reliability discounting. Suppose the probability that the source is reliable is 0.8; when the source is unreliable, it supports only the full set. After discounting, the mass of a is $0.8\times0.6=0.48$, and the mass of the full set is $0.8\times0.4+0.2=0.52$. Discounting describes the reliability of an individual source. Cautious conjunction handles information overlap among multiple sources. General canonical weights may exceed 1, and direct probabilistic interpretation applies only to ordinary simple support functions. DSTZ's current decomposition requires the same frame and strictly positive mass on the full set. [Denœux's combination of nondistinct sources](https://doi.org/10.1016/j.artint.2007.05.008)

To recover multiple simple support functions from one conjunction result, continue with [canonical decomposition, internal conflict, and evidence withdrawal](decomposition.md).

## 5.7　Variation: Can Reliability Discounting of a Copy Replace Deduplication? {#_3}

Can combining an original with a copy of reliability 0.8 as independent sources replace deduplication?

**Answer.** Discounting handles reliability, while deduplication handles duplication; the two are not interchangeable. If an original and a copy of reliability 0.8 are combined as independent sources, the mass of a is $1-0.4\times0.52=0.792$, still higher than the original's 0.6. Look at [how discounting works](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting) and the [cautious conjunction source](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) to locate reliability multiplication and minimum-weight selection, respectively. Returning to the radar's 0.6 and the ground station's 0.3 in 4.1, the conflict 0.18 is redistributed in proportion to the two masses: rain receives $0.18\times0.6/0.9=0.12$ and clear receives 0.06; after adding compatible terms, they become 0.54 and 0.18, while the full set remains 0.28. [PCR5 source](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

None of these results can yet rank actions: under Yager's rule the Pl of c is 1, PCR5 returns mass rather than making a choice, and discount factors must still be supplied externally. Starting from these bounds, Unit 6 converts them into comparable numbers.

## 5.8　Related Resources {#resources}

[BFTA 2025 Lecture 2 · Measuring Inconsistency](https://www.bfasociety.org/BFTA2025/index.html#programme) provides publicly available lecture notes. Using the two identical reports from this chapter, check which metrics are zero and which are nonzero, and explain the differences.

## 5.9　References {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Next unit　From Belief to Action](decisions.md) · [Learning Path](index.md)
