# 22　Graph Features and Pattern Reasoning

!!! abstract "Chapter Highlights"
    - **Question**: Two inspections have identical vertices and edges but different judgments; when focal elements hold only vertices and edges, both collapse to the same graph and can no longer express confirmation versus pending discrimination.
    - **Guiding questions**: If vertices take only true and false values, can they represent something not yet resolved? How can judgments be stored together with a graph in a focal element so that the same graph can carry different judgments? When two graphs are fused, by what rule are vertex judgments combined?
    - **Approach**: Treat the entire graph as a focal element and attach ternary features to vertices: $-1$ for false, 0 for half-true, and $+1$ for true. Graph intersection takes common vertices and common edges, while features are combined by a task-specified rule, such as minimum or maximum.
    - **Limits**: The encoding space has $3^n$ rows, or 27 rows when $n=3$. Computing maximum Deng entropy excludes the 8 rows using only $\pm1$, leaving 19 rows.

**Chapter structure**

```mermaid
mindmap
  root((Graph Features and Pattern Reasoning))
    22.1 One graph, two truth tables
      Three-valued features on vertices
      Store judgments in vertex features
    22.2 When at least one 0 is required
      Restriction for maximum Deng entropy
      27 rows versus 19 rows
    22.3 How features participate in fusion
      Intersect common edges
      Minimum or maximum rules
    22.4 Infer a ranking graph from score intervals
      Counting and stratification
      Undefined when the denominator is zero
    Boundaries and costs
      Feature rules are not unique
```

### Review of Previous Material

Unit 13 treated an entire directed graph as a focal element. Two records were intersected pairwise, retaining only common vertices and common direct edges. The first record assigned mass 0.6 to the chain A → B → C and mass 0.4 to the branching graph A → B, A → C; the second assigned mass 0.75 to the direct graph containing only A → C and mass 0.25 to the graph containing only D. After unnormalized conjunction, the direct graph received $0.4\times0.75=0.30$, the graph containing only isolated vertices A and C received $0.6\times0.75=0.45$, and the empty graph received 0.25; removing the empty graph and normalizing gave 0.40 and 0.60. Unit 21 then wrote paths as adjacency matrices on frame ABC, using diagonal 1s to mark visited stations and off-diagonal 1s to mark direct edges; B → C → A occupies only that fixed table.

Both representations treat vertices and edges as all the information. Graph intersection reads what was drawn in common, and diagonal entries of an adjacency matrix record only whether a station appeared. If two inspections have exactly the same vertices and edges but differ in their judgments about the vertices—one confirms that both are open, while the other has not yet resolved them—then after vertex features are removed the two graphs become the same graph focal element, and masses 0.2 and 0.8 add to 1.0. The judgment itself has no place in the table. Under a ternary projection that retains vertices with value 0 or $+1$, both records collapse to the set $\{A,B\}$, with C excluded because its value is $-1$. Putting judgments together with the graph into a focal element, defining how vertex values represent intermediate states, and specifying how they combine during fusion are the questions this chapter answers.

### Limitations of Previous Material

- **Representation lacks judgments**: Unit 13 put graphs into focal elements, intersecting common vertices and common edges; Unit 21 stored paths as adjacency matrices. Neither left a place for judgments on vertices.
- **Judgments have no place**: Two inspections with identical vertices and edges collapse to the same graph focal element without features, so masses 0.2 and 0.8 add to 1.0. Under a ternary-feature projection C is excluded because its value is $-1$, and both collapse to $\{A,B\}$ (masses in 22.1).
- **Judgments cannot be recovered**: In 22.1, changing 0.8 to 0.3 and the other entry to 0.7 leaves projected set masses unchanged, so the difference cannot be recovered.
- **Binary records are insufficient**: An intermediate state must be forced to choose between false and true and shares the same encoding as genuinely false or true.

### Insights from This Unit

- **Judgments are recorded with the focal element**: A focal element is determined jointly by a graph and a vector of vertex features. The two records become two distinct focal elements, each occupying its own mass.
- **Three values accommodate intermediate states**: $-1$ is false, 0 is half-true, and $+1$ is true. In A, B, C order, $(0,0,-1)$ and $(1,1,-1)$ are distinct in the encoding.
- **Fusion separates responsibilities**: Graph intersection always takes common vertices and common edges, while features of common vertices are determined by a separately supplied rule.
- **Thresholds are directly readable**: Section 22.3 maps minimum and maximum to “both pass” and “either passes,” respectively, so threshold $t$ can be read directly on feature values.
- **Internal counting structure**: A non-empty focal element $S$ has $2^{|S|}-1$ internal choices; summing them yields the 19 rows obtained in 22.2 by subtracting $2^3$ from $3^3$.

