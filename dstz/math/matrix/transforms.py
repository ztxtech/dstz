r"""按二进制子集顺序计算快速 Möbius 变换及其逆变换。

最后一维的第 0 项对应空集。第 $j$ 个原子对应位 `1 << j`。
例如，框架 `['A', 'B']` 的四个位置依次对应
$\emptyset$、$\{A\}$、$\{B\}$ 和 $\{A,B\}$。
"""

from collections.abc import Sequence
from functools import partial
from typing import Any

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.math.backend import array_namespace, as_array
from dstz.math.matrix.func import get_ones_indices
from dstz.math.matrix.spectral import walsh_hadamard_transform


def mass_vector(ev: Evidence, frame: Sequence) -> Any:
    r"""将稀疏证据编码为质量向量，供矩阵变换或批量组合使用。

    从零开始编号。设第 $j$ 个原子为 $x_j$，焦元 $A$ 的质量写入下标

    $$
    i(A)=\sum_{j:\,x_j\in A}2^j
    $$

    Usage:
        把焦元字典转成可批量计算的向量

        准备合并多条记录时，先给所有记录固定同一份原子列表。示例把蓝色放在红色前面，
        所以只支持红色的质量出现在下标 `2`。下一条记录即使只出现蓝色，也要沿用这份列表。

    Args:
        ev: 集合或标量为焦元的分布。标量和对应单元素集合的质量相加。
        frame: 不重复的有序原子序列，长度为 n。

    Returns:
        Any: 当前后端长度为 `2**n` 的双精度向量，保留空集质量。

    Raises:
        ValueError: 框架重复或没有覆盖全部焦元。
        TypeError: 框架无序或焦元是有序排列。

    References:
        `dstz/math/matrix/transforms.py @ v0.0.8` 的位序约定。
        逆映射见 `from_mass_vector`。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.transforms import mass_vector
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

    Usage:
        读取批量运算中某个样本的焦元

        从批次中选一行，用编码时的原子顺序还原。示例的第一项 `0.25` 被保留为空集质量。
        若已确认 `1e-14` 是舍入误差，可设 `atol=1e-12` 过滤它。训练时应在完成求导后再解码。

    Args:
        values: 长度为 `2**n` 的实数数组，不自动归一化。
        frame: 编码时采用的 n 个不重复原子，顺序必须相同。
        atol: 非负有限的绝对容差，绝对值不超过它的分量被忽略。默认 `0.0` 只跳过零。

    Returns:
        Evidence: 单个分布，键为集合焦元，保留超过阈值的有符号质量。

    Raises:
        ValueError: 长度、框架、阈值或数值不合法。

    References:
        `dstz/math/matrix/transforms.py @ v0.0.8` 的 `mass_vector` 编码约定，
        用 `get_ones_indices` 还原焦元。

    Examples:
        >>> from dstz import Element
        >>> from dstz.math.matrix.transforms import from_mass_vector
        >>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
        0.25
        >>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
        1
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
    r"""批量计算信任函数或似然函数，或用已知总质量反演。

    设 $\Omega$ 为全集。信任函数只累加非空子集，似然函数累加与 $A$ 相交的焦元。

    $$
    \operatorname{Bel}(A)=\sum_{\emptyset\ne B\subseteq A}m(B)
    $$

    $$
    \operatorname{Pl}(A)=\operatorname{Bel}(\Omega)-\operatorname{Bel}(\Omega\setminus A)
    $$

    二者都不含空集质量。逆变换用 `total_mass` 减去非空焦元的总质量来恢复空集分量。

    Usage:
        给一个候选项算支持度的上下界

        用同一个向量先算默认的 `belief`，再选 `plausibility`。示例中下标 `1` 对应
        第一个原子，它得到的明确支持为 `0.5`，把仍有可能支持它的质量算上则为 `0.75`。
        若要恢复质量，设 `inverse=True`，并在总质量不为 1 时传入 `total_mass`。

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

    References:
        Shafer（1976），*A Mathematical Theory of Evidence*，[第 2 章](https://doi.org/10.1515/9780691214696)。
        允许非零空集质量的约定见本包 `bel` 和 `pl`。

    Examples:
        >>> from dstz.math.matrix.transforms import belief_transform
        >>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
        [0.0, 0.5, 0.0, 0.75]
        >>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
        [0.0, 0.75, 0.25, 0.75]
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
    r"""批量求超集和、子集和或对应的 Möbius 逆变换。

    对每个集合 $A$，`commonality` 计算 $q$，`implicability` 计算 $b$。

    $$
    q(A)=\sum_{B\supseteq A}m(B)
    $$

    $$
    b(A)=\sum_{B\subseteq A}m(B)
    $$

    每一位把互差一个原子的两个分量相加，反变换改用相减。框架有 $n$ 个原子时，
    每条向量耗时 $O(n2^n)$，工作空间 $O(2^n)$。

    Usage:
        在不建大矩阵的情况下批量求和

        把每个样本的质量放在最后一维。想知道哪些焦元包含给定集合时选 `commonality`，
        只统计落在该集合内的焦元时选 `implicability`。第二个例子来回变换后恢复出
        `[0.25, 0.75]`，反演时要沿用正向计算的 `domain`。

    Args:
        values: 形状 `(..., 2**n)` 的质量向量或待反演的变换值。
        domain: `commonality`（默认）求超集和，`implicability` 求子集和。
            两者都计入空集，前者的第零项为总质量，后者的第零项为空集质量。
        inverse: `False`（默认）做正向累加，`True` 从变换值恢复质量。

    Returns:
        Any: 保留批次形状与计算图的双精度数组。不截断负数或小值。

    Raises:
        ValueError: 无子集轴、末轴长度不是二的幂或域名不支持。

    References:
        Kennes 与 Smets，[Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122)。

    Examples:
        >>> from dstz.math.matrix.transforms import powerset_transform
        >>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
        [1.0, 1.0, 0.75, 0.75]
        >>> values = powerset_transform([0.25, 0.75], domain="implicability")
        >>> powerset_transform(values, domain="implicability", inverse=True).tolist()
        [0.25, 0.75]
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
    r"""批量组合在同一框架上编码的质量向量。

    合取用超集和变换，析取用子集和变换，异或用 Walsh–Hadamard 变换。
    同或把异或结果的每个下标映射到其补集。记所选变换为 $T$，$\odot$ 表示逐项乘法。

    $$
    m=T^{-1}\bigl(T(m_1)\odot T(m_2)\bigr)
    $$

    Usage:
        一次合并两批模型给出的质量向量

        两边的最后一维要使用同一套子集顺序。示例中两个模型分别只选第一个和第二个原子。
        默认合取把质量放到下标 `0`，表示完全冲突。改用 `disjunctive` 后，质量转到最后一项，
        表示两个原子都保留为候选。批量输入时可对每行用同样的方法读结果。

    Args:
        left: 形状 `(..., 2**n)` 的左质量数组。
        right: 同样编码的右质量数组，前导维度允许广播。
        rule: `conjunctive`（默认）取交，`disjunctive` 取并，
            `xor` 取对称差，`xnor` 取对称差的补集。

    Returns:
        Any: 批次维取广播结果，末轴长度 `2**n` 的双精度数组。
            保留空集质量和求导关系，不做归一化。

    Raises:
        ValueError: 规则未知或子集轴长度不一致。

    References:
        Smets（2002），[The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X(02)00066-X)。
        Cheng 与 Deng，[Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818)，式 (29)–(37)。
        [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30)，命题 8。

    Examples:
        >>> from dstz.math.matrix.transforms import combine_vectors
        >>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
        [1.0, 0.0, 0.0, 0.0]
        >>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
        [0.0, 0.0, 0.0, 1.0]
        >>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
        [1.0, 0.0, 0.0, 0.0]
    """
    domains = {"conjunctive": "commonality", "disjunctive": "implicability"}
    if rule not in (*domains, "xor", "xnor"):
        raise ValueError("rule 应为 conjunctive、disjunctive、xor 或 xnor")
    with array_namespace() as arrays:
        if rule in domains:
            transform = partial(powerset_transform, domain=domains[rule])
        else:
            transform = walsh_hadamard_transform
        first = transform(left)
        second = transform(right)
        if first.shape[-1] != second.shape[-1]:
            raise ValueError("两组质量向量的子集轴长度必须相同")
        result = transform(first * second, inverse=True)
        return arrays.flip(result, (-1,)) if rule == "xnor" else result
