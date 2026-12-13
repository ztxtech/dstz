"""最大熵 mass 函数的构造。

按最大熵原则分配质量：每个焦点元素的质量正比于它"内部组合数"，再整体归一化。子集型
空间（DST）与排列型空间（RPS）只差在生成器上，因此这里用生成器注入的方式共用同一套
权重计算与归一化流程。
"""

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import simple_space, powerset
from dstz.element.permutation import permutation_set


def max_entropy_distribution(n, simple_generator, event_generator,
                             component_generator=set, condition_func=None) -> Evidence:
    r"""按内部状态数分配质量，使给定权重下的广义熵最大。

    设 $\mathcal E$ 为 `event_generator(simple_generator(n))` 生成的不同事件。
    对每个事件 $A$，先调用 `component_generator(A)`，再用 `event_generator`
    枚举内部状态。可用 `condition_func` 筛选内部状态，记最终数量为 $w_A$。
    零权重事件的质量固定为零，其余事件的熵和最优质量为

    $$
    H_w(m)=\sum_{A:m(A)>0}m(A)\log_2\frac{w_A}{m(A)}.
    $$

    $$
    m^*(A)=\frac{w_A}{\sum_{B\in\mathcal E}w_B}.
    $$

    Usage:
        按自定义事件规则构造最大熵基准

        先选原子空间，再决定事件是否区分顺序。示例用幂集生成两个单类和一个组合，共三个候选事件。
        两个单类内部各有一种状态，组合有三种，所以质量依次为 0.2、0.2 和 0.6。
        如果只想限制内部状态的计数范围，可以传入筛选函数，候选事件仍会保留。

    Args:
        n (int): 原子数，取值范围由 `simple_generator` 决定。
        simple_generator (Callable): 接收 `n`，生成原子空间，例如 `simple_space`。
        event_generator (Callable): 接收原子空间，返回 `Element` 或可包装为 `Element`
            的值组成的可迭代对象。内部状态经可选筛选后必须支持 `len()`。
        component_generator (Callable): 接收外层事件 `Element`，返回内部枚举所需的原子。
            默认 `set`，去重并忽略排列顺序。标量字符串事件迭代时不产生原子。
        condition_func (Callable | None): 接收整份内部状态集合并返回可计数的筛选结果，
            默认 `None`，不筛选。外层候选事件不受此参数影响。

    Returns:
        Evidence: 按候选事件首次出现顺序存储的 `Element` 到 `float` 的映射。
            空事件空间返回空映射。否则质量和为 1，保留质量为 `0.0` 的键。

    Raises:
        ZeroDivisionError: 事件空间非空但全部权重为零，无法归一化。
        TypeError: 候选事件不可迭代，或最终内部状态集合不支持 `len()`。

    References:
        Kang 与 Deng（2019），DOI 10.1109/ACCESS.2019.2937679。
        Deng 与 Deng（2022），DOI 10.1007/s00500-022-07351-x。
        本包 `dstz/math/stat/distribution.py @ v0.0.8` 将两种计数方式推广到自定义生成器。

    Examples:
        >>> from dstz.element.combination import powerset, simple_space
        >>> from dstz.math.stat.distribution import max_entropy_distribution
        >>> len(max_entropy_distribution(2, simple_space, powerset))
        3
        >>> ev = max_entropy_distribution(2, simple_space, powerset)
        >>> sorted(round(mass, 2) for mass in ev.values())
        [0.2, 0.2, 0.6]
    """
    res = Evidence()
    ss = simple_generator(n)
    # 物化成列表：下面要遍历两次，若传入的是一次性生成器，第二次会拿到空序列
    es = list(event_generator(ss))

    for element in es:
        # 生成器可能直接给 Element，也可能给裸取值（如无权重的原始元组）
        item = element if isinstance(element, Element) else Element(element)
        count = len(condition_func(event_generator(component_generator(item)))) \
            if condition_func else len(event_generator(component_generator(item)))
        res[item] = float(count)

    states = sum(res.values())
    for item in res:
        res[item] /= states

    return res


def max_deng_entropy_distribution(n) -> Evidence:
    r"""在全部非空子集上构造使 Deng 熵最大的质量分配。

    对含 $n$ 个原子的识别框架 $\Theta$，非空焦元 $A$ 的权重是其非空子集数。
    按基数求和可得总权重 $3^n-2^n$。

    $$
    m^*(A)=\frac{2^{|A|}-1}{3^n-2^n},\qquad \varnothing\ne A\subseteq\Theta.
    $$

    若 `temperature_transformation` 的输入覆盖所有非空子集且质量均为正，
    令 $t\to0$ 也得到此分布。

    Usage:
        给小规模识别框架计算邓熵上限

        要判断一份分布的邓熵离上限还有多远，先按相同的原子数构造基准，再用 deng_entropy 计算基准的熵。
        两个原子时，全集包含三个非空子集，因此获得 0.6 的质量，两个单类平分剩余的 0.4。
        原子数为零时返回空映射，比较前要先确认框架中有可选类别。

    Args:
        n (int): 原子数，通常为正。`simple_space` 从 `A` 起取连续字符，
            超过 26 后使用后续 Unicode 字符。

    Returns:
        Evidence: 以集合型 `Element` 为键、`float` 质量为值的映射。
            $n>0$ 时共 $2^n-1$ 项且质量和为 1，$n\le0$ 时返回空映射。

    Raises:
        ValueError: `simple_space` 生成的字符码位超出 Unicode 范围。

    References:
        Kang 与 Deng（2019），The Maximum Deng Entropy，DOI 10.1109/ACCESS.2019.2937679。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.distribution import max_deng_entropy_distribution
        >>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
        0.6
        >>> len(max_deng_entropy_distribution(0))
        0
    """
    return max_entropy_distribution(n, simple_space, powerset)


def max_rps_entropy_distribution(n) -> Evidence:
    r"""在所有非空排列上构造使 RPS 熵最大的质量分配。

    令 $\mathcal P_n$ 为从 $n$ 个原子中任选非空子集并排列得到的事件空间。
    长度为 $k$ 的排列按其原子可组成的全部非空排列数 $N(k)$ 加权。

    $$
    N(k)=\sum_{j=1}^k\frac{k!}{(k-j)!}.
    $$

    $$
    m^*(A)=\frac{N(|A|)}{\sum_{B\in\mathcal P_n}N(|B|)}.
    $$

    Usage:
        为有先后次序的事件建立最大熵参照

        比较排序结果的排列熵时，按可参与排序的原子数生成参照分布。
        下例中 A 在 B 前和 B 在 A 前各占 0.4，两个单元素排列各占 0.1。
        保留元组中的顺序再计算排列熵，转成集合会把相反次序合并。

    Args:
        n (int): 原子数，通常为正。从 `A` 起取连续字符，排列数随原子数快速增长。

    Returns:
        Evidence: 以元组型 `Element` 为键、`float` 质量为值的映射。
            $n>0$ 时共 $N(n)$ 项且质量和为 1，$n\le0$ 时返回空映射。

    Raises:
        ValueError: `simple_space` 生成的字符码位超出 Unicode 范围。

    References:
        Deng 与 Deng（2022），Maximum entropy of random permutation set，
        DOI 10.1007/s00500-022-07351-x。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.math.stat.distribution import max_rps_entropy_distribution
        >>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
        0.4
        >>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
        [0.1, 0.1, 0.4, 0.4]
    """
    return max_entropy_distribution(n, simple_space, permutation_set)
