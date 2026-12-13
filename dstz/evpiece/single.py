"""单证据变换：信任度到概率、FoD 提取、Shafer 折扣、轮廓函数、温度变换。

本模块的函数都只依赖一条约定：`Element.value` 里装的是**原始原子**，DST 下是
`set`、RPS 下是 `tuple`，因此 `for atom in key.value` 拿到的就是可直接哈希的
标量（`'A'`、`1` 等），不需要再剥一层包装。
"""

import math

from dstz.core.atom import Element, atom_set
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.math.func import pl


def pignistic_probability_transformation(ev, *, normalize_conflict: bool = False) -> Evidence:
    r"""把信度分布变换为赌徒概率分布（BetP）。

    每个非空焦元的质量均分给其成员。对集合，$n_A(a)$ 为原子 $a$ 的出现指示值。
    对元组，本包按位置均分，$n_A(a)$ 为出现次数，$|A|$ 为元组长度。
    默认 $Z=1$，开启冲突归一化时 $Z=\sum_{A\ne\varnothing}m(A)$。

    $$
    \operatorname{BetP}(a)=\frac{1}{Z}\sum_{A\ne\varnothing}
    \frac{n_A(a)}{|A|}m(A)
    $$

    Usage:
        将复合事件的支持分给单个类别

        需要为每个类别计算期望收益时，可先把复合焦元的质量平均分给成员。
        第一例中 A 已有 0.4，再分到 0.3，因此 A 和 B 分别得到 0.7 和 0.3。
        第二例先排除 0.8 的冲突，A 在剩余部分占 1.0，报告结果时应同时说明排除了多少冲突。

    Args:
        ev (Evidence): 焦元为集合、标量或元组的证据，质量为非负有限浮点数。
        normalize_conflict (bool): `False`（默认）拒绝空焦元，包括零质量空焦元。`True` 去掉空集，
            按非空质量总和归一化后计算开放世界的 BetP。

    Returns:
        Evidence: 键是以原始原子为值的 `Element`，
            默认保留输入总质量，开启冲突归一化后总和为 1。

    Raises:
        ValueError: 存在负质量或非有限质量，默认模式下包含空焦元，
            或去冲突后没有正质量。

    References:
        Smets 与 Kennes（1994），The transferable belief model，
        DOI 10.1016/0004-3702(94)90026-4。元组计次及默认拒绝空键是本包约定。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.single import pignistic_probability_transformation
        >>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
        >>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
        {'A': 0.7, 'B': 0.3}
        >>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
        >>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
        1.0
    """
    res = Evidence()
    for key in ev:
        if not 0 <= ev[key] < math.inf:
            raise ValueError("BetP 要求质量非负且有限")
        members = key.value if isinstance(key.value, tuple) else atom_set(key.value)
        size = len(members)
        if size == 0:
            if normalize_conflict:
                continue
            raise ValueError(f"焦元 {key} 为空集，无法做赌徒概率变换")
        share = ev[key] / size
        for atom in members:
            s_item = Element(atom)
            if s_item in res:
                res[s_item] += share
            else:
                res[s_item] = share
    if normalize_conflict:
        total = math.fsum(res.values())
        if not 0 < total < math.inf:
            raise ValueError("没有可用于 BetP 的正质量")
        return Evidence({key: mass / total for key, mass in res.items()})
    return res


def get_fod(ev) -> set:
    r"""从证据中出现的全部键提取辨识框架（FoD）。

    对所有键取原子并集，包括零质量项。集合和元组取成员，标量取自身。

    $$
    \Omega_{\mathrm{obs}}=\bigcup_{A\in\operatorname{keys}(m)}\operatorname{atoms}(A)
    $$

    Usage:
        从现有报告中整理出现过的类别

        导入数据时，先检查复合类别是否用集合表示。示例中集合给出两个类别 A 和 B，
        字符串 AB 则只给出一个类别。若业务目录还有从未出现的类别，
        后续需要完整框架的运算应直接使用业务目录。

    Args:
        ev (Evidence): 键为 `Element` 的证据，原子须可哈希，无需归一化。

    Returns:
        set: 由原始原子构成的集合，不含 `Element` 包装。`Element('AB')` 视为
            单个原子 `'AB'`，不会被拆成 `'A'` 与 `'B'`。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        由键推断框架是本包约定，原子解析见 `dstz/core/atom.py @ v0.0.8` 的 `atom_set`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.single import get_fod
        >>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
        ['A', 'B']
        >>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
        ['AB']
    """
    res = set()
    for ele in ev.keys():
        res |= atom_set(ele.value)
    return res


