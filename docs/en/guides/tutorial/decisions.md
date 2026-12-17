# 6　From Belief to Action

!!! abstract "Chapter Highlights"
    - **Question**: Given a mass table and candidate actions, how can intervals be compressed into choices, and where does empty-set mass go?
    - **Guiding questions**: How is a focal element's mass apportioned to atoms, and does empty-set mass count in the denominator? Intervals can only eliminate actions; what if both remain? When rain is split into two candidates, how do the shares change?
    - **Approach**: BetP divides each non-empty focal element's mass equally among the atoms it contains and then divides by the total non-empty mass, giving rain 0.6829, above the threshold 0.6; alternatively, retain the interval for dominance filtering.
    - **Limits**: Equal division is a convention, and the atomic partition must be fixed first; keeping or removing the empty set flips the conclusion, so the criterion must be stated together with the probability.

**Chapter structure**

```mermaid
mindmap
  root((From Belief to Action))
    6.1 Two levels
      Belief level keeps the empty set
      Decision level divides mass equally
    6.2 Decision criteria
      Minimum expected loss under BetP
      Worst case and dominance filtering
    6.3 Split rain into two
      Equal division acts on atoms
      Refine first, then divide
    Limits and costs
      Atomic partition fixed first
      Criteria not determined by data
```

### Review of Previous Material

Unit 1 added the masses of focal elements lying entirely inside an event to obtain the lower bound, and added the masses of focal elements intersecting the event to obtain the upper bound; the single-station rain record gives $\operatorname{Bel}(雨)=0.42$ and $\operatorname{Pl}(雨)=0.82$, and compatible rainy-day probabilities range from 0.42 to 0.82. Unit 4 multiplied the candidate sets of radar and ground station pairwise and grouped the products by intersection; the pair with empty intersection retained mass 0.18, while rain, clear, and the full set received 0.42, 0.12, and 0.28, respectively, totaling 0.82 in the non-empty part. Unit 5 compared four destinations for empty-set mass: unnormalized conjunction leaves it in the empty set, Yager gives it to the full set, Dubois–Prade gives it to the union, and PCR5 returns it proportionally to both sides.

These results give bounds and a complete mass table, but no comparison among actions: taking the expected loss without an umbrella as $10p$ (where $p$ is the probability of rain) and the cost of carrying an umbrella as 6, the threshold probability is $p=0.6$. The interval $[0.42,0.82]$ spans 0.6, so its two endpoints cannot decide whether to carry an umbrella. Keeping empty-set mass in the conjunction table with denominator 1 gives rain 0.56; dividing by the non-empty total 0.82 gives 0.6829, placing the two results on opposite sides of 0.6. How to compress a mass table into a comparable number, and whether empty-set mass enters the denominator during a decision, had not previously been specified.

### Limitations of Previous Material

- **Bounds can only eliminate**: In Unit 1, Bel and Pl are 0.42 and 0.82; the threshold $10p=6$, with zero loss when it does not rain, gives 0.6. Without an umbrella, $p=0.42$ costs 4.2 and $p=0.82$ costs 8.2.
- **The empty set changes the action**: After conjunction the empty set holds 0.18; keeping it in the table with denominator 1 gives rain a share of 0.56, below the threshold, while dividing by the non-empty total 0.82 gives 0.6829, above it.
- **The rule is unspecified**: Units 4 and 5 compared destinations and measures for empty-set mass left in the table but did not decide which one to use in practice; whether equal division at the decision level should again divide by the non-empty total was also unspecified.
- **The objects of equal division are unspecified**: After rain is split into light rain and heavy rain, the probability share of rain (BetP) changes from 0.62 to 0.6867, so the rationale for the same action changes with the partition (6.3).

