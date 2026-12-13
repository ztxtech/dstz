"""广义贝叶斯与独立有放回抽样。

数学依据为 Smets（1993）《Belief functions: The disjunctive rule of
combination and the generalized Bayesian theorem》。行为参照 reineking/pyds
提交 30d669c5826366031ae820623e18f0546a3fa3d6 的 pyds.py 中 MassFunction.gbt、
sample、combine_conjunctive 和 from_samples 的 IDM 估计。
本模块使用本地随机数生成器，要求输入证据总质量为一，允许空集有质量。
"""

import math
import operator
import random
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping
from numbers import Real
from typing import Optional, Union

from dstz.core.atom import Element, atom_set
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set

Likelihoods = Union[Mapping, Iterable[tuple]]
"""条件似然的输入类型。接受映射或由 `(单假设, 似然)` 组成的可迭代对象。"""

Seed = Optional[int]
"""随机种子的输入类型。整数可复现抽样，`None` 表示自动初始化。"""


def _probability(value: Real) -> float:
    """检查似然或质量的范围。

    Usage:
        检查外部表格中的似然数值

        在抽样前先确认输入是零到一之间的数值，百分数应先除以一百。
        例中整数 1 转成浮点数 1.0，表示必然入选。布尔标记即使看起来等同于 1，
        也要先确认其含义，不能直接作为概率传入。

    Args:
        value (Real): 闭区间 `[0, 1]` 内的有限实数，不接受布尔值。

    Returns:
        float: 闭区间 [0, 1] 内的概率。

    Raises:
        TypeError: 输入为布尔值或非实数。
        ValueError: 输入越界或非有限。

    References:
        本包 `dstz/evpiece/sampling.py @ v0.0.8` 的 `_split_likelihoods` 和 `_population`
        共用此检查，防止非法似然或质量进入抽样。

    Examples:
        >>> from dstz.evpiece.sampling import _probability
        >>> _probability(1)
        1.0
    """
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError('概率必须是实数')
    if value < 0 or not value <= 1:
        raise ValueError('概率必须在 [0, 1] 内')
    return float(value)


def _split_likelihoods(
    likelihoods: Likelihoods, normalize: bool
) -> tuple[set, list[tuple[set, float]]]:
    r"""按似然把假设分为必选项和待抽样项，跳过不可能的假设。

    设第 $i$ 个假设为 $a_i$，似然为 $p_i$。待抽样项保持输入顺序。

    $$
    C=\{a_i:p_i=1\},\qquad U=[(\{a_i\},p_i):0<p_i<1]
    $$

    Usage:
        找出哪些假设需要随机抽取

        先把每个假设及其条件似然列一次，再决定是否只关心非空结果。
        例中甲必选、乙不可能入选，所以第一项只有甲，第二项是空列表，
        后续无须再抽取其他假设。若所有似然都为零，只有保留空集时才能继续。

    Args:
        likelihoods (Likelihoods): 单假设到似然的映射或二元组序列。假设须唯一，
            字符串视为整体。似然须为 $[0,1]$ 内的实数，不接受布尔值。
        normalize (bool): `True` 要求至少一项似然为正，`False` 允许全零或空输入。

    Returns:
        tuple[set, list[tuple[set, float]]]: 必选集合及按输入顺序排列的不确定单例和概率。

    Raises:
        TypeError: 参数类型错误。
        ValueError: 假设重复或非单例、似然越界或要求归一化但无正似然。

    References:
        Smets（1993），DOI 10.1016/0888-613X(93)90005-X。
        本包 `dstz/evpiece/sampling.py @ v0.0.8` 先分离确定项，减少枚举和抽样次数。

    Examples:
        >>> from dstz.evpiece.sampling import _split_likelihoods
        >>> _split_likelihoods({'甲': 1, '乙': 0}, True)
        ({'甲'}, [])
    """
    if not isinstance(normalize, bool):
        raise TypeError('normalize 必须为布尔值')
    pairs = likelihoods.items() if isinstance(likelihoods, Mapping) else likelihoods
    seen = set()
    certain = set()
    uncertain = []
    for key, value in pairs:
        atoms = atom_set(key.value if isinstance(key, Element) else key)
        if len(atoms) != 1 or seen & atoms:
            raise ValueError('每个单假设只能出现一次')
        seen.update(atoms)
        probability = _probability(value)
        if probability == 1:
            certain.update(atoms)
        elif probability > 0:
            uncertain.append((atoms, probability))
    if normalize and not certain and not uncertain:
        raise ValueError('全部质量落在空集，无法归一化')
    return certain, uncertain


