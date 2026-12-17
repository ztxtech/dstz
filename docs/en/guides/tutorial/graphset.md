---
title: Random Permutation Sets (RPS) and Random Graph Sets (RGS) in Python
description: Compare sets, permutations, and directed graphs using parcel delivery records. Through DSTZ's left–right intersection and graph fusion examples, see how station order and direct connections affect results.
image: assets/routes.png
---

# 13　From Sets to Permutations and Graph Sets

!!! abstract "Chapter highlights"
    - **Problem**: When records carry order and direct connections, set focal elements cannot hold them.
    - **Guide**: Two records have the same members in different orders; can set intersection still tell them apart? Once focal elements become permutations or directed graphs, how do shared members and shared edges form the output? After removing the empty graph, how is the mass of the remaining focal elements normalized?
    - **Method**: Assign mass to permutations and directed graphs, intersect pairwise, and aggregate by the same formula.
    - **Boundary**: Masses sum to 1; the cost lies in scale and non-unique merging.

**Chapter structure**

```mermaid
mindmap
  root((From sets to permutations and graph sets))
    13.1 Permutation intersection
      Whose order is preserved
      Left and right intersection
    13.2-13.3 Graph sets, empty graphs, and research exercises
      The whole graph as a focal element
      Intersect by shared direct edges
      Empty graph only when no vertices remain
    13.4 Meaning of a missing edge
      An unchecked edge cannot be asserted absent
      The reading of missing edges goes into the frame
    Boundary and cost
      Scale grows with the number of edges
      Retraction is left to Unit 14
```

### Earlier review

Unit 1 adds the masses of focal elements falling entirely inside an event to obtain the lower bound $\operatorname{Bel}(A)$, and adds the masses of focal elements intersecting the event to obtain the upper bound $\operatorname{Pl}(A)$. In Units 1–11 the focal elements are sets, and members have no order; Unit 4 multiplies the focal elements of two bodies of evidence pairwise, aggregates by intersection, records the mass with empty intersection as $K$, and divides each nonempty term by $1-K$ to normalize. Unit 12 counts $2^k-1$ nonempty subsets for a set of size $k$; assigning all mass to $\{甲,乙\}$ gives Deng entropy $\log_2 3\approx1.585$ bit. For ordered events, the number of internal states is instead the number of all nonempty partial permutations of an ordered event of length $k$, $\sum_{j=1}^k k!/(k-j)!$; 甲, 乙, 甲乙, and 乙甲 make four, and the same pair of atoms gives 2 bit. Section 12.6 projects the ordered maximum-entropy distribution back to sets: the two orders merge into the same set with masses 0.1, 0.1, 0.8, Deng entropy 2.1899 bit, a difference of 0.1320 bit from the 2.3219 bit of the set maximum-entropy distribution.

Permutations were used only for counting internal states and the corresponding entropy calculation, while how to merge two permutations was not defined; set intersection keeps only common members and cannot say anything about order or direct segments such as A→C. An operation that takes a whole graph as a focal element and intersects pairwise by shared direct edges had likewise not been defined.

### Limitations so far

