# 1　From Multivalued Mappings to Upper and Lower Probabilities

!!! abstract "Chapter Outline"
    - **Problem**: A record only constrains a candidate set. How do we read the lower and upper bounds of an event from masses on sets?
    - **Guiding questions**: The candidate set lies entirely within A, or merely intersects A—which bound of A does each correspond to? Knowing only these bounds, can we tell whether the upper bounds of different events can be attained simultaneously?
    - **Approach**: Probability transfers to candidate sets via $\Gamma$; the lower bound sums masses lying entirely within the event, and the upper bound sums masses intersecting it.
    - **Boundaries**: Candidate sets must contain the true value, and the frame must be given in advance; the two bounds are not the 90% confidence interval of Section 1.5.

**Chapter Structure**

```mermaid
mindmap
  root((From Multivalued Mappings to Upper and Lower Probabilities))
    1.1 Multivalued mappings
      Records point to candidate sets
      Focal elements and mass functions
    1.2 The two bounds
      Bel sums contained focal masses
      Pl sums intersecting focal masses
    1.3 Upper bounds attained simultaneously
      One shared mass allocation
    1.4 Credal set
      Four vertices
      Linear functions
    Boundaries and costs
      Candidate sets must contain the true value
      No repeated-sampling model
```

### Review of Earlier Units

The learning path opens by comparing rain forecasts from two weather stations, both reporting 50%. An ordinary probability compresses each record into a single number: records are written as rows, each row sums to 1, and the three numbers are, in order, explicit support for rain, explicit support for no rain, and the statement that both are possible, with the last column split evenly between rain and no rain. Station A's three numbers are 0.5, 0.5, 0, giving $0.5+0/2=0.5$; station B's are 0, 0, 1, giving $0+1/2=0.5$. Assigning the entire last column to no rain gives the lower bound on rain probability, and assigning all of it to rain gives the upper bound: the two endpoints coincide at $[0.5,0.5]$ for station A and are $[0,1]$ for station B.

Such a number preserves the result of that even split but discards the level of detail the record can distinguish, that is, the resolution of this evidence. Given two 50% values, the number has no place to record which is more reliable, or whether their agreement is mutual corroboration or merely an even split landing on the same number. This chapter first places support on candidate sets, then explains why an observation can support an entire set and how to read the lower and upper bounds of an event from masses on sets.

### Limitations So Far

- **Undetermined mass can only be split evenly**: With 42% certain rain, 18% certain no rain, and 40% restricted to $\{雨,晴\}$, splitting this undetermined mass evenly at 0.5 gives $0.42\times1+0.18\times0+0.40\times0.5=0.62$ (Section 1.2); assigning all undetermined mass to rain gives 0.82, and all to clear gives 0.42, while ordinary probability keeps only the single number 0.62.
- **The same 50%**: Both a 50-50 split between clear and rain and an even split of a candidate set give 0.5, with compatible intervals $[0.5,0.5]$ and $[0,1]$ (the comparison of the two stations at the start of the learning path).
- **Resolution cannot be inspected**: Each source is compressed into one number, so merging can only operate on the numbers; the gap becomes visible in Unit 4.
- **Simultaneous attainment is invisible**: Comparing only the individual upper and lower bounds of several events without inspecting the focal-element structure cannot tell whether those bounds can be attained by one and the same mass assignment; in Section 1.3, the upper bound 0.6 of A and the upper bound 1 of B cannot be attained simultaneously, and support from two sources cannot be added directly.

### Insights of This Unit

- **Mass lands on candidate sets**: $\Gamma$ maps records to compatible outcomes, and $P$ transfers along with each record to $\Gamma(s)$, introducing no new total mass.
- **Check against candidate sets**: A record only commits to a set; redistributing mass to atoms would add information the record does not have.
- **Both bounds from one table**: The lower bound sums the mass that lies within $A$, and the upper bound sums the mass that intersects $A$.

!!! important "Core Formulas"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### Boundaries and Costs

