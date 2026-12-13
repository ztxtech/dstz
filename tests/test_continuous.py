"""用独立解析积分核对实轴随机区间。"""

import math

import pytest

from dstz.evpiece.continuous import IntervalEvidence


def test_uniform_intersection() -> None:
    """核对均匀三角形的四项交集密度和归一化查询。

    Usage:
        检查冲突在两种模式下的含义

        未归一密度 16x(1-y) 在三角形上积分为三分之二。归一后全域质量为一。

    **Args:** 无需传参。

    Returns:
        None: 所有解析结果吻合。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，式 (19)。

    Examples:
        >>> test_uniform_intersection() is None
        True
    """
    source = IntervalEvidence(0, 1, lambda x, y: 2)
    raw = source.combine(source, normalize=False)
    normalized = source.combine(source)
    for x, y in [(0.1, 0.4), (0.3, 0.9), (0.5, 0.5)]:
        assert raw.density(x, y) == pytest.approx(16 * x * (1 - y))
    assert raw.conflict == pytest.approx(1 / 3)
    assert normalized.conflict == pytest.approx(1 / 3)
    assert raw.bel(0, 1) == pytest.approx(2 / 3)
    assert normalized.bel(0, 1) == pytest.approx(1)
    assert normalized.bel(0.25, 0.75) == pytest.approx(1 / 2)
    assert normalized.pl(0.25, 0.75) == pytest.approx(115 / 128)
    assert normalized.q(0.25, 0.75) == pytest.approx(3 / 128)


def test_nonuniform_queries() -> None:
    """用线性密度检验端点顺序、单点查询和域外查询。

    Usage:
        区分覆盖与相交

        对 6x 积分，右端点分布函数为 y³，左端点分布函数为 3x²−2x³。
        用两侧不相交质量的补集独立计算似然度。

    **Args:** 无需传参。

    Returns:
        None: 三个查询与解析积分一致。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001) 的区间信任函数。

    Examples:
        >>> test_nonuniform_queries() is None
        True
    """
    source = IntervalEvidence(0, 1, lambda x, y: 6 * x, panels=3)
    assert source.bel(0.25, 0.75) == pytest.approx(5 / 16)
    assert source.pl(0.25, 0.75) == pytest.approx(53 / 64)
    assert source.q(0.25, 0.75) == pytest.approx(3 / 64)
    assert source.bel(-1, 0.5) == pytest.approx(1 / 8)
    assert source.q(-1, 0.5) == source.pl(2, 3) == source.bel(0.5, 0.5) == 0
    assert source.pl(0.5, 0.5) == pytest.approx(3 / 8)
    assert source.q(0.5, 0.5) == pytest.approx(3 / 8)
    raw = source.combine(IntervalEvidence(0, 1, lambda x, y: 2), False)
    assert raw.q(0.25, 0.75) == pytest.approx(3 / 512)


def test_shifted_support() -> None:
    """核对不同支持域的交集及极小非空质量。

    Usage:
        检查高冲突归一化

        两单位域重合宽度为 d 时，左侧来源的右端点不小于另一来源左端点的概率为
        2d²−4d³/3+d⁴/6。再扣除反向分离概率 d⁴/6（四个端点均在重叠域且顺序固定）。

    **Args:** 无需传参。

    Returns:
        None: 支持域、共同度和质量均吻合。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，§4.3。

    Examples:
        >>> test_shifted_support() is None
        True
    """
    left = IntervalEvidence(0, 1, lambda x, y: 2)
    for width in (0.5, 2 ** -28, 2 ** -53):
        start = 1 - width
        right = IntervalEvidence(start, start + 1, lambda x, y: 2)
        raw = left.combine(right, False)
        expected = 2 * width**2 - 4 * width**3 / 3
        assert (raw.lower, raw.upper) == (start, 1)
        assert raw.bel(-1, 3) == pytest.approx(expected, rel=1e-7, abs=0)
        assert raw.density(0.2, 0.3) == 0
        assert raw.q(0, 1) == 0
        assert right.combine(left).pl(-1, 3) == pytest.approx(1)
    wide = IntervalEvidence(-4, 1, lambda x, y: 2 / 25)
    assert wide.q(-3, 1 - 2**-53) == pytest.approx(2**-53 * 2 / 25, rel=1e-12, abs=0)


