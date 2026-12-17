# Choosing Papers by Question

Start with a research question, then compare the inputs, assumptions, and outputs of two references. The second column lists the questions to answer during close reading; the third column gives the corresponding exercise or a pointer to the original text. Book titles and paper titles are shortened; see [References](#references) at the end of the page for full titles and publication details. For chapter numbers and page numbers in the anthology, see the [chapter-by-chapter guide](classics.md). For accompanying lecture notes, proceedings, or other implementations, jump to [Courses and Software](#resources).

## Station 1: Lower Probabilities and Statistical Inference

| Reference | Close-reading question | Hands-on comparison |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | How do the inner and outer inverse images of a multivalued mapping give probability bounds? | [Build mass from four records](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | Which parts of sample information in statistical inference can be combined? | [Compare two conditionings](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | What dependencies hold among simple support, weights, the orthogonal sum, and frame refinement? | [Conjunction](combination.md) and [canonical decomposition](decomposition.md) |
| [Fagin and Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | Why does updating compatible probabilities one at a time preserve a wider range? | [Compute 0.4 and 0.7](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | How do sample size and prior strength each affect the prediction interval? | [Leave room for candidates with zero counts](possibility.md) |
| [Martin and Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | How does the validity of a predictive random set constrain support for false assertions? | [Derive 90% coverage from a single-point Pl](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | How can reliability requirements from inference be carried into action evaluation? | First compute the [worst-case expected loss of carrying an umbrella](decisions.md), then check in the original text which baseline the Choquet integral evaluates actions against |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | What is the difference between a belief function's position in belief space and the set of distributions it admits in probability space? | [List the four vertices of the credal set](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | Which regions in the endpoint plane correspond to containment, intersection, and coverage? | [Interval integration](continuous.md) |

**Worked example.** Let the endpoints of a random interval satisfy $0\le l\le r\le1$, with joint density 2. For the interval to lie entirely in the left half requires $0\le l\le r\le1/2$; the integration region is a triangle of area $1/8$, giving probability $2\times1/8=1/4$. For the interval to cover the midpoint requires $0\le l\le1/2\le r\le1$; the integration region is a rectangle of area $1/4$, giving probability $2\times1/4=1/2$.

## Station 2: Belief, Possibility, and Action

| Reference | Close-reading question | Hands-on comparison |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | Why does a possibility distribution evaluate unions with the maximum? | [Nested sets](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | How does the conditional support of one observation under each hypothesis become focal elements? | [Product construction of likelihoods](possibility.md) |
| [Smets and Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | When should mass on the empty set be kept, and when distributed to decision atoms? | [Two levels of judgment](decisions.md) |
| [Cobb and Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | How does normalizing single-point Pl change relative odds? | [Compare two transformations](decisions.md) |
| [Dubois, Prade, and Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | When one point probability corresponds to multiple masses, how is a nested representation chosen? | [Inverse BetP](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | How do belief, uncommitted mass, and base rate jointly determine expected probability? | [Change the base rate](deep.md#opinion); for general opinion operators, read the original text |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | Which criteria give a unique action, and which only eliminate dominated actions? | [Change the umbrella cost](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | How can randomness and conceptual boundaries be distinguished within one model? | [Maximize first vs. average first](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | How does the height of the product intersection change the chance that a pair of focal elements is sampled? | [Compute the height of the intersection](possibility.md#random-fuzzy); for the three sampling schemes, read the original text |

## Station 3: Conflict, Dependence, and Computation

| Reference | Close-reading question | Hands-on comparison |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, reprint](https://doi.org/10.1142/9789814261302_0033) | Why can a candidate that both sides barely support receive all the conditional mass? | [A one-in-ten-thousand compatible term](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | When conflict goes to the full set, how does frame size affect the answer? | [Introduce a third candidate](conflict.md) |
| [Dubois and Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | How can compatible pairs take intersections while conflicting pairs keep a local union? | [Compare where conflict goes](conflict.md) |
| [Kennes and Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | How does accumulating along one bit avoid an explicit transformation matrix? | [Multiplication and inversion](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | Why does conjunctive combination multiply superset sums and disjunctive combination multiply subset sums? | [Recompute the seventh column of the two matrices in Table 10 of the authors' manuscript](transforms.md#smets-table), then see [matrix diagonalization](../matrix.md) |
| [Jousselme, Grenier, and Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | How can distinct focal elements that intersect be closer than those that are disjoint? | [Compare intersection-over-union with distance](conflict.md#redistribution) |
| [Smarandache and Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | To return pairwise conflict to both sides, which products must be retained in the computation? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin and Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | In multi-source conflict, how much does each source account for? | [PCR6 with multiple sources passed at once](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | Which situations are conflated if only the empty-set mass is examined? | [Two identical reports](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | After observing conflict, which modeling assumptions are worth re-examining? | [Re-examine the sources](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | What kind of decomposition lets overlapping information count only once? | [Multi-factor decomposition and cautious conjunction](decomposition.md) |
| [Cheng and Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | How many atoms' phase contributions does one frequency point contain? | [Complex frequency points and inversion](spectral.md#fourier) |
| [Cheng and Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | Why can negative spectral values arise from nonnegative mass? | [Fill in a four-row sign table by hand](spectral.md) |
| [Landes and Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | When do increasing support for a hypothesis and narrowing a probability interval give different evaluations? | [Compare an independent radar with a forwarded report](lab.md); for counterexamples to the two propositions, read the original text |
| [Pichon, Landes, and Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | Under an evidential model, how is a partially reliable source represented? Which assumption changes the conclusion? | Read alongside the previous entry; first compute [reliability discounting](conflict.md) |
| [Dezert and Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | If the original propositions allow overlap, which intersections can still be nonempty? Which are ruled out by constraints? | [Enumerate wrapper states for comparison](conflict.md#overlap); for the construction of the hyper-power set, read the original text |
| [Shenoy and Shafer · Axioms for Probability and Belief-Function Propagation, anthology edition](https://doi.org/10.1007/978-3-540-44792-4_20) | What distributivity properties must local computation satisfy? | [Variable elimination](networks.md) |
| [Sangalli, Krak, and de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | How much wider is the conservative interval obtained by propagating Bel and Pl than the compatible probabilities from direct enumeration of the network? | [Three-variable chain](networks.md); for approximate algorithms for credal networks, read the original text |

## Station 4: Multiattribute Judgment and Extended Representations {#rule-papers}

| Reference | Close-reading question | Hands-on comparison |
| --- | --- | --- |
| [Yang et al. 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | What determines a rule's activation degree, and what determines its consequent? | [Matching, activation, and synthesis in a belief rule base](reasoning.md#brb) |
| [Yang et al. 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | How are rule weights, attribute weights, and consequent beliefs estimated from training samples? | [Infer the consequent from order scores](reasoning.md#training) |
| [Zhou et al. 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | When a new sample arrives, should a rule be added or an existing rule adjusted? | [The effect of adding a rule twice](reasoning.md#online) |
| [Chang et al. 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | Which antecedents and rules should be kept? | [Set one attribute's weight to zero](reasoning.md#activation); for structure search, read the original text |
| [Liu et al. 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | How can a single rule preserve the uncertainty of the input itself? | [Antecedents of traditional BRB and EBRB](reasoning.md#extended) |
| [Yang and Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | Where do importance and reliability enter, respectively? | [Work a two-source special case by hand](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | How do you express that an answer outside the frame may still be possible? | [Two origins of the same table](conflict.md#open-world); for generalized combination, read the original text |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | With complex mass, how are magnitude, phase, and conflict defined? | [Compare the order of summation and modulus](conflict.md#complex); for complex combination, read the original text |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | When support is only 80% assigned, what information does normalization erase? | [Reproduce the integral representation of Eq. (17)](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | Which side determines the order retained by the intersection? | [Swap the left and right inputs](graphset.md) |
| [Wang, Li, and Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | How does order conflict produce multiple candidate outcomes? | [Two reversed rankings](ranking.md) |
| [Cheng et al. 2026 · Adjacency Matrix Encoding for Random Permutation Sets](https://doi.org/10.1016/j.cja.2026.104569) | How do you get a ranking from repeated ratings and then assign mass to candidates? | [Adjacency coding and ranking](ranking.md) |
| [Zhan, Li, and Deng 2024 · Random Graph Set, preprint v2](https://arxiv.org/abs/2402.13058v2) | Which properties belong to generic pattern operations, and which depend on the chosen graph operator? | [Direct reachability edges and projection](graphset.md) and [unobserved edges](graphset.md#partial-graphs) |

## Station 5: Information Content and Structural Counting

| Reference | Close-reading question | Hands-on comparison |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | Are the values of a random variable atoms, focal elements, or internal states? | [Compare the two sampling problems](information.md) |
| [Dubois and Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | Why does average log cardinality quantify nonspecificity? | [Weighted Hartley measure](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | Why does a focal element of size two correspond to three nonempty internal states? | [Take the maximum of two atoms](information.md) |
| [Chen and Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | How do internal states grow when ordered events are counted? | [Permutation entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng and Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | Why do events of different lengths receive different mass under the optimal distribution? | Compare [Eq. (19) of the preprint](https://arxiv.org/abs/2203.11941v1) and the [maximum-entropy distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution), then try [removing order](information.md#forget-order) |
| [Zhan et al. 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | Which measure changes when the rule for generating internal events changes? | [Derive the state count and entropy upper bound](information.md#maximum); for information dimension, read the original text |
| [Zhan, He, and Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | How do two levels of subset selection correspond to three coding states? | [Two truth tables](patterns.md#truth) |

## Station 6: From Nearest Neighbors to Neural Networks

| Reference | Close-reading question | Hands-on comparison |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | As a neighbor with a known label gets farther away, which part of the mass increases? | [Move the query point](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | What do prototype position, reliability, and membership each control? | [Prototype mass layer](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux and Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | With only pairwise distances, how can a set partition be learned? | Read the original text and compare with ECM's input requirements |
| [Masson and Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | How do the costs of compound clusters and outliers compete? | [Midpoint sample](learning.md) |
| [Sensoy et al. 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | Can the same predictive mean come from different total concentrations? | [Classification loss](deep.md) |
| [Amini et al. 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | Does the predictive density uniquely determine the two variances? | [Hold the Student t distribution fixed](deep.md) |
| [Tong, Xu, and Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | How are neural features passed to the prototype layer, and what does the decision layer accept? | [Dimensions of the prototype output](learning.md) |
| [Han et al. 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | How does the ratio of singleton mass to full-set mass simplify combination? | [Six-view training](../learning.md) and [data splits](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | How can a mapping to new objects be learned from pairwise relations among training objects? | Read the original text and compare with [clustering](learning.md) |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | How does a random fuzzy number describe both center location and fuzziness? | Read the original text and compare with the [normal-inverse-gamma model](deep.md) |
| [Shen et al. 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | As data grows, does the quantity used as second-order uncertainty change as expected? | [Same mean, different concentration](deep.md) |
| [Juergens et al. 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | Are solutions to different second-order losses uniquely determined? | Read the original text and compare with the [predictive variance decomposition](deep.md) |
| [Zhou et al., BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | If classification channels are mutually exclusive, how does the network output focal elements that can overlap? | [Compound focal elements in three-class classification](deep.md#power-set); for Power-Set Network training, read the original text |

## Courses, Proceedings, and Software {#resources}

The Belief Functions and Applications Society (BFAS) has released slides for all 11 lectures of the BFTA 2025 school held in Granada. Pick a lecture below and download its PDF from the [programme](https://www.bfasociety.org/BFTA2025/index.html#programme). The exercises in the table use DSTZ; try them first, then compare with the definitions in the slides.

| What you want to pursue | Corresponding lecture | Exercise to bring back |
| --- | --- | --- |
| From one piece of evidence to several | Lecture 1: Foundations; Lecture 2: Inconsistency; Lecture 3: Combination | Why is the distance between [identical reports](conflict.md) zero, while their conjunctive conflict is 0.5? |
| How to avoid exhaustive enumeration | Lecture 4: Graphical models; Lecture 10: Approximation | In the [three-variable chain](networks.md), which step can be eliminated exactly? Why might [high-conflict sampling](sampling.md) miss all compatible pairs? |
| The statistical meaning of upper and lower bounds | Lecture 5: Statistical inference; Lecture 6: Imprecise probabilities | Use [the two conditionings](conditioning.md) to show how a new message changes sample proportions |
| When the description itself is fuzzy | Lecture 7: Random sets and random fuzzy sets; Lecture 9: Generalized evidence theory | [Swap the maximum and the average](possibility.md#random-fuzzy), and write out the lost joint information |
| Training and choosing actions | Lecture 8: Decision making; Lecture 11: Evidential machine learning | [Fix the class probabilities](deep.md#view-conflict), then vary the combination rule and the manual review threshold |

**Tracking new papers.** Enter the proceedings from the [BFAS past conferences](https://www.bfasociety.org/#conferences). The Nanjing [BELIEF 2026 proceedings](https://doi.org/10.1007/978-3-032-41960-6) contains 39 papers. Three entries in the table above are labeled by conference edition; the chapters went online in October 2026, and the volume's copyright year is 2027. When reading alongside the [ISIPTA 2025 imprecise-probabilities conference](https://proceedings.mlr.press/v290/), first check how each side defines "source independence" and "reliability".

**Compute the same number twice.** The [society's software directory](https://www.bfasociety.org/#software) lists tools such as TBM, iBelief, pyds, and evclust. Take the two raw messages from the [Comprehensive Experiment: A Forwarded Forecast](lab.md): first obtain the empty-set mass $K=0.18$ in DSTZ, then look for `conflict` in the [pyds source](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py). That function returns the conflict weight $w=-\ln(1-K)$, which is about 0.19845 here. You can recover the empty-set mass with $1-\exp(-w)$. To run your own experiment, pick a problem from the [society's datasets](https://www.bfasociety.org/#datasets), or reuse the data splits from the [six-view experiment](../learning.md).

## Extending the Tutorial with One Paper {#extend}

When reading a new paper, first compare its research question with the existing [branch experiments](index.md#branches). For example, writing both AB and BA as sets makes the two records identical. To study how order changes support, start from this pair of records and compute [support for identical members and for order compatibility](ranking.md) separately. If the difference between the two supports stems from order, keep the original permutations in the experiment.

Start from an input you can work by hand. State clearly the frame, metrics, formula locations, version, and the output to be checked from the original text. Give a comparison method on the same input, then change one condition so that the two methods produce different answers. For example, with only two mutually exclusive atoms, a local union may happen to be the full set. Add a third atom to make it easy to verify the difference between Yager and Dubois–Prade.

For existing implementations, follow the [function usage guide](../functions/index.md) to the [API and source code](../../api/index.md). Before cross-library validation, check [input and normalization differences](../coverage.md). For methods yet to be implemented, use the [paper reproduction entry point](../paper.md) to provide the original work and expected results; candidate patches must still pass [review against the original text and numerical verification](../../development/paper.md).

## References {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Learning path](index.md) · [Research lineages](traditions.md) · [Chapter-by-chapter guide to the classics](classics.md)