def shafer_discounting(ev, alpha, fod=None) -> Evidence:
    r"""对证据做 Shafer 折扣，把不可信部分转给辨识框架。

    设可信度为 $\alpha$，全集为 $\Omega$。各焦元先按可信度缩放，全集另得
    $1-\alpha$。输入总质量为 1 时输出总质量仍为 1。

    $$
    m'(A)=\alpha m(A)+(1-\alpha)\mathbf{1}_{A=\Omega}
    $$

    Usage:
        按信息源的可信程度降低单点支持

        若决定保留某来源八成的支持，就把可信度设为 0.8，并核对全集是否包含所有可能类别。
        示例中 A 从 0.6 降到 0.48，全集原有质量缩放后再加上 0.2，最终为 0.52。
        增加的部分表示尚不能确定类别，不能全部算给 B。

    Args:
        ev (Evidence): 待折扣的集合证据，通常非负且总和为 1，函数不检查归一化。
        alpha (float): 可信度，取值须在 $[0,1]$ 内。1 表示完全可信，0 表示
            完全不可信（全部质量转给全集）。
        fod (set | None): 原始原子构成的非空全集。默认 `None` 时用 `get_fod(ev)`
            推断。显式传入时由调用方保证覆盖全部焦元。

    Returns:
        Evidence: 折扣后的新 `Evidence`，可能多出一个取值为 `fod` 的焦元。

    Raises:
        ValueError: `alpha` 越界，或显式给出或推断出的框架为空。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        本包 `alpha` 表示保留比例，折扣率为 $1-\alpha$。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.single import shafer_discounting
        >>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
        >>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
        [(['A'], 0.48), (['A', 'B'], 0.52)]
    """
    if not 0 <= alpha <= 1:
        raise ValueError(f"可信度 alpha 必须位于 [0, 1] 内，当前为 {alpha}")

    res = Evidence()
    if fod is None:
        fod = get_fod(ev)
    if not fod:
        raise ValueError("辨识框架为空，无法把不可信质量转给全集")
    fod_element = Element(fod)

    # 每个焦元先按可信度打折
    for key, value in ev.items():
        res[key] = alpha * value

    # 不可信部分 (1 - alpha) 整体交给全集
    if fod_element in res:
        res[fod_element] += 1 - alpha
    else:
        res[fod_element] = 1 - alpha

    return res


def contour_transformation(ev) -> Evidence:
    r"""把证据变换为轮廓函数（contour function）。

    每个原子的似然度等于包含它的所有焦元的质量之和。复合焦元会贡献给多个原子，
    因此各项之和可以超过 1。

    $$
    c(a)=\operatorname{Pl}(\{a\})=\sum_{A:\,a\in A}m(A)
    $$

    Usage:
        查看每个类别得到多少相容支持

        想筛掉已被报告排除的类别时，可逐个查看单点似然度。
        例中报告只支持红色，用包含 red 的单点集合查询得到 1.0。
        若多个类别同时出现在同一焦元中，读数可能同时很高，不能直接相加当作总概率。

    Args:
        ev (Evidence): 集合或标量单点证据，允许空集质量。元组按集合成员处理。

    Returns:
        Evidence: 键为包装单元素集合的 `Element`，值为对应似然度，未归一化。

    References:
        Shafer（1976），A Mathematical Theory of Evidence，DOI 10.1515/9780691214696。
        本包按 `dstz/math/func.py @ v0.0.8` 的 `pl` 逐原子计算。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.single import contour_transformation
        >>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
        1.0
    """
    fod = get_fod(ev)
    res = Evidence()
    for event in fod:
        res[Element({event})] = pl(Element({event}), ev)
    return res


def plausibility_transformation(ev: Evidence) -> Evidence:
    r"""对单原子的 Pl 做归一化，得到以标量原子为键的概率分布。

    $$
    P(a)=\frac{\operatorname{Pl}(\{a\})}{\sum_{b\in\Omega}\operatorname{Pl}(\{b\})}
    $$

    Usage:
        按各类别的相容支持比例分配概率

        希望复合焦元对每个成员都先贡献完整支持时，可先计算单点似然度，再统一归一化。
        例中 A 的似然度为 1，B 为 0.5，因此 A 的概率约为 0.667。
        取值时使用标量 A 包装的键，和查询轮廓函数时的集合键不同。

    Args:
        ev (Evidence): 各质量在 $[0,1]$ 内的集合证据，允许部分质量落在空集，
            总质量无需为 1。

    Returns:
        Evidence: 各原子的 Pl 除以所有单原子 Pl 之和。

    Raises:
        ValueError: 输入包含非法质量或没有正的单原子 Pl。

    References:
        Cobb 与 Shenoy（2006），DOI 10.1016/j.ijar.2005.06.008。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.single import plausibility_transformation
        >>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
        >>> round(plausibility_transformation(source)[Element('A')], 3)
        0.667
    """
    if not all(0 <= weight <= 1 for weight in ev.values()):
        raise ValueError("质量必须在 [0, 1] 内")
    contour = contour_transformation(ev)
    total = math.fsum(contour.values())
    if total <= 0:
        raise ValueError("没有正的单原子 Pl")
    return Evidence({Element(next(iter(key.value))): weight / total
                     for key, weight in contour.items()})


