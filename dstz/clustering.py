"""全幂集证据 C 均值聚类。

依据 Masson 与 Denœux (2008), ECM: An evidential version of the fuzzy
c-means algorithm, https://doi.org/10.1016/j.patcog.2007.08.014 。
对照 CRAN evclust 2.0.3 的 R/ecm.R 独立实现。这里由调用者初始化，
以中心最大坐标变化停止，零距离平分质量，奇异系统用伪逆求最小位移。
"""

import math
from numbers import Real
from typing import Any, NamedTuple

from dstz.math.backend import array_namespace, as_array


class ECMResult(NamedTuple):
    """最终中心、质量、目标值、中心更新次数及是否达到容差。"""

    centers: Any
    masses: Any
    objective: float
    iterations: int
    converged: bool


def evidential_cmeans(data: Any, initial_centers: Any, *, alpha: float = 1.0,
                      beta: float = 2.0, delta: float = 10.0,
                      max_iter: int = 100, tol: float = 1e-6) -> ECMResult:
    """交替优化质量和欧氏空间中的簇中心，返回同一轮的结果。

    每个非空子集的代价为基数的 alpha 次方乘样本到子集均心的距离平方，
    空集代价为 delta 的平方。目标是各代价乘相应质量的 beta 次方之和。
    多个零代价子集均分质量。伪逆在数值零空间保留上一轮中心分量。
    每轮时间为 `O(2**c * (n*d + c*d + c*c) + c**3)`，
    工作空间为 `O(2**c * (n*d + c))`，只适合少量簇。仅支持即时执行。

    Args:
        data: 有限实数样本矩阵，形状 `(n, d)`，各维非空。
        initial_centers: 有限实数初始中心，形状 `(c, d)`，至少一个簇。
        alpha: 非负基数惩罚指数，默认 1。
        beta: 大于 1 的模糊指数，默认 2。
        delta: 正的离群距离，与特征同单位，默认 10。
        max_iter: 正整数更新上限，默认 100。
        tol: 最大坐标位移的非负绝对容差，默认 1e-6。

    Returns:
        ECMResult: 中心 `(c, d)` 和质量 `(n, 2**c)` 为当前后端数组。
            第 0 列为空集，簇下标对应从低到高的二进制位，可直接调用
            `from_mass_vector(result.masses[0], range(c))`。另含目标值、
            更新次数和收敛标记。达到上限仍未满足容差时标记为 False。

    Raises:
        ValueError: 参数、矩阵形状或元素无效。
        FloatingPointError: 代价或迭代结果超出双精度表示范围。

    Examples:
        >>> result = evidential_cmeans([[0], [2]], [[0], [2]])
        >>> result.masses.tolist()
        [[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
    """
    if any(isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value)
           for value in (alpha, beta, delta, tol)):
        raise ValueError("参数必须为有限实数")
    if alpha < 0 or beta <= 1 or delta <= 0 or tol < 0:
        raise ValueError("要求 alpha >= 0、beta > 1、delta > 0、tol >= 0")
    if isinstance(max_iter, bool) or not isinstance(max_iter, int) or max_iter < 1:
        raise ValueError("max_iter 必须为正整数")
    with array_namespace() as arrays:
        samples = as_array(data)
        centers = as_array(initial_centers, like=samples)
        if (samples.ndim != 2 or centers.ndim != 2 or not all(samples.shape)
                or not all(centers.shape) or samples.shape[1] != centers.shape[1]):
            raise ValueError("需要特征维相同的非空二维矩阵")
        if not arrays.isfinite(samples).all() or not arrays.isfinite(centers).all():
            raise ValueError("数据和中心必须有限")
        count = centers.shape[0]
        membership = as_array([[mask >> index & 1 for index in range(count)]
                               for mask in range(1, 1 << count)], like=samples)
        sizes = membership.sum(axis=1)
        averaging = membership / sizes[:, None]
        penalties = sizes ** alpha
        empty = arrays.ones_like(samples[:, :1]) * (delta * delta)
        if not (empty[0, 0] > 0 and arrays.isfinite(empty[0, 0])):
            raise FloatingPointError("空集代价超出双精度范围")

        converged = False
        for iteration in range(max_iter + 1):
            offsets = samples[:, None, :] - averaging @ centers
            distances = (offsets ** 2).sum(axis=2)
            costs = arrays.concatenate((empty, distances * penalties), axis=1)
            if not arrays.isfinite(costs).all():
                raise FloatingPointError("非有限代价，请调整数据尺度或参数")
            # 按行缩放后再取幂，避免直接计算极小距离的倒数。
            minimum = arrays.amin(costs, axis=1, keepdims=True)
            safe = arrays.where(costs == 0, arrays.ones_like(costs), costs)
            ratios = arrays.where(costs == 0, arrays.ones_like(costs), minimum / safe)
            scores = ratios ** (1 / (beta - 1))
            masses = scores / scores.sum(axis=1, keepdims=True)
            powered = masses ** beta
            if converged or iteration == max_iter:
                break
            weights = powered[:, 1:] * penalties
            system = averaging.T @ (weights.sum(axis=0)[:, None] * averaging)
            target = averaging.T @ (weights.T @ samples)
            if not arrays.isfinite(system).all() or not arrays.isfinite(target).all():
                raise FloatingPointError("中心更新超出双精度范围")
            shift = arrays.linalg.pinv(system, rcond=1e-15) @ (target - system @ centers)
            centers = centers + shift
            converged = bool(arrays.amax(arrays.abs(shift)) <= tol)
        objective = float((costs * powered).sum())
        if not math.isfinite(objective):
            raise FloatingPointError("目标值超出双精度范围")
        return ECMResult(centers, masses, objective, iteration, converged)
