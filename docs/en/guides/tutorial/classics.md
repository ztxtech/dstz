# Chapter-by-Chapter Guide to the Classic Collection

*Classic Works of the Dempster-Shafer Theory of Belief Functions*, published by Springer in 2008, contains an introduction and 29 selected papers. The publisher's catalog lists Roland R. Yager and Liping Liu as editors, while the author lines for Chapters 1, 11, and 24 use Ronald R. Yager. Use the bylines in the chapters when looking up an individual's papers. [Publisher catalog](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Introduction byline](https://doi.org/10.1007/978-3-540-44792-4_1)

For a first reading, proceed through Chapters 3, 5, 14, 25, 28, and 29 in that order. Using the [weather station records](bounds.md) as an example, note for each chapter the objects it treats, the assumptions it introduces, and the results it computes. For instance, 40% of the record cannot distinguish rain from clear weather. When studying representation, explain which set that mass belongs to. When studying decisions, explain how it enters the expected loss of an action. Read Chapter 1 last to trace the historical connections among these questions.

The table below follows the collection's chapter numbers and page ranges. The links point to each chapter, and the short titles indicate a reading angle. For the original publications and subsequent research, see the [topic bibliography](papers.md). The examples in the exercises were designed separately for this tutorial. When studying the decomposition of belief functions, you can first use Chapter 15's [internal conflict exercise](decomposition.md#internal) to distinguish conflict mass from conflict weight, then return to [canonical decomposition](decomposition.md) to check the factors before and after normalization.

## Probability, Random Sets, and Belief Functions

| Chapter and pages | Authors and short title | What to ask while reading | Related exercise |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager — Introduction | Why did the editors place statistical inference, artificial intelligence, and decision making in the same book? | [Two identical point probabilities](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster — Posterior inference from samples | What constraints do samples provide, and which choices remain for the inferrer? | [Inferring parameters from observations](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster — Multivalued mappings | Which two events in the original probability space induce the lower and upper bounds, respectively? | [Three types of records](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster — Generalization of Bayesian inference | When all mass lies on singletons, why can additive probability be recovered? | [Prior and two observations](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen — Random sets | Is the randomness in the set or in a point within the set? | [Compatible probabilities](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer — Bernoulli and Lambert | Why did early questions of support touch on additivity? | [Knowing a disjunction and knowing separately](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer — Probability allocation | How can support for an event be traced back to its evidence? | [Mass and belief](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett — Computational methods | What structure in the evidence allows fewer sets to be enumerated? | [Accumulation along ancestor chains](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer — Constructing probability | For the same information, what judgments does each construction of a different probability model require? | [Three constructions with the same likelihood](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer — Parametric models | Given an observation model, how is support for parameters represented? | [Parametric model of a machine](inference.md) |

**Group discussion.** Combine observation records carrying instrument IDs into a mass table. Compute Bel and Pl separately from the raw records and from the mass table, and check the two sets of results. If two observations come from the same instrument, which fields can still identify their origins after aggregation? Explain which information must be retained before fusion.

## Computation, Conflict, and Knowledge Representation

| Chapter and pages | Authors and short title | What to ask while reading | Related exercise |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager — Entropy and specificity | When support is concentrated on one large set, what kind of uncertainty remains? | [Two entropy orderings](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe — Hierarchical hypothesis spaces | If only nodes on a tree are admitted, does an intersection still lie on the tree? | [Intersection-closed hypothesis tree](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky — Languages and designs for judgment | Can changing how experts are questioned yield answers at the same granularity? | [A questionnaire that allows only one site](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade — A set-theoretic view | Which set relations make a singletons-only contour sufficient to describe a joint event? | [Three identical contours](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang — Weights of evidence and internal conflict | How do conflict within one support function and disagreement between two sources differ? | [Computing internal conflict weights from two simple supports](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat — Evidential reasoning systems | After recording sources, hypotheses, and relations separately, which errors become easier to locate? | [Tracing a delivery receipt](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini — Epistemic logic | What is the difference between “knowing A or B” and “knowing A, or knowing B”? | [Scope of a knowledge operator](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan — Combining hierarchical evidence | How do tree constraints reduce the intermediate results that must be retained? | [Exact conjunction on trees and a cross-region counterexample](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray — Möbius inversion | Under what conditions can a monotone lower-bound table be inverted into nonnegative masses? | [Negative mass counterexample](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer — Propagation axioms | Which algebraic conditions make local elimination first and projection last equivalent? | [Three-variable inference](networks.md) |

**Group discussion.** Draw a small example for the “hierarchical hypotheses” in Chapters 12 and 18 and for the “local factors sharing variables” in Chapter 20. Then compare [random graph sets](graphset.md). Do the graph nodes represent hypotheses, variables, or observed entities?

## Extensions, Decisions, and Learning from Data

| Chapter and pages | Authors and short title | What to ask while reading | Related exercise |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen — Fuzzy focal elements | What do the membership of “temperature is high” and the mass from an observation source each describe? | [Fuzzy and random](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray — Bayesian updating | What range is obtained by updating compatible probabilities one by one? | [Filtering delivered samples](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer — Audit risk | If two reports share an upstream record, where should that be marked? | [Risk calculation for two vouchers](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager — Decision making under uncertainty | How does the decision maker's attitude toward the worst case change the choice? | [Umbrella cost](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets — Disjunction and generalized Bayes | Given observation probabilities under each hypothesis, which kind of event produces the empty-set term? | [Disjunction and conjunction](combination.md#_1) · [Selected and not selected](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney — Hint models | How does a probabilistic hypothetical world constrain possible answers? | [Equipment status and compatible answers](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova — Multiple network classifiers | Which step interprets network outputs as combinable evidence? | [Combining character recognizers and reading modern multi-view approaches alongside](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes — Transferable belief model | At which level is the empty set retained, and at which level does pricing actions begin? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux — Nearest-neighbor classification | Which part of the mass changes with the distance between a neighbor and the sample to be classified? | [Choosing neighbors by query point](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster — Logicist statistical inference | Returning to Chapter 2, what roles do samples, unknowns, and logical constraints play? | [Samples, auxiliary random numbers, and logical constraints](inference.md) |

**Reading across eras.** After Chapters 27 and 29, compare [prototype networks](learning.md) and [Dirichlet classification](deep.md) in terms of training signal, output shape, objects of mass allocation, and assumptions combined. When comparing classification performance, use the same data split, class definitions, and evaluation metrics. Preserve each method's original output representation and explain how class predictions are obtained from it.

## Related Resources {#resources}

The [society's public course](papers.md#resources) gives the topics and accompanying exercises for each lecture. When you reach the propagation axioms in Chapter 20, you can first draw a three-variable chain with the graphical model from Lecture 4, then return to the book to identify the conditions on which elimination depends.

## References {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Topic bibliography](papers.md) · [Research lineage](traditions.md) · [Learning path](index.md)
