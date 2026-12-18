# Request Reproduction of a Paper Algorithm

Open the [paper reproduction form](https://github.com/ztxtech/dstz/issues/new?template=paper.yml) and fill in a title and one DOI. The more specific the algorithm you want to reproduce, the easier it is to find the corresponding formula. For example, to compute uncertainty from a classifier's evidence vector, fill it in like this.

| Field | Example |
| --- | --- |
| Paper title | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| Target formula or algorithm | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

[Equation (1)](https://arxiv.org/pdf/1806.01768#page=3) of this paper divides the number of classes by the total strength. With input `[2, 0]`, the two class strengths are 3 and 1, and the uncertainty is `2 / 4 = 0.5`. With input `[0, 0]`, the uncertainty is 1. This example can be checked directly with the existing [EDL interface](../api/edl.md).

The target field can contain only a formula number and a method name. To check a particular boundary, it is best to state the parameters and return value clearly. The `list[float]` in the example above means the function takes an evidence vector with one component per class. When searching for formulas, example numbers inside square brackets are skipped.

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

Both examples are binary classification. Try again with the three-class `[1, 1, 1]`: the total strength is `2 + 2 + 2 = 6`, so `u = 3 / 6 = 0.5`. If the code hard-codes the number of classes as 2, it computes `2 / (3 + 2) = 0.4`.

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## Viewing the Results

1. After submitting, find the corresponding `Issue #<number>` in the [paper reproduction list in Actions](https://github.com/ztxtech/dstz/actions/workflows/paper.yml) and open the run summary.
2. After logging in to GitHub, download `paper-<number>-<run attempt>` under **Artifacts**. The archive is kept for 14 days. `report.json` records the DOI, source site, file digest, and progress. After successful generation, there are also `candidate.patch` and `pytest.txt`, containing the function and test patch and the measured output, respectively.
3. Check the formula, input order, and worked example against the paper. For example, in the example above, the numerator is the number of classes `K`. If both the generated function and its worked example omit `K`, both tests can still pass. Substituting zero evidence reveals the problem: for binary classification, `1 / S` gives only `0.5`, whereas the original formula `K / S` should give `1`. Maintainers check existing interfaces and applicability conditions before deciding whether to merge.

## When No Patch Is Produced

- **Full text missing**. The system looks up a public PDF by DOI. You can change the DOI to that of a public preprint. No need to upload the full text or provide an account; the workflow will not open any attachment or download link in the issue.
- **Formula not found**. Scans, image formulas, and two-column layouts may affect recognition. It is best to write the algorithm name and formula number from the original text; the target field reads at most 160 characters. Focus on one function at a time that can be verified with a scalar or one-dimensional numeric list.
- **Worked example fails**. Open `pytest.txt` to see the expected and actual values, and add the hand calculation to the issue. Maintainers can refer to the [review workflow](../development/paper.md) for troubleshooting.

An ordinary issue can also be triggered by a DOI or `doi.org` link appearing by itself in the title or body. Changing the DOI or the target in the form reruns it. Editing only other text or posting a comment does not rerun it.
