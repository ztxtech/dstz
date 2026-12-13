"""Denœux (2000, DOI 10.1109/3468.833094) 与 Tong 等 (arXiv:2103.13549) 的原型证据层。

参考 https://github.com/tongzheng1992/E-CNN-classifier 的 libs 树 fe324eb3a873。
本实现直接接收约束后的参数，逐个原型归一化，不包含训练和决策层。
与作者代码 DS3_Dempster 的整向量三项相加不同，全集交全集只计一次。
"""

from typing import Any

from dstz.math.backend import array_namespace, as_array, checked


def prototype_masses(features: Any, prototypes: Any, memberships: Any,
                     reliability: Any, precision: Any) -> Any:
    """按平方欧氏距离计算原型支持度，再用 Dempster 规则组合。

    Args:
        features: 形状为 `(..., D)` 的有限实数特征数组。
        prototypes: 形状为 `(P, D)` 的有限实数原型数组，P 和 D 为正。
        memberships: `(P, K)` 隶属度数组，每行非负且和为一，K 至少为二。
        reliability: `(P,)` 可靠度数组，取值在闭区间 [0, 1]。
        precision: `(P,)` 非负有限精度数组，单位为特征单位的负二次方。

    Returns:
        Any: 当前后端的 `(..., K+1)` 双精度质量数组，最后一项为全集。

    Raises:
        ValueError: 形状不匹配、即时执行时参数非法或证据完全冲突。

    Examples:
        >>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1])
        array([0.5, 0. , 0.5])
    """
    samples = as_array(features)
    centers = as_array(prototypes, like=samples)
    degrees = as_array(memberships, like=samples)
    alpha = as_array(reliability, like=samples)
    gamma = as_array(precision, like=samples)
    if (samples.ndim < 1 or centers.ndim != 2 or not all(centers.shape)
            or samples.shape[-1] != centers.shape[1]):
        raise ValueError("特征与原型须具有相同的非空特征维度，且至少有一个原型")
    count = centers.shape[0]
    if degrees.ndim != 2 or degrees.shape[0] != count or degrees.shape[1] < 2:
        raise ValueError("每个原型需要一行隶属度，且至少有两个类别")
    if alpha.shape != (count,) or gamma.shape != (count,):
        raise ValueError("可靠度和精度必须为长度等于原型数的一维数组")

    with array_namespace() as xp:
        samples = checked(samples, xp.isfinite(samples), "特征必须有限")
        centers = checked(centers, xp.isfinite(centers), "原型必须有限")
        degrees = checked(degrees, (degrees >= 0) & (degrees <= 1), "隶属度必须在 [0, 1] 内")
        totals = xp.sum(degrees, axis=-1)[..., None]
        degrees = checked(degrees, xp.abs(totals - 1) <= 1e-7, "隶属度每行之和必须为一") / totals
        alpha = checked(alpha, (alpha >= 0) & (alpha <= 1), "可靠度必须在 [0, 1] 内")
        gamma = checked(gamma, xp.isfinite(gamma) & (gamma >= 0), "精度必须非负有限")
        exponent = -gamma * xp.sum((samples[..., None, :] - centers) ** 2, axis=-1)
        support = alpha * xp.exp(exponent)
        ignorance = (1 - alpha) - alpha * xp.expm1(exponent)
        single = support[..., :1] * degrees[0]
        whole = ignorance[..., :1]
        for index in range(1, count):
            other = support[..., index:index + 1] * degrees[index]
            unknown = ignorance[..., index:index + 1]
            single = single * (other + unknown) + whole * other
            whole = whole * unknown
            total = xp.sum(single, axis=-1)[..., None] + whole
            total = checked(total, total > 0, "原型证据完全冲突")
            single, whole = single / total, whole / total
        return xp.concatenate((single, whole), axis=-1)
