r"""用矩阵变换合并两份证据，或从组合结果中撤回一个已知因子。

设 $m_1,m_2$ 是按同一框架编码的质量向量。合取取两个焦元的交集，析取取并集。
例如，两份证据分别把全部质量给 $\{A\}$ 和 $\{B\}$ 时，合取把质量给空集，
析取把质量给 $\{A,B\}$。两种运算都不做归一化。

**合取** `conjunctive_rule` 使用超集和矩阵 $M_Q$。每个分量统计包含给定集合的总质量。

$$
m_{\cap}=M_Q^{-1}\bigl((M_Qm_1)\odot(M_Qm_2)\bigr)
$$

**析取** `disjunctive_rule` 使用子集和矩阵 $M_B$。每个分量包含空集质量。

$$
m_{\cup}=M_B^{-1}\bigl((M_Bm_1)\odot(M_Bm_2)\bigr)
$$

**逆组合** 已知组合结果 $m_*$ 和第二份证据 $m_2$ 时，在原来的变换域中逐项相除。
下式中 $M$ 取对应的 $M_Q$ 或 $M_B$。符号 $\odot$ 表示逐项乘，$\oslash$ 表示逐项除。

$$
\widehat m_1=M^{-1}\bigl((Mm_*)\oslash(Mm_2)\bigr)
$$

变换后的除数含零时，组合可能已经丢失信息。两个分量都为零时，程序把该项设为零，
得到一个候选解。若分子非零而分母为零，或候选解含显著负质量，函数会报错。

标准规则通过快速 Möbius 变换计算。需要指定其他可逆矩阵时使用 `matrix_rule`。
"""

from typing import Any, Sequence

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.single import get_fod
from dstz.math.backend import array_namespace, as_array
from dstz.math.matrix.transforms import from_mass_vector, mass_vector, powerset_transform

_MASS_EPS = 1e-12


def _combine(first: Any, second: Any, mul: bool) -> Any:
    r"""在变换域内逐项相乘，或用逐项除法撤销已知因子。

    Usage:
        排查逆组合中的零分量

        调试 `matrix_rule` 时，先看变换后的两个数组。把已合成的值放在左边，
        已知因子放在右边，传 `False`。示例中第一项能算出 `0.5`，
        第二项两个数都是零，返回的零只是一个候选值。拿到原始证据时请直接调用对应的逆组合函数。

    Args:
        first: 当前后端的一维数组，逆组合时为变换后的组合结果。
        second: 同形数组，逆组合时为变换后的已知因子。
        mul: `True` 为合成，`False` 为撤销。撤销时约定 $0/0$ 取零。

    Returns:
        Any: 与输入同形的积或商，仍在变换域内。

    Raises:
        ValueError: 撤销时遇到非零分子和零分母。

    References:
        `dstz/math/matrix/dual.py @ v0.0.8` 中 `matrix_rule` 的零分量处理约定。

    Examples:
        >>> from dstz.math.backend import as_array
        >>> from dstz.math.matrix.dual import _combine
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

    Usage:
        判断反演结果能否作为质量分配

        检查反演结果时，传入原来的原子顺序。示例的两个位置分别代表空集和 `{'A'}`，
        返回的分布只保留了质量为 `1.0` 的后者。若负值超过容差，回头核对矩阵和已知因子，
        直接取绝对值会改变质量分配。

    Args:
        values: 逆变换所得的一维数组，长度为 `2**len(frame)`。
        frame: 编码时使用的有序原子序列，无重复项。

    Returns:
        Evidence: 只保留大于 `1e-12` 的质量，不重新归一化。

    Raises:
        ValueError: 质量小于 `-1e-12`、数值非有限，或向量与框架不匹配。

    References:
        `dstz/math/matrix/dual.py @ v0.0.8` 的舍入容差 `_MASS_EPS`，
        解码使用 `from_mass_vector`。

    Examples:
        >>> from dstz import Element
        >>> from dstz.math.matrix.dual import _positive_masses
        >>> _positive_masses([0, 1], ['A'])[Element({'A'})]
        1.0
    """
    masses = from_mass_vector(values, frame, atol=_MASS_EPS)
    if any(mass < 0 for mass in masses.values()):
        raise ValueError("逆变换出现负质量，当前逆组合没有得到合法的非负解")
    return masses


