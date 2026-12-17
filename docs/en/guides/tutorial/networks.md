# 9　Multivariate Propagation and State Prediction

!!! abstract "Chapter highlights"
    - **Problem**: Each relation declares only which variables it involves, and the frame is not fixed in advance. When weather, road surface, and speed each take three values, there are 27 atoms and $2^{27}$, about $1.34\times10^{8}$, positions.
    - **Guide**: Can a joint table of 27 atoms be written out directly? Each relation involves only two or three of them; is it enough to keep only the rows it allows? When connecting relations, which variable must be eliminated first so that no information is lost?
    - **Method**: Do not build a joint table; write each relation as allowed rows and use only the two operations join and eliminate to propagate readings along the target variable (9.1).
    - **Boundary**: The cost lies in the preconditions on elimination order, the size of intermediate tables, and the convention for support strength between rows.

**Chapter structure**

```mermaid
mindmap
  root((Multivariate propagation and state prediction))
    9.1 Join and eliminate
      Allowed rows
      Shared variables have equal values
      Add masses after projection
    9.2 Querying back from results
      Conflict goes to the empty set
      Normalize the conditional result
    9.3 The next time step
      The disjunctive rule takes unions
      Transition masses can multiply
    Boundary
      Elimination order has preconditions
      Reordering changes intermediate table size
```

### Earlier review

The computations of the first eight units all unfold on a mass table over a fixed frame, with mass assigned to several candidate sets (focal elements). Unit 4 intersects two tables pairwise, records the mass with empty intersection as $K$, and divides each nonempty term by $1-K$; the disjunctive rule replaces intersection with union. Unit 8 then adds a weight $w_i$ and a reliability $r_i$ to each attribute: reliability discounting multiplies the mass of proper subsets by $r_i$ and transfers the reduced part to the full set; the ER rule (evidential reasoning) first computes the weighted support of each grade $v_{ji}=w_i p_{ji}$ ($p_{ji}$ is the support given to grade $j$ by report $i$), then aggregates by $t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}$. Taking the timeliness (good 0.8, fair 0.2, $w=0.6$, $r=0.8$) and service (good 0.3, fair 0.7, $w=0.4$, $r=0.5$) of Unit 8 as an example, "good" gets 0.3216; adding it to 0.1496 for "fair" and normalizing gives 0.6825.

These formulas all assume that the variables have already been listed as focal elements in the same frame. When attributes are side by side, one can still enumerate item by item; once the output of one attribute becomes the input of the next, the variables involved in the attributes are not the same: if weather, road surface, and speed each take three values, there are 27 mutually exclusive outcomes (atoms) and $2^{27}$, about $1.34\times10^{8}$, possible focal-element positions; pairing two such tables over all positions can reach the square of $2^{27}$ in the worst case. The end of Unit 8 stopped here; the preceding text did not record which variables were shared, nor did it define join and elimination.

### Limitations so far

- **Frame fixed in advance**: The first eight units take a fixed frame as input and list mass as focal elements over that frame; scale is determined by the number of variables.
- **Pairing is quadratic**: Merging two such tables pairs over all possible focal-element positions ($2^{27}$), reaching $1.8\times10^{16}$ in the worst case.
- **Sources cover only local relations**: The weather station gives only rain 0.8 and undecided 0.2; the road–speed relation lists only wet–slow, dry–slow, and dry–fast. These are local relations; no three-variable joint table is listed.
- **Extension means a joint table**: Extending local constraints one by one to all variables and then intersecting requires item-by-item computation on a joint table listing all atoms.
- **No notation for chaining**: The end of Unit 8 wants to connect an attribute output as the next attribute's input, but there is no notation for which variables are shared; 9.1 writes them into variable names.

### Insights of this unit

