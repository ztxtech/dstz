# Algorithm Validation and Reproduction

First read the [migration mapping](../guides/coverage.md) to establish the versions and mathematical conventions, then run the tests with the commands in the [development environment](index.md). When comparing sparse distributions, align focal elements one by one. When comparing vectors, also fix the order of atoms in the frame.

The reference libraries are used only for research and testing. `pyds` uses the BSD 3-Clause license, `pybelief` and the listed Python `evclust` use MIT, the listed R `ibelief` and `dst` use GPL 2 or later, and R `evclust` uses GPL 3. DSTZ implements the formulas independently; installing the base package does not pull in these libraries. Use their code and data according to the licenses of the respective upstream versions.

## Reproducible Numerical Comparisons

- `tests/test_reference.py` uses random seed `240213058` to generate 64 pairs of three-atom closed-world mass functions. It compares Bel, Pl, Q, and five operations subset by subset with `pybelief`, and additionally compares the two probability transformations, open-world BetP, conflict mass, and two information measures.
- The same file uses seed `20080508` to generate 32 pairs of simple support functions and compares conjunction, normalized conjunction, disjunction, canonical weights, and cautious conjunction with `pyds`, along with generalized Bayesian, inverse BetP, and IDM. The absolute error tolerance for both comparisons is `1e-12`. Generalized weights greater than 1, extremely small full-set mass, and total conflict are tested separately in this package.
- `tests/test_markov.py` checks composite states against hand calculations, explicit disjunction in `pyds`, and singleton predictions. Starting with Python 3.9, `markov` in `pyds` 0.7 falls back to in-place dictionary merging when `|=` is used on composite states. With a prior `{a,b}` of mass 1 and definite transitions `a → x` and `b → y`, calling upstream directly yields two singletons each with mass 1. DSTZ follows disjunctive semantics and gives `{x,y}` mass 1.
- `tests/test_sampling.py` compares generalized Bayesian sampling frequencies with the exact distribution. For likelihoods `1e-300` and `3e-300`, computing `1 − mass of the empty set` directly loses precision. The implementation recurses backward for the probability that at least one remaining hypothesis is selected, and samples under that condition until the first hit.
- `tests/test_network.py` compares local elimination item by item with full joint enumeration over binary variables, and also tests conflict between independent components. When two non-empty paths have masses `1e-400` and `2e-400`, the default mode still recovers the ratio 1 to 2. The elimination follows Almond (1989), *Fusion and Propagation of Graphical Belief Models*, pages 52–53, and `peeling.R` in R `dst`; the variable order and [relation representation](architecture.md) are defined by DSTZ.
- Comparisons with other packages are based on documentation, export lists, and relevant source code. For `ibelief`, `DST.R`, `ConflictPCR6.R`, `decisionDST.R`, and `LCPrinciple.R` were checked; for `dst`, `extmin.R` and `elim.R` were also checked; for R `evclust`, `ecm.R` was checked. The R packages and Python `evclust` have not been run item by item.

## Reading the Primary Sources by Topic

### Conflict, Dependent Sources, and Decomposition

