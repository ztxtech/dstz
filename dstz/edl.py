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
    """均匀基率的 Dirichlet 意见，最后一维是类别轴。

    Usage:
        区分分类概率和直接支持各类的证据

        做分类报告时，可以把预测概率和未分给具体类别的质量一起展示。
        例中第一类直接获得的质量是 0.5，另有 0.5 留给全集。
        两类均分这部分质量后，第一类的预测概率就变成了 0.75。

    Attributes:
        alpha (Any): 形状 `(..., K)` 的 Dirichlet 浓度数组。
        belief (Any): 形状 `(..., K)` 的单类质量数组，列顺序与证据相同。
        uncertainty (Any): 形状 `(..., 1)` 的全集质量数组。
        probability (Any): 形状 `(..., K)` 的期望概率数组，每行之和为 1。

    References:
        [Sensoy 等（2018）](https://arxiv.org/abs/1806.01768v3)，式 (1)–(2)。
        `dirichlet` 用这四个字段返回分类结果。多视图输入可先用 `fuse_views` 合并证据。

    Examples:
        >>> from dstz.edl import Opinion, dirichlet
        >>> opinion: Opinion = dirichlet([2, 0])
        >>> opinion.belief.tolist(), opinion.uncertainty.tolist()
        ([0.5, 0.0], [0.5])
        >>> opinion.probability.tolist()
        [0.75, 0.25]
    """

    alpha: Any
    belief: Any
    uncertainty: Any
    probability: Any


class Prediction(NamedTuple):
    """单目标预测均值、噪声方差和均值的不确定性方差。

    Usage:
        为单次观测计算预测标准差

        报告下一次观测的波动范围时，先把两项方差相加，再开平方。
        下例的预测均值为 5，噪声方差为 2，均值的后验方差为 1，因此预测标准差约为 1.732。
        若只关心均值本身的标准差，就只对后一项开平方。

    Attributes:
        mean (Any): 形状 `(...)` 的预测均值，单位与目标相同。
        aleatoric (Any): 形状 `(...)` 的期望噪声方差，单位为目标单位的平方。
        epistemic (Any): 形状 `(...)` 的均值后验方差，单位为目标单位的平方。

    References:
        [Amini 等（2020）](https://arxiv.org/abs/1910.02600)，式 (5)。
        `regression_prediction` 用这三个字段分别返回均值和两项方差。

    Examples:
        >>> from math import sqrt
        >>> from dstz.edl import Prediction, regression_prediction
        >>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
        >>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
        (5.0, 2.0, 1.0)
        >>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
        1.732
    """

    mean: Any
    aleatoric: Any
    epistemic: Any


