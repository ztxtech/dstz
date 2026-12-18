# Evidential clustering

[`dstz.clustering` API](../../api/clustering.md)

## Find samples that fall exactly between two cluster centers {#usage-dstz.clustering.ECMResult}

[`ECMResult` · View principle and parameters](../../api/clustering.md#dstz.clustering.ECMResult)

First confirm that clustering has converged, then inspect each row's mass by cluster subset.
In the example below, the middle sample falls exactly at the average position of the two centers, and the last column is 1, meaning all mass goes to the set formed by these two clusters.
When you need to retain this kind of ambiguous membership, save the combined column as well; do not just take the maximum of the first two single-cluster columns.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## Check clustering assignments with two known centers {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · View principle and parameters](../../api/clustering.md#dstz.clustering.evidential_cmeans)

First organize samples and initial centers into matrices with one point per row and one feature per column, and choose the outlier distance according to the feature scale.
In the example, the two samples each coincide with one center, so each row has mass 1 only on the corresponding single cluster.
The first update has no displacement, the objective is zero, and the convergence flag is true. If real data carries a large empty-set mass, check whether the outlier distance was set too small.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
