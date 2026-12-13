"""有限集合证据的精确一步预测。

参考 [reineking/pyds 0.7 的 MassFunction.markov](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)。
这里用映射替代回调，只计算精确结果。上游精确分支无法处理先验空焦元，
这里将其质量留在空集，并检查先验和每条转移的总质量。
Python 3.9 起，上游的 `|=` 会继承字典原地合并行为。这里显式调用析取规则。
"""

from collections.abc import Mapping

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.evpiece.dual import disjunctive_rule
from dstz.evpiece.frame import _transform


def markov_predict(prior: Evidence, transitions: Mapping[object, Evidence]) -> Evidence:
    r"""对每个先验焦元内的原子独立转移，取后继集合的并集，再按先验质量加权。

    设 $m$ 是先验质量，$T_a$ 是状态 $a$ 的转移质量，$B_a$ 是它的后继焦元。
    先验空集的后继仍为空集，空乘积取 1。

    $$
    m'(B)=\sum_A m(A)\sum_{(B_a)_{a\in A}:\,\bigcup_{a\in A}B_a=B}
    \prod_{a\in A}T_a(B_a)
    $$

    Usage:
        预测当前状态不确定时的下一步

        已知当前状态是 a 或 b，但无法区分时，把它们写进同一焦元，并分别提供转移表。
        例中 a 确定转到 x，b 确定转到 y，所以包含 x 和 y 的集合获得 1.0。
        继续预测时，下一张转移表需同时覆盖 x 和 y。

    Args:
        prior (Evidence): 非负且总质量为 1 的先验证据，焦元为集合或标量单点。
        transitions (Mapping[object, Evidence]): 从原子到后继证据的映射，须覆盖正质量
            焦元中的全部原子。每条转移均须非负且总质量为 1，可含空集。

    Returns:
        Evidence: 新建的后继证据，保留空集冲突，不修改输入。

    Raises:
        TypeError: 输入类型错误，或焦元包含排列、图等不支持的取值。
        ValueError: 质量不合法，或正质量焦元中的原子缺少转移。

    References:
        Smets（1993），DOI 10.1016/0888-613X(93)90005-X，给出析取规则。
        预测参照 [pyds 0.7 的 MassFunction.markov](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)。
        本包显式调用析取规则，避免字典合并覆盖质量。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.markov import markov_predict
        >>> prior = Evidence({Element({'a', 'b'}): 1.0})
        >>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
        >>> markov_predict(prior, model)[Element({'x', 'y'})]
        1.0
    """
    if not isinstance(prior, Evidence) or not isinstance(transitions, Mapping):
        raise TypeError('先验必须为 Evidence，转移必须为映射')
    source = _transform(prior, set)
    model = {}
    for atom, evidence in transitions.items():
        if not isinstance(evidence, Evidence):
            raise TypeError('转移值必须为 Evidence')
        model[atom] = _transform(evidence, set)

    result = Evidence()
    for focal, weight in source.items():
        predicted = Evidence({Element(set()): 1.0})
        for atom in focal.value:
            if atom not in model:
                raise ValueError(f'原子 {atom!r} 缺少转移')
            predicted = disjunctive_rule(predicted, model[atom])
        for target, mass in predicted.items():
            result[target] = result.get(target, 0.0) + weight * mass
    return result
