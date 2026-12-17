# 14 Canonical decomposition, internal conflict, and retracting evidence

!!! abstract "Key points of this chapter"
    - **Problem**: Can a combined table be decomposed into a unique set of simple factors, and which term carries the conflict mass removed by normalization?
    - **Guided questions**: Once the commonality functions of two simple factors are multiplied, how do we recover each weight from the combined table? When we only know that at least one source is reliable, how does the disjunctive direction swap through complements? After taking logarithms turns products into sums, how do we separate each weight term by term?
    - **Approach**: Take logarithms of the commonality function and solve for the weights $w(S)$ term by term using superset Möbius inversion; in the disjunctive direction, replace subsets with complements.
    - **Boundaries**: Conjunction requires $m(\Omega)>0$, and disjunction requires the empty-set mass of the original table to be positive; weights may exceed 1; retraction also requires saving the unnormalized conjunctive table and the commonality function.

**Chapter structure**

```mermaid
mindmap
  root((Canonical Decomposition and Evidence Retraction))
    14.1 Simple support functions
      Subsets carry weights
      Factors assign w to the full set
    14.2-14.3 Duality and inversion
      Replace a subset with its complement
      Take logarithms to separate the terms
    14.4 Normalization trace
      Empty-set weight 1/0.7
    14.5-14.6 Weights and retraction
      Non-empty-subset weight 4/3
      Divide by the commonality function, then invert again
    Boundaries and costs
      Mass of Ω must be positive
      Retain the unnormalized table
```

### Review of earlier units

Unit 1 sums the masses of focal elements that lie entirely inside an event to obtain the lower bound Bel, and sums the masses of focal elements that intersect the event to obtain the upper bound Pl. Unit 2 switches from mass to the commonality function $Q(S)=\sum_{T\supseteq S}m(T)$, which sums the masses of focal elements containing $S$; this makes unnormalized conjunction multiply term by term in $Q$ and gives the steps to invert bounds back to masses. Unit 4 multiplies two reports pairwise and aggregates by intersection: the radar gives 0.6 to rain and 0.4 to the full set, the ground station gives 0.3 to clear and 0.7 to the full set; after pairing, the empty set gets 0.18, rain 0.42, clear 0.12, and the full set 0.28. Under compatibility, the non-empty terms are divided by $1-K=0.82$, and the mass of rain becomes $0.5122$. Unit 5 compares where empty-set mass goes, and in Section 5.6 decomposes repeated sources into simple support factors, taking the smaller weight for the same factor.

These units either accumulate/invert a single piece of evidence or compute the combined table in the forward direction. In the combined table, products from different focal-element pairs have already been added into the same cell, and normalization has removed the empty-set mass from the table. Starting from the table, you cannot separate the contribution of each report, nor tell how many reports were combined. To solve for each factor term by term and retract one of them, you still need a coordinate system in which conjunction proceeds term by term and the inverse is well defined.

### Limitations of the earlier treatment

- **Mass coordinates**: Conjunction proceeds pairwise, and contributions from different factors to the same cell are added together, so the sum does not reveal individual terms.
- **No way to tell the number of reports**: One report giving 0.6 to A and 0.4 to the full set produces the same table as two aligned reports that each keep $\sqrt{0.4}$ for the full set; from the table you cannot tell which reports combined, so you cannot decide which one to retract.
- **Conflict leaves no trace**: Unit 4 divides the incompatible part by a normalization constant and records the empty-set mass as $K$, and Unit 5 compares four possible destinations for empty-set mass. The radar and ground station give the empty set 0.18, rain 0.42, clear 0.12, and the full set 0.28; after division by 0.82, rain is 0.5122. The normalized table has no empty-set mass, and the conflict survives only in the scaling of the other three cells.
- **Only forward computation**: The commonality-function multiplication of Unit 2 and the intersection aggregation of Unit 4 both compute the combined table forward from known reports; recovering the factors of each report from the combined table has not been defined yet. Retracting an outdated report requires first dividing out its factor and then inverting (14.6); previously there was no such step.