def generalized_bayes(likelihoods: Likelihoods, *, normalize: bool = True) -> Evidence:
    r"""按广义贝叶斯定理枚举焦元，集合内乘似然，集合外乘一减似然。

    设 $p_a$ 是假设 $a$ 的条件似然，$\Omega$ 是输入中的全部假设。

    $$
    u(A)=\prod_{a\in A}p_a\prod_{a\in\Omega\setminus A}(1-p_a)
    $$

    要求归一化时，仅对非空集合返回下式。

    $$
    m(A)=\frac{u(A)}{\sum_{B\ne\varnothing}u(B)}
    $$

    Usage:
        用观测的条件似然推算各集合质量

        为每个假设填写观测在该假设下的似然，各项不用加到 1。
        例中甲必选，乙有 0.2 的机会加入，因此只有甲的集合得到 0.8。
        第二例关闭归一化后能读到空集的 0.75，适合检查所有假设都落选的可能性。

    Args:
        likelihoods (Likelihoods): 单假设到条件似然的映射或二元组序列，字符串视为整体。
            假设不可重复，似然须为 $[0,1]$ 内的非布尔实数。
        normalize (bool): 默认 `True`，按非空事件归一化。`False` 保留空集质量。

    Returns:
        Evidence: 以集合为焦元的精确质量分布，仅枚举不确定假设的组合。

    Raises:
        TypeError: 参数类型错误。
        ValueError: 假设重复或非单例、似然越界或全部质量落在空集且要求归一化。

    References:
        Smets（1993），DOI 10.1016/0888-613X(93)90005-X。
        本包对非空质量直接求和，避免从 1 中减去接近 1 的空集质量。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.evpiece.sampling import generalized_bayes
        >>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
        0.8
        >>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
        0.75
    """
    certain, uncertain = _split_likelihoods(likelihoods, normalize)
    masses = {frozenset(certain): 1.0}
    for atoms, probability in uncertain:
        masses = {
            target: weight
            for focal, mass in masses.items()
            for target, weight in ((focal, mass * (1 - probability)),
                                   (focal | atoms, mass * probability))
            if weight > 0
        }
    if normalize:
        masses.pop(frozenset(), None)
    total = math.fsum(masses.values()) if normalize else 1.0
    return Evidence({Element(set(key)): mass / total for key, mass in masses.items()})


def _population(ev: Evidence) -> tuple[list[frozenset], list[float]]:
    """提取正质量焦元和对应权重。

    Usage:
        核对抽样候选与权重是否对应

        抽样结果异常时，检查每个正质量焦元和权重是否出现在两个列表的相同位置。
        例中只有甲一个候选，第二个列表只含 1.0，所有抽样都应命中甲。
        如果要重排候选，应把对应权重一起移动。

    Args:
        ev (Evidence): 集合或标量单点证据，质量在 `[0, 1]` 内且总和为 1，允许空集。

    Returns:
        tuple[list[frozenset], list[float]]: 按输入顺序排列的不可变焦元列表及其正权重列表。

    Raises:
        TypeError: 输入不是证据或包含排列焦元等非法类型。
        ValueError: 质量越界或总和不为一。

    References:
        本包 `dstz/evpiece/sampling.py @ v0.0.8` 的 `sample_focals` 和
        `monte_carlo_conjunctive` 共享同序列表，用不可变集合统计交集次数。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.sampling import _population
        >>> _population(Evidence({Element('甲'): 1.0}))[1]
        [1.0]
    """
    if not isinstance(ev, Evidence):
        raise TypeError('输入必须为 Evidence')
    focals = []
    weights = []
    for key, mass in ev.items():
        atoms = focal_set(key.value)
        if _probability(mass) > 0:
            focals.append(frozenset(atoms))
            weights.append(mass)
    if not math.isclose(math.fsum(weights), 1.0, rel_tol=1e-12):
        raise ValueError('证据总质量必须为一')
    return focals, weights


