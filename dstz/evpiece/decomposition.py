"""Smets 规范分解和 Denœux 谨慎合取，适用于全集质量为正的有限框架。

定义见 https://doi.org/10.1016/j.artint.2007.05.008 。
输入允许正的空集质量。分解在对数公共函数上使用快速 Möbius 逆变换，
不枚举焦元的所有超集对，也不对权重大于 1 的广义简单支持函数截断。
"""

import math
from typing import Iterable, Mapping, Optional

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.single import get_fod
from dstz.math.backend import array_namespace
from dstz.math.matrix.transforms import from_mass_vector, mass_vector, powerset_transform


def canonical_weights(ev: Evidence, frame: Optional[Iterable] = None) -> dict:
    r"""将质量分解成真子集上的广义简单支持权重。

    简单支持因子给 $A$ 分配 $1-w(A)$，给全集 $\Omega$ 分配 $w(A)$。
    在公共函数的对数上做超集 Möbius 反演，此处 $Q(\varnothing)=1$ 包括空集质量。

    $$
    Q(B)=\sum_{C\supseteq B}m(C)
    $$

    $$
    \ln w(A)=-\sum_{B\supseteq A}(-1)^{|B|-|A|}\ln Q(B),\qquad A\subsetneq\Omega
    $$

    Usage:
        拆出单条证据中的简单支持因子

        需要比较两个来源在同一命题上的支持时，先选定公共框架并检查全集质量为正。
        例中 A 的规范权重是 0.25，对应因子给 A 的支持是 0.75。
        保存分解结果时还要保存框架，单看返回的键会漏掉 B。

    Args:
        ev (Evidence): 非负、总和为 1 的集合证据，要求全集质量严格大于 0。
        frame (Optional[Iterable]): 覆盖所有焦元的非空、无重复原子序列，默认
            `None` 时取输入的全部原子。幂集大小随原子数指数增长。

    Returns:
        dict: 键为 `Element` 包装的真子集（含空集），值为正权重，可能大于 1。
            省略恰好为 1 的中性因子。重建时需另传相同全集。

    Raises:
        ValueError: 框架为空、重复或遗漏原子，质量无效，或权重无法表示为有限正数。
        TypeError: 焦元为排列或图，或框架原子不可哈希。

    References:
        Denœux（2008），DOI 10.1016/j.artint.2007.05.008。
        本包用 `dstz/math/matrix/transforms.py @ v0.0.8` 的快速幂集变换计算。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.decomposition import canonical_weights
        >>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
        >>> canonical_weights(ev)[Element({'A'})]
        0.25
    """
    atoms = tuple(get_fod(ev) if frame is None else frame)
    if not atoms or not all(0 <= weight <= 1 for weight in ev.values()):
        raise ValueError("框架须非空，质量须在 [0, 1] 内")
    if not math.isclose(math.fsum(ev.values()), 1.0, rel_tol=1e-12):
        raise ValueError("质量之和必须为 1")
    with array_namespace() as arrays:
        masses = mass_vector(ev, atoms)
        if masses[-1] <= 0:
            raise ValueError("有限规范分解要求全集质量严格为正")
        commonality = powerset_transform(masses)
        logarithms = from_mass_vector(-powerset_transform(arrays.log(commonality), inverse=True),
                                      atoms)
    logarithms.pop(Element(set(atoms)), None)
    try:
        weights = {key: math.exp(value) for key, value in logarithms.items()}
    except OverflowError as error:
        raise ValueError("规范权重超出双精度范围") from error
    if not all(weight > 0 for weight in weights.values()):
        raise ValueError("规范权重下溢")
    return {key: weight for key, weight in weights.items() if weight != 1.0}


