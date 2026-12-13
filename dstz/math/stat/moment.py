"""mass 函数上的高阶矩、Deng 熵与信息量。

这里把焦点元素的信息量 I(A) 当成随机变量、用 mass 作权重求各阶矩：一阶矩是 Deng
熵，二阶中心矩是 `information_var`。注意这些矩都不再除以总质量，按 `Evidence` 之和
为 1 的约定使用才是通常意义下的期望与方差。

参考文献：
    Shannon, A Mathematical Theory of Communication, DOI 10.1002/j.1538-7305.1948.tb01338.x。
    Dubois 与 Prade, Properties of measures of information in evidence and
    possibility theories, DOI 10.1016/0165-0114(87)90088-1。
    Deng, Deng entropy, DOI 10.1016/j.chaos.2016.07.014。
    Entropy of Random Permutation Set, DOI 10.1080/03610926.2023.2173975。
    Maximum entropy of random permutation set, DOI 10.1007/s00500-022-07351-x。
"""

import math
from typing import Callable, Iterator

from dstz.core.atom import atom_set
from dstz.element.combination import powerset


def high_order_moment(ev, func, order, *args) -> float:
    """计算以 mass 为权重的广义 `order` 阶矩。

        E[f ** order] = Σ_{A} m(A) * f(A, m(A), *args) ** order

    `func` 的签名必须与 `(element, mass, *args)` 一致：每次求值都会把焦点元素和它
    自己的质量一起传进去，所以 `func` 既可以是原始信息量，也可以是中心化后的量。

    Args:
        ev (Evidence): mass 函数，键为焦点元素。
        func (callable): 取值函数，签名为 `func(element, mass, *args)`，返回数值。
        order (int): 矩的阶数。
        *args (object): 原样转发给 `func` 的额外参数。

    Returns:
        float: 各焦点元素 `func` 取值的加权幂和；`ev` 为空时返回整数 `0`（累加
            初始值），否则返回累加结果的类型。

    Examples:
        >>> high_order_moment({}, information_content, 1)
        0
    """
    res = 0
    for element, mass in ev.items():
        res += (func(element, mass, *args) ** order) * mass
    return res


def deng_entropy(ev) -> float:
    """计算 mass 函数的 Deng 熵。

        E_d = Σ_{A} m(A) * log2((2 ** |A| - 1) / m(A))

    即焦点元素信息量 `information_content` 的一阶矩，用 mass 作权重取期望。

    Args:
        ev (Evidence): mass 函数。

    Returns:
        float: Deng 熵，单位为 bit；`ev` 为空时返回整数 `0`（累加初始值）。

    Raises:
        ValueError: 某个焦点元素的质量不为正，或焦点元素为空集（内部状态数为 0）
            时，`information_content` 抛出的异常会原样传上来。

    Examples:
        >>> deng_entropy({})
        0
    """
    return high_order_moment(ev, information_content, 1)