- **Candidate sets must contain the true value**: The two bounds in Sections 1.1–1.2 rely on this condition; if it is violated, both fail.
- **The frame must be given in advance**: A missing atom can only appear as mass on the empty set (Unit 5).
- **Not a confidence interval**: The two bounds contain no repeated-sampling model; Section 1.5 contrasts them with 90% coverage.
- **Answers for a single event only**: Section 1.2 first reads out the bounds, and Section 1.3 then tests whether they can be attained simultaneously.

!!! warning "Common Pitfalls"
    Treating 0.62 as the only probability erases the range $[0.42,0.82]$; if the true outcome lies outside the candidate set, both bounds fail at once.

## 1.1　From Record Probabilities to Set Masses {#_1}

A record with insufficient resolution gives a set of compatible weather states rather than a single outcome, so this information needs an object to carry it first. The record only says that the true value lies in that set and does not favor any atom; splitting the mass onto individual atoms would add resolution that the record does not have. Let $S$ be the set of record types and $P$ the probability of drawing each type. Let $\Omega=\{雨,晴\}$ be the **frame of discernment** for weather, where “晴” represents all non-rain cases in this example. An atom represents one mutually exclusive outcome. The mapping $\Gamma$ sends each record to a set of compatible weather states.

| Record $s$ | Probability $P(s)$ | Candidate set $\Gamma(s)$ | Definitely rain | Possibly rain |
| --- | ---: | --- | --- | --- |
| Raindrops seen | 0.42 | {雨} | Yes | Yes |
| Confirmed no rain | 0.18 | {晴} | No | No |
| Insufficient resolution | 0.40 | {雨, 晴} | No | Yes |

One record type can correspond to multiple weather outcomes, so $\Gamma$ is called a **multivalued mapping**. When a record $s$ is drawn at random, $\Gamma(s)$ is a random set. Adding the probabilities of all record types that map to the same set $B$ gives a **basic probability assignment** (BPA), also called the mass function $m$.

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

A set with positive mass is called a **focal element**. The candidate sets here are all non-empty, so $m(\varnothing)=0$ and all masses sum to 1. When computing $m(\Omega)$, only the candidate set in the third row equals the full set, giving 0.40. When computing the total support for the event “the weather is within the full set”, the candidate sets in all three rows are contained in the full set, giving 1.

## 1.2　Reading the Two Bounds from the Table {#_2}

Once mass rests on candidate sets, we still have to answer the question “to what degree is it supported?” Given an event $A\subseteq\Omega$, which records can confirm that $A$ occurs? Whenever a candidate set lies entirely within $A$, every outcome in it makes $A$ hold. Summing the masses of these focal elements gives the **belief**. If we only require that $A$ may occur, the candidate set need only intersect $A$. Summing the masses of the latter focal elements gives the **plausibility**.

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

If this 0.40 is assigned entirely to clear, the rain probability is 0.42; assigned entirely to rain, it is 0.82. Let $t\in[0,1]$ be the fraction of this undetermined mass that actually corresponds to rain; every compatible rain probability can be written as $0.42+0.40t$. The interval describes the freedom in choosing the actual weather, which comes from the resolution of the records. Building a confidence interval for sampling error would additionally require a repeated-sampling model.