def test_translation_invariance() -> None:
    """整体平移保持常数密度、线性密度和它们的交集质量。

    **Args:** 无需传参。大坐标上的单位区间用来检测积分节点过早舍入。

    Returns:
        None: 冲突量、区间查询和交集密度与原点处的解析值吻合。

    Examples:
        >>> test_translation_invariance()
    """
    for origin in (1e9, -1e14):
        end = origin + 1
        source = IntervalEvidence(origin, end, lambda x, y: 2)
        result = source.combine(source)
        a, b = origin + 0.25, origin + 0.75
        assert result.conflict == pytest.approx(1 / 3, abs=1e-12)
        assert result.bel(a, b) == pytest.approx(0.5, abs=1e-12)
        assert result.pl(a, b) == pytest.approx(115 / 128, abs=1e-12)
        assert result.q(a, b) == pytest.approx(3 / 128, abs=1e-12)
        assert result.density(a, b) == pytest.approx(1.5, abs=1e-12)
        linear = IntervalEvidence(origin, end, lambda x, y, start=origin: 6 * (x - start))
        assert linear.bel(origin, origin + 0.5) == pytest.approx(1 / 8, abs=1e-12)
        assert linear.pl(a, b) == pytest.approx(53 / 64, abs=1e-12)
        assert linear.q(a, b) == pytest.approx(3 / 64, abs=1e-12)
        # 两个来源的共同度相乘得到 6 x³(1-y)²，交集密度为 36 x²(1-y)。
        mixed = linear.combine(source, normalize=False)
        assert mixed.bel(origin, end) == pytest.approx(3 / 5, abs=1e-12)
        assert mixed.density(a, b) == pytest.approx(9 / 16, abs=1e-12)


def test_total_conflict() -> None:
    """核对空交与仅支持域端点接触两种全冲突。

    Usage:
        检查没有非空质量时的返回值

        连续密度在单个端点上的质量为零。保留冲突时三种查询均为零。

    **Args:** 无需传参。

    Returns:
        None: 归一化被拒绝，原始冲突完整保留。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，式 (19)。

    Examples:
        >>> test_total_conflict() is None
        True
    """
    left = IntervalEvidence(0, 1, lambda x, y: 2)
    for start in (1, 2):
        right = IntervalEvidence(start, start + 1, lambda x, y: 2)
        with pytest.raises(ValueError, match="完全冲突"):
            left.combine(right)
        raw = left.combine(right, False)
        assert raw.conflict == 1
        assert raw.bel(0, 3) == raw.pl(0, 3) == raw.q(1, 1) == 0


def test_invalid_inputs() -> None:
    """拒绝无效密度、积分参数、支持域与查询。

    Usage:
        检查负密度与总质量错误

        线性函数 9x−1 的积分为一，但端点附近取负值，必须单独检查。

    **Args:** 无需传参。

    Returns:
        None: 非法输入均触发对应异常。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001) 的区间密度定义。

    Examples:
        >>> test_invalid_inputs() is None
        True
    """
    for density in (lambda x, y: 9 * x - 1, lambda x, y: 1, lambda x, y: math.nan,
                    lambda x, y: math.inf, lambda x, y: 0):
        with pytest.raises(ValueError):
            IntervalEvidence(0, 1, density)
    with pytest.raises(TypeError):
        IntervalEvidence(0, 1, lambda x, y: True)
    with pytest.raises(TypeError):
        IntervalEvidence(0, 1, None)
    with pytest.raises(TypeError):
        IntervalEvidence(0, 1, lambda x, y: 2, panels=True)
    with pytest.raises(ValueError):
        IntervalEvidence(0, 1, lambda x, y: 2, panels=0)
    source = IntervalEvidence(0, 1, lambda x, y: 2)
    with pytest.raises(TypeError):
        source.combine(source, normalize=1)
    for a, b in [(1, 0), (0, math.inf), (math.nan, 1)]:
        with pytest.raises(ValueError):
            IntervalEvidence(a, b, lambda x, y: 2)
        for query in (source.bel, source.pl, source.q, source.density):
            with pytest.raises(ValueError):
                query(a, b)


