# Migrating from Other Evidence Libraries

First align the frame of discernment, the meaning of the empty set, and the normalization method, then compare the two outputs. If a library returns a vector, also confirm the order in which it arranges atoms.

## Selecting Equivalent Features

| Project and checked version | What can be done in DSTZ | What still requires separate handling during migration |
| --- | --- | --- |
| [reineking/pyds 0.7, commit 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q, and inversion; conjunction, disjunction, and cautious conjunction; conditioning; canonical decomposition; generalized Bayesian inference and direct sampling; independent sampling and sampling by count; conditional importance sampling; BetP and inverse BetP; IDM count estimation; [exact Markov prediction](network.md) | Random transition callbacks, confidence-interval-based histogram estimation, and sampling from compatible probability distributions |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | Sparse masses, bitmask vectors, queries, conjunction, Dempster, Yager, conflict, discounting, conditioning, BetP, normalized Pl, nonspecificity, and Deng entropy | Object methods and pruning thresholds. External JSON must be converted to [DSTZ format](serialization.md) |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | Conversion among masses, Bel, Pl, Q, subset sums, and conjunctive weights; PCR6; arithmetic mean; discounting; and six decision criteria | Disjunctive decomposition weights `v`, the complete combination index mapping, and random mass generation. See the table below for Florea weight selection |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | Vacuous extension and marginalization on binary product frames, refinement and coarsening, commonality and Möbius inversion, and [multivariate local elimination](network.md) | Relational tables and column names must be converted to variable-name tuples and set focal elements. Current elimination follows first-appearance order |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) and [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | [Full power-set ECM](learning.md) with given initial centers, outputting each sample's cluster-subset masses and objective value | RECM, constrained clustering, KEVCLUS, BPEC, clustering evaluation, model prediction, and other features must be checked separately for each version |

## Converting Bitmask Masses to Focal Elements

On `["雨", "晴"]`, bitmask 1 denotes rain, 2 denotes clear, and 3 denotes the full set consisting of both. Missing indices are filled with zero. Changing the atom order changes the meaning of each index.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## Different Conventions Behind the Same Name

| Case | How to align them |
| --- | --- |
| Conjunction | `conjunctive_rule` retains conflict. `ds_rule` normalizes nonempty terms by their actual total, matching the default behavior of `pyds.combine_conjunctive`. In case of complete conflict, `ds_rule` raises `ValueError` |
| Conflict | `conflict_mass` returns the empty-set mass K for two sources in the closed world. `pyds.conflict` returns the conflict weight `−ln(1−K)`, which is positive infinity for complete conflict |
| Discounting | `shafer_discounting(ev, 0.8)` retains 80% of the support and corresponds to `discount(0.2)` in `pybelief` |
| Commonality | The sparse query `q(∅)` excludes the empty-set mass. The fast superset sum includes the empty set, and its zeroth entry is the total mass. Use the latter for canonical decomposition |
| Combination rules | `florea_rule` uses symmetric weights and returns the disjunctive result in case of complete conflict. Rule 7 in `ibelief` uses logarithmic weights |
| Decisions | BetP rejects empty focal elements by default. `normalize_conflict=True` first removes conflict. `decide` retains all tied results, and `bel_reject` can return an empty set to indicate rejection |
| Information content | `pybelief.specificity()` corresponds to `nonspecificity`. Information content is measured in bits, while the EDL loss uses the natural logarithm |

Numerical comparisons, known differences, and paper sources for each version appear in [Algorithm Validation and Reproduction](../development/validation.md).
