# Train classification and regression models

[`dstz.edl` API](../../api/edl.md)

## Distinguish classification probabilities from evidence that directly supports each class {#usage-dstz.edl.Opinion}

[`Opinion` · View principle and parameters](../../api/edl.md#dstz.edl.Opinion)

When reporting classification results, you can show the predicted
probabilities together with the mass not assigned to any specific class.
In the example, the first class directly receives mass 0.5, while another
0.5 remains with the full set. After the two classes evenly share that
mass, the predicted probability of the first class becomes 0.75.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## Compute the predictive standard deviation for a single observation {#usage-dstz.edl.Prediction}

[`Prediction` · View principle and parameters](../../api/edl.md#dstz.edl.Prediction)

To report the fluctuation range of the next observation, add the two
variances and then take the square root. In the example, the predictive
mean is 5, the noise variance is 2, and the posterior variance of the mean
is 1, so the predictive standard deviation is about 1.732. If you only care
about the standard deviation of the mean itself, take the square root of
the second term alone.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## Convert evidence from a classification head into predicted probabilities {#usage-dstz.edl.dirichlet}

[`dirichlet` · View principle and parameters](../../api/edl.md#dstz.edl.dirichlet)

Place the non-negative evidence in the class order used during training and
preserve its magnitude; do not scale the total to 1 first. In the example,
only the first class receives 2 units of evidence, yet the second class
still has a predicted probability of 0.25 because both classes share the
uniform prior. To choose one class, take the column with the highest
probability and look up the label in the same order.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## Pass a weather classification result to an evidence combination rule {#usage-dstz.edl.to_evidence}

[`to_evidence` · View principle and parameters](../../api/edl.md#dstz.edl.to_evidence)

Take one prediction from a batch and fill the rain and dry labels in output
column order. In the example, the queried 0.5 belongs to the full set made
of both labels, meaning half the mass still cannot distinguish the two
weather states. Before combining with the result from another weather
station, confirm that both sides use the same set of labels.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## Merge evidence for the same sample across views {#usage-dstz.edl.fuse_views}

[`fuse_views` · View principle and parameters](../../api/edl.md#dstz.edl.fuse_views)

Arrange the views of the same sample as rows and make sure that the same
column always corresponds to the same class. Both views give the first class
2 units of evidence, which fuses to 6, while the other class supported by
only the second view gets 1. These numbers can exceed 1; to report
probabilities, pass the fused result to `dirichlet`.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## Check the classification loss with a zero-evidence sample {#usage-dstz.edl.classification_loss}

[`classification_loss` · View principle and parameters](../../api/edl.md#dstz.edl.classification_loss)

When debugging binary classification training, start with zero evidence and
a one-hot label for the first class, keeping the regularization weight at
zero. The default squared error includes the variance of the probability
and gives 0.6667. With the log loss, the target-class probability is one
half, giving 0.6931. Fix the loss variant when comparing different
training epochs. To try `kind="digamma"` or a non-zero `kl_weight` with
NumPy, first install SciPy by running `python -m pip install -e '.[edl]'`
from the repository root.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## Verify the total loss across terms in multi-view training {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · View principle and parameters](../../api/edl.md#dstz.edl.multiview_loss)

The example computes the digamma function with NumPy; first install SciPy
by running `python -m pip install -e '.[edl]'` from the repository root.
All views of the same sample share one one-hot label, so the label needs no
extra view dimension. In the example, both views have zero evidence and
each produces a loss of 1, while the fused result contributes another 1, for
a total of 3. If training requires a batch average, average the returned
result over samples.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## Turn the raw scores of a regression head into valid parameters {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · View principle and parameters](../../api/edl.md#dstz.edl.nig_parameters)

The last network layer outputs four real numbers per target; pass the four
columns together to this conversion. The example keeps the mean 2 from the
first column. The last three columns all receive zero, so after conversion
the shape parameter is about 1.6931 and the precision weight and scale are
about 0.6931. Share this set of parameters when computing predictive
variance and training loss to avoid converting twice.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## Inspect observation noise and mean uncertainty separately {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · View principle and parameters](../../api/edl.md#dstz.edl.regression_prediction)

When comparing two regression models, use targets in the same units and the
same converted four-column parameters, and inspect the two variances
separately. In the example, 1.0 describes only the posterior variance of the
mean, while data noise contributes another 2.0. To evaluate the prediction
error range of a single observation, use the predictive variance with a
total of 3.0.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## Check the regression loss when the prediction hits the target {#usage-dstz.edl.regression_loss}

[`regression_loss` · View principle and parameters](../../api/edl.md#dstz.edl.regression_loss)

The example computes the log gamma function with NumPy; first install SciPy
by running `python -m pip install -e '.[edl]'` from the repository root.
Prepare one target value for each set of parameters and make the target
exactly equal to the predictive mean. In the example the residual is zero,
so the evidence penalty vanishes; the predictive distribution still has
width, and the negative log-likelihood is 0.9808. To observe the effect of
the regularization coefficient, change the target to 1 and compare the
results with the coefficient set to zero and at its default value.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Diagnose column order and value errors in regression parameters {#usage-dstz.edl._nig_components}

[`_nig_components` · View principle and parameters](../../api/edl.md#dstz.edl._nig_components)

When integrating an external model, first take one row of converted
parameters and check whether the third column holds the shape parameter. In
the example, the third split component is 2, satisfying the requirement to
be greater than 1 when computing variance. If that column is still the raw
network score, convert the whole row with nig_parameters first.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
