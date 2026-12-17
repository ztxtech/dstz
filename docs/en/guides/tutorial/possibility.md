# 7 Possibility, likelihood, and counting

!!! abstract "Key points of this chapter"
    - **Question**: Given a column of singleton likelihoods 1, 0.6, 0.2, can the mass table that produced them be recovered?
    - **Guidance**: Why does adding singleton likelihoods double-count? To remove the duplication, what relation must hold among focal elements? Once they are nested, which of the numbers determines the likelihood of a nonempty event? And what convention is used for the empty set?
    - **Approach**: Take the maximum over nested focal elements; for a fuzzy description, take the maximum under each interpretation first, then weight by interpretation probabilities; there are also product and counting constructions (7.1 to 7.4).
    - **Boundary**: When support is spread over crossing focal elements, the contour gives only an interval.

**Chapter structure**

```mermaid
mindmap
  root((Possibility, Likelihood, and Counting))
    7.1 Nested focal elements
      Consonant belief functions
      Take the maximum
      Recover by descending differences
    7.2 Random fuzzy sets
      Take each interpretation's maximum, then weight by its probability
      Retain membership degrees
    7.3 Generalized Bayes
      Product construction
      Empty-set mass
    7.4 Sample counting
      Prior strength s
      Prediction interval
```

### Review of earlier units

Units 1 through 6 mainly work with an already given mass table (and its variants: open world, D numbers, and complex masses), or with focal elements and masses summarized from records through a multivalued mapping. To query an event, the masses of focal elements lying entirely inside the event are added to obtain the lower bound $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$, and the masses of focal elements intersecting the event are added to obtain the upper bound $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$. The rain record in Unit 1 assigns masses 0.42, 0.18, and 0.40 to $\{雨\}$, $\{晴\}$, and $\{雨,晴\}$, so $\operatorname{Bel}(雨)=0.42$ and $\operatorname{Pl}(雨)=0.82$. Unit 2 uses inversion to recover the entire mass table from the bounds, Unit 4 combines two tables by intersection, and Unit 6's BetP divides the mass of each nonempty focal element equally among the atoms it contains, then divides by the total nonempty mass.

All previous operations take a complete mass table as input. In practice the input is often only the singleton likelihood $\pi(x)=\operatorname{Pl}(\{x\})$, which adds up the masses of all focal elements containing $x$ without recording which focal element each mass falls on; the same column of singleton values 1, 0.6, 0.2 can be matched by infinitely many mass tables. The nested, crossing, and product tables below give $\{b,c\}$ likelihoods of 0.6, 0.8, and 0.68, so recovering a mass table from the contour lacks sufficient conditions. How to obtain singleton values from statistical likelihoods, fuzzy descriptions, or sample counts was also not defined before.

### Limitations of earlier units

- **Table-only operations**: Bel and Pl in Units 1 to 6 sum over a table; with only a contour there is no input, and the contour is insufficient to determine that table.
- **Double counting**: The contour does not record which focal element the mass falls on; adding 0.6 and 0.2 gives 0.8, while the nested table gives only 0.6. Addition cannot self-check structurally.
- **Undetermined origin**: A statistical likelihood can be multiplied by any positive number (7.3); counts determine only a range (7.4); a fuzzy description gives a row of membership degrees under each interpretation (7.2).

### Insights of this unit

- **Nesting removes duplication**: When each focal element contains the previous one, $\operatorname{Pl}(A)$ equals the largest singleton value in $A$ (Section 7.1).
- **Recovery algorithm**: Sort singleton values in descending order and subtract consecutive values; each difference is the mass of the set formed by the first $i$ atoms, with a zero appended after the last term.
- **Why take the maximum**: Under nesting, take an atom $x$ from the smallest focal element that intersects $A$; every focal element intersecting it from then on contains $x$, so $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$.
- **Fuzzy descriptions**: First take the maximum membership degree within each interpretation, then sum weighted by interpretation probabilities; what is added is the maximum under each interpretation (Section 7.2).
- **Necessity measure**: $N(A)=1-\Pi(A^c)$, computed from the complement.

!!! important "Core formula"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    Applies to nested (consonant) belief functions (7.1); the Pl of a random fuzzy set weights the maximum membership degree under each interpretation by the interpretation probability (7.2).

### Boundaries and costs

- **Consonance is a prerequisite**: The same column 1, 0.6, 0.2 can be matched by infinitely many tables; for example, the nested, crossing, and product tables below give $\{b,c\}$ likelihoods of 0.6, 0.8, and 0.68, which sit only between 0.6 and 0.8: the lower bound comes from $\max(0.6,0.2)=0.6$, and the upper bound from subadditivity $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ (7.1, 7.3).
- **Fuzzy focal elements**: Under each interpretation, take the maximum membership degree first, then weight by the interpretation probability; for product intersection, the original membership degrees must also be retained (Section 7.2).
- **Generalized Bayes**: Whether each hypothesis is selected is mutually independent, and inputs must be probabilities; a continuous density may exceed 1, so first fix the observed event and compute conditional probabilities (7.3).
- **Counting construction**: A prior strength $s$ must be given; the interval varies with $s$ (7.4).
- **What follows**: This chapter handles evidence on a single variable (frame of discernment) only; how to organize mass tables when multiple attributes each carry weights and source reliability is left to Unit 8.