### Insights of this unit

- **Commonality function**: $Q(S)=\sum_{T\supseteq S}m(T)$ is the probability that the random focal element contains $S$; an intersection contains $S$ if and only if both focal elements contain $S$, so independent conjunction multiplies commonality functions term by term.
- **Why take logarithms**: A simple factor supporting $T$ contributes 1 to $Q(S)$ when $S\subseteq T$ and contributes $w(T)$ otherwise; taking logarithms turns the product into a sum, and superset Möbius inversion separates the terms, each corresponding to a single subset (14.3).
- **Disjunction**: Taking complements swaps conjunction and disjunction, and requires the empty-set mass of the original disjunctive table to be positive; after taking complements it becomes the full-set mass of the conjunctive table (14.2).
- **Traces of normalization**: Dividing the non-empty $S$ by 0.7 only scales up $Q(S)$ by the same factor, leaving $Q(\Omega)/Q(S)$ unchanged; only $Q(\varnothing)$, which is always 1, does not change with it. The decomposition therefore gains one extra generalized weight, which Section 14.4 verifies with $K=0.3$.

!!! important "Core formula"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### Boundaries and trade-offs

- **Logarithms must be defined**: Conjunction requires $m(\Omega)>0$, and disjunction requires the empty-set mass of the original table to be positive; when mass is assigned only to the two singletons A and B, $Q(\Omega)=0$, which is the limit of the finite-weight algorithm in 14.3.
- **Weights above 1**: The $1-w$ share of that subset is negative, so the factor no longer corresponds to a report; the empty-set weight in 14.4 is $w(\varnothing)=1/0.7\approx1.4286$, and after adding station C in 14.5, $w(A)=4/3$. A generalized factor only performs scaling.
- **Retraction requires archives**: You must keep the unnormalized conjunctive table and the commonality function of the report being retracted; every $Q_2(S)$ of the retracted report must be positive, otherwise the term-wise division hits $0/0$ (14.6). In 14.6, two aligned reports each keeping $\sqrt{0.4}$ produce the same table as a single report, so locating the outdated record still requires checking source identifiers.
- **Point values**: The whole set of weights is a point estimate computed from one table; it does not say how accurate it is when reports come from samples. How to give bounds when parameters are determined from samples is taken up in Unit 15.

!!! warning "Common pitfalls"
    Truncating $w(\varnothing)=1.4286$ or writing it as a separate ordinary report goes wrong: the empty set would receive a negative mass. This weight is responsible for scaling during reconstruction, and truncating it brings the original conflict back (14.4).

## 14.1 Two simple supports combined {#_1}

What retraction removes is a single report, so first look at the table produced by combining two such reports. The parcel is at one of the two stations A and B, and the full set is $\Omega$. The first sorter gives support 0.6 to A and leaves the rest to the full set. The second gives support 0.5 to B and also leaves the rest to the full set. A report that assigns mass only to one non-empty proper subset and to the full set is called a **simple support function**. Writing $w$ for the mass left to the full set, the two factors have $w$ values of 0.4 and 0.5, respectively.