- **Order blindness**: (A,B,C) and (A,C,B) both become $\{A,B,C\}$ in set representation; pairwise intersection still yields only $\{A,B,C\}$, so the different orders of the two routes are invisible.
- **Projection loses structure**: [Removing order](information.md#forget-order) merges the two orders back into a set; the projected Deng entropy is 2.1899 bit versus 2.3219 bit for the set maximum-entropy distribution. The difference of 0.1320 bit is exactly the KL divergence of the projected distribution relative to the optimal set distribution.
- **Edges are also inexpressible**: The second record has a direct edge A→C, while the first is A→B→C; the set intersection $\{A,C\}$ keeps only the shared vertices and says not a word about that edge.
- **Merging is missing**: Unit 12 uses permutation counts to compute entropy but does not define merging between permutations; left and right intersection appear in Deng 2022 on random permutation sets and are adopted in 13.1; the orthogonal sum of Wang, Li, and Deng 2024 is mentioned in 13.1 and calculated in Unit 21.

| Information to preserve | First record | Second record | Content shared by both |
| --- | --- | --- | --- |
| Which stations were visited | {A,B,C} | {A,C} | A, C |
| Order in which stations appear | (A,B,C) | (A,C) | A before C |
| Observed direct segments | A → B → C | A → C | Two vertices, zero shared direct edges |

[![Both routes visit A and C, but only the second has a direct edge from A to C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

Each of the three rows above compares members, order, and direct segments; the set representation covers only the first row, and the other two rows are questions it cannot answer.

### Insights of this unit

- **Where order belongs**: Keeping every candidate order spreads mass over several outputs, no longer a single permutation (see the Wang orthogonal-sum example in Unit 21); keeping only one side leaves a single permutation as the result, at the cost that merging depends on input order.
- **Left and right intersection**: With the first record (A,B,C) and the second (C,A), the two give (A,C) and (C,A), respectively.
- **Graph focal elements**: The chain A→B→C and the fork A→B, A→C have the same vertices but different edges, so as graph focal elements they are two candidates.
- **Graph intersection example**: A→C appears only in the fork graph and contributes $0.4\times0.75=0.30$; the chain and the direct graph share only vertices and contribute $0.6\times0.75=0.45$; the graph with no shared vertices falls to the empty graph, $0.6\times0.25+0.4\times0.25=0.25$.
- **Normalization**: The denominator is 0.75; after removing the empty graph, the graph with the direct edge A→C accounts for 0.40, and the graph with two isolated vertices for 0.60; the examples in 13.1 and 13.2 use pairwise intersection only.

!!! important "Key conclusion"
    The definition of intersection changes to common members arranged in one side's order, or to common direct edges; the unnormalized accumulation formula and the formula normalizing over nonempty results remain unchanged.

### Boundary and cost

- **Scale**: There are $n!/(n-k)!$ permutations of length $k$ with no internal repetition; the internal states of three atoms grow from 19 to 117 (definition in Section 12.4); on a fixed vertex set, if every presence/absence combination of $d$ edges is allowed, there are at most $2^d$ candidate networks.
- **Non-unique merging**: Left and right intersection give the two answers (A,C) and (C,A); agree on the semantics before use. Only an empty vertex set counts as the empty graph; a graph with vertices but no edges can still carry mass, and how missing edges are read is specified by the frame, written as a constraint in Section 13.4.
- **Retraction**: If one wants to retract a record after merging, the original record has to be inferred back from the result; this is left to the canonical decomposition in Unit 14.

!!! warning "Common pitfalls"
    A graph with vertices but no edges is not the empty graph; whether a missing edge means "does not exist" or "was not checked" must be specified in the frame (13.4), and before merging two ordered records one must agree on which side's order to keep.
## 13.1　Whose order does permutation intersection keep {#_1}

Once order enters the focal element, merging must answer whose order the common members are arranged in. A random permutation set (Random Permutation Set, RPS) assigns mass to ordered events. On a frame with $n$ atoms, there are $n!/(n-k)!$ permutations of length $k$ with no internal repetition. Both left intersection and right intersection keep only the common members: left intersection follows the order of the first record, and right intersection follows the order of the second. If the second record is changed to (C,A), what do the two operations return?

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

If the first record fixes the order of departure and the second only specifies which stations should be kept, left intersection can be used to obtain (A,C). If both orderings matter equally and swapping the inputs should not arbitrarily change the result, other operations have to be examined. Wang, Li, and Deng study another orthogonal sum; the DSTZ implementation distributes the mass of a pair of inputs among several candidate orders. First decide whether the problem allows several outputs, then choose the operator. [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang, Li, and Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2　The starting point of GraphSet: making the whole graph a focal element {#graphset}

A permutation can express only a linear order; once there is a fork, the focal element has to change: a sorting machine sends a parcel from A to B or C, and the process graph branches. Write the pattern as $G=(V,E)$, where $V$ is the set of stations and $E$ is the set of directed direct edges. A random graph set (Random Graph Set, RGS) assigns mass to each candidate graph. Two graphs can have the same vertices yet carry different information in their edges.

```pycon
>>> chain = Graph.from_order(("A", "B", "C"))
>>> fork = Graph("ABC", [("A", "B"), ("A", "C")])
>>> chain.vertices == fork.vertices, chain.edges == fork.edges
(True, False)
>>> scan = Evidence({Element(chain): 0.6, Element(fork): 0.4})
>>> direct = Graph.from_order(("A", "C"))
>>> check = Evidence({Element(direct): 0.75, Element(Graph({"D"})): 0.25})
>>> raw = graph_rule(scan, check, normalize=False)
>>> isolated, empty = Graph("AC"), Graph(())
>>> [round(raw[Element(g)], 3) for g in (direct, isolated, empty)]
[0.3, 0.45, 0.25]

```

Suppose the candidate graphs in the two records take values independently; the joint mass of each pair of graphs is the product of the two masses. By default, graph intersection keeps only common vertices and common direct edges. A→C appears only in the fork graph and contributes $0.4\times0.75=0.30$. The chain and the direct graph share only vertices and contribute $0.6\times0.75=0.45$. The graph containing only D shares no vertices with either candidate, so the empty graph receives mass $0.6\times0.25+0.4\times0.25=0.25$. The graph containing only the two isolated vertices A and C is still nonempty. After removing the empty graph, graphs with the direct edge A→C account for $0.30/0.75=0.40$.

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

The last two lines demonstrate the effect of operation order. First converting the permutation to a chain and then taking common direct edges leaves A and C unconnected; if instead (A,B,C) and (C,A) undergo permutation left intersection first and then become a chain, the result is a chain containing the direct edge A→C, different from the graph of isolated vertices. The meaning of this edge has now become "adjacent after filtering". The [NetworkX example with reachability](../structure.md) gives a third interpretation.

## 13.3　Paper, implementation, and questions that remain open {#_2}

The left and right intersection of 13.1 and the graph intersection of 13.2 use only the combination operators themselves; the definitions of the operators and the conventions of this package need to be filled in here. The preprint of Zhan, Li, and Deng uses pattern operations to discuss different types of evidence. When reading equations (21)–(22) and Algorithm 1 in Section 3.5, first note how a pair of patterns produces an output; then read Sections 4.2 and 4.3 to check how graphs and graph operations enter this framework. Here we fix the use of v2. [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

The DSTZ [Graph](../../api/element/graph.md#dstz.element.graph.Graph) uses simple directed graphs without self-loops. The examples above use only vertices and edges. If two records have identical vertices and edges yet differ in their judgment of a switch state, [a truth table of its own](../structure.md) can be attached to each graph focal element. Below we still use feature-free graphs; the default operation takes common vertices and common edges, and only an empty vertex set counts as the empty graph; when a custom $f$ is used, the caller must confirm commutativity and associativity. Let $f$ be an operation that returns one graph for each pair of inputs; the raw mass is

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

The denominator of normalization is the sum of raw masses of all graphs with vertices. In the example above, the denominator is therefore exactly 0.75. You can enter [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) from the [graph combination usage](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule), then look at [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) and [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals). For a comparison between the original denominator notation and the conventions of this package, see the [reproduction notes](../../development/validation.md).

**Research exercise 1.** Assume there are no vertex features. Is intersecting by default and then forgetting all edges the same as forgetting edges first and then taking set intersection? Writing the projection as $\rho(G)=V(G)$, we have

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

The masses of graphs with the same vertex set are added, and the empty graph and the empty set also correspond. Thus, when the total mass of nonempty vertex results is positive, the two calculation orders give the same normalized set evidence. The cost is that questions about direct edges can no longer be answered.

**Research exercise 2.** Can we store only the occurrence probability of each edge? Fix a vertex set and let the two edges be $e_1,e_2$. In distribution A, half the mass goes to the graph containing both edges and half to the graph containing neither. In distribution B, half goes to the graph containing only the first edge and half to the graph containing only the second. In both distributions, each edge has occurrence probability 0.5. The probability that both edges occur together is 0.5 in A and 0 in B.

```pycon
>>> first, second = ("A", "B"), ("B", "C")
>>> together = Evidence({Element(chain): 0.5, Element(Graph("ABC")): 0.5})
>>> apart = Evidence({Element(Graph("ABC", [edge])): 0.5 for edge in (first, second)})
>>> for source in (together, apart):
...     events = [{first}, {second}, {first, second}]
...     print([sum(w for g, w in source.items() if edges <= g.value.edges) for edges in events])
[0.5, 0.5, 0.5]
[0.5, 0.5, 0]

```

This computation treats each graph as a complete candidate; the event is "the candidate graph contains the specified edges". If the records come from a scanner that checked only some segments, how should the missing edges be understood?

## 13.4　Research exercise 3: if an edge was not checked, can we assert it does not exist {#partial-graphs}

The question left at the end of 13.3 is whether a missing edge should be read as absent or unchecked; this section writes it as a constraint in the frame. Still fixing A, B, and C, allow only the two edges above to appear. A first scanner confirms A→B and does not check B→C. First list the complete networks compatible with its record. Both the graph containing only A→B and `chain`, which contains both edges, satisfy the requirement. If the scanner also explicitly reports that B→C does not exist, only the first graph remains.

```pycon
>>> from dstz import bel, pl, ds_rule
>>> from dstz.evpiece import conflict_mass
>>> only_first = Graph("ABC", [first])
>>> only_second = Graph("ABC", [second])
>>> unchecked = Evidence({Element({only_first, chain}): 1.0})
>>> absent = Evidence({Element({only_first}): 1.0})
>>> has_second = Element({only_second, chain})
>>> [(float(bel(has_second, m)), float(pl(has_second, m))) for m in (unchecked, absent)]
[(0.0, 1.0), (0.0, 0.0)]

```

When B→C is unchecked, only `chain` among the two candidate networks contains that edge. The focal element intersects `has_second` but is not fully contained in that event, so the lower bound is 0 and the upper bound is 1. Once B→C is explicitly excluded, the intersection of the focal element with the event is empty, and both bounds are 0.

A second scanner confirms only B→C. It is compatible with the first kind of record and completely conflicts with the second. Directly intersecting the edges drawn by the two scanners gives three isolated vertices.

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

Two layers of sets are used here. `Element(graph)` treats a graph as a pattern, and graph intersection answers "what was drawn in common". The atoms of the outer frame are complete networks; `Element({graph1, graph2})` is a focal element containing two compatible networks, and set intersection answers which networks are jointly allowed by the two constraints. The latter is the finite model constructed in this exercise. On a fixed vertex set, if any combination of presence or absence of $d$ edges is allowed, there are $2^d$ candidate networks. Try instead recording constraints with two sets, "confirmed edges" and "excluded edges". When merging, take the union of confirmed edges and the union of excluded edges; as soon as an edge lies in both the confirmed and excluded sets, no compatible network exists. Given additional connectivity or acyclicity constraints, one must also check whether any fully specified graph satisfying the constraints exists.

**Bringing the graph back to decisions.** If the scanner lost the message source identifier, the two graphs may each represent a complete forwarding relation. First identify independent sources in each graph, then weight the costs of the two situations. Try to work out [when it is worth changing trains](lab.md#uncertain-source).

To see how the same chain is stored as a matrix, try [permutation encoding](ranking.md#adjacency). To assign values item by item to switches on a graph, try [graph features and pattern reasoning](patterns.md).

Two kinds of questions remain. The first is scale: 13.4 has at most $2^d$ candidate networks, so enumeration becomes incomplete once there are many edges; sampling can approximate focal-element pairing (Unit 18), but the representation and sampling of candidate networks must be specified separately. The second is reversibility of merging: after two bodies of evidence are merged, retracting one of them requires inferring the original back from the result, which the canonical decomposition of Unit 14 takes over.

## 13.5　Related resources {#resources}

The third interpretation mentioned at the end of 13.2 reads edges by reachability rather than directness; here we check it with an existing algorithm. Use [NetworkX's transitive closure](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) to compare directness and reachability. First take the closure of A → B → C and then delete B, then swap the order of the two steps. Which procedure leaves A → C?

## 13.6　References {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Next unit　Canonical decomposition, internal conflict, and evidence retraction](decomposition.md) · [Learning path](index.md)