- **Two operations suffice**: Join keeps only rows where shared variables agree; eliminating a variable deletes its column and merges duplicate rows within the same focal element.
- **Projection adds**: When different focal elements project to the same set, their masses are added; join has the same origin as conjunction in Unit 4, and elimination corresponds to marginalization.
- **No joint table is built**: In 9.1 the forecast has 2 focal elements, the road table has 1 focal element containing 2 rows, and the speed table has 1 focal element containing 3 rows; the reading is still $m(\{慢\})=0.8$, $m(\{快,慢\})=0.2$.
- **A relational table has mass 1**: Giving the whole table mass 1 means the constraint holds; assigning mass separately to each row would specify relative support between rows, which the end of 9.3 lists as untreated.
- **Compatibility conditions**: Shenoy and Shafer reduce local computation to combination, marginalization, and their compatibility conditions, ensuring that elimination order does not change the final reading.

!!! important "Key conclusion"
    Write each relation as allowed rows and use only two operations, join and eliminate; a reading can be obtained without building a joint table.

### Boundary and cost

- **Elimination has preconditions**: Before eliminating a variable, all factors that mention it must be joined; if later relations do not mention it, one can project early without affecting the result. In 9.1 weather is eliminated early only because the speed relation needs only the road; if another constraint mentions both weather and speed, one must wait until all are together.
- **Reordering changes intermediate tables**: Elimination order does not change the final reading, but it changes intermediate table sizes; how much difference reordering makes can be computed in the exercise of 9.4, and in the worst case a large joint table can still remain.
- **Hard constraints**: When 9.2 observes high speed, the 0.8 that supported rain moves entirely to the empty set; of the original undecided 0.2 only the part compatible with clear weather remains, and after normalization $0.2/(1-0.8)=1$; the conclusion depends on the row that a wet road allows only slow traffic.
- **Source dependence is untreated**: When two relations come from the same batch of records, merging them as independent sources double-counts.
- **Transition mass**: Stepping to the next time requires separate specification; the three masses 0.4, 0.5, 0.1 for tomorrow in 9.3 are obtained this way; where mass comes from is left to Unit 10.

!!! warning "Common pitfalls"
    If another constraint mentions both weather and speed, locally joining only weather and road before projecting would miss it; all factors involving weather must be joined before elimination.

## 9.1　Join relation tables on shared variables {#_1}

To avoid building a three-variable joint table, first change the representation: write each relation as a set of allowed rows, declaring only which variables it involves. The first allows (rain, wet) and (clear, dry); the second allows (wet, slow), (dry, slow), and (dry, fast). Giving the whole relation table mass 1 means the constraint is known to hold. Assigning mass to each row separately would additionally specify the relative support between rows.