!!! warning "Common pitfalls"
    Adding the singleton values 0.6 and 0.2 of b and c gives 0.8, while the nested table gives only 0.6; the missing 0.2 is the full set being counted twice.

## 7.1 Nested focal elements and possibility {#_1}

Adding singleton values double-counts focal elements that contain several atoms; to remove this duplication, we must first restrict the inclusion relations among focal elements. Let the three nonempty focal elements be {a}, {a,b}, and {a,b,c} in order. Each set contains the previous one; such a belief function is called a consonant belief function. Write $\pi(x)=\operatorname{Pl}(\{x\})$. In this finite normalized frame, the likelihood of any nonempty event $A$ equals the largest singleton value in it, and belief follows from the complement. Set $\Pi(\varnothing)=0$ by convention, so $N(\Omega)=1$.

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

Here $\Pi$ is called the possibility measure and $N$ the necessity measure. If $A\ne\varnothing$ but all singleton values in $A$ are zero, then $\Pi(A)=0$; for $A=\varnothing$, $\Pi(\varnothing)=0$ by convention. Why can we take the maximum? Arrange the nested focal elements in increasing order of inclusion, find the first focal element that intersects $A$, and choose any atom $x$ in the intersection. Every focal element from that one onward (including it) contains $x$, so the focal elements intersecting $A$ are exactly those containing $x$; on one hand their masses sum to $\operatorname{Pl}(A)$, on the other hand the masses of focal elements containing $x$ sum to $\pi(x)$, hence $\Pi(A)=\pi(x)$. Also $x\in A$, and for every $y\in A$ we have $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$, so $\pi(x)=\max_{y\in A}\pi(y)$.

