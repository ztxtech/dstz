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
    """将质量分解成真子集上的广义简单支持权重。

    简单支持因子给 A 分配 `1 - w(A)`，给全集分配 `w(A)`。
    因此 `log w` 是 `log Q` 在真子集上做超集 Möbius 逆变换后取负。
    此处 `Q(∅) = 1` 包括空集质量。

    Args:
        ev: 非负、总和为 1 的集合证据，要求全集质量严格大于 0。
        frame: 原子集合，默认取输入的全部原子。复杂度随原子数指数增长。

    Returns:
        dict: 键为 `Element` 包装的真子集（含空集），值为正权重，可能大于 1。
        省略恰好为 1 的中性因子。重建时需另传相同全集。

    Raises:
        ValueError: 框架为空、包含重复原子、质量无效或不存在有限分解。

    Examples:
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
    """由规范权重恢复质量分配，缺失因子的权重视为 1。

    `Q(B)` 等于所有不包含 B 的焦元对应权重之积。计算使用对数和，
    故允许个别因子大于 1，但最终必须得到非负质量。

    Args:
        weights: 真子集到有限正权重的映射，键为 `Element` 包装的集合。
        frame: 分解时使用的完整非空框架。

    Returns:
        Evidence: 重建的分布。全集的正质量始终保留，其余分量的舍入容差为
        `32 * n * ulp(1)`，其中 n 是框架大小。

    Raises:
        ValueError: 框架、权重或重建质量无效。

    Examples:
        >>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
        1.0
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
    """对可能来自相同信息源的证据取规范权重的逐项最小值。

    Args:
        ev1: 第一条集合证据，全集质量为正。
        ev2: 同一框架上的第二条证据，全集质量为正。
        frame: 公共框架，默认取两条证据的原子并集。

    Returns:
        Evidence: 保留空集冲突的谨慎合取结果，重复同一条证据不会加强它。

    Raises:
        ValueError: 任一证据不满足分解条件或权重无法重建。

    Examples:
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
