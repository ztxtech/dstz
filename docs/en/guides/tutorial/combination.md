---
title: Dempster–Shafer Evidence Combination Rules and a Python Example
description: Hand-calculate the conflict mass 0.18 from radar and ground-station forecasts, then use DSTZ to compare conjunctive, Dempster-normalized, and disjunctive rules and see how high conflict changes the fused result.
image: assets/intersection.png
---

# 4　How to Combine Two Messages

!!! abstract "Key Points"
    - **Question**: How do two reports combine into one mass function, and under what conditions does changing the order or merging step by step give the same result?
    - **Guidance**: When both reports hold at once, which set must the candidate lie in? Where does the probability of each pair of candidates appearing together come from? How is the part with an empty intersection handled under compatibility?
    - **Method**: Multiply pairs → aggregate by intersection → handle the conflict mass $K$ separately; divide by $1-K$ under compatibility.
    - **Boundaries**: Independence is a prerequisite; the rule is undefined when $K=1$; report $1-K$ along with the result.

**Chapter structure**

```mermaid
mindmap
  root((How to Combine Two Messages))
    4.1 Three-step construction
      Pairwise multiplication
      Aggregate by intersection
      Conflict mass K
    4.2 Tiny compatible mass
      Report 1-K alongside the result
    4.3 Variants
      Drop c, then normalize
      Undefined when K=1
    Boundaries and costs
      Independence is required
      Normalization requires K to be less than 1
```

### Review of Previous Chapters

Unit 1 added the probability of each record to the candidate set it points to, obtaining masses, then summed the masses of focal elements fully inside an event to get a lower bound and the masses of focal elements intersecting the event to get an upper bound; the rainfall record thereby yields a lower bound of 0.42 and an upper bound of 0.82. Unit 2 replaced the summation condition with "focal element $B$ contains $A$" and defined the commonality function $Q(A)=\sum_{B\supseteq A}m(B)$, turning unnormalized conjunction into termwise multiplication in $Q$; multiplying and then inverting two identical, mutually independent mass tables gives an empty set of 0.08 and singleton a of 0.56 after unnormalized conjunction. Unit 3 wrote a new message as unit mass $m_E(E)=1$ on event $E$, conjoined it with the original evidence, and normalized by $\operatorname{Pl}(E)$.

The conjunction in Unit 3 had unit mass on only one side, so it merely added an assertion; after normalization, the mass of the empty set was divided away without further account. When two reports both carrying several focal elements meet, how candidate sets pair up, how products aggregate by intersection, and where mass with an empty intersection can go besides leaving the denominator had not been defined; the three-step construction in this chapter exists for that purpose.

### Earlier Limitations

- **Arithmetic mean**: Averaging the positions of radar (rain 0.6, full set 0.4) and ground station (dry 0.3, full set 0.7) gives 0.3, 0.15, and 0.55, without comparing candidate sets.
- **Taking conservative values**: Taking the pointwise minimum of the two sources' likelihoods gives rain's likelihood as $\min(1,0.7)=0.7$, the same as using only the ground station; the radar's 0.6 leaves no trace in the combined result.
- **Adding term by term**: The total becomes 2, which is no longer a mass function.
- **Intersecting item by item**: The conditioning in Unit 3 absorbs only one constraint; there is no corresponding operation when a second report arrives.
- **Missing prerequisite**: $m_1(B)m_2(C)$ holds only for independent draws; after computing the empty-set mass, there is nowhere for it to go.

### Insights of This Unit

- **Three-step construction**: ① Pair candidates to define the probability $m_1(B)m_2(C)$ (same time and place, independent of each other); ② aggregate by intersection to get $m_{\cap}(A)$; ③ handle empty-set terms separately, dividing non-empty terms by $1-K$ under compatibility.
- **Why divide by $1-K$**: Under compatibility, the total mass is exactly $1-K$; the relative weights of non-empty terms are unchanged, and rain and dry remain in the ratio $0.42:0.12$.
- **Intersection or union**: An intersection corresponds to both reports being true; a union corresponds to at least one report's candidate set containing the true value. The union of all four cells is the full set.
- **Three outputs**: Conjunction answers "what do both allow in common", normalization answers "what remains under compatibility", and disjunction answers "what can be ruled out when at least one report is true"; disjunction only replaces the intersection in the second step with a union.

!!! important "Core Formula"
    $$m_D(A)=\frac{\sum_{B\cap C=A}m_1(B)m_2(C)}{1-K},\qquad K=\sum_{B\cap C=\varnothing}m_1(B)m_2(C)$$

### Boundaries and Costs

- **Independence**: It is not in the table and is not implied by the definition; two reports from the same sensor count the same source twice.
- **Normalization requires $K<1$**: In 4.3, deleting the shared c and renormalizing the remaining mass leaves $1-K=0$, so Dempster's rule cannot normalize; if a and b could both hold, redefine the frame.
- **$1-K$ is not in the result**: In 4.2 the compatible mass is $0.01^2=0.0001$; after normalization $m_D(\{c\})=1$, so reporting must give $1-K=0.0001$ as well.
- **What comes next**: Where conflict mass goes and how repeated sources and reliability are accounted for are left for Unit 5.