!!! important "Key Conclusion"
    Ternary features make $(0,0,-1)$ and $(1,1,-1)$ two focal elements, each with its own mass. During fusion, graph intersection takes common vertices and common edges, while vertex features take values according to the rule specified by the task.

### Boundaries and Costs

- **Rules are not unique**: Given readings 0 and 0.6, minimum gives 0 and maximum gives 0.6; at threshold 0.5 they judge fail and pass, respectively.
- **Numeric scores and interval models differ**: Here a feature value is treated as an actual score, and the rule must be specified by the task. To represent ranges with random endpoints, a separate interval evidence model is needed.
- **Interval ranking relies on counting**: When scores are only intervals, order is inferred from counts and stratification, and a ranking graph's mass comes from the ratio of its group count to the total count (22.4).
- **Zero count is undefined**: In 22.4, if both candidates have interval $[2,2]$, all observations are skipped, the normalization denominator is zero, and the code raises `ValueError`.

!!! warning "Common Pitfall"
    The fusion rule is not determined automatically by the data: taking the minimum or maximum changes the conclusion, so the task must specify the choice in advance.

## 22.1　One Graph, Two Truth Tables {#truth}

To separate “pending discrimination” from “confirmed” into two focal elements, first give each vertex a coordinate capable of holding an intermediate value. In A, B, C order, use $-1$ for false, 0 for half-true, and $+1$ for true. In the first record, whether A or B is open is still unresolved, so every member of the multi-member focal element is marked half-true 0 and everything outside is marked $-1$, giving encoding $(0,0,-1)$. The second record confirms that both are open and has encoding $(1,1,-1)$. The two graphs have the same vertices and edges but different vertex features, so they can be stored as two distinct focal elements. Masses 0.2 and 0.8 belong to these two focal elements, respectively.

[![The same three vertices support two feature vectors, (0, 0, −1) and (+1, +1, −1).](../../assets/features.png){ .lesson-figure }](../../assets/features.png)

```pycon
>>> from dstz import Element, Evidence, Graph, ternary_features, graph_rule
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph('ABC', features=ternary_features('ABC', {'A', 'B'}))
>>> confirmed = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
>>> reports = Evidence({Element(pending): 0.2, Element(confirmed): 0.8})
>>> for key, mass in reports.items():
...     print(tuple(dict(key.value.features)[x] for x in 'ABC'), mass)
(0, 0, -1) 0.2
(1, 1, -1) 0.8
>>> ternary_mass(reports) == {Element(set('AB')): 1.0}
True

```

`ternary_mass` keeps vertices with value 0 or $+1$, then adds masses projected onto the same set. Both records project to AB, for total mass $0.2+0.8=1$. Before projection, we can read that the mass confirming both are open is 0.8. Changing it to 0.3 and changing the other to 0.7 still yields the same projection, so this judgment cannot be recovered from set masses.

## 22.2　When Is At Least One 0 Required {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

