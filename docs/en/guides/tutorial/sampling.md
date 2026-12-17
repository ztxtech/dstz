# 18　Approximate Computation and Sampling under High Conflict

!!! abstract "Chapter Highlights"
    - **Question**: With ten thousand focal elements on each side there are about one hundred million pairs; can sampling estimate the conjunction within a given accuracy?
    - **Guiding questions**: When a hundred million pairs cannot be traversed one by one, how can intersection frequencies estimate the mass of each intersection? If a hundred draws all miss compatible pairs, can we conclude complete conflict? When compatible pairs are rare or only selection probabilities are known, how should we change the draw so samples do not land in the empty set?
    - **Approach**: Draw focal elements independently on both sides according to mass and accumulate intersection frequencies; when conflict is rare, fix one side first and then draw from the compatible side.
    - **Limits**: The sample size and seed must be reported with the conclusion; when $K$ is close to 1, a non-empty intersection becomes a rare event.

**Chapter structure**

```mermaid
mindmap
  root((Approximate Computation and Sampling under High Conflict))
    18.1 Intersection frequency estimation
      Draw focal elements independently on both sides
      Empty-set indicator variable
    18.2 High conflict and conditional sampling
      A hundred draws all conflict
      Draw by conditional probability and multiply weights back
    18.3 Selection probabilities
      Generate non-empty sets by default
    Boundaries
      Sample size and seed reported with conclusions
      Applies only to enumerable focal elements
```

### Review of Previous Material

Unit 4 merged two reports by intersection: each pair of focal elements was multiplied, products were grouped by intersection, the empty-intersection part was recorded as $K$, and under compatibility the non-empty terms were divided by $1-K$. The radar gave rain 0.6 and the full set 0.4, while the ground station gave clear 0.3 and the full set 0.7; the four pairwise products yielded empty set 0.18, rain 0.42, clear 0.12, and full set 0.28. Unit 14 used a two-by-two table—one source giving A 0.6 and the full set 0.4, the other giving B 0.5 and the full set 0.5—to obtain empty set 0.3, A 0.3, B 0.2, and full set 0.2, and extracted each one's normalization factor. Unit 17 turned pairwise matching into node-by-node accumulation along ancestor chains when the allowed family forms a tree, but required reports to fall on nodes and the structure to be closed; when the structure does not satisfy this or there are too many focal elements, sampling is still needed.

All these computations inspect the focal elements of both sides pairwise: ten thousand focal elements on each side give about one hundred million pairs, and traversing them pairwise leaves no room for omission; $m_{\cap}(S)$ is the sum of the contributions of every pair whose intersection is $S$, and the conflict mass $K$ also comes only from pairs with empty intersection, so skipping one pair loses one term. Whether finitely many samples can estimate these masses within a given accuracy, how to produce a value when compatible pairs are so rare that a hundred draws find none, and how to make samples avoid the empty set when only selection probabilities are known had not been defined.

### Limitations of Previous Material

- **Pair counts grow quadratically**: Four stations with 7 nodes already require 49 pairs; doubling the number of focal elements quadruples the number of pairs, and ten thousand focal elements give about one hundred million pairs. Unit 17 turns pairwise matching into ancestor-chain accumulation only when the allowed family forms a tree; when the structure does not qualify, pairs must still be visited one by one.
- **Intersection groups cannot be merged**: $m_{\cap}(S)$ is the sum of pairs whose intersection is $S$; skipping one pair loses one term.
- **Conflict mass**: $K$ comes only from pairs with empty intersection; counting the contributions still requires inspecting all pairs.
- **A coordinate change still has exponential cost**: The number of pairs for termwise multiplication grows as the square of the number of focal elements; Unit 2 changes to commonality coordinates and turns unnormalized conjunction into termwise multiplication only at the cost of traversing $2^n$ terms.
- **Approximation gap**: The error must be reported with the sample size; a value must still be given when conflict is so rare that no compatible pair appears.

### Insights from This Unit

- **Frequency is an estimate**: Each pair appears with probability $m_1(X)m_2(Y)$, and the frequency of intersection $S$ estimates $m_{\cap}(S)$ in expectation.
- **Conflict indicator**: Record 1 when the intersection is empty and 0 otherwise; for the two-by-two table of 18.1, 10000 draws (`seed=42`) produce 2946 conflicts, giving $\hat K=0.2946$.
- **Standard deviation**: The variance of the single-draw indicator is $K(1-K)$; for the two-by-two table of 18.1, using the exact $K=0.3$ gives a sample-mean standard deviation of $\sqrt{0.3\times0.7/10000}\approx0.00458$ (substituting $\hat K=0.2946$ gives about 0.00456); halving it requires four times the sample size.
- **Conditional drawing**: First draw $X$ according to $m_1$, then draw the right side according to $m_2(Y)/\operatorname{Pl}_2(X)$ (skip when $\operatorname{Pl}_2(X)=0$), accumulate $\operatorname{Pl}_2(X)$ for the intersection, and divide by the total weight.
- **Selection probabilities**: When both selection probabilities drop to 0.01, independent drawing yields the empty set with probability $0.99^2=0.9801$; conditional drawing yields a non-empty set every time (18.3).