def _generator(count: int, seed: Seed) -> random.Random:
    """校验抽样参数并创建独立随机数生成器。

    Usage:
        为一次抽样实验准备独立随机数源

        探索性试验可让系统自动初始化种子，复现实验则应固定整数种子和候选顺序。
        例中 True 表明已经得到独立生成器，还没有抽出样本。
        一轮实验内连续取样应复用这个生成器，每次用同一种子重建会重放开头的序列。

    Args:
        count (int): 正整数样本数，只接受内置 `int`。
        seed (Seed): 内置整数种子，`None` 表示自动初始化，不接受布尔值。

    Returns:
        random.Random: 本次调用独享的生成器。

    Raises:
        TypeError: 数量或种子类型错误。
        ValueError: 数量非正。

    References:
        本包 `dstz/evpiece/sampling.py @ v0.0.8` 为每次抽样创建独立的
        [random.Random](https://docs.python.org/3/library/random.html#random.Random)，
        避免改变全局生成器状态。

    Examples:
        >>> import random
        >>> from dstz.evpiece.sampling import _generator
        >>> isinstance(_generator(1, None), random.Random)
        True
    """
    if type(count) is not int or (seed is not None and type(seed) is not int):
        raise TypeError('样本数和指定的种子必须为整数')
    if count <= 0:
        raise ValueError('样本数必须为正')
    return random.Random(seed)


def monte_carlo_bayes(
    likelihoods: Likelihoods, count: int, *, normalize: bool = True, seed: Seed = None,
) -> Evidence:
    r"""直接抽取广义贝叶斯焦元，用出现频率估计质量。

    原始抽样中各假设独立地以似然 $p_i$ 入选。归一化且没有必选项时，令
    $q_{n+1}=0$，从第 $n$ 项反推第 $i$ 项及其后至少命中一次的概率。

    $$
    q_i=p_i+(1-p_i)q_{i+1}
    $$

    首次命中前按 $p_i/q_i$ 抽取，之后恢复原概率。每次扫描一遍不确定项。
    用 $N$ 次抽样中集合 $A$ 的出现次数 $N_A$ 估计质量。

    $$
    \widehat m(A)=N_A/N
    $$

    Usage:
        在非空事件很少时直接抽取有效样本

        只关心至少一个假设成立的情况时，保留默认归一化设置，并记录样本数和种子。
        示例中甲的原始似然极小，但它是唯一可能入选的假设，十次有效抽样都得到甲，
        所以条件频率为 1.0。要估计所有假设都落选的频率，应关闭归一化。

    Args:
        likelihoods (Likelihoods): 单假设到似然的映射或二元组序列，字符串视为整体。
            假设不可重复，似然须为 $[0,1]$ 内的非布尔实数。
        count (int): 正整数样本数，只接受内置 `int`。
        normalize (bool): 默认 `True`，仅抽非空集合。`False` 保留空集频率。
        seed (Seed): 本地整数种子，默认 `None` 自动初始化，不接受布尔值。

    Returns:
        Evidence: 抽到的集合焦元及其经验质量。

    Raises:
        TypeError: 参数类型错误。
        ValueError: 样本数非正、假设重复或非单例、似然越界或无法归一化。

    References:
        Smets（1993），DOI 10.1016/0888-613X(93)90005-X。
        参照 [pyds 0.7 的 MassFunction.gbt](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)。
        反向递推是本包为极小似然采用的数值处理。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.evpiece.sampling import monte_carlo_bayes
        >>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
        1.0
    """
    rng = _generator(count, seed)
    certain, uncertain = _split_likelihoods(likelihoods, normalize)
    conditional = []
    if normalize and not certain:
        nonempty = 0.0
        for _, probability in reversed(uncertain):
            nonempty = probability + (1 - probability) * nonempty
            conditional.append(probability / nonempty)
        conditional.reverse()

    hits = Counter()
    for _ in range(count):
        focal = certain.copy()
        for index, (atoms, probability) in enumerate(uncertain):
            if conditional and not focal:
                probability = conditional[index]
            if rng.random() < probability:
                focal.update(atoms)
        hits[frozenset(focal)] += 1
    return Evidence({Element(set(key)): frequency / count for key, frequency in hits.items()})


