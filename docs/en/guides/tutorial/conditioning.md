# 3　After Learning That an Event Occurred

!!! abstract "Chapter highlights"
    - **Problem**: After adding the assertion $E=\{甲,乙\}$, how does the mass table update, and what condition does each of the two readings require?
    - **Guide**: After adding the assertion, how should candidate sets and samples each be filtered? Do the two filters give the same answer for the support of 甲?
    - **Method**: Reading one intersects candidate sets with $E$ and normalizes, giving 甲 a belief of 0.7; reading two filters only compatible samples, leaving the conditional probability in $[0.4,0.7]$.
    - **Boundary**: Reading one requires $\operatorname{Pl}(E)>0$; reading two can be computed in closed form from the original table when $\operatorname{Bel}(E)>0$ (so the denominator is positive); the message itself can also be wrong.

**Chapter structure**

```mermaid
mindmap
  root((After learning that an event occurred))
    3.1 Tighten candidate sets
      Intersect with the message
      Normalize by Pl E
    3.2 Filter samples
      Keep only samples in E
      Conditional probability as an interval
    3.3 Split stations first
      Locker 1's bound goes from 0–0.7 to 0–1
      Adding equal splitting gives 0.35 and 0.5
    Boundary and conditions
      The two readings have different conditions
      Removed mass does not enter the result
```

### Earlier review

Unit 1 takes the candidate set pointed to by each record as an object carrying support: adding the masses of focal elements falling entirely inside an event gives a lower bound, and adding the masses of focal elements intersecting the event gives an upper bound. Unit 2 supplies the reverse direction: going by increasing set size, subtract the masses of proper subsets from the lower bound $\operatorname{Bel}$ to recover $m(A)$; the same page also defines the commonality function $Q(A)=\sum_{B\supseteq A}m(B)$, adding the masses of focal elements containing $A$. These conversions happen only within one mass table, and the table itself does not change with messages.

Units 1 and 2 both give readings inside given evidence and do not explain how the table is recalculated after an event is observed. This chapter starts from $m(\{甲\})=0.2$, $m(\{乙\})=0.3$, and $m(\{甲,丙\})=0.5$ (where 甲, 乙, and 丙 stand for stations A, B, and C and are kept as labels in the code below). When the message $E=\{甲,乙\}$ arrives, one must distinguish two readings: one tightens the candidate set of every record, and the other filters out samples outside the event. The two have different preconditions and give different answers for the same event.

### Limitations so far

- **Static relations**: The mass, Bel/Pl, and commonality function of Unit 2 are mutually invertible, and none changes with a message.
- **Deleting alone is not enough**: For $E=\{甲,乙\}$, all three focal elements intersect the message, so deleting without changing the table leaves the support of 甲 at 0.2; after intersecting one by one, $\{甲,丙\}$ shrinks to $\{甲\}$, giving support 0.7.
- **Intersection is needed after exclusion too**: When the message narrows to 甲, the $\{乙\}$ of mass 0.3 is removed entirely, and the remaining 0.7 is normalized to 1; excluding alone without intersecting $\{甲,丙\}$ with 甲 gives 甲 support of only $0.2/0.7\approx0.29$, while intersecting moves the entire $\{甲,丙\}$ block to 甲, giving support 1.
- **Readings not separated**: When the message only filters parcels already delivered, the part of category-three records delivered to 丙 leaves the denominator, and the probability of 甲 is $[0.4,0.7]$ rather than 0.7.

### Insights of this unit

- **Dempster conditioning**: Write the message as unit mass on $E$; conjunction with the original and normalization gives denominator $\operatorname{Pl}(E)$.
- **Equivalent rewrite**: $B\cap E$ falls inside $A$ if and only if the original focal element $B$ falls inside $A\cup E^c$; focal elements entirely inside $E^c$ must be subtracted.
- **This example**: All three focal elements intersect $E$, so the denominator is 1; $\{甲,丙\}$ shrinks to $\{甲\}$, its mass remains 0.5, and the mass of 甲 is $0.2+0.5=0.7$.
- **Filtering samples only**: Let the share of category-three records assigned to 甲 be $x\in[0,0.5]$; the conditional probability $(0.2+x)/(0.5+x)$ has endpoints 0.4 and 0.7.
- **Conditional belief**: Fagin and Halpern take the infimum of this set of conditional probabilities; when $\operatorname{Bel}(E)>0$ (denominator positive), the lower bound can be computed in closed form from the original table, and here the denominator is $0.2+0.3$.

!!! important "Core formula"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### Boundary and cost