!!! important "Key Conclusion"
    Drawing focal elements independently according to mass makes the expected intersection frequency equal to $m_{\cap}(S)$; when reporting the estimate $\hat K$, also report the sample size and random seed, for example $\hat K=0.2946$ with 10000 draws and `seed=42`.

### Boundaries and Costs

- **Random error**: Changing the seed moves 0.2946; report the sample size and seed with the conclusion, and check with a tolerance.
- **Rare events**: With the same sample size, a rare event has fewer samples and an amplified relative error; when $K$ is close to 1, the rare event becomes a non-empty intersection, as the hundred-draw example of 18.2 shows.
- **Left-right dependence and high conflict**: In the original direction, the probability that a hundred independent draws are all empty is about 0.9048; direct normalization then raises `ValueError` because there is no non-empty intersection. Conditional sampling, by contrast, draws an AB compatible with A every time, giving cumulative weight 0.1. Swapping left and right and doing conditional sampling gives B with probability 0.999, after which the right side has zero probability of being compatible with B; the probability that all hundred draws are skipped is again about 0.9048, the cumulative weight is zero, and `ValueError` is raised; the exact unnormalized compatible mass is still 0.001.
- **Scanning cost**: Ordinary independent sampling only draws each side according to its distribution; conditional importance sampling needs to filter right focal elements for each distinct left focal element, so for large focal-element sets one must organize compatible sets in advance or use another strategy.
- **Enumerable focal elements**: Ten thousand focal elements can be numbered individually; interval focal elements have no finite numbering (see the last paragraph of 18.3 and Unit 19).

!!! warning "Common Pitfall"
    If the seed and sample size are not reported with the conclusion, readings such as 0.2946 cannot be reproduced; when $K$ is close to 1, a hundred draws may find not even one compatible intersection.

## 18.1　Estimating Conflict from Intersection Frequencies {#_1}

A hundred million pairs cannot be traversed one by one, so here we replace them with finitely many independent draws, assuming the two pieces of evidence are independent and the draws are mutually independent; each draw takes one focal element from each side according to its mass distribution. Test this sampling method with the two-by-two table of [Unit 14](decomposition.md). The vector records the masses of the empty set, A, B, and AB in order. Conflict occurs only when the left side draws A and the right side draws B, with probability $0.6\times0.5=0.3$. A intersected with the full set gives A, also with probability 0.3. When the left side draws the full set, the intersection is determined by the right side, so B and AB each get $0.4\times0.5=0.2$.

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

Record 1 each time the intersection is empty and 0 otherwise. Among 10000 independent draws there are 2946 conflicts, giving the sample mean $\hat K=0.2946$. The variance of the single-draw indicator is $K(1-K)$, so the standard deviation of the sample mean is $\sqrt{K(1-K)/10000}\approx0.00458$. This estimate is 0.0054 below the exact value, about 1.18 standard deviations. Halving the standard deviation requires four times the sample size. The code uses `seed=42`; a fixed seed reproduces this estimate. For any set $S$, the estimate of $m_{\cap}(S)$ is likewise an unbiased frequency estimate with variance $m_{\cap}(S)(1-m_{\cap}(S))/N$; one can report the error by normal approximation or invert it to find the sample size. Both kinds of estimates take the variance form $p(1-p)/N$, differing only in the probability parameter.

## 18.2　If a Hundred Draws All Conflict, Can We Conclude Complete Conflict? {#_2}

When normalizing ordinary independent samples, the denominator is the number of samples with non-empty intersection; with conditional sampling, the denominator becomes the cumulative weight, and as soon as not even one compatible draw appears, neither the conditional frequency nor the normalization can be computed. First compute how common this situation is. The left side supports only A, while the right side gives B mass 0.999 and the full set mass 0.001. The intersection is non-empty only when the right side draws the full set. Thus, even though compatible focal-element pairs exist, the probability that 100 independent draws all have empty intersection is still $0.999^{100}\approx0.9048$.