This example uses the column of singleton values from the start of the chapter: $\pi(a)=1$, $\pi(b)=0.6$, $\pi(c)=0.2$. Only the full set contains c, so the full set has mass 0.2. The focal elements containing b also include $\{a,b\}$, whose mass is $0.6-0.2=0.4$. The focal elements containing a also include $\{a,b\}$ and the full set, so $\{a\}$ has mass $1-0.6=0.4$. In general, sort the singleton values in descending order and subtract the next value from the $i$-th value; the difference is the mass of the set formed by the first $i$ atoms. Append zero after the last term; when adjacent values are equal, the difference is zero. [Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois and Prade, Chapter 14 of the collection](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Column heights give plausibilities 1, 0.6 and 0.2. The three layers have masses 0.4, 0.4 and 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

Read horizontally, each color represents a focal element and the thickness of its band represents mass. Read vertically, add the thicknesses of the bands passing through the same column to obtain that atom's Pl.

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

Adding the singleton likelihoods of b and c double-counts focal elements that contain both. In the first piece of evidence the full set is counted twice, so the likelihood of the union is $0.6+0.2-0.2=0.6$. In the second piece of evidence no focal element contains both b and c, so the likelihood of the union is $0.6+0.2=0.8$. The singleton contour cannot tell how much mass was double-counted.

## 7.2 A fuzzy description has two readings {#random-fuzzy}

The maximum rule requires nested focal elements, whereas a fuzzy description gives a whole row of membership degrees under each interpretation, with no ready-made focal elements. An old record retains only the words "near the starting point." The route may start from a or from c, and the two interpretations each have probability one half. In the order a, b, c, the degrees of "near" under the two interpretations are $(1,0.6,0.2)$ and $(0.2,0.6,1)$. Here 0.5 describes which interpretation is chosen at random, and 0.6 describes b's membership degree in "near."

Denœux's random fuzzy set model assigns a mass $m_i$ to each fuzzy focal element $F_i$. For an ordinary nonempty event $A$, first take the maximum membership degree within each interpretation, then weight by the interpretation probability. [Original v2, Eq. (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

Take $A=\{a,c\}$. Under either interpretation, one endpoint fully matches the description. If the membership degrees are averaged pointwise first and the maximum over the endpoints is taken afterward, how far off is the result?

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

The two interpretations reach the maximum 1 at a and c respectively. Averaging pointwise first lowers both endpoints to 0.6, a difference of 0.4 from the 1.0 obtained by taking the maximum directly. Sort the two rows separately in descending order of membership (the second row is c:1.0, b:0.6, a:0.2), then build nested masses from adjacent height differences, multiply each by 0.5, and merge identical sets to obtain `mixture`. Among these, only the two singletons $\{a\}$ and $\{c\}$ are contained in event $A$, so $\operatorname{Bel}(A)=0.2+0.2=0.4$. All five focal elements intersect $A$, so $\operatorname{Pl}(A)=1$. This transformation preserves Bel and Pl for ordinary events: in general, $\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$; in this example $1-\max_{x\notin A}F_i(x)$ is $0.4$ under both interpretations, and multiplying each by 0.5 and adding gives $0.4$. If the two fuzzy focal elements are next combined by product intersection, the original membership degrees must still be retained. Try multiplying the two rows pointwise: the result is $(0.2,0.36,0.2)$. Eq. (48) of the original uses the maximum 0.36 to adjust the weight of this pair of focal elements. Compare with [Monte Carlo combination](https://doi.org/10.1007/978-3-032-41960-6_3) and consider why merely checking that the intersection is nonempty loses information.

## 7.3 How to generate sets from likelihoods {#_2}

Differences can recover masses from a nested contour, but the contour itself may be only the relative support of each hypothesis, in which case there are not even sets yet. A statistical likelihood $L(x)$ expresses the relative support for observing these data under each hypothesis and is usually defined up to multiplication by a common positive number. When the maximum likelihood is positive, dividing by that maximum allows nested focal elements to be constructed by the height differences above. Another model starts from the conditional observation probability $p_x$ for each hypothesis and uses Smets's generalized Bayes construction. In this model, whether each hypothesis enters the random set is mutually independent. For the result to be exactly $B$, every hypothesis in the set must be selected and every hypothesis outside it must not be selected.

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

For example, the mass of selecting exactly a and b is $1\times0.6\times(1-0.2)=0.48$. The probability that at least one of b or c is selected is $1-(1-0.6)(1-0.2)=0.68$. The nested, crossing, and product constructions have exactly the same singleton contour, but give {b,c} plausibilities of 0.6, 0.8, and 0.68. Under a likelihood interpretation, halving all three inputs and then normalizing by the maximum leaves the contour $(1,0.6,0.2)$; for the product model, however, $p_x$ is itself the selection probability. With $(0.5,0.3,0.1)$, the probability that all three hypotheses are excluded is $0.5\times0.7\times0.9=0.315$, which is the retained empty-set mass. Passing $(1,0.6,0.2)$ directly into the product model gives empty-set mass 0. The input must have a definite numerical scale: integrate a continuous density over the chosen observation event to obtain conditional probabilities first, rather than treating density values directly as $p_x$. [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Denœux's random fuzzy sets and statistical inference](https://arxiv.org/abs/2004.11638)

## 7.4 When only sample counts are available {#_3}

The constructions above all require singleton values to be given; with only sample counts, the values themselves can be determined only up to a range. A bag is drawn from twice with replacement, and both draws are red balls. The bag is known to allow red and blue balls. Walley's imprecise Dirichlet model lets the prior class proportions vary over the simplex with a fixed prior strength $s$. Let the number of observations be $n$, of which $n_r$ are red; allocate the strength $s$ as $st$ to red and $s(1-t)$ to blue, where $t\in[0,1]$ is the prior proportion of red. The posterior predictive mean is then $(n_r+st)/(n+s)$. As $t$ ranges from 0 to 1, the predicted probability of drawing a red ball next lies in

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

Here the strength $s$ is split into prior strengths for the red and blue classes (red $st$, blue $s(1-t)$), so the posterior predictive mean is $(n_r+st)/(n+s)$; letting $t$ range from 0 to 1 gives the lower and upper bounds above. In this example $2/(2+2)=0.5$ is assigned to the red singleton and the remaining 0.5 is kept at the full set. When BetP is computed, red receives half of the full-set mass, giving 0.75.

**Variant.** What happens if the zero-count blue ball is removed? Removing blue is equivalent to changing the frame: only one atom remains, the prior proportion can only be 1, and the interval shrinks to $[1,1]$; keeping the zero-count category is what preserves the uncertainty $[0.5,1]$. The inverse BetP of `inverse_pignistic` first sorts probabilities in descending order, then multiplies the difference between adjacent layers at layer $k$ by $k$ to get the mass $m(A_k)=k(p_k-p_{k+1})$ of the set at that layer, where $A_k$ is the set of the $k$ atoms with the largest probabilities and $p_{n+1}=0$; in this example $m(\{红\})=1\times(0.75-0.25)=0.5$ and $m(\{红,蓝\})=2\times(0.25-0)=0.5$. One could also assign 0.75 and 0.25 directly to the two singletons to obtain the same BetP, but Bel/Pl would change and the IDM interval would no longer be preserved. In this example the bag is known to possibly contain blue balls, so the candidate should be retained even though neither draw showed blue. [Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois, Prade, and Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

Compare the [conditional likelihood input example](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes) with the [generalized_bayes source](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) to see how each hypothesis splits the candidate table into two branches. Then compare how [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) and [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) determine the full-set mass.

Without imposing the nested (consonant) restriction, the same column 1, 0.6, 0.2 can be matched by infinitely many mass tables; for example, the nested, crossing, and product tables make the likelihoods of $\{b,c\}$ equal to 0.6, 0.8, and 0.68 respectively, so the contour preserves only the segment from 0.6 to 0.8 and does not uniquely determine the table.

## 7.5 Related resources {#resources}

[BFTA 2025 Lecture 7 · Random sets and random fuzzy sets](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public notes. Using the two rows of membership degrees in this chapter, compute the results of taking the maximum first and averaging first, respectively.

## 7.6 References {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[Next unit: Multi-attribute evaluation and rule bases](reasoning.md) · [Learning path](index.md)
