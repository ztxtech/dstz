---
title: Hands-On Evidence Theory · Dempster–Shafer Theory and Python Practice
description: Start from two forecasts with the same rain probability, compute belief functions and fuse conflicting evidence by hand, then implement multi-view fusion in Python. The course provides worked examples, exercises, and paper guides.
image: assets/two-stations.png
---

# Hands-On Evidence Theory

Both weather stations forecast a 50% chance of rain tomorrow. Do they distinguish rain from no rain equally well? First compare the two records used to produce the forecasts. In the table, the values in each row sum to 1, and each column gives the amount of support assigned to the corresponding statement, called **mass**.

| Weather station | Explicitly supports rain | Explicitly supports no rain | Only says either is possible |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

Both stations split the mass in the last column equally between rain and no rain. Station A gets $0.5+0/2=0.5$, and station B gets $0+1/2=0.5$. If only one more observation can be added, which station still has mass not assigned to any specific weather outcome?

[![Both stations report a probability of 0.5. The compatible rain probabilities are 0.5 at A and 0 to 1 at B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

Assigning the whole last column to no rain gives the lower bound on the probability of rain. Assigning it all to rain gives the upper bound. The line segment below the colored band in the figure shows the range between these two bounds. At station A the two endpoints coincide; at station B the interval covers every value from 0 to 1.

The difference between the two 50% figures is not in the final number but in the record that produced it. Station A's record writes "rain" and "clear" separately, while station B writes only "one of the two". A point probability preserves the result of that equal split, but loses the level of detail the record can distinguish—that is, the resolution of the evidence. Once resolution is compressed into a single number, several questions no longer have answers: if both are 50%, which one is more reliable (Units 5 and 8); if the two records look identical, do they truly corroborate each other or did they merely happen to split to the same number (Units 7 and 12); how much of the combined conclusion comes from observations and how much is merely "some possibilities have been ruled out" (Unit 4); and is the final number enough to order actions, or must both endpoints be kept (Unit 6)? All these answers are written in the structure of the record and are no longer preserved after the equal split.

Moving mass onto candidate sets amounts to storing resolution back in the record: each candidate set records its own amount of support, and the final number becomes the total of these support amounts evened out over the members of each set. The cost is that the record turns from one row of numbers into a table of subsets, the support amounts of two sources can no longer be added directly, and the same focal element enters the bounds of several queries at once (for example, $\{雨,晴\}$ counts toward both $\operatorname{Bel}(\Omega)$ and $\operatorname{Pl}(\{雨\})$), so Bel is not additive and must be read together with Pl. The following units address the problems brought by this cost one by one.

So far all masses have been given by people or rules. When only likelihoods, expert rules, samples, or network outputs are available, constructing the masses becomes a problem in itself: consonance and possibility, multi-attribute rule bases, multivariate relation tables, nearest neighbors and prototypes, and evidential deep learning each provide a construction (Units 7 to 11); after construction, conflict and nonspecificity must also be measured separately (Unit 12).

The set carrier contains neither order nor structure, so focal elements must be extended to permutation sets and graph sets (Unit 13); after fusion, individual factors cannot be recovered, parameters themselves are uncertain, and readings are coupled to states through hint relations (Units 14 to 16). The number of focal elements grows exponentially with the number of atoms, so exact fusion cannot be completed; hierarchical assumptions and sampling take over (Units 17 and 18). When focal elements are intervals, pairing changes from finite to uncountable (Unit 19); in the finite case, pairwise intersection already grows quadratically with the number of focal elements, and moving conjunction to the commonality side replaces it with termwise multiplication (Units 2 and 20). Finally, the course returns to structure itself: paths must be storable and recoverable item by item, and different judgments on the same graph must be stored separately (Units 21 and 22).

Reading the later units requires only two things: basic probability concepts such as conditional probability, independence, and expectation, and slicing and summing NumPy arrays. No prior course in functional analysis or measure theory is needed; wherever integration appears, the integration variables and support are written out so that the result can be recomputed from the definition.

## Verifying probability bounds with Python

Run `python -m pip install -e .` in the repository root, then open Python. Enter the code after `>>>` in order; the continuation prompt `...` may be omitted. Start each page in a fresh session, and run the code on the page segment by segment in sequence. The basic exercises use only NumPy and DSTZ. The [installation instructions](../index.md) list the extras needed for plotting, training, and other backends.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

Each pair gives the lower and upper bounds on the probability of rain in that order. Station A's interval has width 0, and station B's has width 1. If the goal is to distinguish the two weather outcomes further, additional observations should be given to station B first. The equal-split rule gives a number usable for decisions, but it also makes the difference in distinguishing power between the two records disappear from that number.

To explain station B's two endpoints from the code, first read [how to query support](../functions/math/func.md), then open the source of [bel](../../api/math/func.md#dstz.math.func.bel) and [pl](../../api/math/func.md#dstz.math.func.pl). In the example, "clear" stands for every no-rain case. Station B's only candidate set, `{雨, 晴}`, contains both weather outcomes and cannot determine rain, so `bel` counts 0. This set intersects `{雨}`, so rain is still possible, and `pl` counts the full mass 1.

When reading the Markdown in the repository directly, you can also enter `import inspect` in the Python session above and then run `print(inspect.getsource(bel))` to see the function actually called on your machine. To check all inputs and expected outputs on a page one by one, run the following command in the repository root, replacing `lab.md` with any unit file that contains Python examples.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

The unit sequence ordered by dependency at the beginning is a single line; the three tables below do not change this line, they only change the entry point: choosing a path by goal gives a starting point for producing a checkable result quickly, finding experiments by research branch regroups the units by direction, and self-study in order maps the line back to unit numbers while listing the question each unit answers and its corresponding implementation. Except for the row "Write a survey or prepare a group meeting", which points to three guide pages outside the unit sequence, every arrow starts on this line.

## Choose a path by goal

| Where to start | Suggested order | Result you can check yourself after studying |
| --- | --- | --- |
| New to evidence theory | [Lower and upper probabilities](bounds.md) → [Two-source fusion](combination.md) → [Decision](decisions.md) → [Comprehensive Experiment: A Forwarded Forecast](lab.md) | Compute the conflict and two decision results by hand, and explain why they differ |
| Already studied probability theory | [Lower and upper probabilities](bounds.md) → [Inversion](transforms.md) → [Conditioning](conditioning.md) → [Possibility and likelihood](possibility.md) | Construct different answers for the same evidence under two update semantics |
| Work in information fusion and reasoning | [Two-source fusion](combination.md) → [Conflict and dependence](conflict.md) → [Multi-attribute evaluation](reasoning.md) → [Local propagation](networks.md) | Identify duplicate sources, distinguish reliability from importance, and trace marginal distributions |
| Work in machine learning | [Decision](decisions.md) → [Neighbors, prototypes, and clustering](learning.md) → [Deep learning](deep.md) → [Hands-on training](../learning.md) | Recompute masses from network outputs and design independent calibration tests |
| Research new event representations | [Information content](information.md) → [Permutation and graph sets](graphset.md) → [Comprehensive Experiment: A Forwarded Forecast](lab.md) | Explain how removing order changes the maximum-entropy distribution, and compute how source-graph probabilities affect decisions |
| Write a survey or prepare a group meeting | [Research traditions](traditions.md) → [Chapter-by-chapter guide to the classics](classics.md) → [Choose papers by question](papers.md) | Compare two original works and point out the assumption on which they diverge |

## Find experiments by research branch {#branches}

| Direction | Two questions you can compare hands-on |
| --- | --- |
| Random sets, basic belief assignments, and imprecise probabilities | [Lower and upper probabilities from observations](bounds.md) · [Update compatible probabilities one by one](conditioning.md) |
| Statistical inference and parametric models | [Infer machines from samples](inference.md) · [Predict the next observation from counts](possibility.md) |
| Knowledge representation and auditing | [Hint models and epistemic logic](hints.md#knowledge) · [Trace shared credentials](hints.md#audit) |
| Representation and decomposition of belief functions | [Invert masses from commonality](transforms.md) · [Canonical decomposition and retraction](decomposition.md) |
| Evidence distance, conflict, and multi-source fusion | [Conflict when distance is zero](conflict.md) · [Mixed rules and PCR5](conflict.md#_1) · [Redistributing multi-source conflict](conflict.md#redistribution) |
| Generalized evidence theory and complex belief assignments | [Mass outside the frame](conflict.md#open-world) · [Phase and magnitude](conflict.md#complex) |
| D numbers and incomplete assignments | [Compare integrated values with the even split of the assigned part](conflict.md#d-numbers) |
| Source dependence and reliability | [Cautious conjunction and discounting](conflict.md) · [Internal conflict weights](decomposition.md#internal) |
| Transferable belief model and decisions | [BetP and worst-case loss](decisions.md) · [Base rates in subjective logic](deep.md#opinion) |
| Possibility, fuzzy sets, and continuous evidence | [Membership degrees of random fuzzy sets](possibility.md#random-fuzzy) · [Interval densities on the real line](continuous.md) |
| Evidential reasoning and belief rule bases (BRB) | [From inputs to consequent aggregation](reasoning.md#brb) · [Extended belief rule bases](reasoning.md#extended) |
| Belief rule base learning | [Fit consequents from samples](reasoning.md#training) · [Distributional and mixed outputs](reasoning.md#distribution-training) · [Propagation in hierarchical rules](reasoning.md#hierarchical) · [Add rules online](reasoning.md#online) |
| Hierarchical assumptions, evidential networks, and dynamic models | [Fusion on trees](hierarchy.md) · [Variable elimination and Markov prediction](networks.md) |
| Numerical computation and approximate reasoning | [Combination matrices](transforms.md#smets-table) · [Conditional importance sampling](sampling.md) |
| Spectral analysis | [Walsh–Hadamard sign table](spectral.md) · [Fourier sampling and inversion](spectral.md#fourier) |
| Information measures and entropy | [Shannon entropy, nonspecificity, and Deng entropy](information.md) · [Temperature transform and information-content variance](information.md#temperature) |
| Evidential classification, neural networks, and clustering | [Choosing neighbors and prototypes](learning.md#knn) · [Composite clusters and outliers](learning.md) |
| Evidential deep learning | [Dirichlet classification and evidential regression](deep.md) · [Multi-view fusion](deep.md#view-conflict) |
| Random permutation sets | [Adjacency matrices and ranking decisions](ranking.md) · [Entropy after forgetting order](information.md#forget-order) |
| Random graph sets and evidential pattern reasoning | [Graph intersection and unobserved edges](graphset.md#partial-graphs) · [Three-valued features and score graphs](patterns.md) |

## Self-study in order

| Unit | Question to answer | Corresponding implementation |
| --- | --- | --- |
| [1 From multivalued mapping to lower and upper probabilities](bounds.md) | Why can one observation support an entire set? | `bel`, `pl` |
| [2 Mass, commonality, and inversion](transforms.md) | Can original masses be recovered from a table of lower and upper bounds? | `q`, `belief_transform` |
| [3 After learning an event](conditioning.md) | Filter out impossible worlds first, or update probabilities one by one? | `conditioning`, `refinement` |
| [4 How two messages combine](combination.md) | Which assumption do product, intersection, and normalization each introduce? | `conjunctive_rule`, `ds_rule` |
| [5 Conflict, reliability, and duplicate sources](conflict.md) | Can two identical opinions still produce conflict? | `conflict_mass`, `cautious_rule` |
| [6 From belief to action](decisions.md) | Once empty-set mass is retained, how do you decide whether to take an umbrella? | `pignistic_probability_transformation`, `decide` |
| [7 Possibility, likelihood, and counts](possibility.md) | How many pieces of evidence can share the same singleton supports? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8 Multi-attribute evaluation and belief rule bases (BRB)](reasoning.md) | What do numbers with identical weights and reliability represent? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9 Multivariate propagation and state prediction](networks.md) | Going from rain to road surface, when is weather eliminated? | `infer_marginal`, `markov_predict` |
| [10 Neighbors, prototypes, and clustering](learning.md) | When a sample lies between two clusters, how is hesitation expressed? | `prototype_masses`, `evidential_cmeans` |
| [11 Evidential deep learning](deep.md) | With the same classification probabilities, how much information can the model output? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12 Uncertainty and information content](information.md) | How much do the number, size, and internal structure of focal elements each contribute? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13 From sets to permutation and graph sets](graphset.md) | Does removing an intermediate node create a new edge? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14 Canonical decomposition, internal conflict, and evidence retraction](decomposition.md) | After two simple supports are combined, can the original factors be recovered? | `canonical_weights`, `from_canonical_weights` |
| [15 Inferring parameters from samples](inference.md) | With two machines' likelihoods known, why can three different mass tables still be constructed? | `generalized_bayes`, `ds_rule` |
| [16 Hint models, epistemic logic, and auditing](hints.md) | Knowing the parcel is in the north district, can you say you know which station it is at? | `Evidence`, `bel`, `pl` |
| [17 Hierarchical assumptions and sparse fusion](hierarchy.md) | Which tree operation breaks when a report crosses districts? | `conjunctive_rule`, `q` |
| [18 Approximate computation and high-conflict sampling](sampling.md) | If 100 conflict samples are drawn, can you conclude the two reports completely contradict each other? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19 Continuous evidence and interval overlap](continuous.md) | What is the probability difference between a random interval equaling a point and covering that point? | `IntervalEvidence` |
| [20 Two spectra of mass vectors](spectral.md) | Where do negative spectral values come from, and which frequency points suffice to recover the masses? | `walsh_hadamard_transform`, `fourier_transform` |
| [21 Permutation encoding and ranking decisions](ranking.md) | How are two rankings with the same members and reversed order combined? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22 Graph features and pattern reasoning](patterns.md) | Can two graphs with the same structure express different judgments? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [Comprehensive Experiment: A Forwarded Forecast](lab.md) | Can the decision result be traced back to the original source? | Compare sparse, vector, and graph representations |

When studying each unit, first compute an intermediate quantity by hand from the problem statement, then run the code to check it. When working a variant, change only one condition and point out which term in the formula it affects. For example, in Unit 4, remove the only common candidate of the two reports and observe how the normalization denominator changes.

The [references](#references) at the end of each page list the original works; click a title to look it up. For more companion material, see [public courses, paper collections, and software](papers.md#resources). When you reach a research direction not yet covered by the course, you can start extending the tutorial from [one paper and one worked example](papers.md#extend). To add a method to DSTZ, submit it following the [paper reproduction workflow](../paper.md). Numerical comparisons with existing code are in [algorithm validation and reproduction](../../development/validation.md).

## Related resources {#resources}

Lecture 1 of the [BFTA 2025 public course](https://www.bfasociety.org/BFTA2025/index.html#programme) introduces belief functions, and Lectures 2 and 3 discuss conflict and combination. When you reach Unit 12, you can follow the [information theory notes and Python examples](information.md#resources) to recompute entropy and KL divergence.

## References {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