def dirichlet(evidence: Any) -> Opinion:
    r"""从非负证据得到单类质量、全集质量和期望概率。

    对 $K$ 类证据 $e$ 采用均匀基率。令浓度 $\alpha_k=e_k+1$，
    总强度 $S=\sum_{k=1}^K\alpha_k$。单类质量 $b_k$、全集质量 $u$
    与类别概率的期望 $p_k$ 满足

    $$
    b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad
    p_k=b_k+\frac{u}{K}=\frac{\alpha_k}{S}.
    $$

    Usage:
        将分类头的证据换算成预测概率

        按训练时的类别顺序放入非负证据，保留数值大小，别先把总和缩放到 1。
        例中只有第一类获得了 2 份证据，第二类仍然有 0.25 的预测概率，因为两类共享均匀先验。
        需要选一个类别时，取概率最大的列，再按同一顺序查回标签。

    Args:
        evidence (Any): 形状 `(..., K)` 的非负有限数组，$K\ge2$。网络的原始分数
            需要先经过 Softplus 或 ReLU 等非负映射。

    Returns:
        Opinion: 双精度数组 `alpha`、`belief` 和 `probability` 与输入同形，
            分别给出浓度、单类质量和期望概率。`uncertainty` 为 `(..., 1)`
            的全集质量，每个样本的单类质量之和加全集质量为 1。

    Raises:
        ValueError: 类别数、证据或总强度无效。

    References:
        Sensoy、Kaplan 与 Kandemir（2018），[Evidential Deep Learning to Quantify
        Classification Uncertainty](https://arxiv.org/abs/1806.01768v3)，式 (1)–(2)。

    Examples:
        >>> from dstz.edl import dirichlet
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
    r"""将一个分类样本转换成可交给经典规则处理的质量分配。

    令类别集合为 $\Theta=\{c_1,\ldots,c_K\}$，证据为 $e$，
    总强度为 $S=K+\sum_k e_k$。将 `dirichlet` 的输出映射到以下焦元。

    $$
    m(\{c_k\})=\frac{e_k}{S},\qquad m(\Theta)=\frac{K}{S}.
    $$

    Usage:
        把天气分类结果交给证据融合规则

        从批次里取出一条预测，按输出列依次填入降雨和无雨两个标签。
        下例查到的 0.5 属于两个标签组成的全集，表示还有一半质量无法区分两种天气。
        与另一处气象站的结果融合时，先确认双方用同一套标签。

    Args:
        evidence (Any): 形状 `(K,)` 的有限非负证据向量，$K\ge2$。
        classes (Sequence): 按网络输出顺序给出的 $K$ 个不同且可哈希的类别标签。

    Returns:
        Evidence: 以 `Element` 为键、Python `float` 为值的质量分配。
            跳过零质量单类，保留全集。转换到 Python 时结束求导。

    Raises:
        ValueError: 证据或总强度无效、有批次维、标签为集合、标签重复或数目不符。
        TypeError: 标签不可哈希。

    References:
        Sensoy 等（2018），[Evidential Deep Learning to Quantify Classification
        Uncertainty](https://arxiv.org/abs/1806.01768v3)。稀疏存储遵循本包
        `dstz/core/distribution.py @ v0.0.8` 的 `Evidence` 接口。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.edl import to_evidence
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
    r"""按 TMC 的 Dempster 规则融合多个分类视图，返回可继续求导的证据。

    各视图共享 $K$ 个类别及均匀基率，只有单类和全集有质量。将融合后的
    单类质量除以全集质量并乘 $K$，归一化分母消去。以第一视图的证据
    $E_k^{(1)}=e_{1k}$ 为起点，依次并入其余视图，每个样本耗时 $O(VK)$。

    $$
    E_k^{(v)}=E_k^{(v-1)}+e_{vk}+\frac{E_k^{(v-1)}e_{vk}}{K}.
    $$

    Usage:
        合并同一样本在不同视图下的证据

        把同一样本的各个视图排成行，确保同一列始终对应同一类。
        两个视图都给第一类 2 份证据，融合后得到 6，只有第二个视图支持的另一类得到 1。
        这两个数可以超过 1，要报告概率时再把融合结果交给 dirichlet。

    Args:
        evidence (Any): 形状 `(..., V, K)` 的有限非负证据数组，至少一个视图、两个类别。
            视图的类别顺序须相同。单个视图原样保留，零证据视图不影响结果。

    Returns:
        Any: 当前后端形状 `(..., K)` 的双精度融合证据数组，可传入 `dirichlet`
            或 `classification_loss`。

    Raises:
        ValueError: 缺少视图或类别、证据无效或融合结果溢出。

    References:
        Han 等（2021），[Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1)，
        式 (2)–(6)。本包将该文的两视图组合化简成逐类递推。

    Examples:
        >>> from dstz.edl import fuse_views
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
    r"""计算分类风险及非真类证据相对均匀先验的 KL 散度。

    对证据 $e$ 和独热标签 $y$，令 $\alpha_k=e_k+1$、$S=\sum_k\alpha_k$、
    $p_k=\alpha_k/S$。$\psi$ 表示 digamma 函数。按 `kind` 选择风险 $R$。

    $$
    R_{\mathrm{mse}}=\sum_k\left[(y_k-p_k)^2+\frac{p_k(1-p_k)}{S+1}\right].
    $$

    $$
    R_{\mathrm{log}}=-\sum_k y_k\log p_k.
    $$

    $$
    R_{\mathrm{digamma}}=\sum_k y_k[\psi(S)-\psi(\alpha_k)].
    $$

    KL 项用 $\tilde\alpha_k=1+(1-y_k)e_k$ 去掉真类证据。
    调用方可按训练进度传入权重 $\lambda$。

    $$
    L=R+\lambda D_{\mathrm{KL}}\bigl(\mathrm{Dir}(\tilde\alpha)
    \,\Vert\,\mathrm{Dir}(\mathbf{1})\bigr).
    $$

    Usage:
        用零证据样本检查分类损失

        调试二分类训练时，先用零证据和第一类的独热标签，保持正则权重为零。
        默认平方误差包含概率的方差，得到 0.6667。改用对数损失后，真类概率为一半，对应 0.6931。
        比较不同训练轮次的损失时要固定计算方式。用 NumPy 试 `kind="digamma"` 或非零 `kl_weight`
        前，先在仓库根目录运行 `python -m pip install -e '.[edl]'` 安装 SciPy。

    Args:
        evidence (Any): 非负有限数组，形状 `(..., K)`，$K\ge2$。
        target (Any): 同形的独热标签数组，每个样本恰有一项为 1，其余为 0。
        kind (str): `mse`（默认）为期望平方误差，`log` 为负对数边际似然，
            `digamma` 为交叉熵的期望。
        kl_weight (float): 位于 `[0, 1]` 的系数，默认 `0.0` 不加 KL 项。

    Returns:
        Any: 形状为 `(...)` 的双精度逐样本损失数组，单样本返回标量。
            使用自然对数，不对批次取平均。

    Raises:
        ValueError: 模式、系数、证据或标签不合法。
        ImportError: NumPy 下使用 digamma 或 KL 时缺少 `dstz[edl]`。

    References:
        Sensoy 等（2018），[Evidential Deep Learning to Quantify Classification
        Uncertainty](https://arxiv.org/abs/1806.01768v3)，式 (3)–(5) 及 KL 正则项。

    Examples:
        >>> from dstz.edl import classification_loss
        >>> round(float(classification_loss([0, 0], [1, 0])), 4)
        0.6667
        >>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
        0.6931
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
    r"""计算 TMC 的逐视图损失与融合损失之和。

    记各视图证据为 $e_v$，`fuse_views` 给出的融合证据为 $E$，标签为 $y$。
    每项 $\ell_\lambda$ 都是 `classification_loss` 的 `digamma` 风险加权重为
    $\lambda$ 的非真类 KL 正则项。

    $$
    L=\ell_\lambda(E,y)+\sum_{v=1}^{V}\ell_\lambda(e_v,y).
    $$

    Usage:
        核对多视图训练中各项损失的总和

        下例用 NumPy 计算 digamma 函数，先在仓库根目录运行 `python -m pip install -e '.[edl]'` 安装 SciPy。
        同一个样本的多个视图共用一份独热标签，标签里不需要再加视图维度。
        例中两个视图都没有证据，各自产生 1 份损失，融合结果再贡献 1，合计 3。
        若训练需要批次平均值，在返回结果上按样本取平均即可。

    Args:
        evidence (Any): 形状 `(..., V, K)` 的有限非负证据数组，$V,K\ge2$，
            各视图类别顺序一致。
        target (Any): 形状 `(..., K)` 的独热标签数组，每个样本恰有一项为 1，其余为 0。
        kl_weight (float): 各项共用的 KL 系数，范围 `[0, 1]`，默认 `0.0` 不加正则。

    Returns:
        Any: 形状 `(...)` 的双精度损失数组，单样本返回标量。各视图和融合结果
            都计入一次，未对批次取平均。

    Raises:
        ValueError: 视图数量、标签、证据或系数不符合约束。
        ImportError: NumPy 后端缺少 `dstz[edl]`。

    References:
        Han 等（2021），[Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1)，
        式 (8)–(11)。本包返回式 (11) 对每个样本的求和项，保留批次维度。

    Examples:
        >>> from dstz.edl import multiview_loss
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
    r"""将回归头的四个原始输出映射为正态逆伽马分布参数。

    记原始输出为 $z$。本包用 $s(x)=\log(1+\exp x)+2^{-52}$，
    在 Softplus 后加双精度机器精度，避免极负输入使正参数舍入到零。

    $$
    (\gamma,\nu,\alpha,\beta)=(z_1,s(z_2),1+s(z_3),s(z_4)).
    $$

    Usage:
        将回归头的原始分数变成有效参数

        网络最后一层为每个目标输出四个实数，把这四列一起送入转换。
        下例保留了第一列的均值 2。后三列都输入零，转换后形状参数约为 1.6931，精度权重和尺度约为 0.6931。
        算预测方差和训练损失时共用这组参数，避免重复转换。

    Args:
        raw (Any): 形状 `(..., 4)` 的有限实数数组，依次对应均值、精度权重、形状和尺度。

    Returns:
        Any: 同形的双精度参数数组，$\nu,\beta>0$ 且 $\alpha>1$，保证方差有定义。

    Raises:
        ValueError: 末轴长度错误或输入非有限。

    References:
        Amini 等（2020），[Deep Evidential Regression](https://arxiv.org/abs/1910.02600)。
        `dstz/edl.py @ v0.0.8` 在参数映射中额外加入机器精度。

    Examples:
        >>> from dstz.edl import nig_parameters
        >>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
        True
        >>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
        [2.0, 0.6931, 1.6931, 0.6931]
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
    r"""检查正态逆伽马参数并沿末轴拆出四个分量。

    预测和损失共用同一参数顺序。为使期望噪声方差 $\beta/(\alpha-1)$
    有限，逐样本要求

    $$
    (\gamma,\nu,\alpha,\beta)\in\mathbb{R}\times(0,\infty)\times(1,\infty)\times(0,\infty).
    $$

    Usage:
        排查回归参数的列顺序和取值错误

        接入外部模型时，先取一行已转换的参数，检查第三列是否放了形状参数。
        示例拆出的第三项为 2，满足计算方差时必须大于 1 的要求。
        若这一列还是网络的原始分数，应先用 nig_parameters 转换整行。

    Args:
        parameters (Any): 形状 `(..., 4)` 的有限实数数组，依次为均值 $\gamma$、
            精度权重 $\nu>0$、形状 $\alpha>1$ 和尺度 $\beta>0$。

    Returns:
        tuple: 按输入顺序返回四个形状为 `(...)` 的双精度分量，单样本时各为标量。

    Raises:
        ValueError: 末轴长度错误或参数超出定义域。

    References:
        Amini 等（2020），[Deep Evidential Regression](https://arxiv.org/abs/1910.02600)，
        式 (5)。本包 `dstz/edl.py @ v0.0.8` 的预测与损失函数共用此校验。

    Examples:
        >>> from dstz.edl import _nig_components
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
    r"""按给定的正态逆伽马参数分开计算数据噪声方差和均值的后验方差。

    给定均值 $\mu$ 和噪声方差 $\sigma^2$ 的联合后验，三个返回量依次为

    $$
    \mathbb{E}[\mu]=\gamma,\qquad
    \mathbb{E}[\sigma^2]=\frac{\beta}{\alpha-1},\qquad
    \operatorname{Var}(\mu)=\frac{\beta}{\nu(\alpha-1)}.
    $$

    Usage:
        分开查看观测噪声和均值的不确定性

        比较两个回归模型时，用相同单位的目标和已转换的四列参数，分别查看两项方差。
        下例的 1.0 只描述均值的后验方差，数据噪声还贡献了 2.0。
        若要评估单次观测的预测误差范围，应使用合计为 3.0 的预测方差。

    Args:
        parameters (Any): 形状 `(..., 4)` 的有限实数数组，依次为均值 $\gamma$、
            精度权重 $\nu>0$、形状 $\alpha>1$ 和尺度 $\beta>0$。

    Returns:
        Prediction: `mean`、`aleatoric` 和 `epistemic` 形状均为 `(...)`，
            分别为预测均值、期望噪声方差和均值的后验方差。均值单位与目标一致，
            两项方差的单位为目标单位的平方，两者之和为预测方差。

    Raises:
        ValueError: 末轴长度错误、参数非有限或超出定义域。

    References:
        Amini 等（2020），[Deep Evidential Regression](https://arxiv.org/abs/1910.02600)，式 (5)。

    Examples:
        >>> from dstz.edl import regression_prediction
        >>> float(regression_prediction([0, 2, 3, 4]).epistemic)
        1.0
    """
    with array_namespace():
        mean, precision, shape, scale = _nig_components(parameters)
        noise = scale / (shape - 1)
        return Prediction(mean, noise, noise / precision)


def regression_loss(parameters: Any, target: Any, *, regularization: float = 1.0) -> Any:
    r"""计算 Student t 预测分布的负对数似然与证据正则项之和。

    令目标值为 $y$，残差为 $r=y-\gamma$，$\Omega=2\beta(1+\nu)$，
    $\Gamma$ 为伽马函数。实现用自然对数计算负对数似然。

    $$
    L_{\mathrm{NLL}}=\frac12\log\frac{\pi\Omega}{\nu}
    +\left(\alpha+\frac12\right)\log\left(1+\frac{\nu r^2}{\Omega}\right)
    +\log\Gamma(\alpha)-\log\Gamma(\alpha+1/2).
    $$

    正则系数 $\lambda$ 控制大残差样本上对高证据的惩罚。

    $$
    L=L_{\mathrm{NLL}}+\lambda |r|(2\nu+\alpha).
    $$

    Usage:
        检查回归预测命中目标时的损失

        下例用 NumPy 计算对数伽马函数，先在仓库根目录运行 `python -m pip install -e '.[edl]'` 安装 SciPy。
        为每组参数准备一个目标值，先让目标恰好等于预测均值。
        下例残差为零，证据惩罚随之消失，预测分布仍有宽度，负对数似然为 0.9808。
        要观察正则系数的作用，可把目标改成 1，再比较系数取零和默认值时的结果。

    Args:
        parameters (Any): 形状 `(..., 4)` 的有限实数数组，依次为均值 $\gamma$、
            精度权重 $\nu>0$、形状 $\alpha>1$ 和尺度 $\beta>0$。
        target (Any): 形状 `(...)` 的有限目标数组，每个样本对应一个值，单样本传标量。
        regularization (float): 非负有限系数，默认 `1.0`，取 0 时只计算负对数似然。

    Returns:
        Any: 形状 `(...)` 的双精度逐样本损失数组，单样本返回标量。

    Raises:
        ValueError: 系数、分布参数或目标值无效。
        ImportError: NumPy 下缺少 `dstz[edl]`。

    References:
        Amini 等（2020），[Deep Evidential Regression](https://arxiv.org/abs/1910.02600)，
        式 (8)–(10)。本包将对数项合并后用 `log1p` 求值。

    Examples:
        >>> from dstz.edl import regression_loss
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
