# 17	Hierarchical hypotheses and sparse combination

!!! abstract "Key points of this chapter"
    - **Question**: When only seven focal elements are allowed, can conjunction avoid accumulating contributions pair by pair?
    - **Motivation**: What structure must the allowed focal elements have so that an intersection never falls outside the family? How many nodes, plus the empty set, suffice to cover every intersection? Can intersection masses be accumulated in one pass along a tree?
    - **Approach**: Represent the allowed family as tree nodes that are either nested or disjoint, close the family under intersection, and accumulate along ancestor chains to obtain $m_{\cap}(X)$.
    - **Limits**: Every report must itself be a node; a cross-region report invalidates the node formula; when falling back to pairwise intersection, the number of pairs is the square of the node count, whereas the node formula on a tree is linear.

**Structure of this chapter**

```mermaid
mindmap
  root((Hierarchical Hypotheses and Sparse Combination))
    17.1 Intersection checks
      Closed under intersection
      16 subsets compressed to 7 nodes plus the empty set
    17.2 Accumulation along ancestor chains
      Three multiplications and two additions or subtractions
      Pass accumulated values down the tree
    17.3 Cross-region reports
      Missing nesting relation
      Formula contribution is 0
    Boundaries and costs
      Reports must be tree nodes
      Recompute when the tree changes
```

### Review of earlier chapters

Unit 16 recorded readings and equipment states in a hint model: normal 0.8 corresponds to the answer set $\{A,B\}$, and stalled 0.2 to $\{A,B,C\}$. Adding the state probabilities that map to the same answer set yields the mass, so $\operatorname{Bel}(\text{north region})=0.8$ and $\operatorname{Bel}(A)=0$. Unit 4 multiplied focal elements from two reports pairwise and grouped the products by intersection: radar assigned 0.6 to rain and 0.4 to the full set, while the ground station assigned 0.3 to clear and 0.7 to the full set. The four products aggregate to 0.18 for the empty set, 0.42 for rain, 0.12 for clear, and 0.28 for the full set; under compatibility, divide by $1-K=0.82$. The commonality function $Q(S)=\sum_{T\supseteq S}m(T)$ from Unit 2 sums the masses of focal elements containing $S$, turning unnormalized conjunction into term-by-term multiplication in $Q$.

By definition, these operations intersect focal elements from both sides pairwise. Although the $Q$ representation in Unit 2 turns conjunction into term-by-term multiplication, it still requires listing $2^n$ subsets. The powerset of four sites has $2^4=16$ subsets. Even though only seven sets are allowed—the full set, the north region, the south region, and four singletons—direct pairwise pairing still produces 49 pairs among seven focal elements, without checking whether each intersection remains in the allowed family. The scalability problem left by Unit 16 only grows as equipment is added. What structure the allowed family must have to keep intersections inside it, and whether under that structure each intersection mass can avoid pairwise accumulation, had not yet been answered.

### Limitations before this unit

- **Pairwise matching required**: The conjunction is defined on the powerset without checking the allowed family. The powerset of four sites has $2^4=16$ elements, while only seven are allowed: the full set, the north region, the south region, and four singletons. Following the definition directly still pairs seven focal elements, for 49 pairs.
- **Even table lookup requires pairing**: Checking closure under intersection is only a table lookup, but the cost remains in the pairing and grows with the square of the number of focal elements. With four sites, 49 pairs can still be checked row by row; doubling the number of focal elements quadruples the number of pairs.
- **Conditions undetermined**: No criterion had been given for the structure the allowed family must have to keep intersections inside it. With four sites, the seven nodes could only be checked pairwise across 49 intersections, and it had not been defined whether, under such a structure, each intersection's mass could avoid pairwise accumulation.

### Insight of this unit

- **Tree nodes**: Represent each set in the allowed family as a tree node together with all its leaves. Any two nodes are either nested or disjoint; in the former case their intersection is the smaller node, and in the latter it is the empty set (17.1).
- **Closure**: The family is closed under intersection within these seven nodes and the empty set, compressing 16 subsets into seven nodes plus an empty set. A full binary tree with $n$ leaves has $2n-1$ nodes (a general tree in which every internal node has at least two children has at most $2n-1$ nodes), which is linear in the number of sites.
- **Aggregation along chains**: Let $Q_i(X)$ be the mass, including $X$, accumulated to the root along the ancestor chain for the $i$th report. For the intersection to equal exactly $X$, at least one side must select $X$; subtract the overlap in which both sides select it.
- **Node cost**: One computation drops to three multiplications and two additions or subtractions. Parent cumulative values propagate down the tree, each edge is traversed once, and 49 pairs are no longer needed.

!!! important "Core formula"
    $$m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$$

### Limits and costs

- **Reports must be nodes**: A report saying the parcel is in A or C gives $\{A,C\}$, which intersects the north region without either set containing the other. On $X=\{A\}$, the formula in 17.2 gives 0, whereas the actual value in the 17.3 example is $0.6\times1=0.6$; a formula written for a tree cannot replace pairwise intersection.
- **The tree can change**: Adding a district or a cross-district association changes the node set, so both closure and cumulative values must be recomputed.
- **Scale**: A full binary tree with $n$ leaves has $2n-1$ nodes (a general tree has at most $2n-1$, plus the empty set). The tree-node formula accumulates once along each edge per report, with cost linear in the number of nodes; falling back to pairwise intersection makes the number of pairs the square of the node count, so sampling is needed only for cross-region reports or very many nodes. Section 17.3 uses a cross-region report to pinpoint the exact step where the formula fails, and Unit 18 switches to sampling to estimate intersections and conflict.

