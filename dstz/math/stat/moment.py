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
    r"""计算焦元取值函数以质量为权重的指定阶矩。

    设 $A$ 为焦元，$m(A)$ 为其质量，$r$ 为阶数，$a$ 为附加参数。
    每个条目都会调用一次 $f$，包括质量为零的条目。结果不除以总质量。

    $$
    M_r=\sum_A m(A)\,f(A,m(A),a)^r.
    $$

    Usage:
        计算信息量平方的加权平均值

        要让高信息量的焦元在统计中占更大比重，可以选信息量作为取值函数，把阶数设为 2。
        示例中三个焦元的信息量分别是 1、2 和 2，比特数平方后按质量加权得到 2.5。
        如果关心信息量围绕均值的波动，改用 information_var，它会先减去均值。

    Args:
        ev (Evidence): `Element` 到浮点质量的映射。作为期望时应非负且总和为 1。
        func (Callable): `func(element, mass, *args)`，返回可取幂的数值。
        order (int): 矩的阶数，通常为非负整数。实现不限制指数，按 Python 幂运算求值。
        *args (object): 原样转发给 `func` 的额外位置参数，可省略。

    Returns:
        float: 各焦元取值的加权幂和。空映射返回整数 `0`，其他情况由数值运算决定类型。

    Raises:
        ZeroDivisionError: 取值为 Python 数值零且指数为负。回调抛出的异常也会直接传出。

    References:
        `dstz/math/stat/moment.py @ v0.0.8` 的 `deng_entropy` 和
        `central_information_content` 共用离散加权求和，回调决定是否中心化。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import high_order_moment, information_content
        >>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
        >>> high_order_moment(ev, information_content, 2)
        2.5
        >>> high_order_moment({}, information_content, 1)
        0
    """
    res = 0
    for element, mass in ev.items():
        res += (func(element, mass, *args) ** order) * mass
    return res