!!! warning "Common Pitfalls"
    Treating the $1-K$ in 4.2 as a normalization factor that can be moved anywhere is wrong: deleting the shared c in 4.3, normalizing, and then pairing gives $1-K=0$, and the rule is undefined.

## 4.1　Splitting One Combination into Three Steps {#_1}

Each of the two reports distributes mass among several candidate sets; one pairing consists of a candidate set from one device and a candidate set from the other. To give "both hold" a numerical value, first assign a probability to each pairing, then decide which pairings enter the result and what happens to the remaining mass. A pairing also has a prerequisite: the two reports refer to the same time, place, and weather definition.

**Step 1: Compute the probability of each pair of candidate sets appearing.** Suppose the radar gives candidate set $B$ and the ground station gives candidate set $C$. Under the independence assumption, the probability of this pair appearing is $m_1(B)m_2(C)$.

**Step 2: Aggregate mass by intersection.** Weather that satisfies both reports must belong to $B\cap C$. Several pairs of candidate sets may produce the same intersection $A$, so the masses of these pairs must be added.

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

Here "dry" stands for all no-rain situations, and the full set is $\Omega$.

| Radar and ground station | Dry, 0.3 | Full set, 0.7 |
| --- | --- | --- |
| Rain, 0.6 | Empty set, 0.18 | Rain, 0.42 |
| Full set, 0.4 | Dry, 0.12 | Full set, 0.28 |

[![Four intersections have masses 0.18, 0.42, 0.12 and 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

Row height represents the mass given by the radar, and column width represents the mass given by the ground station. The area in the upper left is the conflict mass $0.6\times0.3=0.18$.

**Step 3: Decide how to handle conflict.** Let $K=m_{\cap}(\varnothing)$. If we condition on both sides being compatible, keep the total mass $1-K$ and rescale it to 1. This is the normalized Dempster rule, which requires $K<1$.

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

The four columns of the output correspond, in order, to the empty set, rain, dry, and the full set. The first row keeps the conflict 0.18. The second row divides the non-empty terms by $0.82$; the mass of rain changes from $0.42$ to $0.42/0.82\approx0.5122$. The ratio of the masses of rain and dry is still $0.42:0.12$, so normalization preserves the relative weights among non-empty terms.

Swapping the two reports only changes the order of pair summation, and both conjunction and normalization are unchanged; merging three or more reports step by step gives the same table as matching all pairs and then normalizing, as long as $1-K>0$ at each step.

The third row uses the disjunctive rule. When we only know that at least one candidate set contains the true value, taking the union of the two covers the true value. The union results of the four cells all happen to be the full set. The three questions answered by conjunction, normalization, and disjunction are, respectively: what both sides allow in common, what remains under compatibility, and what can be ruled out when at least one report is true. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　Interpreting the Normalized Result When Compatible Mass Is Tiny {#_2}

Step 3 divides all non-empty terms by $1-K$; whether the compatible mass is 0.82 or 0.0001, the result again reduces to a mass function, and the size of $1-K$ cannot be seen from the result. This section looks at the case where $1-K$ is extremely small, borrowing the structure of Zadeh's counterexample. The first report gives 0.99 to a and 0.01 to c; the second gives 0.99 to b and 0.01 to c. Only c and c are compatible. First predict the normalized result, then run the code below; the last two queries inspect the unnormalized result and the normalized result in turn.

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

The mass with which both reports support c is $0.01^2=0.0001$. After normalization $m_D(\{c\})=1$, because c is the only candidate under compatibility. When reporting this result, $1-K=0.0001$ should be given at the same time. This lets readers judge how small the compatible mass on which the conclusion depends is, and check accordingly whether the frame of discernment is complete and whether the two sources describe the same object. [Zadeh's discussion](https://doi.org/10.1142/9789814261302_0033) · [Smets's analysis of conflict](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　Variant: What If Both Sides Drop c and Normalize {#c}

The normalization in 4.2 happens after pairing, so conflict mass is computed first and then divided away. If, before merging, we treat the small mass c shared by both reports as noise and delete it, and renormalize each side's remaining mass to 1, the two reports become $m_1'(\{a\})=1$ and $m_2'(\{b\})=1$. The only remaining pairing is then a with b, whose intersection is empty, so conflict becomes all the mass: $K=1$, $1-K=0$, and Dempster's rule cannot normalize. This variant shows that keeping or deleting small mass, and where normalization sits, both affect the conclusion.

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**Explanation.** Under complete conflict the denominator is zero. If we merely add a positive number to the denominator, the numerators of all non-empty terms are still zero, so the total mass after normalization is also zero. If a and b can both hold in the actual problem, redefine the frame so that it includes the state where both hold simultaneously.

From [conjunctive usage](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule), go into [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) and identify the two steps of pairwise multiplication and accumulation for equal keys. Then look at [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule). DSTZ directly sums non-empty mass, which can reduce the precision loss from subtraction when conflict is close to 1.

Where $K$ went, what to do when a shared sensor counts the same source twice, and how to handle sources whose reliability is not absolutely guaranteed are left for the next unit.

## 4.4　Related Resources {#resources}

[BFTA 2025 Lecture 3 · Combining Belief Functions](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Use the same pairing table to compare conjunction and disjunction and find the cells where the two rules begin to diverge.

## 4.5　References {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[Next unit　Conflict, Reliability, and Repeated Sources](conflict.md) · [Learning Path](index.md)