def _standard_rule(ev1: Evidence, ev2: Evidence, domain: str, mul: bool) -> Evidence:
    """在统一框架中应用标准变换，避免显式求逆。

    Usage:
        核对组合规则选用的变换

        调试标准规则时，先拿一份只支持 `A` 的证据做自检。合取要用 `commonality`
        并传 `True`，两次都确定为 `A`，结果应保持不变。处理业务数据时可直接用
        `conjunctive_rule` 或 `disjunctive_rule`，由它们选择变换。

    Args:
        ev1: 左侧集合证据，逆组合时传合成结果。
        ev2: 右侧集合证据，逆组合时传要撤回的因子。
        domain: `commonality` 用于交，`implicability` 用于并。
        mul: `True` 组合，`False` 撤销。

    Returns:
        Evidence: 在两个输入的联合框架上还原的质量，滤去绝对值不超过 `1e-12` 的分量。

    Raises:
        ValueError: 域名无效、逆组合无解或反演产生显著负质量或非有限值。

    References:
        Kennes 与 Smets，[Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.dual import _standard_rule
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
    r"""用指定的可逆矩阵合并两份证据或撤回第二份证据。

    记变换矩阵为 $M$。质量向量的下标 $i$ 对应一个子集，第 $j$ 位为 1
    表示该子集包含 `fod[j]`。下标 0 对应空集。两个向量使用同一套编码。
    先变换再逐项运算，最后求解线性方程组得到质量向量 $m$。

    $$
    Mm=\begin{cases}
    (Mm_1)\odot(Mm_2) & \text{mul = True}\\
    (Mm_1)\oslash(Mm_2) & \text{mul = False}
    \end{cases}
    $$

    Usage:
        用自选矩阵验证一条组合规则

        把矩阵的原子顺序原样传给 `fod`。示例用 `get_qfrm(2)` 验证合取，
        先读出冲突 `0.75` 和留给 `A` 的 `0.25`，再把结果放在第一位，设 `mul=False` 撤回第二份证据。
        第二份证据给全集保留了 `0.25`，所以每个超集和都大于零，撤回后可以找回第一份证据。
        若它只支持 `B`，合取后就无法区分第一份证据支持 `A` 还是空集。遇到 `0/0` 时只能得到候选解。

    Args:
        ev1 (Evidence): 第一份证据，撤回时传组合结果。
        ev2 (Evidence): 第二份证据，撤回时传已知因子。
        matrix (array): 形状为 `(2 ** n, 2 ** n)` 的可逆变换矩阵，通常由
            `get_qfrm` 或 `get_bfrm` 生成。
        fod (list): 有序的单元素列表，决定向量下标的编码顺序，长度 n 必须与
            `matrix` 规模匹配，必须覆盖全部焦元。
        mul (bool): `True` 时域内相乘（组合），`False` 时相除（逆组合）。
            默认为 `True`。
        curItem (callable): 默认为 `Element`。兼容旧调用，改变它不影响输出焦元的类型。

    Returns:
        Evidence: 组合或撤回的结果。只保留大于 `1e-12` 的有限分量，
            包括符合条件的空集质量。使用自定义矩阵时总质量未必为 1。

    Raises:
        ValueError: `mul=False` 且除数在域内某分量为 0、而被除数在同一分量上不为
            0 时，这对输入不可能由该组合规则产生，逆组合无定义，抛出并给分量下标。
            两者同为 0 的分量取 0 作为候选，若反演产生实质负质量也会报错。
        ValueError: 框架或矩阵大小错误，或求解结果非有限。奇异矩阵也可能直接
            触发后端的线性代数异常。

    References:
        Smets（2002），[The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X(02)00066-X)。
        自定义矩阵及零分量的处理是本包的接口约定。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.const import get_qfrm
        >>> from dstz.math.matrix.dual import matrix_rule
        >>> first = Evidence({Element({'A'}): 1.0})
        >>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
        >>> matrix, frame = get_qfrm(2), ['A', 'B']
        >>> result = matrix_rule(first, second, matrix, frame)
        >>> result[Element(set())], result[Element({'A'})]
        (0.75, 0.25)
        >>> matrix_rule(result, second, matrix, frame, mul=False) == first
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
    r"""按交集合并证据，保留空集上的冲突质量。

    对每个集合 $A$，把交集恰好为 $A$ 的焦元对的质量乘积相加。
    实现时在超集和域逐项相乘，再用 Möbius 逆变换恢复质量。

    $$
    m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C)
    $$

    Usage:
        保留两台设备的分歧

        两台设备独立判断同一目标时，可以先算合取，查看有多少证据互相矛盾。
        示例中第一台只支持 `A`，第二台把 `0.75` 给了 `B`，其余部分允许 `A` 或 `B`。
        结果中空集的 `0.75` 就是冲突，留给 `A` 的质量为 `0.25`。
        需要进一步按非空质量归一化时，再考虑 `dstz.ds_rule`。

    Args:
        ev1 (Evidence): 第一份集合证据。
        ev2 (Evidence): 第二份集合证据，两者的原子并集确定计算框架。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 质量大于 `1e-12` 的交集及其质量，不做冲突归一化。

    References:
        Smets（2002），[The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X(02)00066-X)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.dual import conjunctive_rule
        >>> first = Evidence({Element({'A'}): 1.0})
        >>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
        >>> result = conjunctive_rule(first, second)
        >>> result[Element(set())], result[Element({'A'})]
        (0.75, 0.25)
    """
    return _standard_rule(ev1, ev2, "commonality", True)


