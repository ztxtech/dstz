---
title: Train evidential classification and regression models with PyTorch
description: Use DSTZ and PyTorch to predict rain and rainfall, train an evidential classification head, fuse two views, and estimate predictive uncertainty from regression model outputs.
image: assets/forecast-density.png
---

# Training evidential classification and regression models

Continuing the [weather forecast](evidence.md) example. The weather station now provides a set of sensor readings, and we train a network to predict whether it will rain. The model must report support for each class and also leave room for what it cannot distinguish.

Run `python -m pip install -e '.[edl,torch,jax]'` from the repository root to run every example on this page; Python 3.12 is recommended. PyTorch tensor computations need only `.[torch]`. The special functions in the NumPy examples and reading MAT data both require SciPy; to reproduce the six-view experiment alone, install `.[edl,torch]`.

## The same predicted probability can correspond to different evidence

The network outputs a non-negative number `e` for each class. Under a uniform base rate, adding a unit prior to each of the K classes gives the concentration `α = e + 1`. The total strength `S = sum(α)` determines how much mass is still left to the full set.

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

Both predictions give a 75% probability of rain. The first piece of evidence leaves half its mass to the full set, while the second leaves only one sixth. Storing only the probability loses this distinction.

[![Beta(3, 1) and Beta(9, 3) have the same mean of 0.75. The second distribution is more concentrated.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

In the binary case, taking the single rain-probability component lets you draw its density with a Beta distribution. The dashed line marks the mean shared by both predictions.

| Quantity | Formula | Where it is used |
| --- | --- | --- |
| Mass on a single class `belief` | `e / S` | The part that supports one class |
| Mass on the full set `uncertainty` | `K / S` | The part not yet assigned to any class |
| Predicted probability `probability` | `α / S` | The decision after spreading the full-set mass uniformly |

## Connecting to classical DST

An independent second device outputs `[0, 2]`, leaning toward no rain. Convert the evidence from both devices into mass assignments, then apply Dempster's combination.

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

The two opinions oppose each other, and the conflict mass is `0.5 × 0.5 = 0.25`. The other three focal elements each receive one third. You can view the intervals with `plot_evidence(result)`. If you want graph focal elements to express causal edges or paths, you must supply edges and graph operations separately; classification scores alone do not carry this information.

## Training a classification head with PyTorch

`classification_loss` requires **non-negative evidence** and one-hot labels of the same shape. Apply Softplus to the raw network output. The return value keeps the batch dimension; the caller decides how to aggregate it.

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` is the expected squared error including predictive variance, `"log"` is the negative log marginal likelihood, and `"digamma"` is the expected cross-entropy. Pick any one of the three. `kl_weight` defaults to 0. Passing `min(1.0, epoch / 10)` gradually increases the penalty on evidence for the wrong class over the first ten epochs. Checking that the loss decreases for one step verifies the gradient connection; generalization performance needs separate held-out data to measure.

## Training two views together

Stack the evidence from different sensors as `(..., views, classes)`, with the same class order in every view. `fuse_views` uses only singletons and the full set, skipping the power-set enumeration. With two views, it computes `e₁ + e₂ + e₁ e₂ / K` for each class, which follows from the ratio of the singleton mass to the full-set mass after Dempster's combination.

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` adds the `digamma` risk of each view and of the fused result together with a KL regularization term. The input should be different measurements of the same samples. If you duplicate the output of one device twice, Dempster's combination counts the support twice. For sources that may overlap, compare [cautious conjunction](evidence.md) at inference time.

### Training once on six-view handwritten digits

Download the [original MAT file from the TMC authors' repository](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat), then run the command below from the repository root, replacing the last argument with the file path. The script verifies the data digest; the data is not distributed with the package.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

The six groups of features come from the same digit. Each group uses one linear layer and Softplus to produce evidence for ten classes. When the run ends, `accuracy` is the fraction of correct predictions, `uncertainty` is the average full-set mass, and `brier` measures the squared error between predicted probabilities and true labels. For the data split, preprocessing, and a set of reference results, see [Algorithm validation and reproduction](../development/validation.md).

## A regression head predicts rainfall

Replace the classification head with four outputs and pass them through `nig_parameters` to obtain the normal-inverse-gamma parameters `(γ, ν, α, β)`. `γ` is the predicted mean, `ν` is the precision weight of that mean, and `α` and `β` are the shape and scale of the inverse gamma, respectively. The requirements are `ν > 0`, `α > 1`, and `β > 0`.

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

In the first example the target equals the mean exactly, the error regularization is zero, and the Student t negative log-likelihood is `ln(8/3)`. If the unit is millimeters, the data noise variance `β / (α − 1)` and the posterior variance of the mean `β / (ν (α − 1))` are both 1 square millimeter, and the predictive variance is 2 square millimeters. The same predictive density can arise from different parameter combinations. A real application should also check the coverage of predictive intervals; these two values alone do not show that the model is calibrated.

## Switching to JAX, or replacing the classification head with prototypes

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` decays support according to the distance between each sample and each prototype, then fuses the results with Dempster's rule. The output above is already a mass function: the first two entries go to the two classes and the last entry goes to the full set. The last axis of the array has length `K + 1`, which has a different meaning from the `K` evidence values of the classification head and the `2**K` components of the full power set.

Keep tensors during training. `to_evidence` converts a single sample into Python floats, which suits interpretation and decision-making after training. Under JAX compilation, invalid values propagate as `NaN`, so check inputs at the data entry point first. See [Algorithms and sources](../development/validation.md) for the papers, authors' code, and the scope of this package's implementation.

## When there are no class labels

Evidential C-means clustering (ECM) allows a sample to be assigned to a set of several clusters. Place the two initial centers at 0 and 2; the middle sample 1 lies exactly at the mean of the two centers.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

All the mass of this sample lies on the composite focal element. The first column is the empty set, which represents the outlier part. The larger `delta` is, the higher the cost of assigning mass to the empty set. Full power-set ECM stores `2**number of clusters` values per sample and suits a small number of clusters. On real data, compare several initial centers and judge the result together with `objective` and `converged`.