def deng_entropy(ev) -> float:
    r"""计算质量分配的 Deng 熵。

    对焦元 $A$，$2^{|A|}-1$ 是其非空子集数。以质量 $m(A)$ 为权重，
    对 `information_content` 求一阶矩。所有焦元均为单原子时等于 Shannon 熵。

    $$
    E_d(m)=\sum_A m(A)\log_2\frac{2^{|A|}-1}{m(A)}.
    $$

    Usage:
        衡量候选类别尚未区分时的不确定性

        当一条记录只能确定类别在 A 和 B 之间时，把质量全部放到包含两者的集合上。
        这个集合有三个非空子集，因此即使只有一个焦元，邓熵仍约为 1.585 比特。
        输入前先删去零质量占位项，否则计算单个焦元的信息量时会报错。

    Args:
        ev (Evidence): 非空焦元到正质量的映射。通常总和为 1，实现不做归一化，
            需要调用方事先移除零质量项。

    Returns:
        float: Deng 熵，单位为 bit；`ev` 为空时返回整数 `0`（累加初始值）。

    Raises:
        ValueError: 某个焦点元素的质量不为正，或焦点元素为空集（内部状态数为 0）
            时，`information_content` 抛出的异常会原样传上来。

    References:
        Deng（2016），Deng entropy，DOI 10.1016/j.chaos.2016.07.014。
        对零质量项报错是本包 `information_content` 的约定。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import deng_entropy
        >>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
        1.585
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
    r"""按输入顺序逐项校验质量，仅产出正质量条目。

    每次迭代才检查当前质量是否在 $[0,1]$ 内，不检查总质量。
    筛选后的条目满足

    $$
    0<m(A)\le1.
    $$

    Usage:
        排查熵计算时被跳过的零质量条目

        调试统计函数时，遍历这个内部生成器，可以看到哪些条目会真正参与求和。
        例中 A 的质量为零，输出只剩质量为 1 的 B，空映射则没有任何输出项。
        检查整份数据时要遍历到底，后面条目的非法取值只有读到时才会报错。

    Args:
        ev (Evidence): `Element` 到浮点质量的映射，允许空集焦元。

    Returns:
        None: 调用得到 `Iterator[tuple]` 生成器，迭代结束时无额外返回值。

    Yields:
        tuple: 每个 `(element, mass)` 对，依次为原焦元和对应的正质量。

    Raises:
        ValueError: 遍历到超出闭区间 `[0, 1]` 的质量或 NaN。

    References:
        `dstz/math/stat/moment.py @ v0.0.8` 的 `shannon_entropy`、`nonspecificity`
        和 `rps_entropy` 共用此筛选，以免对零质量取对数或检查其焦元。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import _positive_items
        >>> ev = {Element('A'): 0.0, Element('B'): 1.0}
        >>> [(key.value, mass) for key, mass in _positive_items(ev)]
        [('B', 1.0)]
        >>> list(_positive_items({}))
        []
    """
    for element, mass in ev.items():
        if not 0 <= mass <= 1:
            raise ValueError(f"质量必须在 [0, 1] 内，实际为 {mass}")
        if mass:
            yield element, mass


def shannon_entropy(ev) -> float:
    r"""计算质量分布的 Shannon 熵，每个键（包括空集）各算一个类别。

    记键 $A$ 的质量为 $m(A)$。仅对正质量项求和，不计焦元内部的原子数。

    $$
    H(m)=-\sum_{A:m(A)>0}m(A)\log_2 m(A).
    $$

    Usage:
        比较质量在不同焦元之间的分散程度

        如果只关心质量分给了多少个不同的选项、分得是否均匀，就把每个选项作为一个键。
        下例两个单类各占一半，熵为 1 比特。
        如果把全部质量改放在包含两类的同一个集合上，这里只剩一个选项，熵会降为零。

    Args:
        ev (Evidence): 质量在 `[0, 1]` 内的分配，通常总和为 1，函数不做归一化。

    Returns:
        float: 以 bit 为单位的熵。没有正质量项时返回 `0.0`。

    Raises:
        ValueError: 质量不在 [0, 1] 内。

    References:
        Shannon（1948），A Mathematical Theory of Communication，
        DOI 10.1002/j.1538-7305.1948.tb01338.x。本包以焦元为类别。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import shannon_entropy
        >>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
        1.0
    """
    return math.fsum(-mass * math.log2(mass) for _, mass in _positive_items(ev))


def nonspecificity(ev) -> float:
    r"""计算质量加权的 Hartley 非特异性，衡量焦元内部的选择范围。

    令 $|A|$ 为焦元中不同原子的数量，单原子贡献为零。排列的顺序不影响基数。

    $$
    N(m)=\sum_{A:m(A)>0} m(A)\log_2 |A|.
    $$

    Usage:
        量化每条证据还留下多少选择

        当标注者只能给出一组备选标签时，把备选标签放在同一个集合里，保留这组标签的整体质量。
        例中全部质量都指向一个二选一的集合，非特异性为 1 比特。
        若拆成两个单类各占一半，每条证据都只留下一个选择，这项指标会变成零。

    Args:
        ev (Evidence): 质量在 `[0, 1]` 内的分配，正质量焦元须非空。
            通常质量和为 1，函数跳过零质量项，不做归一化。

    Returns:
        float: 非特异性，单位为 bit。没有正质量项时返回 `0.0`。

    Raises:
        ValueError: 质量不在 [0, 1] 内或空集质量为正。

    References:
        Dubois 与 Prade（1987），Properties of measures of information in evidence
        and possibility theories，DOI 10.1016/0165-0114(87)90088-1。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import nonspecificity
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
    r"""计算随机排列集的熵，对不同次序分别计权。

    长度为 $k$ 的排列 $A$ 含有 $k$ 个不同原子。从这些原子中任选非空子集
    并排列，所得状态数记为 $N(k)$。先选首元素，再接空序列或剩余原子的排列。

    $$
    N(0)=0,\qquad N(k)=\sum_{j=1}^k\frac{k!}{(k-j)!}=k[1+N(k-1)].
    $$

    $$
    H_{\mathrm{RPS}}(m)=\sum_{A:m(A)>0}m(A)\log_2\frac{N(|A|)}{m(A)}.
    $$

    Usage:
        评估排序证据中的不确定性

        记录排序结果时，用元组保存先后次序，并给相反的次序分别分配质量。
        例中全部质量落在 A 排在 B 前的元组上，这两个原子可组成两个单元素排列和两个完整排列。
        四种内部状态对应 2 比特，计算时无需手动把这一条记录拆成四条。

    Args:
        ev (Evidence): 质量在 `[0, 1]` 内的排列分配。用非空无重复元组表示排列，
            标量视为单原子。通常质量和为 1，函数跳过零质量项，不做归一化。

    Returns:
        float: RPS 熵，单位为 bit。没有正质量项时返回 `0.0`。

    Raises:
        ValueError: 质量不在 `[0, 1]` 内，或正质量焦元为空、正质量元组含重复原子。

    References:
        Chen 与 Deng（2023），Entropy of Random Permutation Set，
        DOI 10.1080/03610926.2023.2173975。递推计数避免显式生成排列。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import rps_entropy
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
    r"""计算 Deng 信息量的二阶中心矩。

    令 $I(A)=\log_2((2^{|A|}-1)/m(A))$ 为焦元信息量，
    $E_d=\sum_A m(A)I(A)$ 为 Deng 熵。函数只计算一次中心 $E_d$。

    $$
    \operatorname{Var}_m(I)=\sum_A m(A)\bigl(I(A)-E_d\bigr)^2.
    $$

    结果不再除以总质量，只有质量和为 1 时才等于通常意义下的方差。

    Usage:
        检查不同焦元的信息量相差多大

        比较两份平均信息量相近的分布时，先确认各自质量和为 1，再对照信息量方差。
        例中三个单类的信息量为 1、2 和 2 比特，与加权均值 1.5 都相差半比特，因此方差为 0.25 平方比特。
        空映射也会返回零，所以看到零方差时要先确认输入中确实有数据。

    Args:
        ev (Evidence): 非空焦元到正质量的映射，计算前需移除零质量项。

    Returns:
        float: 信息量的二阶中心矩，单位为 bit²；`ev` 为空时返回整数 `0`（累加
            初始值）。

    Raises:
        ValueError: 质量不为正或焦点元素为空集时，`information_content` 抛出的
            异常会原样传上来。

    References:
        Deng（2016），Deng entropy，DOI 10.1016/j.chaos.2016.07.014。
        `dstz/math/stat/moment.py @ v0.0.8` 以该熵为均值计算加权平方偏差。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import information_var
        >>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
        >>> information_var(ev)
        0.25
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
    r"""根据焦元的质量和内部状态数计算信息量。

    令 $m(A)$ 为焦元 $A$ 的质量，$N(A)$ 为内部状态数。默认按 Deng 熵
    统计非空子集，直接计算 $N(A)=2^{|A|}-1$，不枚举子集。自定义生成器
    接收经 `atom_set` 去重后的原子集合，计算前已忽略排列顺序。

    $$
    I(A)=\log_2 N(A)-\log_2 m(A).
    $$

    Usage:
        比较单类事件和有序事件的信息量

        先确定要数哪些内部状态，再传入该焦元在原分布中的质量。
        质量同为 0.5，单类 A 只有一种内部状态，信息量为 1 比特。
        对有序的 A 和 B 选用排列生成器后，四种内部状态让信息量增至 3 比特，沿用默认幂集会少算一种次序。

    Args:
        element (Element): 焦元。标量或字符串视为单原子，默认要求焦元非空。
        mass (float): 焦元质量，通常在 `(0, 1]` 内，函数只检查非正值。
        event_generator (Callable): 接收 `component_generator` 的输出并返回支持
            `len()` 的内部状态集合，默认 `powerset`，排除空集。
        component_generator (Callable): 将原子集合转换成事件生成器的输入，默认 `set`。

    Returns:
        float: 信息量，单位为 bit。

    Raises:
        ValueError: `mass <= 0`，或内部状态数为 0。
        TypeError: 自定义事件生成器的结果不支持 `len()`。

    References:
        Deng（2016），Deng entropy，DOI 10.1016/j.chaos.2016.07.014。
        本包 `dstz/math/stat/moment.py @ v0.0.8` 允许调用方替换内部状态的计数方法。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import information_content
        >>> information_content(Element('A'), 0.5)
        1.0
        >>> from dstz.element.permutation import permutation_set
        >>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
        3.0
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
    r"""计算焦元信息量相对整个分布平均信息量的偏差。

    令 $I(A)=\log_2((2^{|A|}-1)/m(A))$。每次调用都根据 `ev` 计算
    Deng 熵作为中心。正值表示该焦元的信息量高于平均值。

    $$
    \Delta I(A)=I(A)-\sum_B m(B)I(B).
    $$

    Usage:
        找出信息量高于分布平均值的焦元

        从同一份质量分配中取出焦元和对应质量，并保留完整分布用于计算均值。
        只有一个单类时，偏差为零。第二个例子里 A 的信息量为 1 比特，低于均值 1.5，所以结果是负的 0.5 比特。
        若要挑出信息量高于平均水平的条目，保留偏差为正的焦元即可。

    Args:
        element (Element): 待查询的非空焦元，标量视为单原子。
        mass (float): 该焦元的正质量，通常取 `ev[element]`，函数不检查二者是否相等。
        ev (Evidence): 用来计算平均信息量的分布，焦元非空且各质量为正，
            通常质量和为 1，函数不做归一化。

    Returns:
        float: 中心化后的信息量，单位为 bit。

    Raises:
        ValueError: `mass` 或 `ev` 中某个质量不为正、或其中任一焦点元素为空集时，
            由 `information_content` 抛出。

    References:
        Deng（2016），Deng entropy，DOI 10.1016/j.chaos.2016.07.014。
        本包 `dstz/math/stat/moment.py @ v0.0.8` 以此熵中心化。
        若需要整个分布的方差，可用 `information_var` 复用同一个均值。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.moment import central_information_content
        >>> central_information_content(Element('A'), 1, {Element('A'): 1})
        0.0
        >>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
        >>> central_information_content(Element('A'), 0.5, ev)
        -0.5
    """
    center = high_order_moment(ev, information_content, 1)
    return information_content(element, mass) - center
