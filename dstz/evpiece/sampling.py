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

    Args:
        value: 待检查的实数。

    Returns:
        float: 闭区间 [0, 1] 内的概率。

    Raises:
        TypeError: 输入为布尔值或非实数。
        ValueError: 输入越界或非有限。

    Examples:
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
    """校验单假设及似然，跳过不可能的假设。

    Args:
        likelihoods: 单假设到似然的映射或二元组序列。
        normalize: True 要求至少一项似然为正，False 允许全零。

    Returns:
        tuple[set, list[tuple[set, float]]]: 必选集合及按输入顺序排列的不确定单例和概率。

    Raises:
        TypeError: 参数类型错误。
        ValueError: 假设重复或非单例、似然越界或要求归一化但无正似然。

    Examples:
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
    """按广义贝叶斯定理枚举焦元，集合内乘似然，集合外乘一减似然。

    Args:
        likelihoods: 单假设到条件似然的映射或二元组序列，字符串视为整体。
        normalize: 默认 True，按非空事件归一化。False 保留空集质量。

    Returns:
        Evidence: 以集合为焦元的精确质量分布，仅枚举不确定假设的组合。

    Raises:
        TypeError: 参数类型错误。
        ValueError: 假设重复或非单例、似然越界或全部质量落在空集且要求归一化。

    Examples:
        >>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
        0.8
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

    Args:
        ev: 允许空集质量的证据。

    Returns:
        tuple[list[frozenset], list[float]]: 同序的焦元列表和权重列表。

    Raises:
        TypeError: 输入不是证据或包含排列焦元等非法类型。
        ValueError: 质量越界或总和不为一。

    Examples:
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

    Args:
        count: 正整数样本数。
        seed: 整数种子，None 表示自动初始化。

    Returns:
        random.Random: 本次调用独享的生成器。

    Raises:
        TypeError: 数量或种子类型错误。
        ValueError: 数量非正。

    Examples:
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
    """直接抽取广义贝叶斯焦元，用出现频率估计质量。

    依据 Smets（1993）及模块所列 reineking/pyds 的 MassFunction.gbt。
    各假设独立地以似然 pᵢ 入选。归一化且没有必选项时，令 qₙ = 0，
    用 `qᵢ = pᵢ + (1 - pᵢ) qᵢ₊₁` 反推剩余项至少命中一次的概率，
    避免上游扣除空集质量时的精度损失。首次命中前用 `pᵢ / qᵢ`，
    之后恢复原概率。每次抽样只扫描一遍不确定项。

    Args:
        likelihoods: 单假设到似然的映射或二元组序列，字符串视为整体。
        count: 正整数样本数。
        normalize: 默认 True，仅抽非空集合。False 保留空集频率。
        seed: 本地整数种子，默认 None 自动初始化。

    Returns:
        Evidence: 抽到的集合焦元及其经验质量。

    Raises:
        TypeError: 参数类型错误。
        ValueError: 样本数非正、假设重复或非单例、似然越界或无法归一化。

    Examples:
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
    """按质量抽取焦元，或按期望次数的最大余数分配样本。

    Args:
        ev: 总质量为一的证据，可含空集。
        count: 正整数样本数。
        seed: 本地整数种子，默认 None 自动初始化。
        quantization: `False`（默认）独立有放回抽样。`True` 按比例分配整数次数，
            剩余名额按小数部分降序分配，平局按输入顺序处理，最后打乱次序。

    Returns:
        list[Element]: 按抽取顺序排列的集合焦元副本。

    Raises:
        TypeError: 参数类型或焦元类型错误。
        ValueError: 样本数非正或质量无效。

    Examples:
        >>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
        True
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
    """对已抽到的左焦元按右侧相容质量加权，返回非空交集的加权计数。

    Args:
        draws: 第一源独立抽出的焦元。
        population: 第二源的焦元及同序权重列表。
        rng: 当前调用独享的随机数生成器。

    Returns:
        dict[frozenset, float]: 对每个左焦元 A，只抽与它相交的右焦元，样本权重为 `Pl₂(A)`。
            对相同 A 仅扫描一次第二源。无相容焦元时跳过该组。

    Examples:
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
    """用独立抽样估计合取，或用条件重要性抽样估计归一化结果。

    Args:
        ev1: 第一条总质量为一的证据。
        ev2: 第二条总质量为一的证据。
        count: 正整数样本对数。
        normalize: 默认 False，保留空集频率。True 仅按非空交集计数归一化。
        seed: 本地整数种子，默认 None 自动初始化。
        importance_sampling: `False`（默认）独立抽两源。`True` 需同时设
            `normalize=True`，按第二源与左焦元相容的条件抽样并以其 Pl 加权。

    Returns:
        Evidence: 经验质量，空集频率为一也可能只是未抽到非空交集。

    Raises:
        TypeError: 参数类型或焦元类型错误。
        ValueError: 数量、质量或模式组合无效，归一化时真实全冲突或未抽到相容对。

    Examples:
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
    """用不精确 Dirichlet 模型从互斥类别计数构造单类和全集质量。

    参见 Walley (1996), Inferences from Multinomial Data: Learning About a Bag
    of Marbles。总数 N，先验强度 s，单类获得 `nᵢ / (N + s)`，全集获得
    `s / (N + s)`。取 `s = 类别数` 时与均匀基率的 EDL 质量一致。

    Args:
        counts: 非空类别到非负整数计数的映射，零计数类别也属于全集。
        strength: 有限非负先验强度，默认 1。取 0 时返回经验频率。

    Returns:
        Evidence: 集合焦元上的归一化质量。只有一个类别时合并单类与全集。

    Raises:
        ValueError: 框架为空、计数或强度非法，或无观测且先验强度为零。

    Examples:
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
