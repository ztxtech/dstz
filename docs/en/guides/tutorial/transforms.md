# 2　Mass, Commonality, and Inversion

!!! abstract "Chapter Highlights"
    - **Question**: Given bounds or superset sums accumulated from masses, how can we recover the mass assigned independently to each set and turn the conjunction of two pieces of evidence into a termwise operation?
    - **Guiding questions**: A subset sum does not decompose termwise under intersection; which system of quantities turns conjunction into termwise multiplication? And how do these new coordinates convert back and forth with the original masses?
    - **Approach**: Möbius inversion returns from bounds to masses, and the commonality function returns from masses to superset sums; conjunction multiplies termwise on $Q$ and then inverts.
    - **Limits**: The standard expansion assumes $m(\varnothing)=0$, and empty-set mass is handled according to Section 2.5; conversion still traverses $2^n$ terms.

**Chapter structure**

```mermaid
mindmap
  root((Mass, Commonality, and Inversion))
    2.1 Subsets to supersets
      Commonality multiplies termwise
      Conjunction becomes multiplication
    2.2 Difference between Pl and Q
      Intersection and containment
      Difference at most 1
    2.3 Combination matrices
      Compare the two matrices column by column
    2.4 Inversion check
      Negative-mass criterion
      Monotonicity is not enough
    2.5 Two conventions for the empty set
      Total-mass and non-empty views
    Boundaries and costs
      Empty-set convention
      Traversal size
```

### Review of Previous Material

Unit 1 let each record point to a set of compatible weather conditions and added the probabilities of records mapping to the same set to obtain masses: 0.42 goes to $\{雨\}$, 0.18 to $\{晴\}$, and 0.40 to $\{雨,晴\}$. When querying an event, summing the masses of focal elements that fall entirely inside the event gives the belief, and summing the masses of focal elements that intersect the event gives the plausibility; the lower and upper bounds of rain therefore read $\operatorname{Bel}(雨)=0.42$ and $\operatorname{Pl}(雨)=0.82$.

Both bounds are accumulated term by term from the whole mass table, so reading each bound requires scanning the focal elements. The accumulated bounds do not show how much a particular set received on its own; returning from the bounds to the masses requires another inversion, and combining two pieces of evidence requires taking intersections pairwise, with the number of pairs growing as the square of the number of focal elements. This chapter asks whether the mass independently assigned to each set can be recovered from these bounds, and whether a different system of quantities can turn the conjunction of two pieces of evidence into a termwise operation.

### Limitations of Previous Material

Take the binary frame $\Omega=\{a,b\}$; the masses of the four sets, the two bounds, and the commonality function form one table:

| Event | Mass $m$ | Belief Bel | Plausibility Pl | Commonality $Q$ |
| --- | ---: | ---: | ---: | ---: |
| Empty set | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **The mass of non-singletons must be inverted**: The Bel column in the table has only 0, 0.4, 0.1, and 1; singleton masses can be read directly from Bel in this example, but how much $\{a,b\}$ receives on its own requires subtracting the two singletons from $\operatorname{Bel}(\{a,b\})=1$, yielding 0.5.
- **Cost of termwise accumulation**: With three atoms and 7 non-empty subsets, one must perform $3^3-2^3=19$ additions and subtractions.
- **Growth with the number of atoms**: Four atoms need 65 groups, eight atoms 6305 groups, and twenty atoms about $3.5\times10^{9}$ groups.
- **Monotonicity does not guarantee nonnegative mass**: In Section 2.4, with singleton lower bounds of 0, binary lower bounds of 0.6, and a full-set lower bound of 1, the recovered full-set mass is $1-3\times0.6=-0.8$.
- **Pairing remains**: Combining two pieces of evidence still takes intersections pairwise; with $p,q$ focal elements the number of pairs is $pq$, which is quadratic at equal sizes (Unit 4).

### Insights from This Unit

- **Möbius inversion**: Subtract from $\operatorname{Bel}(A)$ the masses of all non-empty proper subsets; the remainder is $m(A)$, computed in increasing order of set size.
- **Recursion closes**: Every proper subset of $A$ is smaller than $A$, so each step uses only terms already computed, and the inversion result is unique.
- **Commonality function**: $Q(A)=\sum_{B\supseteq A}m(B)$ replaces the sum by a superset sum, so conjunction becomes termwise multiplication followed by inversion.
- **Why supersets**: The intersection containing $A$ is equivalent to both sides each containing $A$; a subset sum cannot give the same conclusion.

