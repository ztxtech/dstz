# 用证据聚类

[`dstz.clustering` 的 API](../../api/clustering.md)

## 找出落在两个簇中心正中间的样本 {#usage-dstz.clustering.ECMResult}

[`ECMResult` · 查看原理和参数](../../api/clustering.md#dstz.clustering.ECMResult)

先确认聚类已经收敛，再按簇子集查看每行质量。
下例的中间样本正好落在两个中心的平均位置，最后一列为 1，表示全部质量都给了这两个簇组成的集合。
需要保留这种模糊归属时，应同时保存组合列，别只取前两个单簇的最大值。

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## 用两个已知中心检查聚类的分配结果 {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · 查看原理和参数](../../api/clustering.md#dstz.clustering.evidential_cmeans)

先把样本和初始中心整理成每行一个点、每列一个特征的矩阵，按特征尺度选择离群距离。
示例中的两个样本各自与一个中心重合，所以每行只有对应单簇的质量为 1。
第一次更新就没有位移，目标值为零，收敛标记为真。实际数据若有较大的空集质量，可检查离群距离是否设得过小。

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