def temperature_transformation(ev, t) -> Evidence:
    r"""对证据做温度变换并按焦元基数缩放。

    本包直接用 $t$ 作幂指数。对每个非空焦元 $A$，取 $s_A=2^{|A|}-1$，
    即集合的非空子集数。元组按长度计算 $s_A$，包括重复位置。

    $$
    m_t(A)=\frac{s_A(m(A)/s_A)^t}{\sum_B s_B(m(B)/s_B)^t}
    $$

    $t>1$ 放大单位子集质量的比值，$0<t<1$ 使正的单位子集质量更接近。
    公式只遍历输入键，未列出的焦元不会自动补入。

    Usage:
        比较大小不同的焦元在变换后的权重

        当单点和复合焦元质量相同，想突出按子集数平摊后支持更集中的焦元，可选大于 1 的指数。
        例中两个焦元原本各占一半，指数取 2 后，单点 A 占 0.75，复合焦元占 0.25。
        这里的 0.75 仍是焦元质量，需要分类概率时还要做概率变换。

    Args:
        ev (Evidence): 非空证据，焦元非空，质量应为有限非负数。
        t (float): 有限实数指数。$t=1$ 时只做归一化，$t=0$ 时所有输入键
            （包括零质量键）的输出质量正比于 $s_A$。负指数要求各质量严格为正。

    Returns:
        Evidence: 变换后并按总和归一化的新 `Evidence`，键与输入一致。

    Raises:
        ValueError: 有空焦元、幂运算超出实数定义域或变换后总和为零。
        OverflowError: 幂运算或基数缩放超出浮点数范围。

    References:
        Chen、Zhan 与 Deng（2026），Temperature-controlled power normalization
        of belief function，DOI 10.1016/j.physa.2026.131662。
        指数及零质量键的处理见 `dstz/evpiece/single.py @ v0.0.8`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.evpiece.single import temperature_transformation
        >>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
        >>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
        [(['A'], 0.75), (['A', 'B'], 0.25)]
    """
    res = Evidence()
    for key, value in ev.items():
        size = len(key.value) if isinstance(key.value, tuple) else len(atom_set(key.value))
        scale = 2 ** size - 1
        if scale == 0:
            raise ValueError(f"焦元 {key} 为空集，温度变换的分母为 0")
        res[key] = math.pow(value / scale, t) * scale

    # 归一化，保证质量之和为 1
    norm_factor = sum(res.values())
    if norm_factor == 0:
        raise ValueError(
            f"温度变换后的质量总和为 0（t={t}），无法归一化；"
            "请检查输入质量是否含 0 且 t 为负"
        )
    for key, value in res.items():
        res[key] = value / norm_factor

    return res


def ternary_mass(ev: Evidence) -> Evidence:
    r"""按三值表中仍有可能成立的命题汇总质量。

    第 $i$ 行的概率为 $p_i$，命题 $v$ 的取值为 $t_i(v)$。保留真和半真的命题，
    累加映到同一集合的概率。此投影舍去有向边以及真和半真之间的区别。

    $$
    m(A)=\sum_{i:\,\{v:t_i(v)\ne -1\}=A}p_i.
    $$

    Usage:
        从三值记录计算一个命题的似然度

        每条记录用同一组顶点，并逐个给出真、假或半真。先将这些记录投影到集合，
        再用 `pl` 累加与目标相交的质量。下面的两行都没有排除 A。

    Args:
        ev: `Element(Graph(...))` 到概率的映射。每张图在相同的非空框架上
            完整赋值，每个值取 −1、0 或 1。概率非负且和为 1。

    Returns:
        Evidence: 以原子集合为焦元的质量分配。全假行映到空集，保留其质量。

    Raises:
        TypeError: 焦元不是图。
        ValueError: 框架为空或不一致、特征缺失、非三值特征或概率非法。

    References:
        Zhan、He 与 Deng（2026），[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913)，
        第 5.2 节例 8，式 (20)–(23)。

    Examples:
        >>> from dstz import Element, Evidence, Graph, pl
        >>> from dstz.evpiece import ternary_mass
        >>> both = Graph('AB', features={'A': 1, 'B': 1})
        >>> missing = Graph('AB', features={'A': 0, 'B': 1})
        >>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
        >>> pl(Element('A'), projected)
        1.0
    """
    result = Evidence()
    frame = None
    for key, probability in ev.items():
        graph = key.value
        if not isinstance(graph, Graph):
            raise TypeError('三值记录必须用图焦元表示')
        if frame is None:
            frame = graph.vertices
        if not frame or graph.vertices != frame or len(graph.features) != len(frame):
            raise ValueError('三值记录需要在同一非空框架上逐个赋值')
        if any(value not in (-1, 0, 1) for _, value in graph.features):
            raise ValueError('三值记录只能取 -1、0、1')
        if not 0 <= probability <= 1:
            raise ValueError('概率必须在 [0, 1] 内')
        focal = Element({node for node, value in graph.features if value != -1})
        result[focal] = result.get(focal, 0.0) + probability
    if not math.isclose(math.fsum(ev.values()), 1.0, rel_tol=1e-12):
        raise ValueError('记录概率之和必须为 1')
    return result