[![The two supports assign 0.30 to conflict, 0.30 to A, 0.20 to B and 0.20 to the full set.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

The four cells are, in order, the empty set, A, B, and the full set. Assuming the two reports are independent, take intersections pairwise and multiply the corresponding masses. A comes from the first report supporting A while the second retains the full set, with mass $0.6\times0.5=0.3$. When the two reports support A and B respectively, the intersection is empty, and the conflict mass is also $0.6\times0.5=0.3$.

## 14.2 Decomposition directions for conjunction and disjunction {#dual}

Conjunctive decomposition assumes both reports hold; when you only know that at least one of them is reliable, the combination switches to the disjunctive rule and the factors must be recomputed in the disjunctive direction. The disjunctive rule takes the union of each pair of focal elements, and the two directions swap via complementation. To verify the duality between disjunction and conjunction, first take complements of the focal elements of the two simple supports in the example above; the full set becomes the empty set. The new factors give mass only to one proper subset and to the empty set. By De Morgan's law, taking the conjunction and then the complement equals taking complements and then the disjunction. Retaining the empty-set term is what makes this verifiable.

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

In a binary frame, complementation swaps indices 0 and 3 and indices 1 and 2. To find the factors of this disjunctive table, replace each focal element by its complement, perform the conjunctive decomposition of the next section, and then take the complements of the factor sets. This requires the empty-set mass of the original disjunctive table to be positive; it becomes exactly the full-set mass of the conjunctive table. [Smets's disjunctive rule](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3 Recovering canonical factors from a conjunctive result {#_2}

The previous section only showed that the two directions can be exchanged; it gave no algorithm for solving for the weights from a table. Switch to the [commonality function](transforms.md) coordinates. The full set is denoted $\Omega$. Here we use the superset sum including the empty-set mass, with $Q(\varnothing)=1$. The commonality function $Q(S)=\sum_{T\supseteq S}m(T)$ is the probability that the random focal element contains $S$. An intersection contains $S$ if and only if both focal elements contain $S$, so independent conjunction multiplies commonality functions term by term. In this example $Q(A)=m(A)+m(AB)=0.5$, and similarly $Q(B)=0.4$.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

Why does the factor for A use $Q(A)$ as the denominator? On the two coordinates full set and A, the factor supporting B contributes 0.5 in both places, so dividing cancels it out. The factor supporting A contributes 0.4 and 1 in the two places respectively, so $w(A)=Q(\Omega)/Q(A)=0.2/0.5$. Similarly $w(B)=0.2/0.4$. A factor with weight 1 leaves all its mass to the full set, so the returned table may omit it.

In general, a simple factor supporting $T$ contributes 1 to $Q(S)$ when $S\subseteq T$ and contributes $w(T)$ otherwise. Thus $Q(S)$ is the product of the weights of all factors whose support $T$ does not contain $S$ (that is, $S\not\subseteq T$). Taking logarithms turns the product into a sum, and superset Möbius inversion then separates the terms. For every proper subset $S$ (including the empty set; setting $S=\varnothing$ gives $w(\varnothing)$), we have

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

Once the frame is fixed, $m(\Omega)>0$ guarantees that every logarithm is defined. The base of the logarithm can be fixed arbitrarily: changing the base only changes intermediate quantities, not $w$, and the code and the text below use the natural logarithm $\ln$. The weights are uniquely determined by $Q(S)$ (ignoring neutral factors of weight 1); the canonical factors are unique, but the number of original reports still cannot be determined from the table (14.6). If mass is assigned only to the two singletons A and B, then $Q(\Omega)=0$, and this finite-weight algorithm reaches its limit. Compare `log` and `inverse=True` in the [source of `canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights). [Denœux, combination of non-independent evidence](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4 Where internal conflict goes after normalization {#internal}

The inversion in 14.3 uses the conjunctive table from 14.1, which still carries the empty-set mass 0.3, whereas the system stores the normalized version: the empty-set entry is dropped and the other three cells are divided by 0.7. After this division, do the recovered weights change?

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

For non-empty $S$, $Q(S)$ is scaled up uniformly by a factor of $1/0.7$, so $Q(\Omega)/Q(A)$ and $Q(\Omega)/Q(B)$ stay unchanged. $Q(\varnothing)$ remains 1, so the decomposition gains one extra generalized factor $w(\varnothing)=1/0.7$. If you write it as a separate ordinary report, the empty set would receive a negative mass. This weight above 1 is what carries the scaling during reconstruction; truncating it brings the original conflict back.

For the separable support function constructed here by combining (with Dempster's rule normalization) two ordinary simple supports—that is, a support function synthesized from several simple support factors—the logarithmic weight of the empty-set factor is $\ln w(\varnothing)=-\ln(1-K)$ (often called the conflict weight in the literature), where $K=0.3$ comes from the two factors that built it. If two copies of the normalized result are treated as independent reports, only the two cross pairings of A with B produce conflict, and the empty-set mass is $2\times(3/7)\times(2/7)=12/49\approx0.244898$. When reading [Zhang, Chapter 15 of the Selected Works](https://doi.org/10.1007/978-3-540-44792-4_15), watch for what conditions are needed to extend this definition to general support functions.

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5 Can weights exceed 1 even without empty-set mass? {#1}

The weight above 1 in the previous section fell on the empty set, so it could still be read as the destination of conflict. When the table has no empty-set mass, can weights still exceed 1? Add a station C and split the mass equally among AB, AC, and ABC. All focal elements contain A and intersect one another. Try to explain this using only ordinary factors supporting AB and AC. As soon as the two factors support AB and AC respectively, some mass falls on the singleton A, yet in the original table the singleton focal element $\{A\}$ has mass $m(\{A\})=0$ (although all three focal elements contain A, $\operatorname{Pl}(\{A\})=1$, while $\operatorname{Bel}(\{A\})=0$).

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

Substituting into the inversion formula gives $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$. Take the two ordinary factors from 14.5 with weights of $1/2$ each, supporting AB and AC respectively; their conjunction leaves $1/4$ on A. If we multiply into the commonality function the generalized factor supporting A with weight $w(A)=4/3$, then every $Q(S)$ with $S\not\subseteq A$ is multiplied by $4/3$ (including $Q(B)$, $Q(C)$, $Q(BC)$, as well as $Q(AB)$, $Q(AC)$, and $Q(ABC)$, which are actually used in the inversion). After inversion, the masses of $AB$, $AC$, and $ABC$ each change from $1/4$ to $1/3$, $A$ drops from $1/4$ to 0, and $B$, $C$, $BC$, and the empty set remain 0. In this example, a weight above 1 appears directly on a non-empty subset.

## 14.6 Retracting a known report, then trying a duplicate {#_3}

Retracting an outdated report amounts to dividing its factor out of the combined result, which requires keeping the unnormalized conjunctive table at hand. With the original conjunction retained, you can divide term by term by the commonality function of the known report and then invert. The second sorter's full-set mass is 0.5, so all divisors are positive. For example, after retracting the second report, $Q_1(A)=0.5/0.5=1$ and $Q_1(AB)=0.2/0.5=0.4$, hence $m_1(A)=1-0.4=0.6$. If the second report is changed to assign all mass to B, then $Q_2(A)=Q_2(AB)=0$: the A of the first report and the B of the second intersect to the empty set, while the AB of the first and the B of the second intersect to B. If the first report also contained mass supporting B, that mass would fall into cell B as well, so the conjunctive table alone cannot distinguish the original shares of B and AB. In this extreme example, $0/0$ occurs in both places, and the result returned after the code sets those terms to 0 is not the first report. The code below still uses the original table `raw` from 14.1 and the second report `second` (full-set mass 0.5), so the second report can be retracted normally and the first report recovered.

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

Cautious conjunction takes the smaller weight for the same factor, so an existing 0.4 meeting another 0.4 stays 0.4. If the first report is counted again under independent conjunction, $0.2\times0.6=0.12$ of the mass that originally supported B moves into the empty set, and the conflict mass grows to $0.3+0.12=0.42$. **Can decomposition tell which record is the duplicate?** Two aligned reports each leaving $\sqrt{0.4}$ for the full set also leave 0.4 after conjunction. Locating which record is outdated still requires checking source identifiers.

Two gaps remain: you cannot tell which reports were combined, so you have to check source identifiers; and the weights are point values computed from one table, which says nothing about how accurate they are if the reports come from samples. How to give bounds when parameters are determined from samples is taken up in the next chapter.

## 14.7 Related resources {#resources}

[BFTA 2025 Lecture 3 · Combining belief functions](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Compare cautious conjunction and independent conjunction using two copies of the same report.

## 14.8 References {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[Matrix implementation of retraction](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [Next unit: Inferring parameters from samples](inference.md) · [Learning path](index.md)