- [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) discusses upper and lower probabilities induced by multivalued mappings. Chapter 6 of Shafer's *A Mathematical Theory of Evidence* (1976) can be read alongside [frame transformations](../api/evpiece/frame.md).
- [Yager 1987](https://doi.org/10.1016/0020-0255(87)90007-7) transfers conflict to the full set. [Dubois and Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) transfer local conflict to the corresponding union. [PCR5](https://arxiv.org/abs/cs/0408064) and [PCR6](https://arxiv.org/abs/0806.1797) return conflict proportionally to the relevant focal elements. PCR6 enumerates the focal-element combinations of the sources directly; folding them pairwise generally changes the result.
- Formulas (15)–(16) of [Florea's symmetric weights](https://arxiv.org/abs/0806.1640) take the disjunction under total conflict. Rule 7 in `ibelief` uses a different set of logarithmic weights. `mean_rule` averages the masses directly. The [Jousselme distance](https://doi.org/10.1016/S1566-2535(01)00026-4) measures focal-element similarity by the ratio of intersection to union of sets. See [fusion and metrics](../api/evpiece/fusion.md).
- [Denœux 2008](https://doi.org/10.1016/j.artint.2007.05.008) discusses combination when sources overlap. [Canonical decomposition](../api/evpiece/decomposition.md) performs Möbius inversion on the logarithmic commonality function and requires positive mass on the full set. Cautious conjunction takes the minimum of the weights item by item. See also [Kennes and Smets' fast transform](https://arxiv.org/abs/1304.1122).
- Smets (1993), *Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem*, and Walley (1996), *Inferences from Multinomial Data: Learning About a Bag of Marbles*, correspond to [generating evidence from likelihoods or counts](../api/evpiece/sampling.md). Dubois, Prade, and Smets (2008), *A definition of subjective possibility*, corresponds to [inverse BetP](../api/evpiece/decision.md).

### Permutations, Graphs, and Information Measures

- [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) introduced the random permutation set (RPS). Left and right intersection each preserve the order of one side. The new orthogonal sum of [Wang, Li, and Deng 2024](https://doi.org/10.1016/j.fss.2024.109034) splits mass equally when multiple candidate orders appear.
- [Zhan, Li, and Deng, Random Graph Set preprint v2](https://arxiv.org/abs/2402.13058v2), Sections 4.2 and 4.3 discuss graph sets and graph operations. This package uses simple directed graphs without self-loops and by default keeps common vertices and common edges. The denominator notation in equations (21)–(22) and Algorithm 1 of Section 3.5 is ambiguous relative to the requirement that non-empty masses sum to 1. Here normalization uses the sum of non-empty masses, which equals `1−K` for a unit input. The caller is responsible for confirming commutativity and associativity of custom graph operations. You can recompute the masses of isolated vertices and the empty graph in the [graph set experiments](../guides/tutorial/graphset.md).
- [Shannon entropy](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), [weighted Hartley nonspecificity](https://doi.org/10.1016/0165-0114(87)90088-1), [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014), and [RPS entropy](https://arxiv.org/abs/2203.11941) each quantify different kinds of uncertainty. See [information measures and moments](../api/math/stat/moment.md) and [maximum entropy distributions](../api/math/stat/distribution.md).

### Evidential Learning

| Method | Paper and implementation basis | Choices in this package |
| --- | --- | --- |
| Classification EDL | [Sensoy et al. 2018](https://arxiv.org/abs/1806.01768v3), equations (1)–(5), [author example](https://github.com/muratsensoy/muratsensoy.github.io/blob/master/uncertainty.ipynb) | Uniform base rate, choose one of three risks, KL weight passed by the caller. The author example anneals `mse_loss` by training step |
| Regression EDL | [Amini et al. 2020](https://arxiv.org/abs/1910.02600), equations (5), (7)–(10), [author loss functions](https://github.com/aamini/evidential-deep-learning/blob/d1d8e395fb083308d14fa92c5ce766e97b2a066a/evidential_deep_learning/losses/continuous.py) | Single-target normal-inverse-gamma, returns per-sample loss and two variance terms. The predictive density cannot uniquely determine the variance decomposition |
| Prototype evidential network | [Denœux 2000](https://doi.org/10.1109/3468.833094), [Tong et al. Section II-B](https://arxiv.org/abs/2103.13549), [author code](https://github.com/tongzheng1992/E-CNN-classifier) `libs` tree `fe324eb3a873` | Accepts parameters directly after the constraint; each prototype produces one mass assignment, and the intersection of the full set with itself is counted only once. Compared item by item with sparse DS |
| Multi-view TMC | [Han et al. 2021](https://arxiv.org/abs/2102.02051), [author model](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/model.py) | Class-wise recursion replaces the pairwise conflict matrix and keeps per-view and fusion losses. The [six-view training example](../guides/learning.md) uses the same data split |
| Evidential clustering | [Masson and Denœux 2008](https://doi.org/10.1016/j.patcog.2007.08.014), R `evclust` 2.0.3 `R/ecm.R` | The caller chooses initial centers, zero distances are split equally, singular systems use a pseudoinverse for the minimum shift, and convergence is judged by the largest coordinate change |

## Six-View Digits Experiment

Download the data and run `example.multiview` as described in the [training guide](../guides/learning.md). The script verifies the original files with SHA-256. The dimensions of the six feature groups are 240, 76, 216, 47, 64, and 6, respectively. The experiment keeps 1,600 training samples and 400 test samples, with 40 test samples per class. The authors' `data.py` scales the two datasets separately; this example transforms both datasets using only the minimum and range of the training set.

| Configuration | Result of a single CPU run |
| --- | --- |
| Python 3.12.13, PyTorch 2.15.0, double precision, random seed 42 | 390 / 400 correct, accuracy 97.5% |
| Adam, learning rate 0.01, batch size 128, 20 epochs | Mean full-set mass 0.2341, multi-class Brier score 0.1338 |

The Brier score first sums, over classes, the squared error between the predicted probability and the one-hot label, then averages over samples. A single seed is used to check the training pipeline. Comparing models requires consistent preprocessing, multiple independent runs, control groups, and calibration evaluation.

## Further Validation

1. **Interoperability between libraries.** Compare external JSON fields and more count-based estimators, and verify zero-mass atoms, empty sets, and composite focal elements on identical frames.
2. **Large frames and network inference.** Compare peak memory, runtime, and error under different elimination orders. For graph paths, first define multiple edges, weights, and conflict semantics.
3. **Learning and evaluation.** Extend to composite focal-element outputs, relational evidential clustering, and more datasets. Compare probability calibration, rejection performance, and prediction-interval coverage under consistent splits and computational budgets, reporting CPU and accelerator results separately.
