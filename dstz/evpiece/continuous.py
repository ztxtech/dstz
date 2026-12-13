"""有限实轴上的随机闭区间。端点联合密度以 dl dr 为测度，不含点质量或对角线质量。

Smets 的 [Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001)
在[作者稿](https://iridia.ulb.ac.be/~psmets/Continuous.pdf) 第 4.3.1 节定义 4.4 给出
交集密度的四项。独立来源的交集包含指定区间，当且仅当两个来源都包含它。
因此未归一共同度是两个共同度的乘积，见定理 4.8 式 (20)。
"""

import math
from collections.abc import Callable
from numbers import Real
from typing import Optional


def _finite(value: Real) -> float:
    """检查端点或密度是否为有限实数。

    Usage:
        检查区间数据的类型

        排查端点或密度报错时，先单独检查读入的值。示例把整数 `2` 转成 `2.0`。
        如果输入是布尔标记或无穷大，应回到原始记录查明原因。

    Args:
        value (Real): 待检查的实数。

    Returns:
        float: 有限数值。

    Raises:
        TypeError: 输入不是实数或为布尔值。
        ValueError: 数值非有限。

    References:
        [Python math.isfinite](https://docs.python.org/3/library/math.html#math.isfinite)。

    Examples:
        >>> from dstz.evpiece.continuous import _finite
        >>> _finite(2)
        2.0
    """
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError("端点和密度必须是实数")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("端点和密度必须有限")
    return result


# Gauss 7 点与 Kronrod 15 点共用节点。各列为正节点、两组权重，见 QUADPACK DQK15。
_RULE = (
    (0.20778495500789847, 0.0, 0.20443294007529889),
    (0.40584515137739717, 0.38183005050511894, 0.19035057806478542),
    (0.5860872354676911, 0.0, 0.1690047266392679),
    (0.7415311855993945, 0.27970539148927667, 0.14065325971552592),
    (0.8648644233597691, 0.0, 0.10479001032225019),
    (0.9491079123427585, 0.1294849661688697, 0.06309209262997855),
    (0.9914553711208126, 0.0, 0.022935322010529224),
)