- **Separate conditions**: Reading one requires $\operatorname{Pl}(E)>0$; for reading two, the closed-form lower bound from the original table holds when $\operatorname{Bel}(E)>0$ (so the denominator is positive); the code on this page treats closed-world evidence, requiring $m(\varnothing)=0$ and total mass 1.
- **The message can also be wrong**: Both paths inherit the reliability requirements of the combination rule; the assertion itself comes from an observation.
- **Where removed mass goes**: The removed mass is $1-\operatorname{Pl}(E)$; reading one retains its effect only through the denominator, so the result alone cannot tell how much was removed.
- **Refinement adds an assumption**: Section 3.3 splits station 甲 into two lockers; locker 1's bound changes from $[0,0.7]$ to $[0,1]$, and only adding an equal-split assumption gives 0.35 and 0.5.

!!! warning "Common pitfalls"
    Reading one requires $\operatorname{Pl}(E)>0$ and gives 0.7; reading two filters samples and gives the conditional probability range $[0.4,0.7]$, whose infimum (conditional belief) is 0.4, computed in closed form from the original table when $\operatorname{Bel}(E)>0$ (denominator positive). The conditions differ, so the two cannot be substituted for each other.

## 3.1　Approach one　Tighten the candidate set of every record {#_1}

The first reading treats the message as a restriction on candidate sets: it constrains how broad a commitment each record can still make. Write the new evidence as $m_E(E)=1$, where $E=\{甲,乙\}$. Intersect each original candidate set with $E$. Compatible records are kept, completely incompatible records are removed, and the remaining mass is normalized proportionally. This is called Dempster conditioning. For a query event $A$, it requires $\operatorname{Pl}(E)>0$.

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

Here $E^c$ is the complement of $E$ in the frame. How is the numerator obtained? The intersection $B\cap E$ falls inside $A$ if and only if the original focal element $B$ falls inside $A\cup E^c$. Focal elements entirely inside $E^c$ become empty after intersecting with $E$, so they must be subtracted. The denominator is the total mass of all focal elements intersecting $E$.

In this example all three original focal elements intersect $E$, so the denominator is 1. The candidate set of category-three records shrinks from {甲, 丙} to {甲}, and its mass remains 0.5. The mass of 甲 is therefore $0.2+0.5=0.7$.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2　Approach two　Filter parcels that have already arrived {#_2}

The first reading assigns the whole 0.5 block to 甲; under the sample-filtering reading, the part of this block delivered to 丙 leaves the denominator, and the probability of 甲 is no longer a fixed value. If the parcel has already arrived and the logistics system only filters samples that are "actually at 甲 or 乙", the part of category-three records originally delivered to 丙 is filtered out. Let the mass assigned to 甲 within category-three records be $x$; it can range from 0 to 0.5. The total mass already at 甲 or 乙 is $0.5+x$.

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

Write the fraction as $1-0.3/(0.5+x)$; it is increasing in $x$. If all category-three parcels were delivered to 丙, only the first two categories remain after filtering, and 甲 accounts for $0.2/0.5=0.4$. If all were delivered to 甲, all three categories remain, and 甲 accounts for 0.7. This gives the interval $[0.4,0.7]$. The conditional belief studied by Fagin and Halpern takes the infimum of this set of conditional probabilities. When $\operatorname{Bel}(E)>0$, the denominator is guaranteed positive, and the lower bound can be computed directly from the original table.

[![Conditioning each probability gives a rising curve from 0.4 to 0.7. Intersecting every record gives 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

In this example the denominator is $0.2+0.3$. The first approach makes the new constraint act on candidate sets, preserving relative weights among compatible records. The second conditions each compatible distribution on $E$, and the share of 甲 among remaining samples varies with $x$. How the records were produced determines which interpretation to use. [Fagin and Halpern, Theorem 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray, Chapter 22 of the anthology](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3　Variation　Split the station first {#_3}

Approach one gives one number for station 甲 as a whole; how the bounds follow when moving down to the locker level must be stated separately. Split station 甲 into two lockers, and let station 乙 have only one locker. Continuing with the result of approach one, first only know that the parcel arrived at 甲 or 乙. Can each locker of station 甲 now receive 0.35? If a text message then confirms that the parcel arrived at station 甲, how does the answer change?

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**Solution.** Before the text message arrives, the 0.7 of 甲 goes to the union of the two lockers, and locker 1's bound is $[0,0.7]$. After the message arrives, 乙 is excluded, the union of the two lockers receives 1, and locker 1's bound becomes $[0,1]$. If an equal-split assumption is added, the values assigned to locker 1 in the two stages are 0.35 and 0.5, respectively. A message that determines the station still allows either of the two lockers.

First see the [event-update usage](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning), then how [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) constructs unit mass and calls `ds_rule`. The second approach enumerates endpoints directly on this page. For frame transformations see [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement).

The question left open is precisely this message: here it is treated as absolutely certain evidence, but in practice it also comes from observation and can be wrong. The next chapter combines two sources that can both be wrong.

## 3.4　Related resources {#resources}

[BFTA 2025 Lecture 6 · Imprecise probability](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. First condition each compatible probability, then find the minimum and maximum of the conditional probability.

## 3.5　References {#references}

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[Next unit　How to combine two messages](combination.md) · [Learning path](index.md)