When recording switch states, every encoded row is usable. When computing maximum Deng entropy, only a subset participates in counting; the difference must first be counted clearly. In the encoding space for maximum Deng entropy, each non-empty focal element $S$ corresponds to $2^{|S|}-1$ internal choices. Fix $S$; for every non-empty $T\subseteq S$, set the bits of $S\setminus T$ to $+1$, the bits of $T$ to 0, and bits outside $S$ to $-1$, producing exactly $2^{|S|}-1$ rows. When $T=\varnothing$, all bits in $S$ are $+1$ and bits outside $S$ remain $-1$; these rows, together with the all-$-1$ row ($S=\varnothing$), form exactly the $2^n$ rows containing only $-1$ and $+1$, so they are excluded. For $S=\{A,B\}$, the retained rows are $(0,0,-1)$, $(0,1,-1)$, and $(1,0,-1)$. Across the full three-item frame, subtracting the $2^3$ rows containing only $-1$ and $+1$ from $3^3$ leaves 19 rows. When recording switch states, all 27 rows are available, including $(1,1,-1)$. See the [ternary encoding paper and table examples](../structure.md) and the [maximum entropy derivation](information.md#maximum).

## 22.3　How Features Participate in Fusion {#_1}

Once intersection of graph structures—common vertices and common edges—is fixed, features on common vertices still require a separately agreed combination rule. Here we use floating-point scores, where 0.0 is an actual reading of 0, not the half-true encoding of 22.1. Two instruments score A as 0 and 0.6 on the same scale. Suppose the decision condition is that a score reaches at least threshold $t$. If both instruments must pass, the equivalent condition is $\min(x,y)\ge t$. If either instrument passing suffices, the equivalent condition is $\max(x,y)\ge t$. Keep graph intersection fixed below and change only the feature rule on common vertices.

```pycon
>>> from functools import partial
>>> first = Evidence({Element(Graph('A', features={'A': 0.0})): 1.0})
>>> second = Evidence({Element(Graph('A', features={'A': 0.6})): 1.0})
>>> for rule in (min, max):
...     operation = partial(Graph.intersection, feature_rule=lambda node, x, y: rule(x, y))
...     fused = graph_rule(first, second, operation)
...     key = next(iter(fused))
...     print(dict(key.value.features)['A'], fused[key])
0.0 1.0
0.6 1.0

```

For example, take $t=0.5$. Under minimum, A fails; under maximum, A passes. Both fusions have only one pair of graph focal elements of mass 1, and the intersection graph contains A in both cases, so the resulting graph mass is 1 in both. A feature value of 0 here is an actual score. To represent a measurement range with random endpoints, a separate [interval evidence model](continuous.md) is needed.

## 22.4　Inferring a Ranking Graph from Score Intervals {#eprm}

When a score is a single number, order follows directly from magnitude. When each candidate has only a range, order must be read through counting and stratification. The evidence pattern reasoning model (EPRM) separately specifies the fusion rule for focal elements and the decision rule based on the fused result. First construct closed intervals from each item's minimum and maximum scores, giving A as $[1,2]$, B as $[2,3]$, and C as $[4,4]$.

For each observation, find all intervals containing that score and increment once for every non-empty subset of the corresponding candidates. If the score falls in every candidate's interval, skip that observation. Score 2 lies on the shared boundary of A and B, and its two occurrences each contribute once to A, B, and AB. Scores 1, 3, and 4 each contribute once to A, B, and C, respectively, so five observations produce nine counts in total.

```pycon
>>> from dstz import pattern_fusion, eprm
>>> from dstz.evpiece import score_interval_counts, score_evidence, ranking_pattern, ranking_decision
>>> scores = {'A': [1, 2], 'B': [2, 3], 'C': [4]}
>>> counts = score_interval_counts(scores)
>>> sorted((''.join(sorted(k)), v) for k, v in counts.items())
[('A', 3), ('AB', 2), ('B', 3), ('C', 1)]
>>> group = score_evidence(scores)
>>> sorted((round(p, 4), sorted(k.value.edges)) for k, p in group.items())
[(0.2222, [('A', 'C'), ('B', 'C')]), (0.7778, [('A', 'B'), ('B', 'C')])]

```

Within each group, candidates share the mean of all observations in the group, while candidates outside the group keep their own means. Stratify by mean from low to high and connect only adjacent strata, from lower to higher score.

- Singleton groups A, B, and C retain their original means 1.5, 2.5, and 4, generating the same chain A → B → C, with total mass $(3+3+1)/9=7/9$.
- The merged mean of group AB is $(1+2+2+3)/4=2$. A and B tie and each points to C; this graph has mass $2/9$.

The premise for deriving mass from counts is that the total count is greater than zero. If there are only candidates A and B, each scored once with 2, both closed intervals are $[2,2]$. Both observations fall in every interval and are skipped by the rule. `score_evidence` then raises `ValueError` because the normalization denominator is zero.

Add one more piece of evidence assigning all mass to A → B → C, and inspect the fused graph mass and decision path.

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` first compares the occurrence counts of each edge and its reverse, retaining directions with a strict majority. Combining the two chains still yields the original chain. When a tied graph and a chain are combined, A → B, B → C, and A → C have no reverse edges. In this acyclic graph, the longest path from start A to end C is A → B → C, so the ranking operator discards direct edge A → C. Both combinations yield the same graph, with mass $(7/9)\times1+(2/9)\times1=1$. `ranking_decision` reads the path from lower to higher score from this unique highest-mass graph. If ordinary graph intersection were taken between the tied graph and the chain, which edges would disappear? Compare [preprint v2, Algorithms 1–5](https://arxiv.org/abs/2402.13058v2), the [ranking operator source](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern), and the [graph intersection exercise](graphset.md).

Two issues remain, in counting and semantics: $3^n$ grows exponentially with the number of vertices, so recording conventions (27 rows) and entropy-counting conventions (19 rows) must be specified separately; under minimum or maximum, readings on common vertices are 0 and 0.6, respectively, and the rule itself has no unique answer. This closes the methods in the main text. The next page's comprehensive experiment only combines existing representations, applying existing masses, conflicts, and decisions to forwarded forecasts.

## 22.5　Related Resources {#resources}

Use [NetworkX's transitive reduction](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html) to check the chapter's three-vertex directed acyclic graph. Add A → B, B → C, and A → C, and observe which edge can be removed while preserving reachability between every pair of vertices.

## 22.6　References {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Comprehensive Experiment: A Forwarded Forecast](lab.md) · [Learning Path](index.md)
