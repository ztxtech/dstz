"""证据深度学习的分类和回归输出、逐样本损失及 DST 转换。

分类依据 Sensoy 等（2018），https://arxiv.org/abs/1806.01768 。
多视图融合依据 Han 等（2021），https://arxiv.org/abs/2102.02051 。
对照 hanmenghan/TMC@a3272b874686 的 `TMC ICLR/model.py`，用等价的逐类递推
替代冲突矩阵，将模型结构、批次平均和退火进度留给调用方。
回归依据 Amini 等（2020），https://arxiv.org/abs/1910.02600 。
NumPy 可用于对照计算，Torch 与 JAX 的数组路径支持求导。
JAX 跟踪中无法即时抛出取值异常，无效样本会产生 NaN。
"""

import math
from typing import Any, NamedTuple, Sequence

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.math.backend import array_namespace, as_array, checked, special_functions


class Opinion(NamedTuple):
    """均匀基率的 Dirichlet 意见，最后一维是类别轴。"""

    alpha: Any
    belief: Any
    uncertainty: Any
    probability: Any


class Prediction(NamedTuple):
    """单目标预测均值、噪声方差和均值的不确定性方差。"""

    mean: Any
    aleatoric: Any
    epistemic: Any


def dirichlet(evidence: Any) -> Opinion:
    """从非负证据得到单类质量、全集质量和期望概率。

    对 K 个类别取 `α = evidence + 1` 和 `S = sum(α)`。
    单类质量 `b = evidence / S`，全集质量 `u = K / S`，概率 `p = b + u / K`。

    Args:
        evidence: 形状 `(..., K)` 的非负有限数组，K 至少为 2。网络的原始分数
            需要先经过 Softplus 或 ReLU 等非负映射。

    Returns:
        Opinion: `alpha`、`belief` 和 `probability` 与输入同形，`uncertainty`
        形状为 `(..., 1)`，每个样本的单类质量之和加全集质量为 1。

    Raises:
        ValueError: 类别数、证据或总强度无效。

    Examples:
        >>> dirichlet([2, 0]).probability.tolist()
        [0.75, 0.25]
    """
    with array_namespace() as arrays:
        values = as_array(evidence)
        if not values.ndim or values.shape[-1] < 2:
            raise ValueError("末轴至少要有两个类别")
        values = checked(values, (values >= 0) & arrays.isfinite(values), "证据必须非负且有限")
        alpha = values + 1
        strength = alpha.sum(-1)[..., None]
        strength = checked(strength, arrays.isfinite(strength), "证据总强度溢出")
        return Opinion(alpha, values / strength, values.shape[-1] / strength, alpha / strength)


def to_evidence(evidence: Any, classes: Sequence) -> Evidence:
    """将一个分类样本转换成可交给经典规则处理的质量分配。

    Args:
        evidence: 一维非负证据向量，长度 K。
        classes: 按网络输出顺序给出的 K 个不同且可哈希的类别标签。

    Returns:
        Evidence: 单类与全集的质量分配，跳过零质量。转换到 Python 时结束求导。

    Raises:
        ValueError: 有批次维、标签无序或重复、标签数与输出不符。

    Examples:
        >>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
        0.5
    """
    opinion = dirichlet(evidence)
    if (isinstance(classes, (set, frozenset)) or opinion.belief.shape != (len(classes),)
            or len(set(classes)) != len(classes)):
        raise ValueError("请为单个样本按顺序提供互异类别")
    result = Evidence({Element({classes[index]}): weight
                       for index, weight in enumerate(opinion.belief.tolist()) if weight})
    result[Element(set(classes))] = opinion.uncertainty.item()
    return result


def fuse_views(evidence: Any) -> Any:
    """按 TMC 的 Dempster 规则融合多个分类视图，返回可继续求导的证据。

    各视图共享 K 个类别及均匀基率，只有单类和全集有质量。将融合后的
    单类质量除以全集质量并乘 K，归一化分母消去，得到逐类递推
    `e = e1 + e2 + e1 * e2 / K`。每条样本只需 `O(V * K)` 次运算。

    Args:
        evidence: 形状 `(..., V, K)` 的有限非负证据，至少一个视图、两个类别。
            视图的类别顺序须相同。单个视图原样保留，零证据视图不影响结果。

    Returns:
        Any: 形状 `(..., K)` 的融合证据，可传入 `dirichlet` 或 `classification_loss`。

    Raises:
        ValueError: 缺少视图或类别、证据无效或融合结果溢出。

    Examples:
        >>> fuse_views([[2, 0], [2, 1]]).tolist()
        [6.0, 1.0]
    """
    with array_namespace() as arrays:
        views = as_array(evidence)
        if views.ndim < 2 or views.shape[-2] < 1 or views.shape[-1] < 2:
            raise ValueError("多视图证据的末两维须至少有一个视图、两个类别")
        views = checked(views, (views >= 0) & arrays.isfinite(views), "证据必须非负且有限")
        combined = views[..., 0, :]
        for index in range(1, views.shape[-2]):
            other = views[..., index, :]
            combined = combined + other + combined * (other / views.shape[-1])
        return checked(combined, arrays.isfinite(combined), "融合证据溢出")