!!! important "Key Formulas"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### Boundaries and Costs

- **Precondition of inversion**: The standard expansion assumes the empty-set term is zero; to recover $m(\varnothing)$, supply the total mass as in Section 2.5, and when conflict mass stays in the empty set, handle $Q(\varnothing)$ according to the two conventions respectively.
- **Cost of subset traversal**: Converting among the three representations still traverses $2^n$ terms, requiring $O(n2^n)$ operations for $n$ atoms; the fast transform of Section 2.5 does not reduce the number of terms.
- **Input is given**: Inversion assumes the mass table does not change with later messages; on a finite frame, bounds and masses convert into each other by inversion, but obtaining a valid mass function also requires correct endpoints and nonnegative Möbius coefficients (Section 2.4).
- **Check first**: The negative-value example in Section 2.4 shows that monotonicity is insufficient; one must first check that the Möbius coefficients are nonnegative.

!!! warning "Common Pitfall"
    The lower bounds in Section 2.4 are monotone yet invert to $-0.8$; substituting $m(\varnothing)=0$ into a mass table containing conflict computes $Q(\varnothing)$ incorrectly.

## 2.1　Replacing Subsets with Supersets {#_1}

Inversion gives the masses back, but combining still takes intersections pairwise, and a subset sum does not decompose termwise under intersection: for the intersection to fall inside $A$, neither side needs to fall inside $A$ on its own. The commonality function asks “how much mass was given to candidate sets that contain all of $A$.” Let $B$ denote a focal element in the sum.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

For a singleton, “intersects” and “contains” coincide. For two atoms, Pl requires at least one to appear, while $Q$ requires both to appear. In the unnormalized conjunction of independent sources, the intersection of two candidate sets contains $A$ exactly when both sides each contain $A$. Thus the two commonality functions can be multiplied termwise and then inverted once.