[![The unresolved mass spans the interval from 0.42 to 0.82. Splitting it evenly gives 0.62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

BetP in the figure corresponds to $t=0.5$, that is, splitting records with insufficient resolution evenly between rainy and non-rainy days.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

The code splits records with insufficient resolution into two entries of 0.25 and 0.15. They point to the same set, so they are accumulated first. Writing the same key twice directly would leave only the last assignment in a Python dictionary.

## 1.3　Can Different Events Attain Their Upper Bounds Simultaneously? {#_3}

Reading each bound separately does not mean they can be attained at the same time. Consider three candidate locations, A, B, and C. All we know is that the mass for the parcel being at A or B is 0.6, and for B or C is 0.4. The upper bound of A is 0.6, and the upper bound of B is 1. Can both attain their upper bounds simultaneously?

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**Solution.** If the probability of A reaches 0.6, all the mass of the focal element {甲, 乙} goes to A. Then B can receive at most 0.4 from {乙, 丙}. The two upper bounds depend on different allocations of the same mass and cannot be attained simultaneously. All probability distributions satisfying $P(A)\geq\operatorname{Bel}(A)$ (for every event $A$) form the **credal set**.

## 1.4　Plotting Compatible Probabilities as a Region {#credal-set}

The fact that the upper bounds cannot be attained simultaneously shows that more than one compatible probability distribution lies behind these bounds. Let $x$ be the part of the first mass assigned to A, and $z$ the part of the second mass assigned to C. In the order A, B, C, the allocation is

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

Plotting only $x$ on the horizontal axis and $z$ on the vertical axis gives a rectangle. Writing out the probability of B as well, the four vertices all lie on the plane where the three probabilities sum to 1. Try assigning the entire mass of each focal element to one of the locations to list these four extreme allocations.

[![The four corners show the extreme allocations to A, B and C. At the top right, B receives zero.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

Why is it enough to look at the four vertices? The event probability is a linear function of the coordinates, and every interior point can be written as a weighted average of the four vertices. Try again: let the costs of sending the parcel to A, B, and C be 2, 5, and 1, respectively. The expected cost is $5-3x-4z$, with minimum 1.6 and maximum 5. If you only compute the individual bounds for each location, it is easy to plug in all three lower bounds at once by mistake, yielding an allocation whose probabilities sum to zero. [Cuzzolin, The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　Optional Reading: When Can We Talk About 90% Coverage? {#calibration}

Return to the rain records. 0.42 and 0.82 are two probability bounds for the same event. They give a range of compatible values and contain no repeated-sampling model. To draw an interval for an unknown parameter, we must also specify how the data change under repeated measurement. Read the Gaussian example of Martin and Liu. Suppose the measurement $X$ follows a normal distribution with mean $\theta$ and variance 1, and we observe $x=5$. Let $\Phi$ denote the standard normal distribution function.

At the true parameter, $U=\Phi(X-\theta)$ is uniformly distributed on 0 to 1. Draw another independent uniform number $V$ and cover the unknown $U$ with a random interval centered at 0.5 with radius $|V-0.5|$. Substituting a candidate value $t$, the probability that the interval contains $\Phi(x-t)$ is its singleton Pl. [Original equations (2.7), (2.12), (3.4)](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

Keeping candidates with Pl greater than 0.1 yields the open interval between the two endpoints above. Why is the coverage exactly 90%? At the true parameter, the condition simplifies to $0.05<U<0.95$, and the probability that repeated measurements fall in this range is 0.9. The two endpoints here are in the units of the measurement, and 90% describes the frequency with which repeatedly constructed intervals cover the fixed parameter.

## 1.6　Primary Sources and Implementation {#_4}

The two bounds actually come from the same construction. Dempster derives upper and lower probabilities from an existing probability space and a multivalued mapping. Shafer describes evidential support directly with masses on sets and discusses how to combine evidence from different sources. Nguyen studies the relationship between random sets and belief functions in its own right. Reading them side by side, first circle the objects that carry probability in each article, then find where the sets come from. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen, Selected Works Chapter 5](https://doi.org/10.1007/978-3-540-44792-4_5)

Open the [implementation of bel](../../api/math/func.md#dstz.math.func.bel) and find `focal.issubset(hypothesis)`. Then read the [implementation of pl](../../api/math/func.md#dstz.math.func.pl) to see how `isdisjoint` filters out disjoint sets. Check the two endpoints with the [weather diagram](../evidence.md).

Both Bel and Pl are cumulative sums over subsets, and reading them is one-directional: given the masses we can compute the two bounds, but to recover how much mass a particular set received from the bounds, we have to invert the accumulation. The next unit inverts this accumulation, solving for the mass of each focal element from Bel and Pl.

## 1.7　Related Resources {#resources}

Computing the four vertices by hand works only with two variables; with more variables, hand the problem to a solver. Use [SciPy's linear programming solver](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) to verify the lower and upper bounds on the shipping cost. Take variables $(x,z)$, set `bounds=[(0, 0.6), (0, 0.4)]` and objective coefficients `[-3, -4]`, and add the constant 5 back to the minimum. For the maximum, negate the objective coefficients and subtract the resulting minimum from 5.

## 1.8　References {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[Next unit: Recovering Masses from Belief](transforms.md) · [Learning path](index.md)