def sample_focals(ev: Evidence, count: int, *, seed: Seed = None,
                  quantization: bool = False) -> list[Element]:
    r"""按质量抽取焦元，或按期望次数的最大余数分配样本。

    设样本数为 $N$。按次数分配时，先给每个焦元 $\lfloor e_A\rfloor$ 个名额，
    再按 $e_A-\lfloor e_A\rfloor$ 从大到小补齐。

    $$
    e_A=N\frac{m(A)}{\sum_B m(B)}
    $$

    Usage:
        按目标比例生成一批焦元样本

        研究随机波动时用独立抽样，制作小批量演示数据时可按次数分配。
        第一例只有甲，抽到的集合与预期相同，所以输出 True。
        第二例给甲四分之三的质量，四个名额中恰有三个分给甲，随机种子只影响这一批的排列。

    Args:
        ev (Evidence): 集合或标量证据，质量非负、总和为 1，可含空集。
        count (int): 正整数样本数，只接受内置 `int`。
        seed (Seed): 本地整数种子，默认 `None` 自动初始化，不接受布尔值。
        quantization (bool): `False`（默认）独立有放回抽样。`True` 按比例分配整数次数，
            剩余名额按小数部分降序分配，平局按输入顺序处理，最后打乱次序。

    Returns:
        list[Element]: 长度为 `count` 的集合焦元副本列表，按抽取或打乱后的顺序排列。

    Raises:
        TypeError: 参数类型或焦元类型错误。
        ValueError: 样本数非正或质量无效。

    References:
        [pyds 0.7 的 MassFunction.sample](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)
        默认按次数分配。本包 `dstz/evpiece/sampling.py @ v0.0.8` 默认独立抽样。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.sampling import sample_focals
        >>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
        True
        >>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
        >>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
        3
    """
    rng = _generator(count, seed)
    focals, weights = _population(ev)
    if not isinstance(quantization, bool):
        raise TypeError("quantization 必须为布尔值")
    if not quantization:
        return [Element(set(focal)) for focal in rng.choices(focals, weights, k=count)]
    scale = count / math.fsum(weights)
    expected = [mass * scale for mass in weights]
    quotas = [math.floor(number) for number in expected]
    order = sorted(range(len(quotas)), key=lambda index: quotas[index] - expected[index])
    for index in order[:count - sum(quotas)]:
        quotas[index] += 1
    draws = [Element(set(focal)) for index, focal in enumerate(focals)
             for _ in range(quotas[index])]
    rng.shuffle(draws)
    return draws