[![Bel sums over subsets of {a}. Q sums over supersets of {a}. The two sums are 0.4 and 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

Vector indices are in binary order. The least significant bit is a and the second bit is b, so index 3 is the full set. The last line computes exactly the unnormalized conjunction of two identical, independent pieces of evidence. For singleton a, the mass whose intersection contains a is $0.9^2=0.81$; subtracting the mass whose intersection is the full set, $0.5^2=0.25$, gives $0.56$. The two mutually exclusive singleton pairings each contribute $0.4\times0.1$, so the empty-set mass is 0.08. If the two messages share one source, see [repeated evidence](conflict.md).

## 2.2　Warm-up: How Far Apart Can the Pl and Commonality of One Event Be? {#pl}

Bel, Pl, and $Q$ are all accumulated from masses; their summation conditions differ only slightly: Bel requires focal elements fully inside $A$, Pl requires focal elements intersecting $A$ (the difference between these two bounds comes from focal elements containing atoms outside $A$), and $Q$ requires focal elements containing $A$ (its difference from Pl comes from focal elements covering only part of $A$). For a non-empty event $A$, how large can the difference between Pl and $Q$ be? Let three atoms be arranged as a, b, c, and give the two focal elements {a,b} and {a,c} masses 0.3 and 0.7. Set $A=\{b,c\}$. For each focal element $B$, check $B\subseteq A$, $B\cap A\ne\varnothing$, and $B\supseteq A$ in turn, and compute Bel, Pl, and $Q$ accordingly.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**Answer.** Both focal elements contain a, which lies outside event $A$, so $\operatorname{Bel}(A)=0$. They intersect $A$ through b and c respectively, so $\operatorname{Pl}(A)=0.3+0.7=1$. Both focal elements lack one member of $A$, so $Q(A)=0$. In this example $A=\{b,c\}$ is non-empty and the difference between Pl and $Q$ reaches its maximum of 1; for $A=\varnothing$ it is computed separately under the convention of Section 2.5.

Add one more message that gives all its mass to {b,c}, and try conjunction and disjunction separately. The former keeps the intersection, the latter the union. For the union of two sets to fall inside some set, both sides must fall inside it, so disjunction multiplies subset sums (`implicability`), that is, $I(A)=\sum_{B\subseteq A}m(B)$. It includes the empty-set term, matching Bel only when $m(\varnothing)=0$.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

The two entries in the first line go to b and c respectively. In the second line, the union is the full set regardless of which focal element one starts from. If the mass of `extra` is instead moved to singleton b, how much falls into the empty set after conjunction? Only {a,c} is disjoint from it, so the conflict is 0.7.

## 2.3　Recomputing Smets's Two Combination Matrices {#smets-table}

Writing conjunction as termwise multiplication on $Q$ needs an external check: below, the two combination matrices are recomputed column by column; the diagonal of the conjunction matrix should equal $Q$ term by term, and the diagonal of the disjunction matrix should equal the subset sum term by term. The original data come from [Smets's matrix paper](https://doi.org/10.1016/S0888-613X%2802%2900066-X), compared with the two matrices in [Table 10 of Section 10 of the author's manuscript](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18). The last column of the conjunction matrix $S$ equals the first column of the disjunction matrix $G$. Store this column in `published` in increasing row order, as the mass vector of the first piece of evidence. The eight positions are, in order, the empty set, a, b, ab, c, ac, bc, abc, where bc abbreviates the set {b,c}.

Why read these two columns? Column $j$ of a matrix gives the combination result when the second piece of evidence puts all its mass on the $j$-th set. Any set intersected with the full set or united with the empty set yields itself. Using the eight rows of the identity matrix in turn as the second piece of evidence computes all eight groups at once. The array interface outputs one group per row; transposing lets us compare column by column with the original.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**Hand-computing the seventh column.** Index 6 corresponds to bc. After conjunction, the mass left on bc comes from bc and abc, totaling $0.13+0.02=0.15$, which equals $Q(bc)$. After disjunction, the mass left on bc comes from the empty set, b, c, and bc, totaling $0.10+0.20+0.27+0.13=0.70$. Removing the empty set's 0.10 leaves $\operatorname{Bel}(bc)=0.60$. The mass intersecting bc must also count ab, ac, and abc, so $\operatorname{Pl}(bc)=0.85$.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

The last two checks apply the reasoning about bc to all sets. Continue with Tables 11 and 12 of the original, or compare with [Matrix methods and fast combination](../matrix.md) and the [combine_vectors source](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) to find the line where conjunction and disjunction choose different transform directions.

## 2.4　Checking a Table in Reverse {#_2}

Inversion has another use: given a set of lower bounds, if the recovered masses contain a negative value, that set of numbers cannot come from any nonnegative assignment. Let the lower bounds of the three singletons A, B, and C all be zero, the lower bound of any pair be 0.6, and the full-set lower bound be 1. These lower bounds are monotone as sets grow; can they be generated by nonnegative masses?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**Answer.** Each of the three binary sets requires 0.6, leaving only $1-3\times0.6=-0.8$ for the full set. Monotonicity is not enough to guarantee that a table can be represented by a mass function. On a finite frame, correct endpoints plus nonnegative Möbius coefficients yield a normalized belief function. One can go further and raise the singleton lower bounds to 0.2; then each binary set still needs an exclusive 0.2, and the full set is still short by 0.2.

## 2.5　Two Conventions When the Empty Set Is Included {#_3}

The inversion expansion assumes $m(\varnothing)=0$, but real data often carry conflict mass in the empty set, so one must first state which convention governs the empty-set entry. The vector interface `powerset_transform` retains all entries, so $Q(\varnothing)$ equals the total mass. DSTZ's sparse [q](../../api/math/func.md#dstz.math.func.q) accumulates only non-empty focal elements. The difference between the two in the example below is exactly the conflict. `belief_transform` recovers the empty-set entry using the given total mass, with total mass 1 by default; when the total mass is not 1, pass it via `total_mass=`.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

Follow [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) down to [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform). Each round handles one binary bit, adding in the forward direction and subtracting in the reverse direction. $n$ atoms require $O(n2^n)$ operations and still store $2^n$ numbers. When there are few focal elements, one can traverse the sparse table directly. [Chateauneuf and Jaffray, Chapter 19 of the collection](https://doi.org/10.1007/978-3-540-44792-4_19) · [Original fast transform paper](https://arxiv.org/abs/1304.1122)

What remains unresolved is scale and preconditions: conversions among the three representations still proceed term by term over $2^n$ entries, and the empty-set entry still must be handled separately according to its convention. All these conclusions assume that the evidence is already given; how masses update when a new message arrives is the question taken up by the next chapter.

## 2.6　Related Resources {#resources}

The [BFAS software directory](https://www.bfasociety.org/#software) lists several implementations of belief functions. Before using its TBM toolbox to recompute Table 10, first align the empty-set position, the subset order, and the row/column orientation.

## 2.7　References {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[Next unit　After Learning an Event](conditioning.md) · [Learning Path](index.md)