[![A wet road allows only slow traffic. A dry road allows both slow and fast traffic.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

When joining two tables, merge only rows with equal values on shared variables. When eliminating a variable, delete its column and merge duplicate rows within the same focal element. If different focal elements project to the same set, add their masses.

First join the forecast with the first relation table on weather, then eliminate weather. Mass 0.8 corresponds to a wet road, and mass 0.2 corresponds to both dry and wet roads. Then join the second table on road surface and eliminate road surface. A wet road allows only slow traffic, so $m(\{慢\})=0.8$. Dry and wet roads together allow fast and slow traffic, so $m(\{快,慢\})=0.2$. Eliminating weather early is valid because all factors mentioning weather have already been joined, and the later speed relation only needs the road; if there were another constraint mentioning both weather and speed, one would have to wait until all terms involving weather were processed together.

Shenoy and Shafer reduce this kind of local computation to combination, marginalization, and their compatibility conditions. Elimination order changes the size of intermediate tables. In the worst case a very large joint table may still appear. [Propagation axioms, Chapter 20 of the anthology](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　Query the evidence back from results {#_2}

9.1 only propagates the relation tables to the speed side. The reverse question is whether weather can be inferred backward from an observation. If high speed is also observed at the same moment, only a dry road in the relation table allows fast traffic, so the weather can only be clear. This message simultaneously excludes the 0.8 that originally supported rain. Look at conflict first, then at the conditional result.

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

The focal element that originally supported rain has no compatible row, so its mass 0.8 moves entirely to the empty set. The remaining 0.2 is compatible only with clear weather; after normalization the mass of clear weather is $0.2/(1-0.8)=1$. This conclusion depends on the hard constraint "a wet road allows only slow traffic". When a real vehicle can also travel fast on a wet road, that row should be allowed to appear. If the two relations come from the same batch of training records, source dependence must also be considered separately.

## 9.3　Candidate sets at the next time step {#_3}

Both directions in 9.1 and 9.2 stop at the same time step. Stepping to the next time step changes the question from "which rows are compatible" to "what does each of today's candidate states allow for tomorrow", and a candidate set need not contain only one state. Suppose it rains today; tomorrow may be rainy or clear, each with probability one half. If today is clear, tomorrow must be clear. If today's candidate set is $\{雨,晴\}$, both starting states may hold, so prediction must keep the successors allowed by either state. `markov_predict` uses the disjunctive rule to take the union of successor sets across states, weighting by products of transition masses. In this example, the clear state in focal element $\{雨,晴\}$ must go to clear; when the rainy state goes to rain with probability 0.5, taking the union with the clear state's successor gives $\{雨,晴\}$; when it goes to clear with probability 0.5, the union is $\{晴\}$.

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

Today's 0.8 supporting only rain contributes 0.4 each to tomorrow's rain and clear. Today's undecided 0.2 contributes 0.1 each to tomorrow's clear weather and the full set. The three masses are therefore 0.4, 0.5, and 0.1 in order.

**Why can transition masses be multiplied?** `markov_predict` assumes that, given the current focal element, a successor set is drawn independently for each possible state in it. Suppose the current focal element contains two states, each of which goes to x or y with the same probability. With independent draws, two of the four equiprobable combinations produce different successors, so the probability that the union is {x, y} is $2/4=0.5$. If the two states share one draw, both go to x when x is drawn and both go to y when y is drawn, so this probability becomes 0. The two models have the same single-row transition probabilities but different joint transition mechanisms.

**Variation.** What happens if BetP is first computed for today's forecast and then ordinary probabilistic transition is applied? Today's rain probability is 0.9, and tomorrow's rain probability is 0.45. In this example, predicting first and then taking BetP also gives 0.45. Change to three possible current states all in the same focal element, with two necessarily going to x and one necessarily going to y. Splitting first gives x two thirds; taking the successor union first and splitting afterwards gives x only one half. When taking the union, the identical successor x produced by two states is kept only once.

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

Enter [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) from the [multivariate example](../network.md), and find which rows `_join` keeps and how `_project` merges identical results. Then read how [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) calls `disjunctive_rule`. The graph here represents how variables connect to one another. The [graph-set unit](graphset.md) puts an entire graph into one focal element—what object does each of the two treat?

Three things remain: the elimination order only states the preconditions, and how much the intermediate table size differs after reordering has to be calculated in the exercise of 9.4; the relation tables treat every constraint as a hard constraint, and confidence between rows and whether two relations come from the same batch of records are not handled here; where the mass itself comes from is always taken as known. The last item is the question Unit 10 takes over: there are only samples, with no expert-provided table.

## 9.4　Related resources {#resources}

[BFTA 2025 Lecture 4 · Graphical models and local computation](https://www.bfasociety.org/BFTA2025/index.html#programme) provides public lecture notes. Change the elimination order of the three-variable chain and record the largest intermediate table in each computation (by total entries, that is, rows times columns): eliminating weather first gives a maximum of 8 entries, while eliminating road surface first gives a maximum of 9; if one counts only rows or focal elements, both orders peak at 4 rows and 2 focal elements. Intermediate tables can be computed by hand through each join and projection step, or inspected by calling `_join` and `_project` in the source; changing the order of `factors` changes the elimination order.

## 9.5　References {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Next unit　Nearest neighbors, prototypes, and clustering](learning.md) · [Learning path](index.md)
