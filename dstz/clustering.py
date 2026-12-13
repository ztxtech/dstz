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
    """最终中心、质量、目标值、中心更新次数及是否达到容差。

    Usage:
        找出落在两个簇中心正中间的样本

        先确认聚类已经收敛，再按簇子集查看每行质量。
        下例的中间样本正好落在两个中心的平均位置，最后一列为 1，表示全部质量都给了这两个簇组成的集合。
        需要保留这种模糊归属时，应同时保存组合列，别只取前两个单簇的最大值。

    Attributes:
        centers (Any): 形状 `(c, d)` 的最终簇中心数组。
        masses (Any): 形状 `(n, 2**c)` 的样本质量数组，第零列对应空集。
        objective (float): 最终中心与质量对应的目标函数值。
        iterations (int): 已执行的中心更新次数。
        converged (bool): 最后一次更新的最大坐标位移是否达到容差要求。

    References:
        Masson 与 Denœux（2008），[ECM](https://doi.org/10.1016/j.patcog.2007.08.014)。
        `dstz/clustering.py @ v0.0.8` 的 `evidential_cmeans` 定义列顺序和停止条件。

    Examples:
        >>> from dstz.clustering import ECMResult, evidential_cmeans
        >>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
        >>> result.converged, result.centers.tolist()
        (True, [[0.0], [2.0]])
        >>> result.masses[1].tolist()
        [0.0, 0.0, 0.0, 1.0]
    """

    centers: Any
    masses: Any
    objective: float
    iterations: int
    converged: bool


def evidential_cmeans(data: Any, initial_centers: Any, *, alpha: float = 1.0,
                      beta: float = 2.0, delta: float = 10.0,
                      max_iter: int = 100, tol: float = 1e-6) -> ECMResult:
    r"""交替优化质量和欧氏空间中的簇中心，返回同一轮的结果。

    设 $\Theta$ 为 $c$ 个簇的集合，$x_i$ 为样本，$v_j$ 为簇中心。
    非空子集 $A$ 的中心是其成员中心的平均值。样本对各子集的代价为

    $$
    C_{iA}=|A|^\alpha\left\|x_i-\frac{1}{|A|}\sum_{j\in A}v_j\right\|^2
    \quad(A\ne\varnothing),\qquad C_{i\varnothing}=\delta^2.
    $$

    对每个样本分配总和为 1 的非负质量 $m_i(A)$，最小化以下目标。

    $$
    J=\sum_{i=1}^n\sum_{A\subseteq\Theta} C_{iA}\,m_i(A)^\beta.
    $$

    固定中心时，若该样本的所有代价均为正，质量按下式更新。

    $$
    m_i(A)=\frac{C_{iA}^{-1/(\beta-1)}}{\sum_{B\subseteq\Theta}C_{iB}^{-1/(\beta-1)}}.
    $$

    若有零代价子集，仅由这些子集均分质量。固定质量时用伪逆求中心的
    最小位移，在数值零空间保留上一轮中心分量。停止后按最终中心重算质量和目标。
    每轮时间为 `O(2**c * (n*d + c*d + c*c) + c**3)`，
    工作空间为 `O(2**c * (n*d + c))`，只适合少量簇。仅支持即时执行。

    Usage:
        用两个已知中心检查聚类的分配结果

        先把样本和初始中心整理成每行一个点、每列一个特征的矩阵，按特征尺度选择离群距离。
        示例中的两个样本各自与一个中心重合，所以每行只有对应单簇的质量为 1。
        第一次更新就没有位移，目标值为零，收敛标记为真。实际数据若有较大的空集质量，可检查离群距离是否设得过小。

    Args:
        data (Any): 有限实数样本矩阵，形状 `(n, d)`，各维非空。
        initial_centers (Any): 有限实数初始中心矩阵，形状 `(c, d)`，至少一个簇。
        alpha (float): 有限非负基数惩罚指数，默认 `1.0`。
        beta (float): 大于 1 的有限模糊指数，默认 `2.0`。
        delta (float): 有限正离群距离，与特征同单位，默认 `10.0`。
        max_iter (int): 正整数中心更新上限，默认 `100`。
        tol (float): 最大坐标位移的有限非负绝对容差，与特征同单位，默认 `1e-6`。

    Returns:
        ECMResult: 中心 `centers` 形状 `(c, d)`，质量 `masses` 形状 `(n, 2**c)`，
            均为当前后端的双精度数组。每行质量和为 1。
            第 0 列为空集，簇下标对应从低到高的二进制位，可直接调用
            `from_mass_vector(result.masses[0], range(c))`。另含目标值 `objective`
            (`float`)、更新次数 `iterations` (`int`) 和收敛标记 `converged` (`bool`)。
            达到上限仍未满足容差时标记为 `False`。

    Raises:
        ValueError: 参数、矩阵形状或元素无效。
        FloatingPointError: 代价或迭代结果超出双精度表示范围。

    References:
        Masson 与 Denœux（2008），DOI 10.1016/j.patcog.2007.08.014。
        对照 R `evclust` 2.0.3 的 `R/ecm.R`。本包由调用方初始化，
        对零代价平分质量，以伪逆求最小位移，按最大坐标位移判定收敛。

    Examples:
        >>> from dstz.clustering import evidential_cmeans
        >>> result = evidential_cmeans([[0], [2]], [[0], [2]])
        >>> result.masses.tolist()
        [[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
        >>> result.objective, result.iterations, result.converged
        (0.0, 1, True)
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