def classification_loss(evidence: Any, target: Any, *, kind: str = "mse",
                        kl_weight: float = 0.0) -> Any:
    """计算分类风险及非真类证据相对均匀先验的 KL 散度。

    参见 Sensoy 等的式 (3) 至 (5)。`mse` 含 Dirichlet 方差项。
    KL 项将真实类别的浓度替换为 1，退火系数由调用者按训练进度传入。

    Args:
        evidence: 非负有限数组，形状 `(..., K)`，K 至少为 2。
        target: 同形的独热标签，每个样本恰有一项为 1，其余为 0。
        kind: `mse`（默认）为期望平方误差，`log` 为负对数边际似然，
            `digamma` 为交叉熵的期望。
        kl_weight: 位于 `[0, 1]` 的系数，默认 0 不加 KL 项。

    Returns:
        Any: 形状为 `(...)` 的逐样本损失，使用自然对数，不对批次取平均。

    Raises:
        ValueError: 模式、系数、证据或标签不合法。
        ImportError: NumPy 下使用 digamma 或 KL 时缺少 `dstz[edl]`。

    Examples:
        >>> round(float(classification_loss([0, 0], [1, 0])), 4)
        0.6667
    """
    if not 0 <= kl_weight <= 1:
        raise ValueError("kl_weight 必须在 [0, 1] 内")
    with array_namespace() as arrays:
        opinion = dirichlet(evidence)
        alpha, probability = opinion.alpha, opinion.probability
        labels = as_array(target, like=alpha)
        if labels.shape != alpha.shape:
            raise ValueError("独热标签与分类证据必须同形")
        valid = ((labels == 0) | (labels == 1)) & (labels.sum(-1)[..., None] == 1)
        labels = checked(labels, valid, "每条标签必须恰有一个 1，其余为 0")
        strength = alpha.sum(-1)[..., None]
        if kind == "mse":
            variance = probability * (1 - probability) / (strength + 1)
            loss = ((labels - probability) ** 2 + variance).sum(-1)
        elif kind == "log":
            loss = (labels * (arrays.log(strength) - arrays.log(alpha))).sum(-1)
        elif kind == "digamma":
            digamma = special_functions().digamma
            loss = (labels * (digamma(strength) - digamma(alpha))).sum(-1)
        else:
            raise ValueError("kind 必须是 mse、log 或 digamma")
        if not kl_weight:
            return loss
        special = special_functions()
        adjusted = labels + (1 - labels) * alpha
        total = adjusted.sum(-1)
        normalizer = (special.gammaln(total) - special.gammaln(adjusted).sum(-1)
                      - math.lgamma(alpha.shape[-1]))
        expected_log = special.digamma(adjusted) - special.digamma(total)[..., None]
        return loss + kl_weight * (normalizer + ((adjusted - 1) * expected_log).sum(-1))


def multiview_loss(evidence: Any, target: Any, *, kl_weight: float = 0.0) -> Any:
    """计算 TMC 的逐视图损失与融合损失之和。

    每项均为 `classification_loss` 的 `digamma` 风险加非真类 KL。
    参见 Han 等的式 (12)，https://arxiv.org/abs/2102.02051 。

    Args:
        evidence: 形状 `(..., V, K)` 的非负证据，V 至少为 2，各视图类别顺序一致。
        target: 形状 `(..., K)` 的独热标签，每个样本一份。
        kl_weight: 各项共用的 KL 系数，范围 `[0, 1]`，默认 0 不加正则。

    Returns:
        Any: 形状 `(...)` 的损失。各视图和融合结果都计入一次，未对批次取平均。

    Raises:
        ValueError: 视图数量、标签、证据或系数不符合约束。
        ImportError: NumPy 后端缺少 `dstz[edl]`。

    Examples:
        >>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
        3.0
    """
    with array_namespace() as arrays:
        views = as_array(evidence)
        labels = as_array(target, like=views)
        if views.ndim < 2 or views.shape[-2] < 2:
            raise ValueError("多视图损失需要至少两个视图")
        if labels.shape != views.shape[:-2] + views.shape[-1:]:
            raise ValueError("每个样本须提供一份与类别数匹配的独热标签")
        repeated = arrays.broadcast_to(labels[..., None, :], views.shape)
        separate = classification_loss(views, repeated, kind="digamma", kl_weight=kl_weight)
        joint = classification_loss(fuse_views(views), labels, kind="digamma", kl_weight=kl_weight)
        return separate.sum(-1) + joint


