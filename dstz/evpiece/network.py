"""有限集合证据的局部变量消元。

参考 Almond (1989), Fusion and Propagation of Graphical Belief Models,
第 52–53 页，以及 CRAN dst 1.8.0 的 R/peeling.R
（https://cran.r-project.org/package=dst）。独立实现关系自然连接，
按变量首次出现顺序消元。归一化查询采用对数质量，原始查询保留空集。
"""

import math
from collections.abc import Sequence
from functools import partial, reduce

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.evpiece.dual import _drop_empty_and_renormalize, combine_focals
from dstz.evpiece.frame import _transform

_Scope = tuple[str, ...]
_Factor = tuple[_Scope, Evidence]


def _check_scope(scope: _Scope) -> None:
    """检查有序变量名。

    Args:
        scope: 因子或查询的变量名组成的元组。

    Returns:
        None: 校验通过。

    Raises:
        TypeError: 容器或变量名类型错误。
        ValueError: 名称为空、重复或没有变量。

    Examples:
        >>> _check_scope(('天气', '路况'))
    """
    if not isinstance(scope, tuple) or not all(isinstance(name, str) for name in scope):
        raise TypeError('变量名必须用字符串元组表示')
    if not scope or len(set(scope)) != len(scope) or any(not name.strip() for name in scope):
        raise ValueError('变量列表和名称不能为空，名称不能重复')


def _accumulate(result: Evidence, focal: Element, weight: float, logarithmic: bool) -> None:
    """将同一关系的权重相加，对数域中先减去较大值再求指数。

    Args:
        result: 就地更新的关系权重表。
        focal: 投影或连接后的元组集合。
        weight: 新路径的质量或自然对数质量。
        logarithmic: True 表示对数权重且忽略冲突，False 表示原始质量。

    Returns:
        None: 更新指定焦元。

    Examples:
        >>> result = Evidence()
        >>> _accumulate(result, Element({(1,)}), 0.5, False)
        >>> sum(result.values())
        0.5
    """
    if logarithmic and not focal.value:
        return
    if focal not in result:
        result[focal] = weight
    elif logarithmic:
        previous = result[focal]
        result[focal] = max(previous, weight) + math.log1p(math.exp(-abs(previous - weight)))
    else:
        result[focal] += weight


def _join(left: _Factor, right: _Factor, *, logarithmic: bool = False) -> _Factor:
    """在全部同名列上自然连接，累加相同关系的质量乘积。

    Args:
        left: 左侧列名和元组关系证据。
        right: 右侧列名和元组关系证据。
        logarithmic: 默认 False，按原始质量相乘。True 时相加对数质量。

    Returns:
        _Factor: 保留左列并追加右侧独有列的因子。

    Examples:
        >>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
        >>> _join(factor, factor) == factor
        True
    """
    columns, masses = left
    other, weights = right
    shared = [(columns.index(name), other.index(name)) for name in columns if name in other]
    extra = tuple(name for name in other if name not in columns)
    indices = [other.index(name) for name in extra]

    def connect(rows: set, candidates: set) -> set:
        """保留共享列取值一致的行对。

        Args:
            rows (set): 左焦元中的行。
            candidates (set): 右焦元中的行。

        Returns:
            set: 合并后的行集合，无匹配时为空集。

        Examples:
            >>> connect(set(), set())
            set()
        """
        matches = {}
        for candidate in candidates:
            key = tuple(candidate[second] for _, second in shared)
            matches.setdefault(key, []).append(tuple(candidate[index] for index in indices))
        return {row + suffix for row in rows
                for suffix in matches.get(tuple(row[first] for first, _ in shared), ())}

    if not logarithmic:
        return columns + extra, combine_focals(masses, weights, connect)
    result = Evidence()
    for first, first_log in masses.items():
        for second, second_log in weights.items():
            focal = Element(connect(first.value, second.value))
            _accumulate(result, focal, first_log + second_log, logarithmic)
    return columns + extra, result


def _project(factor: _Factor, target: _Scope, *, logarithmic: bool = False) -> _Factor:
    """按目标列顺序投影，合并同像焦元。

    Args:
        factor: 待投影的元组关系因子。
        target: 要保留的列，可为空。
        logarithmic: 默认 False，累加原始质量。True 时合并对数质量。

    Returns:
        _Factor: 零列时用 `{()}` 表示可满足，空集表示冲突。

    Examples:
        >>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
        >>> _project(source, ())[1][Element({()})]
        1.0
    """
    columns, masses = factor
    indices = [columns.index(name) for name in target]
    result = Evidence()
    for focal, mass in masses.items():
        key = Element({tuple(row[index] for index in indices) for row in focal.value})
        _accumulate(result, key, mass, logarithmic)
    return target, result


def infer_marginal(
    factors: Sequence[tuple[tuple[str, ...], Evidence]], query: tuple[str, ...], *,
    normalize: bool = True,
) -> Evidence:
    """组合有限集合证据，求指定变量的边缘证据。

    Args:
        factors: 非空因子序列，每项是 `(变量名元组, Evidence)`。
            单变量用原子集合或标量，多变量用与列名等长的元组集合。
            每份证据质量非负且总和为一，允许空集。
        query: 非空、无重复的已知变量名元组，顺序决定结果列序。
        normalize: 默认 True，在对数域合并非空路径并归一化。False 返回含冲突的
            原始质量，极小的连乘结果可能低于浮点表示下限。

    Returns:
        Evidence: 单变量返回原子集合焦元，多变量返回元组集合焦元。

    Raises:
        TypeError: 变量、证据、焦元或归一化选项类型错误。
        ValueError: 变量名、行宽或质量无效，查询未知变量，或全冲突时要求归一化。

    Examples:
        >>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
        >>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
        1.0
    """
    _check_scope(query)
    if not isinstance(normalize, bool):
        raise TypeError('normalize 必须是布尔值')
    active = []
    for scope, evidence in factors:
        _check_scope(scope)
        if not isinstance(evidence, Evidence):
            raise TypeError('因子必须提供 Evidence')
        if len(scope) == 1:
            relation = _transform(evidence, lambda atoms: {(atom,) for atom in atoms})
        else:
            relation = _transform(evidence, set)
            for focal in evidence:
                for row in focal_set(focal.value):
                    if not isinstance(row, tuple) or len(row) != len(scope):
                        raise ValueError('多变量原子必须是与变量名等长的元组')
        if normalize:
            relation = Evidence({key: math.log(mass) for key, mass in relation.items() if key.value})
        active.append((scope, relation))
    variables = dict.fromkeys(name for scope, _ in active for name in scope)
    if not active or not set(query).issubset(variables):
        raise ValueError('每个查询变量都必须出现在因子中')
    join = partial(_join, logarithmic=normalize)
    for name in variables:
        if name in query:
            continue
        bucket = [factor for factor in active if name in factor[0]]
        active = [factor for factor in active if name not in factor[0]]
        combined = reduce(join, bucket)
        remaining = tuple(column for column in combined[0] if column != name)
        active.append(_project(combined, remaining, logarithmic=normalize))
    combined = reduce(join, active)
    result = _project(combined, query, logarithmic=normalize)[1]
    if normalize:
        peak = max(result.values(), default=0.0)
        scaled = Evidence({key: math.exp(weight - peak) for key, weight in result.items()})
        result = _drop_empty_and_renormalize(scaled, Element(set()))
    if len(query) == 1:
        result = Evidence({Element({row[0] for row in key.value}): mass
                           for key, mass in result.items()})
    return result
