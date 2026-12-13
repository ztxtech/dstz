"""置信规则库（BRB）的数值匹配、合取激活和证据推理。

依据 Yang 等的 RIMER（2006，DOI 10.1109/TSMCA.2005.851270）独立实现。
对照 [brunompacheco/brb](https://github.com/brunompacheco/brb/tree/8e3e58597c7d5883d3c2ac370f5dc7e21b5dbff9)
的几何匹配及解析合成。本模块用递推计算，显式返回未分配量，零激活时报告错误。
"""

from typing import Any

from dstz.math.backend import array_namespace, as_array, checked


def reference_matching(values: Any, references: Any) -> Any:
    r"""把一个数值属性在相邻参考值之间线性分配。

    当 $r_i\le x\le r_{i+1}$，右端得到 $(x-r_i)/(r_{i+1}-r_i)$，左端得到余量。

    Usage:
        将测量值换成对各档的匹配度

        每个属性使用自己的升序参考值。例中 70 位于 60 与 100 之间，
        对中档和高档的匹配度分别是 0.75 和 0.25。按规则前件选择对应列。

    Args:
        values (Any): 形状为 `(...)` 的有限实数观测，允许标量，须在参考范围内。
        references (Any): 形状为 `(N,)` 的严格递增有限参考值，至少两个，单位与观测相同。

    Returns:
        Any: 当前后端的 `(..., N)` 双精度匹配度，每行之和为 1。

    Raises:
        ValueError: 参考值形状错误，或即时执行时参考间距非正、非有限或观测越界。

    References:
        Yang 等（2006），RIMER 的定量输入转换，DOI 10.1109/TSMCA.2005.851270。

    Examples:
        >>> from dstz.evpiece import reference_matching
        >>> reference_matching([60, 70], [0, 60, 100]).tolist()
        [[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]
    """
    x = as_array(values)
    levels = as_array(references, like=x)
    if levels.ndim != 1 or levels.shape[0] < 2:
        raise ValueError("至少需要两个一维参考值")
    with array_namespace() as xp:
        widths = levels[1:] - levels[:-1]
        widths = checked(widths, xp.isfinite(widths) & (widths > 0), "参考值须递增且间距有限")
        x = checked(x, (x >= levels[0]) & (x <= levels[-1]), "输入必须在参考范围内")
        # 分别量到两端的距离，避免用 1 减去接近 1 的比例丢掉小匹配度。
        bounded = xp.minimum(xp.maximum(x[..., None], levels[:-1]), levels[1:])
        left = (levels[1:] - bounded) / widths
        right = (bounded - levels[:-1]) / widths
        middle = xp.minimum(right[..., :-1], left[..., 1:])
        return xp.concatenate((left[..., :1], middle, right[..., -1:]), axis=-1)


def rule_activation(matches: Any, *, rule_weights: Any = None,
                    attribute_weights: Any = None) -> Any:
    r"""计算合取型置信规则的归一化激活权重。

    每条规则的匹配度按属性加权相乘，再乘规则权重。以对数计算避免多属性连乘下溢。

    $$
    s_k=\theta_k\prod_i \alpha_{ki}^{\delta_i/\max_j\delta_j},\qquad
    w_k=s_k/\sum_l s_l.
    $$

    Usage:
        检查当前输入激活了哪些规则

        每行是一条规则，每列是输入对该规则某个前件的匹配度。
        例中第二条规则的权重减半，激活比例从 3 比 2 变为 3 比 1。

    Args:
        matches (Any): `(..., R, D)` 匹配度，值在 `[0, 1]`，规则数和属性数均为正。
        rule_weights (Any): `(R,)` 非负有限规则权重，默认 `None` 为等权，零表示禁用。
        attribute_weights (Any): `(D,)` 非负有限属性权重，所有规则共用，至少一项为正。
            默认 `None` 为等权，零权重属性不参与匹配。

    Returns:
        Any: 当前后端的 `(..., R)` 双精度激活权重，每个样本沿末轴求和为 1。

    Raises:
        ValueError: 形状错误，或即时执行时匹配度、权重非法或有样本未激活任何规则。

    References:
        Yang 等（2006），RIMER 的规则激活，DOI 10.1109/TSMCA.2005.851270。

    Examples:
        >>> from dstz.evpiece import rule_activation
        >>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
        [0.75, 0.25]
    """
    degrees = as_array(matches)
    if degrees.ndim < 2 or not all(degrees.shape[-2:]):
        raise ValueError("匹配度末两轴须为非空规则和属性")
    rules, attributes = degrees.shape[-2:]
    with array_namespace() as xp:
        degrees = checked(degrees, (degrees >= 0) & (degrees <= 1), "匹配度须在 [0, 1] 内")
        if attribute_weights is None:
            powers = 1.0
        else:
            powers = as_array(attribute_weights, like=degrees)
            if powers.shape != (attributes,):
                raise ValueError("每个属性须有一个权重")
            powers = checked(powers, xp.isfinite(powers) & (powers >= 0), "属性权重须非负有限")
            largest = xp.amax(powers)
            powers = powers / checked(largest, largest > 0, "属性权重不能全为零")
            degrees = xp.where(powers == 0, 1.0, degrees)
        # 零匹配单独屏蔽，避免在反向传播中计算 log(0)。
        active = xp.all(degrees > 0, axis=-1)
        scores = xp.sum(xp.log(xp.where(degrees == 0, 1.0, degrees)) * powers, axis=-1)
        if rule_weights is not None:
            weights = as_array(rule_weights, like=degrees)
            if weights.shape != (rules,):
                raise ValueError("每条规则须有一个权重")
            weights = checked(weights, xp.isfinite(weights) & (weights >= 0), "规则权重须非负有限")
            active = active & (weights > 0)
            scores = scores + xp.log(xp.where(weights == 0, 1.0, weights))
        scores = xp.where(active, scores, -xp.inf)
        peak = xp.amax(scores, axis=-1)[..., None]
        peak = checked(peak, xp.isfinite(peak), "输入未激活任何规则")
        support = xp.exp(scores - peak)
        return support / xp.sum(support, axis=-1)[..., None]


