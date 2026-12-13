"""矩阵法实现的两类组合规则及其逆运算。

四个对外函数共享同一条流水线，差别只在变换矩阵与域内运算：

    disjunctive:  子集和域       b = M_B · m，b = b1 ⊙ b2，m = M_B^{-1} · b
    conjunctive:  commonality 域 q   = M_Q · m，q   = q1   ⊙ q2，m = M_Q^{-1} · q
    de_*:         在同一个域内做逐点除法，用于"撤回"一次组合

其中 `M_B`、`M_Q` 分别是 `get_bfrm`、`get_qfrm` 生成的 Kronecker 幂矩阵，⊙ 为
逐元素乘。这里的 `disjunctive_rule` 走 BFRM（与并集语义一致），`conjunctive_rule`
走 QFRM（与交集语义一致），与 `dstz.evpiece.dual` 里同名函数的集合运算一致。

两条规则都不做冲突归一化：冲突质量留在空集分量上原样返回（质量之和仍为 1），是否
按 `1 - m(∅)` 归一化由调用方决定。

标准规则通过快速 Möbius 变换应用相同的矩阵。`matrix_rule` 仍支持显式传入
可逆矩阵。所有输入使用同一个有序框架，超出框架的焦元会报错。
"""

from typing import Any, Sequence

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.single import get_fod
from dstz.math.backend import array_namespace, as_array
from dstz.math.matrix.transforms import from_mass_vector, mass_vector, powerset_transform

_MASS_EPS = 1e-12


def _combine(first: Any, second: Any, mul: bool) -> Any:
    """在变换域内合成或撤销已知因子。

    Args:
        first: 左侧一维数组。
        second: 右侧同形数组。
        mul: `True` 为合成，`False` 为撤销，约定 0/0 取 0。

    Returns:
        Any: 按分量相乘或相除的后端数组。

    Raises:
        ValueError: 要求用零除非零数。

    Examples:
        >>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
        [0.5, 0.0]
    """
    if mul:
        return first * second
    zeros = second == 0
    invalid = zeros & (first != 0)
    if invalid.any():
        indices = [index for index, flag in enumerate(invalid.tolist()) if flag]
        raise ValueError(f"除数的第 {indices} 个域内分量为 0，但被除数不为 0，逆组合无定义")
    with array_namespace() as arrays:
        return first / arrays.where(zeros, arrays.ones_like(second), second)


def _positive_masses(values: Any, frame: Sequence) -> Evidence:
    """过滤舍入残差，保留正质量，拒绝有实质负分量的候选解。

    Args:
        values: 经过逆变换的一维数组。
        frame: 编码时使用的有序原子序列。

    Returns:
        Evidence: 过滤阈值为 `1e-12` 的稀疏分布。

    Raises:
        ValueError: 逆变换无法得到非负分布。

    Examples:
        >>> _positive_masses([0, 1], ['A'])[Element({'A'})]
        1.0
    """
    masses = from_mass_vector(values, frame, atol=_MASS_EPS)
    if any(mass < 0 for mass in masses.values()):
        raise ValueError("逆变换出现负质量，当前逆组合没有得到合法的非负解")
    return masses


def _standard_rule(ev1: Evidence, ev2: Evidence, domain: str, mul: bool) -> Evidence:
    """在统一框架中应用标准变换，避免显式求逆。

    Args:
        ev1: 左侧集合证据。
        ev2: 右侧集合证据。
        domain: `commonality` 用于交，`implicability` 用于并。
        mul: `True` 组合，`False` 撤销。

    Returns:
        Evidence: 还原到质量域的正分量。

    Examples:
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> _standard_rule(source, source, 'commonality', True) == source
        True
    """
    frame = list(get_fod(ev1) | get_fod(ev2))
    with array_namespace():
        first = powerset_transform(mass_vector(ev1, frame), domain=domain)
        second = powerset_transform(mass_vector(ev2, frame), domain=domain)
        values = powerset_transform(_combine(first, second, mul), domain=domain, inverse=True)
        return _positive_masses(values, frame)