def from_canonical_weights(weights: Mapping[Element, float], frame: Iterable) -> Evidence:
    r"""由规范权重恢复质量分配，缺失因子的权重视为 1。

    对每个 $B$，将所有不包含 $B$ 的真子集的权重在对数域相乘，再反演公共函数。

    $$
    Q(B)=\prod_{A\subsetneq\Omega:\,B\not\subseteq A}w(A)
    $$

    $$
    m(A)=\sum_{B\supseteq A}(-1)^{|B|-|A|}Q(B)
    $$

    Usage:
        用保存的权重恢复原始质量分配

        读取分解结果时，把原来的完整框架一起传回。例中空权重表把 1.0 全给全集，
        表示没有偏向任何单个类别。再加入 A 的权重 0.25 后，A 单独得到 0.75，
        可用这个例子检查存储时是否误把支持质量写成了权重。

    Args:
        weights (Mapping[Element, float]): 真子集到有限正权重的映射，键为 `Element`
            包装的集合。允许个别权重大于 1，重建质量须非负。
        frame (Iterable): 分解时使用的完整非空框架，原子可哈希且不重复。

    Returns:
        Evidence: 重建的分布。全集的正质量始终保留，其余分量的舍入容差为
            `32 * n * ulp(1)`，其中 $n$ 是框架大小。

    Raises:
        ValueError: 框架、权重或重建质量无效。

    References:
        Denœux（2008），DOI 10.1016/j.artint.2007.05.008。
        舍入容差和全集保留策略见 `dstz/evpiece/decomposition.py @ v0.0.8`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.evpiece.decomposition import from_canonical_weights
        >>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
        1.0
        >>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
        0.75
    """
    atoms = tuple(frame)
    universe = set(atoms)
    if not universe:
        raise ValueError("框架不能为空")
    logarithms = Evidence()
    for key, weight in weights.items():
        if not isinstance(key.value, (set, frozenset)) or not key.value < universe:
            raise ValueError("权重的键必须是框架的真子集")
        if not 0 < weight < math.inf:
            raise ValueError("规范权重必须为有限正数")
        logarithms[key] = math.log(weight)
    with array_namespace() as arrays:
        supersets = powerset_transform(mass_vector(logarithms, atoms))
        commonality = arrays.exp(supersets[0] - supersets)
        result = from_mass_vector(powerset_transform(commonality, inverse=True), atoms)
    tolerance = 32 * len(atoms) * math.ulp(1.0)
    if (result.get(Element(universe), 0.0) <= 0
            or any(weight < -tolerance or weight > 1 + tolerance for weight in result.values())):
        raise ValueError("这些权重无法重建有效的非负质量分配")
    masses = Evidence({key: min(weight, 1.0) for key, weight in result.items()
                       if weight > tolerance or key.value == universe})
    if not math.isclose(math.fsum(masses.values()), 1.0, rel_tol=1e-12):
        raise ValueError("重建的总质量偏离 1，无法可靠恢复分布")
    return masses


def cautious_rule(ev1: Evidence, ev2: Evidence,
                  frame: Optional[Iterable] = None) -> Evidence:
    r"""对可能来自相同信息源的证据取规范权重的逐项最小值。

    缺失的权重视为 1。用合并后的权重重建质量。

    $$
    w(A)=\min\{w_1(A),w_2(A)\},\qquad A\subsetneq\Omega
    $$

    Usage:
        合并可能重复引用同一观测的报告

        两份报告可能沿用同一条观测时，先检查它们在同一全集上都保留了正质量。
        示例把同一份报告传入两次，结果与原报告相等，因此比较结果为 True。
        若还要据此决策，先检查合取结果是否保留了空集质量。

    Args:
        ev1 (Evidence): 非负且总和为 1 的集合证据，全集质量为正。
        ev2 (Evidence): 同一框架上的第二条证据，满足相同质量约束。
        frame (Optional[Iterable]): 非空、无重复的公共框架，默认 `None` 时取两源原子并集。

    Returns:
        Evidence: 保留空集冲突的谨慎合取结果，重复同一条证据不会加强它。

    Raises:
        ValueError: 任一证据不满足分解条件或权重无法重建。
        TypeError: 焦元为排列或图，或框架原子不可哈希。

    References:
        Denœux（2008），DOI 10.1016/j.artint.2007.05.008，谨慎合取规则。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.decomposition import cautious_rule
        >>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
        >>> cautious_rule(ev, ev) == ev
        True
    """
    atoms = tuple(get_fod(ev1) | get_fod(ev2) if frame is None else frame)
    first = canonical_weights(ev1, atoms)
    second = canonical_weights(ev2, atoms)
    weights = {key: min(first.get(key, 1.0), second.get(key, 1.0))
               for key in first.keys() | second.keys()}
    return from_canonical_weights(weights, atoms)
