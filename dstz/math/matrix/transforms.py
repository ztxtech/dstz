"""按二进制子集顺序计算快速 Möbius 变换及其逆变换。

最后一维的第 0 项对应空集。第 j 个原子对应位 `1 << j`。
算法参见 Kennes 与 Smets，https://arxiv.org/abs/1304.1122 。
"""

from typing import Any, Sequence

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.math.backend import array_namespace, as_array
from dstz.math.matrix.func import get_ones_indices


def mass_vector(ev: Evidence, frame: Sequence) -> Any:
    """按给定的原子顺序将集合证据编码成数组。

    Args:
        ev: 集合或标量为焦元的分布。标量和对应单元素集合的质量相加。
        frame: 不重复的有序原子序列，长度为 n。

    Returns:
        Any: 当前后端长度为 `2**n` 的双精度向量，保留空集质量。

    Raises:
        ValueError: 框架重复或没有覆盖全部焦元。
        TypeError: 框架无序或焦元是有序排列。

    Examples:
        >>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
        [0.0, 0.0, 1.0, 0.0]
    """
    if isinstance(frame, (set, frozenset)):
        raise TypeError("请指定原子的排列顺序")
    bits = {atom: 1 << index for index, atom in enumerate(frame)}
    if len(bits) != len(frame):
        raise ValueError("辨识框架中存在重复原子")
    values = [0.0] * (1 << len(bits))
    for key, weight in ev.items():
        atoms = focal_set(key.value)
        if not atoms.issubset(bits):
            raise ValueError(f"焦元 {key} 超出辨识框架")
        values[sum(bits[atom] for atom in atoms)] += weight
    return as_array(values)


def from_mass_vector(values: Any, frame: Sequence, *, atol: float = 0.0) -> Evidence:
    """将单个向量解码为稀疏分布，转换到 Python 时结束自动求导。

    Args:
        values: 长度为 `2**n` 的实数数组，不自动归一化。
        frame: 编码时采用的 n 个不重复原子，顺序必须相同。
        atol: 绝对值不超过此阈值的分量视作舍入残差。默认只跳过零。

    Returns:
        Evidence: 单个分布，键为集合焦元，保留超过阈值的有符号质量。

    Raises:
        ValueError: 长度、框架、阈值或数值不合法。

    Examples:
        >>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
        0.25
    """
    if isinstance(frame, (set, frozenset)) or len(set(frame)) != len(frame):
        raise ValueError("请使用不重复的有序原子序列")
    vector = as_array(values)
    if vector.shape != (1 << len(frame),) or not 0 <= atol < float("inf"):
        raise ValueError("期望长度为 2**n 的向量和非负有限阈值")
    with array_namespace() as arrays:
        if not arrays.isfinite(vector).all():
            raise ValueError("质量向量包含非有限数")
    result = Evidence()
    for mask, weight in enumerate(vector.tolist()):
        if abs(weight) > atol:
            result[Element({frame[index] for index in get_ones_indices(mask)})] = weight
    return result