def _conditional_hits(draws: list[frozenset], population: tuple,
                      rng: random.Random) -> dict[frozenset, float]:
    r"""对已抽到的左焦元按右侧相容质量加权，返回非空交集的加权计数。

    每个不同的左焦元 $A$ 只扫描一次右侧。令
    $\operatorname{Pl}_2(A)=\sum_{A\cap B\ne\varnothing}m_2(B)$。
    跳过相容质量为零的组，其他组按下式抽右焦元，并给交集增加权重 $\operatorname{Pl}_2(A)$。

    $$
    P(B\mid A,\ A\cap B\ne\varnothing)=\frac{m_2(B)}{\operatorname{Pl}_2(A)},
    \qquad A\cap B\ne\varnothing
    $$

    Usage:
        检查条件抽样中每次命中的贡献

        对一批已经抽出的左焦元，准备右侧的候选和对应权重，只从相容项中选择。
        示例两侧都只有红色，相容质量为 1.0，所以一次命中的加权次数也是 1.0。
        若右侧只有部分质量与左侧相容，每次命中的贡献就会小于 1，最后还要统一归一化。

    Args:
        draws (list[frozenset]): 第一源独立抽出的焦元，可重复。
        population (tuple): `_population` 返回的第二源焦元列表及等长的正权重列表。
        rng (random.Random): 调用方提供的随机数生成器，抽样会推进其状态。

    Returns:
        dict[frozenset, float]: 非空交集到未归一化加权次数的映射，无命中时为空。

    References:
        对照 [pyds 0.7 的 MassFunction._combine_importance_sampling](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)。
        本包按左焦元分组，直接在相容的右焦元中有放回抽样。

    Examples:
        >>> import random
        >>> from dstz.evpiece.sampling import _conditional_hits
        >>> focal = frozenset({"red"})
        >>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
        1.0
    """
    focals, weights = population
    hits = defaultdict(float)
    for left, count in Counter(draws).items():
        indices = [index for index, right in enumerate(focals) if not left.isdisjoint(right)]
        if not indices:
            continue
        compatible = [weights[index] for index in indices]
        plausibility = math.fsum(compatible)
        selected = Counter(rng.choices(indices, compatible, k=count))
        for index, frequency in selected.items():
            hits[left & focals[index]] += plausibility * frequency
    return hits


def monte_carlo_conjunctive(
    ev1: Evidence, ev2: Evidence, count: int, *, normalize: bool = False,
    seed: Seed = None, importance_sampling: bool = False,
) -> Evidence:
    r"""用独立抽样估计合取，或用条件重要性抽样估计归一化结果。

    设 $A_i,B_i$ 是第 $i$ 对样本。独立抽样取 $w_i=1$。条件抽样仅从与
    $A_i$ 相交的右焦元中抽取 $B_i$，取 $w_i=\operatorname{Pl}_2(A_i)$，
    没有相容项时跳过该次抽样。

    $$
    H(C)=\sum_i w_i\mathbf{1}_{A_i\cap B_i=C}
    $$

    原始模式返回 $H(C)/N$。归一化模式对非空交集返回

    $$
    \widehat m(C)=\frac{H(C)}{\sum_{D\ne\varnothing}H(D)}
    $$

    Usage:
        用有限次抽样估计两份报告的交集

        想同时估计冲突比例时，使用默认的独立抽样并保留空集。
        例中两份报告都只支持甲，两对样本的交集都是甲，所以经验质量为 1.0。
        若相容样本很少且只需归一化结果，可同时开启归一化和重要性抽样。

    Args:
        ev1 (Evidence): 第一条集合或标量证据，质量非负、总和为 1，允许空集。
        ev2 (Evidence): 第二条集合或标量证据，质量要求相同。
        count (int): 样本对数 $N$，只接受内置正整数。
        normalize (bool): 默认 `False`，保留空集频率。`True` 仅按非空交集计数归一化。
        seed (Seed): 本地整数种子，默认 `None` 自动初始化，不接受布尔值。
        importance_sampling (bool): `False`（默认）独立抽两源。`True` 需同时设
            `normalize=True`，按第二源与左焦元相容的条件抽样并以其 Pl 加权。

    Returns:
        Evidence: 经验质量，空集频率为一也可能只是未抽到非空交集。

    Raises:
        TypeError: 参数类型或焦元类型错误。
        ValueError: 数量、质量或模式组合无效，归一化时真实全冲突或未抽到相容对。

    References:
        Smets 与 Kennes（1994），DOI 10.1016/0004-3702(94)90026-4。
        参照 [pyds 0.7 的 MassFunction.combine_conjunctive](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)。
        本包默认保留冲突，且显式拒绝未归一化的条件抽样。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.sampling import monte_carlo_conjunctive
        >>> ev = Evidence({Element('甲'): 1.0})
        >>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
        1.0
    """
    if not isinstance(normalize, bool) or not isinstance(importance_sampling, bool):
        raise TypeError('normalize 和 importance_sampling 必须为布尔值')
    if importance_sampling and not normalize:
        raise ValueError("条件重要性抽样需要 normalize=True")
    rng = _generator(count, seed)
    left, right = _population(ev1), _population(ev2)
    draws1 = rng.choices(*left, k=count)
    if importance_sampling:
        hits = _conditional_hits(draws1, right, rng)
    else:
        draws2 = rng.choices(*right, k=count)
        hits = Counter(map(operator.and_, draws1, draws2))
    if normalize:
        hits.pop(frozenset(), None)
        if not hits:
            if set().union(*left[0]).isdisjoint(set().union(*right[0])):
                raise ValueError('两源完全冲突，无法归一化')
            raise ValueError('未抽到非空交集，请增加样本数')
    total = math.fsum(hits.values())
    return Evidence({Element(set(key)): frequency / total for key, frequency in hits.items()})


