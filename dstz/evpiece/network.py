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

    Usage:
        在连接表格前核对变量列名

        导入关系表时，把列名按原有顺序放入元组，先排查重名和空白列。
        示例中天气和路况是两个有效名称，所以返回值为 None，判断结果为 True。
        接下来还要检查实际数据行的列数与顺序。

    Args:
        scope (_Scope): 因子或查询的非空字符串元组，名称不得重复或仅含空白。

    Returns:
        None: 校验通过。

    Raises:
        TypeError: 容器或变量名类型错误。
        ValueError: 名称为空、重复或没有变量。

    References:
        本包 `dstz/evpiece/network.py @ v0.0.8` 的 `infer_marginal` 按名称匹配列，
        需要每个变量名在同一作用域内只对应一列。

    Examples:
        >>> from dstz.evpiece.network import _check_scope
        >>> _check_scope(('天气', '路况')) is None
        True
    """
    if not isinstance(scope, tuple) or not all(isinstance(name, str) for name in scope):
        raise TypeError('变量名必须用字符串元组表示')
    if not scope or len(set(scope)) != len(scope) or any(not name.strip() for name in scope):
        raise ValueError('变量列表和名称不能为空，名称不能重复')


def _accumulate(result: Evidence, focal: Element, weight: float, logarithmic: bool) -> None:
    r"""将同一关系的权重相加，对数域中先减去较大值再求指数。

    若已有的对数质量为 $x$，新增的对数质量为 $y$，合并结果为

    $$
    \ln(e^x+e^y)=\max(x,y)+\ln(1+e^{-|x-y|})
    $$

    Usage:
        合并通往同一关系的多条路径

        排查推理结果的总质量时，先确认表里存的是普通质量还是自然对数质量。
        示例向空表写入一条普通路径，随后读表得到 0.5。若改用对数模式，
        所有路径都要先取对数，直接对表中的值求和就不再代表总质量。

    Args:
        result (Evidence): 就地更新的关系权重表，各项须与新权重采用相同表示。
        focal (Element): 投影或连接后的元组集合，空集表示冲突。
        weight (float): 新路径的非负质量或正质量的自然对数。
        logarithmic (bool): `True` 合并对数权重并忽略冲突，`False` 直接累加原始质量。

    Returns:
        None: 更新指定焦元。

    References:
        本包 `dstz/evpiece/network.py @ v0.0.8` 的 `_join` 和 `_project`
        共用此计算，避免在归一化前将极小路径质量转回浮点概率。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.network import _accumulate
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
    r"""在全部同名列上自然连接，累加相同关系的质量乘积。

    记 $A\bowtie B$ 为共享列取值相同的行对拼成的集合。无共享列时取笛卡尔积。

    $$
    m(R)=\sum_{A,B:\,A\bowtie B=R}m_L(A)m_R(B)
    $$

    Usage:
        对齐两个传感器报告的共同列

        同一物理量在两张表中要用相同列名和单位，才能按值匹配。
        示例两侧都只支持温度 30，连接后仍是同一列、同一行和单位质量，所以比较为 True。
        如果两列名称不一致，连接会把它们视为不同变量。

    Args:
        left (_Factor): 左侧列名元组和关系证据，每行的宽度与列数相同。
        right (_Factor): 右侧列名元组和关系证据，权重表示与左侧相同。
        logarithmic (bool): 默认 `False`，按原始质量相乘并保留冲突。`True` 时
            输入、输出均为自然对数质量，忽略空关系。

    Returns:
        _Factor: 保留左列并追加右侧独有列的因子。

    Raises:
        IndexError: 连接所需的列超出行宽。

    References:
        Almond（1989），Fusion and Propagation of Graphical Belief Models，第 52–53 页。
        本包 `dstz/evpiece/network.py @ v0.0.8` 用关系连接实现扩展后的交集。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.network import _join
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
        r"""保留共享列取值一致的行对。

        设 $S$ 为共享列，$E$ 为右侧独有列，$\Vert$ 表示拼接。右表按共享列建索引。

        $$
        A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
        $$

        Usage:
            找出同名列没有匹配行的原因

            用外层连接函数传入两份只含温度列的报告，保留原始质量以查看冲突。
            示例一侧只有 30，另一侧只有 31，没有行能同时满足两份记录，因此得到空集。
            先检查单位和测量精度，再判断两份观测是否确实互斥。

        Args:
            rows (set): 左焦元的元组集合，每行按左表列序排列。
            candidates (set): 右焦元的元组集合，每行按右表列序排列。

        Returns:
            set: 合并后的行集合，无匹配时为空集。

        Raises:
            IndexError: 行缺少共享列或应追加的列。

        References:
            本包 `dstz/evpiece/network.py @ v0.0.8` 的 `_join` 传入两侧列位置，
            `connect` 只追加右侧独有列，避免复制同名列。

        Examples:
            >>> from dstz.core.atom import Element
            >>> from dstz.core.distribution import Evidence
            >>> from dstz.evpiece.network import _join
            >>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
            >>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
            >>> next(iter(_join(left, right)[1])).value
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
    r"""按目标列顺序投影，合并同像焦元。

    令 $\pi_T$ 按目标列 $T$ 选取各行的分量并去重。

    $$
    m_T(B)=\sum_{A:\,\pi_T(A)=B}m(A)
    $$

    Usage:
        消去最后一列后检查相容质量

        某组变量与查询无关时，可用空元组作为目标列，检查这部分还剩多少相容质量。
        例中温度 30 这一行投影后成为空元组，包含它的集合仍有 1.0 的质量。
        注意区分含一行的零列表和完全没有行的空关系，后者表示冲突。

    Args:
        factor (_Factor): 待投影的列名元组和关系证据，行宽与列数相同。
        target (_Scope): 要保留的已知列名元组，可为空。
        logarithmic (bool): 默认 `False`，累加原始质量。`True` 时输入、输出均为
            自然对数质量，忽略空关系。

    Returns:
        _Factor: 目标列及其关系证据。零列时用 `{()}` 表示可满足，空集表示冲突。

    Raises:
        ValueError: 目标列不在输入因子中。
        IndexError: 行缺少目标列。

    References:
        Almond（1989），Fusion and Propagation of Graphical Belief Models，第 52–53 页。
        本包 `dstz/evpiece/network.py @ v0.0.8` 用零列关系保留独立分量的相容质量。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.network import _project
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
    r"""组合有限集合证据，求指定变量的边缘证据。

    将各因子的焦元 $A_i$ 按同名列连接，再投影到查询列 $T$，得到原始质量

    $$
    u(B)=\sum_{(A_i):\,\pi_T(\bowtie_i A_i)=B}\prod_i m_i(A_i)
    $$

    实际按变量首次出现的顺序做局部消元。归一化时去掉空关系，对非空 $B$ 返回

    $$
    m_T(B)=\frac{u(B)}{\sum_{C\ne\varnothing}u(C)}
    $$

    Usage:
        从天气与路面关系推断路面状态

        把天气、路面按列名顺序配成行，无法区分的多行放进同一个焦元。
        示例中无论雨还是雪，路面都湿，所以只查询路面时，湿得到 1.0。
        加入其他报告后若想查看相互矛盾的份额，可关闭归一化并查看空集质量。

    Args:
        factors (Sequence[tuple[tuple[str, ...], Evidence]]): 非空因子序列，每项是
            `(变量名元组, Evidence)`。各因子的变量名须非空且互异。
            单变量用原子集合或标量，多变量用与列名等长的元组集合。
            每份证据质量非负且总和为一，允许空集。
        query (tuple[str, ...]): 非空、无重复的已知变量名元组，顺序决定结果列序。
        normalize (bool): 默认 `True`，在对数域合并非空路径并归一化。`False` 返回含冲突的
            原始质量，极小的连乘结果可能低于浮点表示下限。

    Returns:
        Evidence: 单变量返回原子集合焦元，多变量返回元组集合焦元。

    Raises:
        TypeError: 变量、证据、焦元或归一化选项类型错误。
        ValueError: 变量名、行宽或质量无效，查询未知变量，或全冲突时要求归一化。

    References:
        Almond（1989），Fusion and Propagation of Graphical Belief Models，第 52–53 页。
        参照 [CRAN dst](https://cran.r-project.org/package=dst) 1.8.0 的 `R/peeling.R`。
        消元顺序和对数域累加由本包定义。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.network import infer_marginal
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