def belief_transform(values: Any, *, domain: str = "belief", inverse: bool = False,
                     total_mass: Any = 1.0) -> Any:
    """批量计算信任函数或似然函数，或用已知总质量反演。

    Bel 只累加非空子集。按位掩码倒序即可取得补集，因此
    `Pl(A) = Bel(全集) - Bel(补集)`，反向也可用同一公式交换两者。

    Args:
        values (Any): 形状 `(..., 2**n)` 的质量或函数值，首项对应空集。
            正向忽略空集质量，逆向约定空集函数值为零。
        domain (str): `belief`（默认）计算 Bel，`plausibility` 计算 Pl。
        inverse (bool): 默认 False 做正变换，True 恢复质量。
        total_mass (Any): 仅逆向使用，含空集的总质量，默认 1.0。
            可传标量或形状与批次维完全相同的数组。

    Returns:
        Any: 与输入同形的双精度数组，保留计算图，不归一化或截断。

    Raises:
        ValueError: 域名无效、缺少子集轴、末轴长度非二的幂或总质量形状不符。

    Examples:
        >>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
        [0.0, 0.5, 0.0, 0.75]
        >>> belief_transform([0, 0.75], inverse=True).tolist()
        [0.25, 0.75]
    """
    if domain not in ("belief", "plausibility"):
        raise ValueError("domain 应为 belief 或 plausibility")
    with array_namespace() as arrays:
        vector = as_array(values)
        if not vector.shape or not vector.shape[-1]:
            raise ValueError("最后一维的长度必须是二的幂")
        zero = arrays.zeros_like(vector[..., :1])
        vector = arrays.concatenate((zero, vector[..., 1:]), -1)
        if not inverse:
            vector = powerset_transform(vector, domain="implicability")
        if domain == "plausibility":
            vector = vector[..., -1:] - arrays.flip(vector, (-1,))
        if not inverse:
            return vector
        total = as_array(total_mass, like=vector)
        if total.shape and total.shape != vector.shape[:-1]:
            raise ValueError("总质量必须是标量或与批次形状相同")
        empty = total[..., None] - vector[..., -1:]
        masses = powerset_transform(vector, domain="implicability", inverse=True)
        return arrays.concatenate((empty, masses[..., 1:]), -1)


def powerset_transform(values: Any, *, domain: str = "commonality",
                       inverse: bool = False) -> Any:
    """批量求超集和、子集和或对应的 Möbius 逆变换。

    每一位把互差一个原子的两个分量相加，反变换改用相减。
    每条向量耗时 `O(n * 2**n)`，工作空间 `O(2**n)`，无需构造方阵。

    Args:
        values: 形状 `(..., 2**n)` 的质量向量或待反演的变换值。
        domain: `commonality`（默认）求超集和，`implicability` 求子集和。
            两者都计入空集，前者的第零项为总质量，后者的第零项为空集质量。
        inverse: `False`（默认）做正向累加，`True` 从变换值恢复质量。

    Returns:
        Any: 保留批次形状与计算图的双精度数组。不截断负数或小值。

    Raises:
        ValueError: 无子集轴、末轴长度不是二的幂或域名不支持。

    Examples:
        >>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
        [1.0, 1.0, 0.75, 0.75]
    """
    if domain not in ("commonality", "implicability"):
        raise ValueError("domain 应为 commonality 或 implicability")
    with array_namespace() as arrays:
        result = as_array(values)
        shape = tuple(result.shape)
        if not shape or not shape[-1] or shape[-1] & (shape[-1] - 1):
            raise ValueError("最后一维的长度必须是二的幂")
        sign = -1 if inverse else 1
        width = 1
        while width < shape[-1]:
            pairs = result.reshape((*shape[:-1], shape[-1] // (2 * width), 2, width))
            lower, upper = pairs[..., 0, :], pairs[..., 1, :]
            if domain == "commonality":
                lower = lower + sign * upper
            else:
                upper = upper + sign * lower
            result = arrays.stack((lower, upper), -2).reshape(shape)
            width *= 2
        return result


def combine_vectors(left: Any, right: Any, *, rule: str = "conjunctive") -> Any:
    """在变换域中逐点相乘，批量组合在同一框架上编码的质量向量。

    Args:
        left: 形状 `(..., 2**n)` 的左质量数组。
        right: 同样编码的右质量数组，前导维度允许广播。
        rule: `conjunctive`（默认）取交，`disjunctive` 取并。

    Returns:
        Any: 末轴长度 `2**n` 的双精度数组，保留空集质量及求导关系。

    Raises:
        ValueError: 规则未知或子集轴长度不一致。

    Examples:
        >>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
        [1.0, 0.0, 0.0, 0.0]
    """
    domains = {"conjunctive": "commonality", "disjunctive": "implicability"}
    if rule not in domains:
        raise ValueError("rule 应为 conjunctive 或 disjunctive")
    domain = domains[rule]
    with array_namespace():
        first = powerset_transform(left, domain=domain)
        second = powerset_transform(right, domain=domain)
        if first.shape[-1] != second.shape[-1]:
            raise ValueError("两组质量向量的子集轴长度必须相同")
        return powerset_transform(first * second, domain=domain, inverse=True)