class IntervalEvidence:
    r"""用光滑的联合概率密度描述随机闭区间 $[l,r]$。

    设支持域为 $[L,U]$，左、右端点的联合密度为 $f(l,r)$。构造时要求

    $$
    \int_L^U \int_l^U f(l,r)\,\mathrm{d}r\,\mathrm{d}l=1.
    $$

    只处理有连续密度的端点对。单点区间上的集中质量需要另行建模。

    Usage:
        用端点分布描述测量范围

        如果每次测量只给出一个范围，先确定所有可能端点的上下限，再用函数描述
        各种端点对出现的密度。示例把端点限制在 `[0, 1]`，左端点不能超过右端点，
        所以可选区域的面积为 `0.5`，均匀密度应填 `2`。
        `bel(0, 0.5)` 返回 `0.25`，表示四分之一的区间完全落在左半段。

    构造参数和积分精度见 `__init__`。融合结果引用原始分布，密度函数在整个查询期间须保持一致。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，§4.3。

    Examples:
        >>> from dstz.evpiece.continuous import IntervalEvidence
        >>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
        0.25
    """

    def __init__(self, lower: float, upper: float, density: Callable[[float, float], float],
                 *, panels: int = 2) -> None:
        """检查支持域及三角形上的总质量。

        Usage:
            调节光滑密度的积分精度

            先用默认的 `panels=2` 计算，再将分段数翻倍，比较关心的查询结果是否稳定。
            每段按 Gauss–Kronrod 估计误差并自适应细分。构造时只检查采样点和三个顶点，窄峰或局部负值可能漏检。
            示例把支持域改为 `[0, 2]`，端点对的可选面积变为 `2`，常数密度取 `0.5` 才能使总质量为 `1`。

        Args:
            lower (float): 左端点下限。
            upper (float): 右端点上限，要求跨度有限且为正。
            density (Callable[[float, float], float]): 在 lower ≤ l ≤ r ≤ upper 上确定、光滑的联合密度。
            panels (int): 每维初始分段数，须为正整数，默认 2。

        Returns:
            None: 保存密度并将初始冲突设为零。

        Raises:
            TypeError: 端点或密度值非实数，密度不可调用，分段数非整数。
            ValueError: 支持域、分段数或密度非法，总质量与 1 相差超过 1e-9。

        References:
            [NIST DLMF §3.5(v)](https://dlmf.nist.gov/3.5#v) 的高斯求积公式。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
            >>> round(e.bel(0, 2), 8)
            1.0
        """
        self.lower, self.upper = _finite(lower), _finite(upper)
        if self.lower >= self.upper or not math.isfinite(self.upper - self.lower):
            raise ValueError("支持域须有有限正长度")
        if not callable(density):
            raise TypeError("密度必须可调用")
        if isinstance(panels, bool) or not isinstance(panels, int):
            raise TypeError("分段数必须是整数")
        if panels < 1:
            raise ValueError("分段数必须为正")
        self.panels = panels
        self._density = density
        self._sources = None
        self._scale = 1.0
        self.conflict = 0.0
        self.density(self.lower, self.lower)
        self.density(self.lower, self.upper)
        self.density(self.upper, self.upper)
        if abs(self.bel(self.lower, self.upper) - 1) > 1e-9:
            raise ValueError("密度积分须为 1，请检查密度或增加分段数")

    def _integrate(self, function: Callable[[float], float], a: float, b: float) -> float:
        """分段积分，用七点与十五点的结果之差估计误差。

        每段比较 7 点 Gauss 与 15 点 Kronrod 结果，目标相对误差为 1e-9，
        绝对误差预算 1e-12 按区间长度分摊。两种估计相差较大时对半细分。

        Usage:
            对单个端点积分

            调试端点积分时，先用能手算的单变量函数核对上下界。示例对 `x` 从 0 积到 1，
            返回值 `0.5` 等于直线与横轴围成的三角形面积。

        Args:
            function (Callable[[float], float]): 有限区间上的光滑被积函数。
            a (float): 积分下界。
            b (float): 积分上界。

        Returns:
            float: 数值积分，若 b ≤ a 则为零。

        Raises:
            ValueError: 细分达到 12 层或已无可表示的中点，误差估计仍超出阈值。

        References:
            A. S. Kronrod（1965），*Nodes and Weights of Quadrature Formulas*。
            [QUADPACK 的 DQK15 节点与权重](https://www.netlib.org/quadpack/dqk15.f)。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> e = IntervalEvidence(0, 1, lambda l, r: 2)
            >>> round(e._integrate(lambda x: x, 0, 1), 8)
            0.5
        """
        if b <= a:
            return 0.0
        width = (b - a) / self.panels
        points = [a + i * width for i in range(self.panels)] + [b]
        pending = [(points[i], points[i + 1], 0) for i in range(self.panels)]
        pieces = []
        while pending:
            left, right, depth = pending.pop()
            half = (right - left) / 2
            middle = left + half
            center = half * function(middle)
            gauss = 0.4179591836734694 * center
            kronrod = 0.20948214108472782 * center
            for node, gauss_weight, kronrod_weight in _RULE:
                lo = max(left, middle - half * node)
                hi = min(right, middle + half * node)
                pair = half * function(lo) + half * function(hi)
                gauss += gauss_weight * pair
                kronrod += kronrod_weight * pair
            budget = 1e-12 / (self.panels * 2**depth)
            if math.isclose(gauss, kronrod, rel_tol=1e-9, abs_tol=budget):
                pieces.append(kronrod)
                continue
            if depth >= 12 or not left < middle < right:
                raise ValueError("区间积分未收敛，请检查密度并增加初始分段数")
            pending.extend([(left, middle, depth + 1), (middle, right, depth + 1)])
        return math.fsum(pieces)

    def density(self, x: float, y: float) -> float:
        """读取区间 [x, y] 的端点密度，在支持域之外取零。

        Usage:
            区分密度与区间质量

            检查自定义的密度函数时，传入一对端点。示例在 `(0.2, 0.8)` 处返回 `2.0`。
            密度可以大于 1，单个端点对的概率仍为零。要算落在某个范围内的质量，请用 `bel`。

        Args:
            x (float): 有限左端点。
            y (float): 不小于 x 的有限右端点。

        Returns:
            float: 相对于 dx dy 的联合密度。

        Raises:
            TypeError: 坐标或密度值不是实数。
            ValueError: 端点倒置、输入非有限或密度为负。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，第 3 节的端点密度。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
            2.0
        """
        x, y = _interval(x, y)
        if x < self.lower or y > self.upper:
            return 0.0
        if self._sources is not None:
            return _finite(self._terms(x, y)[3])
        return self._value(x, y)

    def _value(self, x: float, y: float) -> float:
        """在原始支持域内求用户给出的密度，检查每个采样值。

        Usage:
            在积分节点上检查密度

            积分器已经确定左右端点的顺序，只需检查回调返回的数值。

        Args:
            x: 原始坐标下的左端点。
            y: 原始坐标下的右端点。

        Returns:
            float: 非负、有限的端点联合密度。

        Raises:
            TypeError: 密度返回布尔值或非实数。
            ValueError: 密度为负或非有限。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，第 3 节。

        Examples:
            >>> from dstz import IntervalEvidence
            >>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
            3.0
        """
        value = _finite(self._density(x, y))
        if value < 0:
            raise ValueError("密度不能为负")
        return value

    def _sample(self, left_origin: float, x: float, right_origin: float, y: float) -> float:
        """在局部坐标上采样，必要时在相邻浮点数之间做三角形线性插值。

        Usage:
            处理远离零点的小区间

            设原点是一个很大的时间戳。加上测量偏移时若低位被舍入，用相邻坐标
            上的密度恢复线性变化。沿左下到右上的对角线划分网格，采样始终满足左端点
            小于等于右端点。曲率很大的密度宜先把时间戳换成相对于起点的秒数。

        Args:
            left_origin: 左端点积分的局部原点。
            x: 左端点相对 `left_origin` 的偏移。
            right_origin: 右端点积分的局部原点。
            y: 右端点相对 `right_origin` 的偏移。

        Returns:
            float: 近似的联合密度，对线性函数精确到浮点舍入误差。

        References:
            Python [math.fsum](https://docs.python.org/3/library/math.html#math.fsum)
            和 [math.nextafter](https://docs.python.org/3/library/math.html#math.nextafter)。

        Examples:
            >>> from dstz import IntervalEvidence
            >>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
            >>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
            0.6
        """
        left, right = left_origin + x, right_origin + y
        if left - left_origin == x and right - right_origin == y:
            return self._value(left, right)
        bounds = []
        for point, origin, offset in ((left, left_origin, x), (right, right_origin, y)):
            error = math.fsum((origin, offset, -point))
            neighbor = math.nextafter(point, self.upper if error > 0 else self.lower)
            if error == 0 or neighbor == point:
                bounds.append((point, point, 0.0))
            elif error > 0:
                bounds.append((point, neighbor, error / (neighbor - point)))
            else:
                bounds.append((neighbor, point, 1 + error / (point - neighbor)))
        (x0, x1, wx), (y0, y1, wy) = bounds
        if wx <= wy:
            return math.fsum(((1 - wy) * self._value(x0, y0), (wy - wx) * self._value(x0, y1),
                              wx * self._value(x1, y1)))
        return math.fsum(((1 - wx) * self._value(x0, y0), (wx - wy) * self._value(x1, y0),
                          wy * self._value(x1, y1)))

    def bel(self, a: float, b: float) -> float:
        r"""累加完全包含在查询区间内的非空焦元质量。

        将查询与支持域取交，记交集为 $[a',b']$。交集为空时返回零，否则对端点密度 $f$ 积分。

        $$
        \mathrm{Bel}([a,b])=\int_{a'}^{b'}\int_l^{b'} f(l,r)\,\mathrm{d}r\,\mathrm{d}l.
        $$

        Usage:
            计算完全落在目标范围内的质量

            要求整个测量范围都在允许区间内时用 `bel`。示例查询 `[-1, 0.5]`，
            端点只能落在 `[0, 1]`，所以有效范围是 `[0, 0.5]`。返回的 `0.25`
            只计入左右端点都在这个范围内的区间，跨过 `0.5` 的区间不计入。

        Args:
            a (float): 查询下界。
            b (float): 查询上界。

        Returns:
            float: 信任度，不含空集质量。

        Raises:
            TypeError: 端点非实数。
            ValueError: 端点倒置、非有限或积分未收敛。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，定理 3.1 式 (5)。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
            0.25
        """
        a, b = _interval(a, b)
        a, b = max(a, self.lower), min(b, self.upper)
        return self._left_mass(a, b, b)

    def pl(self, a: float, b: float) -> float:
        r"""累加与查询区间相交的焦元质量。

        在支持域 $[L,U]$ 内，对满足 $l\le b$ 且 $r\ge a$ 的端点对积分。
        记端点密度为 $f$，实现按左端点是否小于 $a$ 分成两部分。

        $$
        \mathrm{Pl}([a,b])=\iint_{\substack{L\le l\le r\le U\\l\le b,\ r\ge a}}f(l,r)\,\mathrm{d}r\,\mathrm{d}l.
        $$

        Usage:
            计算与查询至少有一点重合的质量

            想知道测量范围是否可能包含某个值，就把它同时作为查询的两个端点。
            示例中一半区间覆盖 `0.5`，所以 `pl(0.5, 0.5)` 返回 `0.5`。
            同一组数据的 `bel(0.5, 0.5)` 为零，因为连续密度没有集中在该点的质量。

        Args:
            a (float): 查询下界。
            b (float): 查询上界。

        Returns:
            float: 与查询相交的质量。

        Raises:
            TypeError: 端点非实数。
            ValueError: 端点倒置、非有限或积分未收敛。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，定理 3.1 式 (6)。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
            >>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
            (0.5, 0.0)
        """
        a, b = _interval(a, b)
        a, b = max(a, self.lower), min(b, self.upper)
        if a > b:
            return 0.0
        return self.q(a, a) + self._left_mass(a, b, None)

    def q(self, a: float, b: float) -> float:
        r"""累加覆盖整个查询区间的焦元质量。

        对支持域 $[L,U]$ 内的查询，左端点须不大于 $a$，右端点须不小于 $b$。
        在这个矩形上积分端点密度 $f$。查询超出支持域时返回零。

        $$
        Q([a,b])=\int_L^a\int_b^U f(l,r)\,\mathrm{d}r\,\mathrm{d}l.
        $$

        Usage:
            查询包含整个目标区间的质量

            要求一次测量同时容纳 `0.25` 到 `0.75` 的全部取值时用 `q`。
            左端点只能落在 `[0, 0.25]`，右端点只能落在 `[0.75, 1]`。
            示例中密度为 `2`，所以合格的区间占 `2 × 0.25 × 0.25 = 0.125`。

        Args:
            a (float): 查询下界。
            b (float): 查询上界。

        Returns:
            float: 共同度，即包含查询的质量。

        Raises:
            TypeError: 端点非实数。
            ValueError: 端点倒置、非有限或积分未收敛。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，定理 3.1 式 (7)。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
            0.125
        """
        a, b = _interval(a, b)
        if a < self.lower or b > self.upper:
            return 0.0
        if self._sources is not None:
            first, second = self._sources
            return first.q(a, b) * second.q(a, b) / self._scale
        return self._integrate(
            lambda x: self._integrate(lambda y: self._sample(a, x, b, y), 0.0, self.upper - b),
            self.lower - a, 0.0)

    def _left_mass(self, a: float, b: float, stop: Optional[float]) -> float:
        r"""累加左端点落在 $[a,b]$ 且右端点不超过指定上界的非空质量。

        Usage:
            对交集的左端点积分

            以 `a` 为局部原点。积分区间的长度直接由端点差给出，只有传入密度函数
            时才加回原点。这样即使 `a` 很大，分段节点之间的距离也能保留。

        Args:
            a: 与支持域相交后的左边界。
            b: 与支持域相交后的右边界。
            stop: 右端点上界。信任度取 `b`，似然度和非空质量取 `None`。

        Returns:
            float: 满足条件的质量，空范围返回零。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，式 (5)–(7)。

        Examples:
            >>> from dstz import IntervalEvidence
            >>> e = IntervalEvidence(0, 1, lambda x, y: 2)
            >>> round(e._left_mass(0, 0.5, None), 6)
            0.75
        """
        if self._sources is None:
            end = self.upper if stop is None else stop
            return self._integrate(
                lambda x: self._integrate(lambda y: self._sample(a, x, a, y), x, end - a),
                0.0, b - a)
        return self._integrate(lambda x: self._slice(a, x, stop)[1], 0.0, b - a)

    def _slice(self, origin: float, x: float,
               stop: Optional[float]) -> tuple[float, float, float, float]:
        r"""按右端点是否超过上界，将覆盖同一点的区间分为两组。

        记 $t=\text{origin}+x$。第一组满足 $l\le t\le r\le b$，第二组满足
        $l\le t\le b<r$。每组同时计算区域质量和固定 $l=t$ 时的边界密度。
        两区间的交集落入第一组有两种互斥情形。第一个区间属于第一组，或
        第一个属于第二组且第二个属于第一组。用乘积求导法则计算左边界密度。

        Usage:
            核对狭窄查询区间的质量

            直接积分第一组，避免两次近似相等的共同度相减。例中固定左端点为
            `0.25`，对右端点从 `0.25` 积到 `0.75`，得到边界密度 `1`。

        Args:
            origin: 查询区间的左端点，作为积分的局部原点。
            x: 从原点到当前左端点的距离。
            stop: 右端点上界 $b$，取 `None` 时所有非空交集均计入第一组。

        Returns:
            tuple[float, float, float, float]: 第一组质量和边界密度，第二组质量和边界密度。

        References:
            [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001)，式 (19) 的交集运算。

        Examples:
            >>> from dstz import IntervalEvidence
            >>> e = IntervalEvidence(0, 1, lambda x, y: 2)
            >>> round(e._slice(0, 0.25, 0.75)[1], 6)
            1.0
        """
        if self._sources is None:
            end = self.upper - origin
            split = end if stop is None else stop - origin
            values = []
            for lower, upper in ((x, split), (split, end)):
                if lower >= upper:
                    values.extend((0.0, 0.0))
                    continue
                mass = self._integrate(
                    lambda left, start=lower, end=upper: self._integrate(
                        lambda right: self._sample(origin, left, origin, right), start, end),
                    self.lower - origin, x)
                edge = self._integrate(lambda r: self._sample(origin, x, origin, r), lower, upper)
                values.extend((mass, edge))
            return tuple(values)

        first, second = self._sources
        one = first._slice(origin, x, stop)
        p1, d1, tail1, edge1 = one
        p2, d2, tail2, edge2 = one if first is second else second._slice(origin, x, stop)
        mass = p1 * (p2 + tail2) + tail1 * p2
        edge = d1 * (p2 + tail2) + p1 * (d2 + edge2) + edge1 * p2 + tail1 * d2
        return (mass / self._scale, edge / self._scale, tail1 * tail2 / self._scale,
                (edge1 * tail2 + tail1 * edge2) / self._scale)

    def _terms(self, x: float, y: float) -> tuple[float, float, float, float]:
        r"""同时求共同度、两个端点的边界积分与联合密度。

        记 $Q=Q([x,y])$。四项依次为 $Q$、$Q_x$、$-Q_y$ 和 $-Q_{xy}$。
        两个独立来源的原始共同度相乘。用乘积求导法则合并这四项，逐层应用
        相应的归一化因子。只有最初的端点密度需要数值积分。

        Usage:
            核对多次融合的局部密度

            在交集支持域上选取端点，用 `density` 读取最后一项。两个均匀来源的
            未归一密度为 $16x(1-y)$，在 $(0.25,0.75)$ 处为 1。

        Args:
            x: 支持域内的左端点。
            y: 支持域内的右端点，须满足 `x <= y`。

        Returns:
            tuple[float, float, float, float]: 共同度、左边界积分、右边界积分和密度。

        References:
            [Smets（2005）](https://doi.org/10.1016/j.ijar.2005.04.001) 式 (19)–(20)。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> e = IntervalEvidence(0, 1, lambda left, right: 2)
            >>> round(e.combine(e, False).density(0.25, 0.75), 6)
            1.0
        """
        if self._sources is None:
            left = self._integrate(lambda upper: self._sample(x, 0.0, y, upper), 0.0, self.upper - y)
            right = self._integrate(lambda lower: self._sample(x, lower, y, 0.0), self.lower - x, 0.0)
            return self.q(x, y), left, right, self.density(x, y)

        first, second = self._sources
        q1, left1, right1, density1 = first._terms(x, y)
        q2, left2, right2, density2 = second._terms(x, y)
        density = math.fsum((density1 * q2, density2 * q1, left1 * right2, left2 * right1))
        return (q1 * q2 / self._scale,
                (left1 * q2 + left2 * q1) / self._scale,
                (right1 * q2 + right2 * q1) / self._scale,
                density / self._scale)

    def combine(self, other: 'IntervalEvidence', normalize: bool = True) -> 'IntervalEvidence':
        r"""对独立来源的随机区间取交集，按需归一化非空质量。

        交集覆盖查询区间时，两个原区间都覆盖它。记两个来源的共同度为 $Q_1,Q_2$，
        未归一化的交集密度为 $f_{\cap}$，其左右端点为 $x,y$。

        $$
        f_{\cap}(x,y)=-\frac{\partial^2}{\partial x\,\partial y}
        \bigl[Q_1([x,y])Q_2([x,y])\bigr].
        $$

        对交集的左端点边界密度积分得到非空质量 $s$，避免高冲突时用两个相近的数相减来求分母。
        `conflict` 记录 $1-s$（舍入产生的负值取零），归一化时用 $f_{\cap}/s$。

        Usage:
            在融合后检查冲突比例

            两个独立来源采用相同的端点分布时，可以用同一个分布对象演示融合。示例中三分之一的
            区间对不相交。传 `normalize=False` 时，整个支持域上的非空质量约为 `0.666667`。
            默认归一化后该值为 `1.0`，仍可用 `conflict` 查看归一化前的冲突。
            高冲突时受浮点精度影响，`conflict` 可能显示为 `1.0`。逐层合并共同度和导数，
            分段数取两个来源的较大值。

        Args:
            other (IntervalEvidence): 独立来源。
            normalize (bool): 默认 True，除以非空质量。False 保留原始非空密度。

        Returns:
            IntervalEvidence: 支持域为原两域之交。空交时下界大于上界，所有查询为零。

        Raises:
            TypeError: 来源或归一化开关类型错误。
            ValueError: 完全冲突时要求归一化，或非空积分异常。

        References:
            [Smets（2005）作者稿](https://iridia.ulb.ac.be/~psmets/Continuous.pdf)
            式 (19) 给出交集端点，式 (20) 给出未归一共同度乘积。
            在混合偏导存在时，式 (12) 从共同度还原密度。本实现可再按非空质量归一化。

        Examples:
            >>> from dstz.evpiece.continuous import IntervalEvidence
            >>> source = IntervalEvidence(0, 1, lambda left, right: 2)
            >>> raw = source.combine(source, normalize=False)
            >>> normalized = source.combine(source)
            >>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
            (0.666667, 1.0)
            >>> round(normalized.conflict, 6)
            0.333333
        """
        if not isinstance(other, IntervalEvidence) or not isinstance(normalize, bool):
            raise TypeError("需要区间证据和布尔归一化开关")
        result = object.__new__(IntervalEvidence)
        result.lower = max(self.lower, other.lower)
        result.upper = min(self.upper, other.upper)
        result.panels = max(self.panels, other.panels)
        result._sources = (self, other)
        result._scale = 1.0
        # 对交集左端点的边界密度积分，直接得到非空质量。
        mass = result._left_mass(result.lower, result.upper, None)
        if mass > 1 + 1e-9:
            raise ValueError("交集质量超过 1，请增加积分分段数")
        result.conflict = max(0.0, 1 - mass)
        if normalize:
            if mass == 0:
                raise ValueError("完全冲突，无法归一化")
            result._scale = mass
        return result


def _interval(a: float, b: float) -> tuple[float, float]:
    """检查查询区间的端点顺序。

    Usage:
        检查单点查询

        检查单点查询时，将相同的值传给两个端点。示例的两个 `1` 都转为 `1.0`，
        区间仍然有效。只有左端点大于右端点时才会触发顺序错误。

    Args:
        a (float): 有限左端点。
        b (float): 有限右端点。

    Returns:
        tuple[float, float]: 按原顺序返回两个端点。

    Raises:
        TypeError: 端点不是实数。
        ValueError: 端点非有限或倒置。

    References:
        [Smets (2005)](https://doi.org/10.1016/j.ijar.2005.04.001) 的闭区间约定。

    Examples:
        >>> from dstz.evpiece.continuous import _interval
        >>> _interval(1, 1)
        (1.0, 1.0)
    """
    a, b = _finite(a), _finite(b)
    if a > b:
        raise ValueError("左端点不能大于右端点")
    return a, b