def test_oscillating_density() -> None:
    r"""用解析积分检查振荡密度的局部精度。

    对密度 $2+1.99x\sin(kx)$，全域上振荡项积分为零。只检验全域会漏掉局部误差。

    **Args:** 无需传参，使用 16 个完整周期。

    Returns:
        None: 互补区间的信任度和似然度分别满足解析结果。

    Examples:
        >>> test_oscillating_density()
    """
    k = 32 * math.pi
    source = IntervalEvidence(0, 1, lambda x, y: 2 + 1.99 * x * math.sin(k * x))
    a = 0.1
    left = a**2 + 1.99 * (2 * (1 - math.cos(k * a)) / k**3 - a * math.sin(k * a) / k**2)
    assert source.bel(0, a) == pytest.approx(left, abs=1e-11)
    assert source.pl(a, 1) == pytest.approx(1 - left, abs=1e-11)


def test_three_independent_intervals() -> None:
    r"""用六个独立均匀端点的排序核对三次观测。

    六个端点的三种来源一共可以排出 90 个不同序列。恰有 36 个序列前三位
    来自不同来源，此时三个区间存在公共交集。原始共同度为单源共同度的三次方。

    **Args:** 无需传参，使用单位三角形。

    Returns:
        None: 直接的三源合取与分步归一化给出相同的条件分布。

    Examples:
        >>> test_three_independent_intervals()
    """
    source = IntervalEvidence(0, 1, lambda left, right: 2.0)
    raw = source.combine(source, False).combine(source, False)
    normalized = source.combine(source.combine(source))
    assert raw.conflict == pytest.approx(3 / 5)
    assert raw.bel(0, 1) == pytest.approx(2 / 5)
    assert raw.q(0.25, 0.75) == pytest.approx(1 / 512)
    assert normalized.conflict == pytest.approx(2 / 5)
    assert normalized.q(0.25, 0.75) == pytest.approx(5 / 1024)
    assert normalized.density(0.25, 0.75) == pytest.approx(45 / 64)

    middle = IntervalEvidence(0.25, 1.25, lambda x, y: 2)
    last = IntervalEvidence(0.5, 1.5, lambda x, y: 2)
    shifted = source.combine(middle, False).combine(last, False)
    assert shifted.conflict == pytest.approx(0.8)
    assert shifted.bel(0.5, 1) == pytest.approx(0.2)
    assert shifted.pl(0.5, 1) == pytest.approx(0.2)
    assert shifted.q(0.6, 0.8) == pytest.approx(0.010584)


def test_nonuniform_intersection() -> None:
    r"""在重叠支持域上用多项式的解析积分核对三源合取。

    令 $c=1/8$。在 $c\le x\le y\le 1$ 上，三份证据的共同度之积是
    $18x^3(x-c)(1-y)^2(1+c-y)^2$。对负混合偏导分别在整个三角形、
    查询内的小三角形和与查询相交的区域积分，得到下列分数。

    **Args:** 无需传参。前两个来源分别偏向较大的左端点和较小的右端点。

    Returns:
        None: 原始分布与改变融合顺序后逐步归一化的分布都符合解析积分。

    Examples:
        >>> test_nonuniform_intersection()
    """
    first = IntervalEvidence(0, 1, lambda x, y: 6 * x)
    second = IntervalEvidence(0.125, 1.125, lambda x, y: 6 * (1.125 - y))
    third = IntervalEvidence(0, 1, lambda x, y: 2)
    raw = first.combine(second, False).combine(third, False)
    normalized = second.combine(third.combine(first))
    mass = 25890669 / 83886080
    assert raw.conflict == pytest.approx(1 - mass, abs=1e-12)
    for result, scale in ((raw, 1.0), (normalized, mass)):
        assert result.bel(0.25, 0.75) == pytest.approx(531831 / 2293760 / scale, abs=1e-12)
        assert result.pl(0.25, 0.75) == pytest.approx(2646129 / 9175040 / scale, abs=1e-12)
        assert result.q(0.25, 0.75) == pytest.approx(81 / 262144 / scale, abs=1e-12)
