"""闭世界决策和最少承诺逆变换。

参考 CRAN ibelief 1.3.1 的 R/decisionDST.R、BayesianMass 和
R/LCPrinciple.R（函数名 LCPrincple）。采用集合运算直接求补集，避免
decisionDST 的索引累加在三类以上选错补集。保留全部并列解，默认只比较
单原子，集合决策由调用者给出候选，避免枚举幂集。

逆变换也可对照 github.com/reineking/pyds 的 MassFunction.pignistic_inverse
及 Dubois、Prade、Smets (2008)《A definition of subjective possibility》。
这里直接计算相邻概率层之差，省去逐对取最小值构造可能度的步骤。
"""

import math
from typing import Iterable, Mapping, Optional

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.evpiece.fusion import _closed, jousselme_distance
from dstz.evpiece.single import pignistic_probability_transformation
from dstz.math.func import bel, pl


def decide(ev: Evidence, *, criterion: str = 'betp',
           candidates: Optional[Iterable[Element]] = None,
           exponent: float = 0.5) -> set[Element]:
    """选择全部最优候选，分数相对误差不超过 1e-12 视为并列。

    Args:
        ev: 闭世界证据，正质量焦元的并集构成识别框架。
        criterion: 单原子准则包括最大 `betp`（默认）、`bel`、`pl` 和
            `bel_reject`。后者仅保留 Bel 不低于其补集 Bel 的最大信任解。
            `jousselme` 最小化到候选上单位质量的距离，`appriou` 最大化
            Pl(A) / |A|^exponent，省略不影响排序的公共归一化因子。
        candidates: 候选焦元，默认取框架内全部单原子。后两种准则也允许复合集合。
        exponent: Appriou 的基数惩罚指数，取值 [0, 1]，默认 0.5。

    Returns:
        set[Element]: 所有并列最优的集合焦元，空集合表示拒绝决策。

    Raises:
        ValueError: 闭世界质量、准则、候选范围或惩罚指数无效。
        TypeError: 焦元为排列或图。

    Examples:
        >>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
        True
    """
    mass = _closed(ev)
    frame = set().union(*(key.value for key in mass))
    if criterion not in ('bel', 'pl', 'betp', 'bel_reject', 'jousselme', 'appriou'):
        raise ValueError('未知决策准则')
    if criterion == 'appriou' and not 0 <= exponent <= 1:
        raise ValueError('Appriou 指数必须在 [0, 1] 内')
    if candidates is None:
        choices = {Element({atom}) for atom in frame}
    else:
        choices = {Element(focal_set(item)) for item in candidates}
    if not choices or any(not item.value or not item.value <= frame for item in choices):
        raise ValueError('至少提供一个候选，且每个候选必须是框架的非空子集')
    if criterion not in ('jousselme', 'appriou') and any(len(item.value) != 1 for item in choices):
        raise ValueError('该准则只接受单原子候选')

    if criterion == 'betp':
        probabilities = pignistic_probability_transformation(mass)
        scores = {item: probabilities[Element(next(iter(item.value)))] for item in choices}
    elif criterion == 'jousselme':
        scores = {item: -jousselme_distance(mass, Evidence({item: 1.0})) for item in choices}
    elif criterion == 'appriou':
        scores = {item: pl(item, mass) / len(item.value) ** exponent for item in choices}
    else:
        measure = pl if criterion == 'pl' else bel
        scores = {item: measure(item, mass) for item in choices}
    best = max(scores.values())
    winners = {item for item, score in scores.items() if math.isclose(score, best, rel_tol=1e-12)}
    if criterion == 'bel_reject':
        accepted = set()
        for item in winners:
            opposite = bel(Element(frame - item.value), mass)
            if scores[item] >= opposite or math.isclose(scores[item], opposite, rel_tol=1e-12):
                accepted.add(item)
        return accepted
    return winners


def inverse_pignistic(probabilities: Mapping[object, float]) -> Evidence:
    """构造具有给定 BetP 的最少承诺嵌套质量。

    Args:
        probabilities: 原始标量或单原子 Element 到概率的映射，总和为 1。

    Returns:
        Evidence: 按概率降序排列时，前 k 个原子的集合获得 k 倍的相邻
            概率差，末项与零比较。平局不拆分，零概率原子省略。

    Raises:
        ValueError: 概率无效、原子重复或输入含非单原子键。
        TypeError: 键为排列或图。

    Examples:
        >>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
        0.5
    """
    levels = {}
    for key, probability in probabilities.items():
        atoms = focal_set(key)
        if len(atoms) != 1 or not 0 <= probability <= 1:
            raise ValueError('需要单原子键和 [0, 1] 内的有限概率')
        atom = atoms.pop()
        if atom in levels:
            raise ValueError('同一原子不能重复出现')
        levels[atom] = float(probability)
    if not math.isclose(math.fsum(levels.values()), 1.0, rel_tol=1e-12):
        raise ValueError('概率总和必须为 1')
    ordered = sorted(levels.items(), key=lambda pair: pair[1], reverse=True)
    result = Evidence()
    prefix = set()
    for index, (atom, probability) in enumerate(ordered, start=1):
        prefix.add(atom)
        following = ordered[index][1] if index < len(ordered) else 0.0
        if probability > following:
            result[Element(prefix.copy())] = index * (probability - following)
    return result
