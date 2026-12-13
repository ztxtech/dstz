"""根据样本到各个原型的距离计算支持度，融合成一份质量分配。

原型证据层依据 Denœux (2000, DOI 10.1109/3468.833094) 与 Tong 等 (arXiv:2103.13549)。
参考 https://github.com/tongzheng1992/E-CNN-classifier 的 libs 树 fe324eb3a873。
本实现直接接收约束后的参数，逐个原型归一化，不包含训练和决策层。
与作者代码 DS3_Dempster 的整向量三项相加不同，全集交全集只计一次。
"""

from typing import Any

from dstz.math.backend import array_namespace, as_array, checked


def prototype_masses(features: Any, prototypes: Any, memberships: Any,
                     reliability: Any, precision: Any) -> Any:
    r"""按平方欧氏距离计算原型支持度，再用 Dempster 规则组合。

    对样本 $x$ 和第 $i$ 个原型 $p_i$，用可靠度 $\alpha_i$、
    精度 $\gamma_i$ 和归一化隶属度 $u_{ik}$ 计算类别 $k$ 与全集 $\Theta$ 的质量。

    $$
    s_i=\alpha_i\exp(-\gamma_i\lVert x-p_i\rVert^2),\qquad
    m_i(\{k\})=s_i u_{ik},\qquad m_i(\Theta)=1-s_i.
    $$

    从第一条质量分配开始，设当前单类质量和全集质量分别为 $b_k,w$，
    新原型对应的质量为 $b'_k,w'$。先计算非空交集的质量。

    $$
    t_k=b_k(b'_k+w')+wb'_k,\qquad t_\Theta=ww'.
    $$

    再把各项除以 $t_\Theta+\sum_k t_k$。本包每轮只计一次全集与全集的交集。

    Usage:
        查看原型意见相反时的全集质量

        先对齐样本与原型的特征尺度，再按原型的行顺序填写隶属度、可靠度和精度。
        例中样本与第一个原型重合，可靠度只有 0.5，因此还有一半质量留给全集。
        加入一个同样可靠但支持另一类的原型后，两类和全集各占约三分之一，最后一项表示仍无法区分两类的质量。

    Args:
        features (Any): 形状为 `(..., D)` 的有限实数特征数组。
        prototypes (Any): 形状为 `(P, D)` 的有限实数原型数组，$P,D\ge1$。
        memberships (Any): `(P, K)` 隶属度数组，$K\ge2$，每项在 `[0, 1]` 内。
            每行之和与 1 的差不超过 `1e-7`，计算前按行归一化。
        reliability (Any): `(P,)` 可靠度数组，取值在闭区间 `[0, 1]`。
        precision (Any): `(P,)` 非负有限精度数组，单位为特征单位的负二次方。

    Returns:
        Any: 当前后端的 `(..., K+1)` 双精度质量数组，前 $K$ 项顺序与隶属度列一致，
            最后一项为全集质量，每个样本的质量和为 1。

    Raises:
        ValueError: 形状不匹配，或即时执行时参数非法、非空交集的总质量为零。

    References:
        Denœux（2000），DOI 10.1109/3468.833094。
        Tong、Xu 与 Denœux（2021），DOI 10.1016/j.neucom.2021.03.066，第 II-B 节。
        本包接收约束后的参数，省略网络训练和决策层。

    Examples:
        >>> from dstz.enn import prototype_masses
        >>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
        [0.5, 0.0, 0.5]
        >>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
        >>> [round(float(value), 4) for value in masses]
        [0.3333, 0.3333, 0.3333]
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