def nig_parameters(raw: Any) -> Any:
    """将回归头的四个原始输出映射为正态逆伽马分布参数。

    Args:
        raw: 形状 `(..., 4)` 的有限实数，依次对应均值、精度权重、形状和尺度。

    Returns:
        Any: 同形的 `(γ, ν, α, β)`。后三项通过 Softplus 后加双精度机器精度，
        避免极负输入下舍入到零。形状参数另加 1，保证方差有定义。

    Raises:
        ValueError: 末轴长度错误或输入非有限。

    Examples:
        >>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
        True
    """
    with array_namespace() as arrays:
        values = as_array(raw)
        if not values.ndim or values.shape[-1] != 4:
            raise ValueError("回归头末轴应包含四个参数")
        values = checked(values, arrays.isfinite(values), "回归头输入必须有限")
        logits = values[..., 1:]
        positive = arrays.logaddexp(logits, arrays.zeros_like(logits)) + math.ulp(1.0)
        return arrays.stack((values[..., 0], positive[..., 0], positive[..., 1] + 1,
                             positive[..., 2]), -1)


def _nig_components(parameters: Any) -> tuple:
    """检查正态逆伽马参数并拆出四个分量。

    Args:
        parameters: 形状 `(..., 4)` 的有限 `(γ, ν, α, β)` 数组。

    Returns:
        tuple: 四个形状为 `(...)` 的分量，ν 和 β 为正，α 大于 1。

    Raises:
        ValueError: 末轴长度错误或参数超出定义域。

    Examples:
        >>> float(_nig_components([0, 1, 2, 1])[2])
        2.0
    """
    with array_namespace() as arrays:
        values = as_array(parameters)
        if not values.ndim or values.shape[-1] != 4:
            raise ValueError("参数顺序应为 γ、ν、α、β")
        valid = (values[..., 1] > 0) & (values[..., 2] > 1) & (values[..., 3] > 0)
        values = checked(values, arrays.isfinite(values) & valid[..., None],
                         "参数须有限且 ν > 0、α > 1、β > 0")
        return tuple(values[..., index] for index in range(4))


def regression_prediction(parameters: Any) -> Prediction:
    """分开计算数据噪声方差和均值的后验方差，参见 Amini 等的式 (5)。

    Args:
        parameters: `(..., 4)` 的 `(γ, ν, α, β)` 数组，要求 ν、β 为正且 α 大于 1。

    Returns:
        Prediction: 三个形状为 `(...)` 的数组。均值单位与目标一致，两项方差的
        单位为目标单位的平方，两者之和为预测方差。

    Examples:
        >>> float(regression_prediction([0, 2, 3, 4]).epistemic)
        1.0
    """
    with array_namespace():
        mean, precision, shape, scale = _nig_components(parameters)
        noise = scale / (shape - 1)
        return Prediction(mean, noise, noise / precision)


def regression_loss(parameters: Any, target: Any, *, regularization: float = 1.0) -> Any:
    """计算 Student t 预测负对数似然与证据正则，参见 Amini 等的式 (8) 至 (10)。

    Args:
        parameters: 形状 `(..., 4)` 的 `(γ, ν, α, β)`，ν、β 为正且 α 大于 1。
        target: 形状 `(...)` 的有限目标值，每个样本对应一个值。
        regularization: 非负有限系数，默认 1，取 0 时只计算负对数似然。

    Returns:
        Any: 形状 `(...)` 的逐样本损失，正则项为 `λ |y - γ| (2ν + α)`。

    Raises:
        ValueError: 系数、分布参数或目标值无效。
        ImportError: NumPy 下缺少 `dstz[edl]`。

    Examples:
        >>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
        0.9808
    """
    if not 0 <= regularization < math.inf:
        raise ValueError("正则系数必须非负且有限")
    with array_namespace() as arrays:
        mean, precision, shape, scale = _nig_components(parameters)
        labels = as_array(target, like=mean)
        if labels.shape != mean.shape:
            raise ValueError("每组参数应对应一个目标值")
        residual = checked(labels, arrays.isfinite(labels), "目标必须有限") - mean
        log_gamma = special_functions().gammaln
        omega = 2 * scale * (1 + precision)
        nll = (0.5 * (math.log(math.pi) + arrays.log(omega) - arrays.log(precision))
               + (shape + 0.5) * arrays.log1p(precision * residual**2 / omega)
               + log_gamma(shape) - log_gamma(shape + 0.5))
        return nll + regularization * arrays.abs(residual) * (2 * precision + shape)