def from_histogram(counts: Mapping, *, strength: float = 1.0) -> Evidence:
    r"""用不精确 Dirichlet 模型从互斥类别计数构造单类和全集质量。

    设总数 $N=\sum_i n_i$，先验强度为 $s$。多类别时质量为

    $$
    m(\{i\})=\frac{n_i}{N+s},\qquad m(\Omega)=\frac{s}{N+s}
    $$

    取 $s=|\Omega|$ 时与均匀基率的 EDL 质量一致。

    Usage:
        从少量观测中保留尚未确定的质量

        先把所有可能的类别写入计数表，即使某个类别还没有出现。
        示例中观测到两次降雨、零次干燥，先验强度取 2，因此降雨得到 0.5，
        余下的 0.5 留在全集。若删掉干燥这一项，降雨就会和全集合并，结果变成 1.0。

    Args:
        counts (Mapping): 非空类别计数表，值须为内置非负整数，零计数类别也属于全集。
        strength (float): 有限非负先验强度，默认 `1.0`。取 0 时返回经验频率，
            这时至少需要一次观测。

    Returns:
        Evidence: 集合焦元上的归一化质量。只有一个类别时合并单类与全集。

    Raises:
        ValueError: 框架为空、计数或强度非法，或无观测且先验强度为零。

    References:
        Walley（1996），Inferences from Multinomial Data: Learning About a Bag
        of Marbles，DOI 10.1111/j.2517-6161.1996.tb02065.x。
        计数到集合质量的表示参照 pyds 0.7 的 `MassFunction.from_samples` 的 `idm` 选项。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.evpiece.sampling import from_histogram
        >>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
        0.5
    """
    if not counts or any(type(value) is not int or value < 0 for value in counts.values()):
        raise ValueError("请提供非空的非负整数计数表")
    if not 0 <= strength < math.inf:
        raise ValueError("先验强度必须非负且有限")
    total = sum(counts.values()) + strength
    if total <= 0:
        raise ValueError("没有观测时需要正的先验强度")
    masses = Evidence({Element({atom}): count / total for atom, count in counts.items() if count})
    if strength:
        universe = Element(set(counts))
        masses[universe] = masses.get(universe, 0.0) + float(strength / total)
    return masses