!!! warning "Common pitfalls"
    Cross-region reports such as $\{A,C\}$ are not nested with the north region. On $X=\{A\}$, the formula in 17.2 gives 0, whereas the actual value in the 17.3 example is $0.6\times1=0.6$; if the tree structure changes, both closure and cumulative values must be recomputed.
## 17.1	First check which intersections can occur {#_1}

Before using a tree, confirm that intersecting any two allowed focal elements still produces a member of the family. Represent each tree node as the set of all leaves in the subtree rooted at that node. Any two nodes are either nested or disjoint. In the first case, the intersection is the smaller set; in the second, it is the empty set. Four sites have $2^4=16$ subsets in total, but conjunction needs to record only seven nodes and the empty set representing conflict.

[![The root covers all depots. The north branch contains A and B, the south branch C and D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

This property keeps exact conjunction within the original table. When comparing [Chapter 12 of the selected readings](https://doi.org/10.1007/978-3-540-44792-4_12) and [Chapter 18](https://doi.org/10.1007/978-3-540-44792-4_18), first identify the family of hypotheses allowed by the authors, then examine how a tree is used to accelerate the computation. Below, we check the hand calculation on the tree using general sparse conjunction.

## 17.2	Accumulate mass along ancestor chains {#_2}

Closure only guarantees that every intersection remains in the table; it does not say how much mass that intersection should receive. Pairing the seven nodes still produces 49 pairs. Suppose two scanners provide evidence independently. The first assigns 0.6 to the north region and 0.4 to the root. The second assigns 0.5 to site A, 0.2 to the south region, and 0.3 to the root. Compute each focal-element pair's contribution by multiplying the masses from the two sides.

- A belongs to both the north region and the root, so the mass of A is $(0.6+0.4)\times0.5=0.5$.
- The south region intersects the root to produce the south region, with mass $0.4\times0.2=0.08$. The south region is disjoint from the north region, contributing conflict mass $0.6\times0.2=0.12$.
- The second scanner's 0.3 on the root intersects the first scanner's north region and root, giving $0.6\times0.3=0.18$ for the north region and $0.4\times0.3=0.12$ for the root.

During normalization, the total mass on nonempty intersections is $1-0.12=0.88$, so the mass of A is $0.5/0.88\approx0.5682$.

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

For any nonempty node $X$, let $Q_i(X)$ be the mass of the $i$th report accumulated to the root along the ancestor chain, including $X$ itself. For the intersection to equal exactly $X$, at least one side must place its mass directly on $X$, while the other side places mass on $X$ or one of its ancestors ($Q$ already includes the latter). Subtracting the overlap where both sides select it gives

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

This computes only nonempty nodes; the conflict mass on the empty set must be calculated separately. When the total mass is 1, $m_{\cap}(\varnothing)=1-\sum_{X \text{ is a node}}m_{\cap}(X)$.

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

Pass each parent node's cumulative value down from the root; each edge is traversed only once. The `q` queries above are convenient for checking the arithmetic term by term; to take advantage of the tree's speed, cache each parent's result. [The computational problem in Chapter 8](https://doi.org/10.1007/978-3-540-44792-4_8) can also be read this way: first identify the input structure, then estimate how many terms actually need to be computed.

## 17.3	Which step does one cross-region report break? {#_3}

The conclusion in 17.1 relies on nodes being nested or disjoint, and the formula in 17.2 encodes this in every term. A third scanner reports that the parcel is in A or C, assigning all its mass to $\{A,C\}$. This set intersects the north region, but neither contains the other. Their intersection is exactly $\{A\}$, and neither report assigns mass directly to it. Substituting into the formula above, both reports have zero direct mass on A, so the formula also returns zero, while the actual contribution is $0.6\times1=0.6$. Therefore, merely checking that intersections stay within the allowed family, or closure under intersection, is not enough: all focal elements must be nodes of the same tree, meaning that every pair is nested or disjoint. Adding $\{A,C\}$ and the empty set to the original seven nodes still gives a nine-set family closed under intersection, but it is not a hierarchical structure, and the formula still fails.

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

At that point, you can return to [pairwise intersection](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule). If nodes represent different variables such as weather and road conditions, consult [local elimination](networks.md), which exploits the variables shared by the factors.

What remains unresolved are scale and conditions: closure is guaranteed by the tree, but as soon as a cross-region report appears, the node formula must fall back to pairwise intersection; the number of nodes itself may also become too large for pairwise fusion to finish. The next chapter switches to sampling to estimate intersections and conflict.

## 17.4	Related resources {#resources}

[BFTA 2025 Lecture 4 · Graphical models and local computation](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Compare a hypothesis tree with a variable graph, and write down what object a node represents in each.

## 17.5	References {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[Next unit — Approximate computation and high-conflict sampling](sampling.md) · [Learning path](index.md)