[![With conflict probability 0.999 per draw, all 100 draws conflict with probability 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

Normalization requires conditioning on a non-empty intersection. This batch has zero non-empty count, so the conditional frequency cannot be computed. One can first draw the left focal element $X$ from $m_1$, then draw $Y$ from the right-side focal elements that intersect $X$. The total mass of the candidates is $\operatorname{Pl}_2(X)$, so each candidate's draw probability becomes $m_2(Y)/\operatorname{Pl}_2(X)$.

To restore the original relative weights of the pairs, add $\operatorname{Pl}_2(X)$ to the intersection at each draw, and finally divide by the cumulative total weight. If $\operatorname{Pl}_2(X)=0$, skip this draw. In general, given $X$, draw $Y$ with probability $m_2(Y)/\operatorname{Pl}_2(X)$ and take $\operatorname{Pl}_2(X)\mathbf 1\{X\cap Y=C\}$ as the contribution to a non-empty $C$; taking expectation over both the drawn $X$ and the conditionally drawn $Y$ yields $m_\cap(C)$; the expected sum of weights of all non-empty intersection contributions in one draw, $\operatorname{Pl}_2(X)$, is $1-K$, and the expected cumulative weight of $N$ draws is $N(1-K)$; normalization uses the actual cumulative weight. The unnormalized $H(C)/N$ is unbiased; the normalized ratio $\hat m(C)=H(C)/\sum_D H(D)$ is a ratio estimate, biased in finite samples but convergent as $N$ grows. `importance_sampling=True` must be combined with `normalize=True`, otherwise the interface raises `ValueError`. In this example $X$ is always A, and the right side can only draw the full set. The 100 draws add $100\times0.001=0.1$ to A, which is the whole cumulative weight, so after normalization A is 1.0.

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**Why multiply the compatible mass back?** Suppose the left side assigns 0.5 to each of the two singletons A and B, and the right side assigns 0.9 and 0.1 respectively. Given the left singleton, the right side can only draw the same singleton. Counting occurrences alone makes the frequencies of A and B both approach 0.5. After multiplying the compatible mass back, the expected contributions per draw are $0.5\times0.9=0.45$ and $0.5\times0.1=0.05$, respectively. Normalizing gives 0.9 and 0.1, consistent with the exact calculation: the exact unnormalized conjunction is A 0.45, B 0.05, $K=0.5$, and only after normalization 0.9 and 0.1.

**Back to the high-conflict example: what happens after swapping left and right?** The probability of drawing B first is 0.999, after which the other side has only A, so the compatibility probability is zero. The probability that all 100 draws are skipped is still about 0.9048. The cumulative weight is then zero, normalization is undefined, and the function raises `ValueError`. The exact unnormalized compatible mass in this example is still 0.001. Exact conjunction is commutative, yet the efficiency of conditional sampling depends on which side is drawn first. In the [conditional sampling source](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive), look at `_conditional_hits` called by `monte_carlo_conjunctive` to find where incompatible left focal elements are skipped.

## 18.3　When Only the Selection Probability of Each Hypothesis Is Known {#_3}

The empty set consumes samples in another way: when selection probabilities are all small, independent draws mostly land in the empty set. In the default normalized mode, estimating the mass of a singleton from selection probabilities requires conditioning the samples on non-empty sets; otherwise independent drawing mostly lands in the empty set (`normalize=False` also keeps the empty set, estimating the unnormalized mass). The [generalized Bayesian construction](possibility.md) assumes A and B independently enter the same random set with probabilities 0.6 and 0.3. The probability that at least one enters is $1-0.4\times0.7=0.72$. The probability that only A enters is $0.6\times0.7=0.42$; conditioning on the set being non-empty gives the mass of singleton A as $0.42/0.72\approx0.5833$.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` directly generates non-empty sets by default. In this example A is selected with probability $0.6/0.72$. If A is selected, B is still selected with probability 0.3. If A is not selected, B must be selected. This is the two-hypothesis case; for multiple hypotheses, compute each conditional draw probability by the backward recursion $q_i=p_i+(1-p_i)q_{i+1}$, using $p_i/q_i$ before the first hit. When both selection probabilities drop to 0.01, independent drawing yields the empty set with probability $0.99^2=0.9801$, while direct conditional drawing still yields a non-empty set every time. [Smets's generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Sampling usage](../functions/evpiece/sampling.md)

The cost is random error: quadrupling the sample size only halves the standard deviation, and both the seed and the sample size must be written into the conclusion. The problem of the number of focal elements remains: ten thousand focal elements can be numbered individually and drawn by mass, but interval focal elements have no finite numbering, so the sampling distribution itself must be defined first. The next unit handles continuous evidence and interval overlap.

## 18.4　Related Resources {#resources}

[BFTA 2025 Lecture 10 · Approximate Computation of Belief Functions](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Fix the sampling budget and record how many valid samples remain as conflict rises.

## 18.5　References {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Next unit　Continuous Evidence and Interval Overlap](continuous.md) · [Learning Path](index.md)