def matrix_rule(ev1, ev2, matrix, fod, mul=True, curItem=Element) -> Evidence:
    """用给定的变换矩阵组合两个 mass 函数。

    流程固定为四步：

    1. 向量化：整数 i 的二进制第 j 位为 1 表示第 i 个分量对应集合含 `fod[j]`，
       i = 0 对应空集，同一套编码用于 `ev1` 与 `ev2`；
    2. 正变换 `v1 = matrix · m1`、`v2 = matrix · m2`；
    3. 域内逐点运算 `v = v1 * v2`（`mul=True`）或 `v = v1 / v2`（`mul=False`）；
    4. 反变换 `m = matrix^{-1} · v`，只把 `m[i] > 0` 的分量写回 `Evidence`。

    Args:
        ev1 (Evidence): 第一个 mass 函数。
        ev2 (Evidence): 第二个 mass 函数，焦点元素需与 `ev1` 落在同一个 FoD 上。
        matrix (array): 形状为 `(2 ** n, 2 ** n)` 的可逆变换矩阵，通常由
            `get_qfrm` 或 `get_bfrm` 生成。
        fod (list): 有序的单元素列表，决定向量下标的编码顺序，长度 n 必须与
            `matrix` 规模匹配，必须覆盖全部焦元。
        mul (bool): `True` 时域内相乘（组合），`False` 时相除（逆组合）。
            默认为 `True`。
        curItem (callable): 仅为兼容签名保留，函数体未使用——输出元素固定由
            `Element` 构造。默认为 `Element`。

    Returns:
        Evidence: 组合结果。反变换后只保留大于 `_MASS_EPS` 的有限分量，
            冲突保留在空集分量上。不做归一化，质量之和未必为 1。

    Raises:
        ValueError: `mul=False` 且除数在域内某分量为 0、而被除数在同一分量上不为
            0 时，这对输入不可能由该组合规则产生，逆组合无定义，抛出并给分量下标。
            两者同为 0 的分量取 0 作为候选，若反演产生实质负质量也会报错。
        ValueError: 框架或矩阵大小错误，或求解结果非有限。奇异矩阵也可能直接
            触发后端的线性代数异常。

    Note:
        反变换结果理论上不应出现负质量，但浮点误差可能给出 -1e-16 量级的负值；
        绝对值小于等于 `_MASS_EPS` 的分量会被丢弃。更大的负值会报错，
        避免截断负数后增加总质量。

    Examples:
        >>> from dstz.math.matrix.const import get_qfrm
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> matrix_rule(source, source, get_qfrm(1), ['A']) == source
        True
    """
    with array_namespace() as arrays:
        transform = as_array(matrix)
        if transform.shape != (1 << len(fod),) * 2:
            raise ValueError("矩阵形状与辨识框架不匹配")
        first = transform @ mass_vector(ev1, fod)
        second = transform @ mass_vector(ev2, fod)
        return _positive_masses(arrays.linalg.solve(transform, _combine(first, second, mul)), fod)


def conjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用矩阵法实现交组合（QFRM）。

    FoD 取 `ev1` 与 `ev2` 单元素集合的并集，按位应用 QFRM。与
    `dstz.evpiece.dual.ds_rule` 不同，这里不做冲突归一化：冲突质量留在空集分量上
    原样返回。

    Args:
        ev1 (Evidence): 第一个 mass 函数。
        ev2 (Evidence): 第二个 mass 函数。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 交组合结果，只保留反变换后大于阈值的有限分量；冲突质量留在
            空集分量上，不做归一化。

    Examples:
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> conjunctive_rule(source, source) == source
        True
    """
    return _standard_rule(ev1, ev2, "commonality", True)


def de_conjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用矩阵法实现交组合的逆运算（QFRM 域内相除）。

    在公共函数域逐点相除。遇到 0/0 时因子不唯一，取 0 作为候选值。

    Args:
        ev1 (Evidence): 被除的 mass 函数。
        ev2 (Evidence): 作为除数的 mass 函数。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 逆组合结果，只保留反变换后大于阈值的有限分量。

    Raises:
        ValueError: `ev2` 在 commonality 域某分量为 0，而 `ev1` 在同一分量上不为
            0，或候选解反演后含超过容差的负质量。

    Examples:
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> de_conjunctive_rule(source, source) == source
        True
    """
    return _standard_rule(ev1, ev2, "commonality", False)


def disjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用矩阵法实现并组合（BFRM）。

    FoD 取 `ev1` 与 `ev2` 单元素集合的并集，在子集和域逐点相乘后反变换。
    不做归一化。

    Args:
        ev1 (Evidence): 第一个 mass 函数。
        ev2 (Evidence): 第二个 mass 函数。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 并组合结果，只保留反变换后大于阈值的有限分量；冲突质量留在空集
        分量上，不做归一化。

    Examples:
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> disjunctive_rule(source, source) == source
        True
    """
    return _standard_rule(ev1, ev2, "implicability", True)


def de_disjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    """用矩阵法实现并组合的逆运算（BFRM 域内相除）。

    在子集和域逐点相除。遇到 0/0 时因子不唯一，取 0 作为候选值。

    Args:
        ev1 (Evidence): 被除的 mass 函数。
        ev2 (Evidence): 作为除数的 mass 函数。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 逆组合结果，只保留反变换后大于阈值的有限分量。

    Raises:
        ValueError: 非零数除以零，或候选解反演后含超过容差的负质量。

    Examples:
        >>> source = Evidence({Element({'A'}): 1.0})
        >>> de_disjunctive_rule(source, source) == source
        True
    """
    return _standard_rule(ev1, ev2, "implicability", False)