[![At a rain probability of 0.6 the expected loss is 6 for either choice.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### Insights from This Unit

- **One probability transformation**: BetP divides the mass of each non-empty focal element equally among the atoms it contains and then divides by the non-empty total, turning one table into a comparable scalar (6.1).
- **Radar and ground station**: Empty set, rain, clear, and full set hold 0.18, 0.42, 0.12, and 0.28 in order; rain gets 0.6829, above the threshold (6.1).
- **Convention and criterion**: BetP gives 0.62 for the single-station record, whereas treating Bel's 0.42 directly as a probability lands on the other side of the threshold; the three criteria in the table of 6.2 use the same evidence, with minimum expected loss and minimum worst-case loss both choosing an umbrella while dominance elimination keeps both candidates; the last paragraph of 6.2 separately compares the normalized singleton Pl transformation, which yields another conclusion.

!!! important "Key Formula"
    $$\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}\sum_{B\ni x}\frac{m(B)}{|B|}.$$

### Boundaries and Costs

- **Three preconditions**: BetP requires a fixed decision frame, total mass 1, and $0\le m(\varnothing)<1$; when non-empty mass is zero the denominator is zero and BetP is undefined (6.1).
- **Where the empty set goes**: `normalize_conflict=True` only selects the non-empty total; the original table can still be queried for conflict.
- **Atoms and criterion**: Dividing then refining and refining then dividing give different numbers, which explains the difference between 0.62 and 0.6867 (6.3); when the umbrella cost changes to 7, the BetP choice flips while the worst-case choice stays the same, and the two criteria estimate the no-umbrella loss as 6.2 and 8.2, a difference of 2 (6.2).
- **Refusal and ties**: A conclusion need not be a single action: refusal returns the empty set, while ties retain multiple candidates (6.3).
- **Closed-world input**: `decide` accepts only closed-world evidence; when empty-set mass is present, first process it into a closed-world table under the chosen convention (for example, remove the empty-set entry and renormalize, or use BetP with `normalize_conflict=True`); the raw table cannot be passed directly.

!!! warning "Common Pitfall"
    When the umbrella cost changes to 7, the BetP choice flips to leaving the umbrella behind while the worst-case criterion still carries it; treating the interval or point probabilities as exact values directly selects the wrong action.

## 6.1　The Two Levels of Smets and Kennes {#smets-kennes}

The two earlier difficulties—the endpoints do not yield an ordering, and keeping or removing the empty set can flip the conclusion—need a dedicated translation layer. The Transferable Belief Model (TBM) separates judgment into two levels. At the **belief level**, support and its transfer are retained, allowing the empty set to carry mass. At the **decision level**, concrete options must be priced, so the mass of each non-empty focal element is divided equally among the atoms it contains. This gives the pignistic probability BetP. Fix the decision frame, assume total mass 1, and take empty-set mass to be less than 1. For an atom $x$,

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

Continue with the radar and ground-station data of Unit 4. After conjunction, the empty set, rain, clear, and full set have masses 0.18, 0.42, 0.12, and 0.28 in order. Rain receives $0.42+0.28/2=0.56$. The non-empty part totals 0.82, so the decision probability is approximately 0.6829.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> raw = Evidence({Element(set()): 0.18, rain: 0.42, dry: 0.12, sky: 0.28})
>>> round(bel(rain, raw) + pl(dry, raw), 2)
0.82
>>> p = betp(raw, normalize_conflict=True)[Element("雨")]
>>> round(p, 4), round(10 * p, 2), 6 < 10 * p
(0.6829, 6.83, True)

```

Note that `betp` returns scalar atoms as keys, so a lookup uses `Element("雨")`, while the evidence table is keyed by set-valued `Element({"雨"})`; the default raises when empty-set mass is present, so `normalize_conflict=True` is passed explicitly here. For a mass function with total mass 1, complementary events satisfy $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$; the original table can still be queried for conflict. If non-empty mass is zero, BetP is undefined. [Smets and Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　How Different Decision Criteria Use the Same Evidence {#_1}

The 0.6829 of the previous section is not merely a number: it already contains a transformation convention. Treating it directly as the probability of rain hides that convention. Return to the single-station record of Unit 1. Now the probability of rain can take values between 0.42 and 0.82, and the expected loss without an umbrella lies between 4.2 and 8.2. Decision makers can choose different criteria.

| Criterion | Calculation | Action |
| --- | --- | --- |
| Minimum expected loss under BetP | Compare $10\times0.62=6.2$ with 6 | Carry an umbrella |
| Minimum worst-case expected loss | Compare 8.2 with 6 | Carry an umbrella |
| Eliminate only actions worse under every compatible probability | The interval spans 6 | Keep both actions |

If the cost of carrying an umbrella changes to 7, the first row chooses not to carry one while the second still chooses to carry one. The first splits the full set's 0.40 equally and evaluates the loss at $p=0.62$. The second considers the most unfavorable case when leaving the umbrella behind and evaluates the loss at $p=0.82$. The two criteria differ by 2 loss units in their estimate for the same action. [Denœux's review of decision-making](https://arxiv.org/abs/1808.05322) · [Yager, Chapter 24 of the collection](https://doi.org/10.1007/978-3-540-44792-4_24)

```pycon
>>> from dstz.evpiece import decide, plausibility_transformation
>>> station = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(betp(station)[Element("雨")], 3)
0.62
>>> round(plausibility_transformation(station)[Element("雨")], 3)
0.586
>>> decide(station) == {rain}
True
>>> uniform = Evidence({sky: 1.0})
>>> decide(uniform) == {rain, dry}
True

```

The normalized singleton Pl transformation first accumulates, for each atom, the masses of all focal elements containing it (singleton Pl), and then divides by the sum of the singleton Pl values. For rain, this gives $0.82/(0.82+0.58)\approx0.586$. When carrying an umbrella costs 6, the expected loss without one under this probability is about 5.86, so the choice is not to carry one. BetP gives 6.2, which makes carrying an umbrella cheaper. `decide` selects candidate classes with the largest BetP by default (`criterion='betp'`) and keeps multiple candidates on ties; the cost of carrying an umbrella must be computed separately by the caller, and the dominance filtering in the table is a conceptual comparison, not this function's default behavior. `decide` returns a `set` of set-valued candidates; a `raw` table with empty-set mass must first be processed into a closed-world table. [Cobb and Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　Variation: Splitting Rain into Two {#_2}

Equal division takes place among atoms, so the shares follow the partition, introducing a choice not previously explained. Refine rain into light rain and heavy rain, with a loss of 10 without an umbrella in either case. Is first dividing in the binary frame and then reading the total probability of rain the same as first refining and then dividing?

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**Answer.** Half of the original full-set mass went to rain; now two-thirds goes to the two rain types, for a total of $0.42+0.40\times2/3=0.6867$. If one first divides in the binary frame and then refines, rain has probability $0.42+0.40/2=0.62$, which differs from the former result. Computing BetP first and then refining preserves 0.62, whereas refining first and then computing BetP gives 0.6867, so the decision atoms must be fixed before discussing equal division.

Compare the [BetP usage](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation), the [apportionment source](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation), and the [candidate decision source](../../api/evpiece/decision.md#dstz.evpiece.decision.decide). Note that `decide(ev, criterion='bel_reject')` returns the empty set to indicate refusal and retains multiple candidates on ties.

A conclusion must be given together with its criterion and convention; otherwise the same evidence can lead to opposite actions. The next unit takes up an earlier step: when a complete mass table is unavailable and only a singleton likelihood contour is present, can the judgment still be reconstructed?

## 6.4　Related Resources {#resources}

[BFTA 2025 Lecture 8 · Decision-Making Under Uncertainty](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Apply the decision criteria from the lecture to the umbrella problem, raise the umbrella cost step by step, and observe when the action changes.

## 6.5　References {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[Next unit　Possibility, Likelihood, and Counting](possibility.md) · [Learning path](index.md)