def brb_inference(matches: Any, consequents: Any, *, rule_weights: Any = None,
                  attribute_weights: Any = None) -> Any:
    r"""用 RIMER 合并合取型置信规则，保留后件未分配的置信度。

    设激活权重为 $w_k$，后件置信度为 $\beta_{kj}$。第 $k$ 条规则给等级 $j$
    分配 $w_k\beta_{kj}$，其余分为权重残余 $1-w_k$ 和后件未决量
    $w_k(1-\sum_j\beta_{kj})$。递推保留非冲突项，最后剔除所有规则均未参与的部分。

    Usage:
        从多条置信规则推断等级分布

        规则按行对齐，后件各列按同一等级顺序填写。例中两条规则激活程度相同，
        第一条有一半置信度未分配。输出最后一项是合并后仍未分给任何等级的份额。

    Args:
        matches (Any): `(..., R, D)`，完整输入对每条规则各前件的匹配度，取值在 `[0, 1]`。
        consequents (Any): `(R, K)`，每行对至少两个互斥等级的非负置信度，行和至多为 1。
            行和超出 1 不超过 `1e-7` 时按浮点误差归一化。
        rule_weights (Any): `(R,)` 非负有限权重，默认 `None` 为等权，零表示禁用。
        attribute_weights (Any): `(D,)` 非负有限权重，默认 `None` 为等权，零表示忽略该属性。

    Returns:
        Any: 当前后端的 `(..., K+1)` 双精度分布。前 K 列是等级置信度，末列为未决量。

    Raises:
        ValueError: 形状错误，或即时执行时参数非法、所有属性权重为零或无规则激活。

    References:
        Yang 等（2006），RIMER，DOI 10.1109/TSMCA.2005.851270。
        Yang 等（2007），Optimization Models for Training Belief-Rule-Based Systems，
        DOI 10.1109/TSMCA.2007.897606。这里使用给定参数进行前向推理。

    Examples:
        >>> from dstz.evpiece import brb_inference
        >>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
        >>> result.round(4).tolist()
        [0.2, 0.6, 0.2]
    """
    activation = rule_activation(matches, rule_weights=rule_weights, attribute_weights=attribute_weights)
    beliefs = as_array(consequents, like=activation)
    if beliefs.ndim != 2 or beliefs.shape[0] != activation.shape[-1] or beliefs.shape[1] < 2:
        raise ValueError("每条规则须有一行后件，且至少有两个等级")
    with array_namespace() as xp:
        beliefs = checked(beliefs, (beliefs >= 0) & (beliefs <= 1), "后件置信度须在 [0, 1] 内")
        totals = xp.sum(beliefs, axis=-1)[..., None]
        totals = checked(totals, totals <= 1 + 1e-7, "每条规则的后件置信度之和不能超过 1")
        beliefs = beliefs / xp.where(totals > 1, totals, 1.0)
        gaps = xp.where(totals > 1, 0.0, 1 - totals)
        # 分开累计两类残余，避免从接近的乘积相减得到微小未决量。
        grades, unknown, unused = 0.0, 0.0, 1.0
        for index in range(beliefs.shape[0]):
            weight = activation[..., index:index + 1]
            assigned = weight * beliefs[index]
            incomplete = weight * gaps[index]
            remaining = (1 - weight) + incomplete
            grades = grades * (assigned + remaining) + (unused + unknown) * assigned
            unknown = unknown * remaining + unused * incomplete
            unused = unused * (1 - weight)
        result = xp.concatenate((grades, unknown), axis=-1)
        return result / xp.sum(result, axis=-1)[..., None]