def de_conjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""从未归一化的合取结果中撤回一份已知证据。

    对超集和 $q(A)=\sum_{B\supseteq A}m(B)$，先在分母非零的位置求商，再反演。
    若分子、分母都为零，商取零。此时原始证据可能不唯一。

    $$
    \widehat q_1(A)=\frac{q_{\cap}(A)}{q_2(A)}
    $$

    Usage:
        从合取结果中撤回一台设备

        设备需要重新标定时，可以先移除它之前贡献的证据。把保留了冲突的合取结果传给
        `ev1`，原设备的证据传给 `ev2`。示例恢复出另一台设备对 `A` 的质量为 `1.0`。
        这里 `ev2` 给全集分配了 `0.25`，每个超集和都非零。若某个超集和为零，
        即使保留了冲突，也可能有多份证据产生同一结果。若只保存了归一化结果，原来的冲突量
        已经丢失。这两种情况都建议从原始数据重新计算。

    Args:
        ev1 (Evidence): `conjunctive_rule` 的结果，须保留空集质量。
        ev2 (Evidence): 已参与合取、现在要撤回的证据。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 另一份证据的候选解，只保留大于 `1e-12` 的有限质量。

    Raises:
        ValueError: `ev2` 在 commonality 域某分量为 0，而 `ev1` 在同一分量上不为
            0，或候选解反演后含超过容差的负质量。

    References:
        由 [Smets（2002）的矩阵合取公式](https://doi.org/10.1016/S0888-613X(02)00066-X)逐项解出因子。
        零除零取零是本包的约定。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.dual import de_conjunctive_rule
        >>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
        >>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
        >>> de_conjunctive_rule(combined, known)[Element({'A'})]
        1.0
    """
    return _standard_rule(ev1, ev2, "commonality", False)


def disjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""按并集合并证据，把每对焦元的质量乘积交给它们的并集。

    在子集和域逐项相乘，再反演得到每个集合 $A$ 的质量。
    只有两个焦元都为空集时，并集才是空集。

    $$
    m_{\cup}(A)=\sum_{B\cup C=A}m_1(B)m_2(C)
    $$

    Usage:
        汇总至少一台设备支持的候选项

        当你只能确定至少一台设备可靠，又无法判断是哪一台时，可以保留两边给出的候选。
        示例中第一台只选 `A`，第二台选 `B` 或者允许两者。合并后 `{'A', 'B'}` 的质量为 `1.0`，
        表示还无法区分这两个候选，不能据此断言它们各占一半。

    Args:
        ev1 (Evidence): 第一份集合证据。
        ev2 (Evidence): 第二份集合证据，两者的原子并集确定计算框架。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 质量大于 `1e-12` 的并集及其质量，不做归一化。

    References:
        Smets（1993），[Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X(93)90005-X)。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.dual import disjunctive_rule
        >>> first = Evidence({Element({'A'}): 1.0})
        >>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
        >>> disjunctive_rule(first, second)[Element({'A', 'B'})]
        1.0
    """
    return _standard_rule(ev1, ev2, "implicability", True)


def de_disjunctive_rule(ev1, ev2, curItem=Element) -> Evidence:
    r"""从析取结果中撤回一份已知证据。

    对含空集质量的子集和 $b(A)=\sum_{B\subseteq A}m(B)$，在分母非零的位置求商。
    若分子、分母都为零，商取零。此时原始证据可能不唯一。

    $$
    \widehat b_1(A)=\frac{b_{\cup}(A)}{b_2(A)}
    $$

    Usage:
        从候选并集中还原另一份证据

        已知某个来源的原始分配和两者的析取结果时，按“结果、已知来源”的顺序传入。
        示例中已知来源有 `0.25` 的空集质量，保留了辨别另一份证据所需的信息，
        因而可以恢复出 `A` 的质量为 `1.0`。若已知来源的子集和含零，最好同时保留原始记录。

    Args:
        ev1 (Evidence): `disjunctive_rule` 的组合结果。
        ev2 (Evidence): 已参与析取、现在要撤回的证据。
        curItem (callable): 仅为兼容签名保留，未向下传递。默认为 `Element`。

    Returns:
        Evidence: 另一份证据的候选解，只保留大于 `1e-12` 的有限质量。

    Raises:
        ValueError: 非零数除以零，或候选解反演后含超过容差的负质量。

    References:
        由 [Smets（2002）的矩阵析取公式](https://doi.org/10.1016/S0888-613X(02)00066-X)逐项解出因子。
        零除零取零是本包的约定。

    Examples:
        >>> from dstz import Element, Evidence
        >>> from dstz.math.matrix.dual import de_disjunctive_rule
        >>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
        >>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
        >>> de_disjunctive_rule(combined, known)[Element({'A'})]
        1.0
    """
    return _standard_rule(ev1, ev2, "implicability", False)