def _check_frame_size(n: int) -> None:
    """检查计算最大熵所需的原子数。

    Usage:
        检查最大熵的输入范围

        从数据中统计不同原子的数量后再计算上限。只有一个原子时仍有一种可行状态，
        空框架则没有可分配正质量的非空焦元。

    Args:
        n: 识别框架中的原子数。

    Returns:
        None: 原子数合法时直接返回。

    Raises:
        TypeError: 输入为布尔值或非整数。
        ValueError: 原子数小于 1。

    References:
        `dstz/element/combination.py @ v0.0.8` 的 `ternary_codes` 使用相同的正整数约定。

    Examples:
        >>> from dstz.math.stat.moment import _check_frame_size
        >>> _check_frame_size(1) is None
        True
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("原子数必须是整数")
    if n < 1:
        raise ValueError("原子数必须为正")


def max_deng_entropy(n: int) -> float:
    r"""计算含 $n$ 个原子的识别框架上可达到的最大 Deng 熵。

    每个非空集合 $A$ 对应 $2^{|A|}-1$ 个内部状态。总数等于至少有一位
    为半真的三值编码数。用整数直接计数，最后取对数。

    $$
    H_{d,\max}=\log_2\sum_{k=1}^n\binom{n}{k}(2^k-1)=\log_2(3^n-2^n).
    $$

    Usage:
        按原子数直接计算最大 Deng 熵

        要比较一份集合证据的熵和理论上限，传入整个框架的原子数。
        三个原子对应 19 个等质量状态。若还需要每个集合的最优质量，
        可在小框架上调用 `max_deng_entropy_distribution`。

    Args:
        n: 识别框架中的原子数，须为正整数。

    Returns:
        float: 全部非空子集均可参与分配时的最大熵，单位为 bit。

    Raises:
        TypeError: 输入为布尔值或非整数。
        ValueError: 原子数小于 1。

    References:
        Zhan、He 与 Deng（2026），[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913)，
        式 (15) 和表 3–4。

    Examples:
        >>> from dstz.math.stat.moment import max_deng_entropy
        >>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
        [0.0, 2.3219, 4.2479]
    """
    _check_frame_size(n)
    return math.log2(3**n - 2**n)


def _positive_items(ev) -> Iterator[tuple]:
    """略过零质量项，按输入顺序读取质量。

    Args:
        ev (Evidence): 不自动归一化的质量分配。

    Returns:
        None: 所有正质量项产出后结束。

    Yields:
        tuple: 每个焦元和它的正质量。

    Raises:
        ValueError: 质量不在闭区间 [0, 1] 内。

    Examples:
        >>> list(_positive_items({}))
        []
    """
    for element, mass in ev.items():
        if not 0 <= mass <= 1:
            raise ValueError(f"质量必须在 [0, 1] 内，实际为 {mass}")
        if mass:
            yield element, mass


def shannon_entropy(ev) -> float:
    """计算质量分布的 Shannon 熵，每个键（包括空集）视为独立类别。

    Args:
        ev (Evidence): 归一化质量分配，零质量项贡献为零。

    Returns:
        float: 以 bit 为单位的负质量对数加权和。

    Raises:
        ValueError: 质量不在 [0, 1] 内。

    Examples:
        >>> from dstz.core.atom import Element
        >>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
        1.0
    """
    return math.fsum(-mass * math.log2(mass) for _, mass in _positive_items(ev))


def nonspecificity(ev) -> float:
    """计算 Hartley 非特异性的质量加权和 Σ m(A) log₂|A|。

    Args:
        ev (Evidence): 归一化质量分配，零质量项贡献为零。

    Returns:
        float: 非特异性，单位为 bit。

    Raises:
        ValueError: 质量不在 [0, 1] 内或空集质量为正。

    Examples:
        >>> from dstz.core.atom import Element
        >>> nonspecificity({Element({'A', 'B'}): 1.0})
        1.0
    """
    total = 0.0
    for element, mass in _positive_items(ev):
        size = len(atom_set(element.value))
        if not size:
            raise ValueError("空集的非特异性无定义")
        total += mass * math.log2(size)
    return total


def _rps_state_count(size: int) -> int:
    r"""计算给定原子集合能组成的非空排列数。

    选定首个原子后，可直接结束，也可以从剩余原子中取一个非空排列。
    因此 $N(0)=0$，$N(k)=k[1+N(k-1)]$。

    Usage:
        核对一个排列焦元的内部状态数

        传入焦元中不同原子的数量。三个原子分别能组成 3 个单元素排列、
        6 个双元素排列和 6 个完整排列，合计 15 个。

    Args:
        size: 已由调用方核对的非负整数原子数。

    Returns:
        int: 所有长度的非空排列总数。

    References:
        Deng 与 Deng，[Maximum Entropy of Random Permutation Set](https://arxiv.org/abs/2203.11941v1)，
        定义 2.6 式 (8) 中的 $F(k)-1$。

    Examples:
        >>> from dstz.math.stat.moment import _rps_state_count
        >>> [_rps_state_count(k) for k in range(4)]
        [0, 1, 4, 15]
    """
    states = 0
    for length in range(1, size + 1):
        states = length * (states + 1)
    return states


def rps_entropy(ev) -> float:
    """计算排列熵 Σ m(A) log₂(N(|A|) / m(A))。

    长度为 k 的焦元包含 N(k) = Σ_{j=1}^k k!/(k-j)! 个非空子排列。
    先选首元素，再接空序列或剩余元素的非空子排列，得到递推式。

    Args:
        ev (Evidence): 排列质量分配。不同顺序分别计权，零质量项贡献为零。

    Returns:
        float: RPS 熵，单位为 bit。

    Raises:
        ValueError: 质量不在 [0, 1] 内，或正质量排列为空、含重复原子。

    Examples:
        >>> from dstz.core.atom import Element
        >>> rps_entropy({Element(('A', 'B')): 1.0})
        2.0
    """
    total = 0.0
    for element, mass in _positive_items(ev):
        size = len(atom_set(element.value))
        if not size or (isinstance(element.value, tuple) and len(element.value) != size):
            raise ValueError("排列必须非空且原子不能重复")
        states = _rps_state_count(size)
        total += mass * (math.log2(states) - math.log2(mass))
    return total


def max_rps_entropy(n: int) -> float:
    r"""计算含 $n$ 个原子的随机排列集的最大熵。

    长度为 $k$ 的排列有 $P(n,k)=n!/(n-k)!$ 个，每个排列有 $N(k)$ 个
    非空内部排列。将总数按长度展开为 $n[N(1)+(n-1)[N(2)+\cdots]]$，
    从最长的排列向前累加，每步只需用小整数乘除。

    $$
    H_{\mathrm{RPS},\max}=\log_2\sum_{k=1}^n P(n,k)N(k).
    $$

    Usage:
        计算保留排列次序时的熵上限

        输入可参与排序的原子总数。三个原子时，按长度分组的内部状态数合计为
        `3 × 1 + 6 × 4 + 6 × 15 = 117`。要查看每种次序的最优质量，
        可在小框架上调用 `max_rps_entropy_distribution`。

    Args:
        n: 识别框架中的原子数，须为正整数。

    Returns:
        float: 全部非空排列均可参与分配时的最大熵，单位为 bit。

    Raises:
        TypeError: 输入为布尔值或非整数。
        ValueError: 原子数小于 1。

    References:
        Deng 与 Deng，[Maximum Entropy of Random Permutation Set](https://arxiv.org/abs/2203.11941v1)，
        定理 4 式 (19) 和表 1。期刊 DOI 10.1007/s00500-022-07351-x。

    Examples:
        >>> from dstz.math.stat.moment import max_rps_entropy
        >>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
        [0.0, 3.3219, 6.8704]
    """
    _check_frame_size(n)
    states = _rps_state_count(n)
    total = 0
    for length in range(n, 0, -1):
        total = (n - length + 1) * (states + total)
        # 由 N(k) = k[1 + N(k-1)] 反求上一项，整除没有舍入误差。
        states = states // length - 1
    return math.log2(total)


def information_var(ev) -> float:
    """计算信息量的二阶中心矩。

        Var = Σ_{A} m(A) * (I(A) - E_d) ** 2

    其中 `E_d` 是 Deng 熵。得到的矩不再除以总质量 Σ m(A)，只有输入本身是归一化的
    mass 函数时才等同于通常意义下的方差。

    Args:
        ev (Evidence): mass 函数。

    Returns:
        float: 信息量的二阶中心矩，单位为 bit²；`ev` 为空时返回整数 `0`（累加
            初始值）。

    Raises:
        ValueError: 质量不为正或焦点元素为空集时，`information_content` 抛出的
            异常会原样传上来。

    Examples:
        >>> information_var({})
        0
    """
    center = deng_entropy(ev)
    return sum(
        mass * (information_content(element, mass) - center) ** 2
        for element, mass in ev.items()
    )


def information_content(
    element, mass, event_generator: Callable = powerset, component_generator: Callable = set
) -> float:
    """计算单个焦点元素的信息量。

        I(A) = -log2(m(A) / N(A)),
        其中 N(A) = len(event_generator(component_generator(A)))

    默认参数下 `N(A) = 2 ** |A| - 1`（非空子集个数），即 Deng 熵采用的信息量定义：
    焦距越大、质量越小，信息量越大。

    Args:
        element (Element): 焦点元素。
        mass (float): 该元素的质量，必须为正。
        event_generator: 把元素集合展开成内部状态的生成器，默认
            `powerset`。
        component_generator: 把原子集合规整成集合，默认 `set`。处理
            排列型元素时它起去掉顺序与重复的作用。

    Returns:
        float: 信息量，单位为 bit。

    Raises:
        ValueError: `mass <= 0`，或 `element` 的内部状态数为 0（空集焦点元素）时
            没有定义信息量，直接抛出并指明是哪种情况。

    Note:
        `element.value` 是标量时按单原子焦点元素处理，`N = 2 ** 1 - 1 = 1`，因此
        对贝叶斯 mass 函数（全部为单元素命题）`deng_entropy` 退化为香农熵。

    Examples:
        >>> from dstz.core.atom import Element
        >>> information_content(Element('A'), 0.5)
        1.0
    """
    if mass <= 0:
        raise ValueError(f"焦点元素 {element} 的质量必须为正，实际为 {mass}")
    atoms = atom_set(element.value)
    if event_generator is powerset and component_generator is set:
        states = (1 << len(atoms)) - 1
    else:
        states = len(event_generator(component_generator(atoms)))
    if states == 0:
        raise ValueError(
            f"焦点元素 {element} 的内部状态数为 0（空集占位），信息量无定义")
    return math.log2(states) - math.log2(mass)


def central_information_content(element, mass, ev) -> float:
    """计算焦点元素信息量相对整个分布的偏离量。

        ΔI(A) = I(A) - E_d

    减去的 `E_d` 是整条 mass 函数的 Deng 熵，即平均信息量。结果为正表示该元素比
    平均水平更"意外"。

    Args:
        element (Element): 焦点元素。
        mass (float): 该元素的质量。
        ev (Evidence): 用来计算平均信息量的整条 mass 函数。

    Returns:
        float: 中心化后的信息量，单位为 bit。

    Raises:
        ValueError: `mass` 或 `ev` 中某个质量不为正、或其中任一焦点元素为空集时，
            由 `information_content` 抛出。

    Note:
        单独调用时重新计算均值。计算整个分布的方差请用 information_var。

    Examples:
        >>> from dstz.core.atom import Element
        >>> central_information_content(Element('A'), 1, {Element('A'): 1})
        0.0
    """
    center = high_order_moment(ev, information_content, 1)
    return information_content(element, mass) - center
