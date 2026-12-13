# 用区间表示和融合连续证据

[`dstz.evpiece.continuous` 的 API](../../../api/evpiece/continuous.md)

## 用端点分布描述测量范围 {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

如果每次测量只给出一个范围，先确定所有可能端点的上下限，再用函数描述
各种端点对出现的密度。示例把端点限制在 `[0, 1]`，左端点不能超过右端点，
所以可选区域的面积为 `0.5`，均匀密度应填 `2`。
`bel(0, 0.5)` 返回 `0.25`，表示四分之一的区间完全落在左半段。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## 调节光滑密度的积分精度 {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

先用默认的 `panels=2` 计算，再将分段数翻倍，比较关心的查询结果是否稳定。
每段按 Gauss–Kronrod 估计误差并自适应细分。构造时只检查采样点和三个顶点，窄峰或局部负值可能漏检。
示例把支持域改为 `[0, 2]`，端点对的可选面积变为 `2`，常数密度取 `0.5` 才能使总质量为 `1`。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## 区分密度与区间质量 {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

检查自定义的密度函数时，传入一对端点。示例在 `(0.2, 0.8)` 处返回 `2.0`。
密度可以大于 1，单个端点对的概率仍为零。要算落在某个范围内的质量，请用 `bel`。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## 计算完全落在目标范围内的质量 {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

要求整个测量范围都在允许区间内时用 `bel`。示例查询 `[-1, 0.5]`，
端点只能落在 `[0, 1]`，所以有效范围是 `[0, 0.5]`。返回的 `0.25`
只计入左右端点都在这个范围内的区间，跨过 `0.5` 的区间不计入。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## 计算与查询至少有一点重合的质量 {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

想知道测量范围是否可能包含某个值，就把它同时作为查询的两个端点。
示例中一半区间覆盖 `0.5`，所以 `pl(0.5, 0.5)` 返回 `0.5`。
同一组数据的 `bel(0.5, 0.5)` 为零，因为连续密度没有集中在该点的质量。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## 查询包含整个目标区间的质量 {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

要求一次测量同时容纳 `0.25` 到 `0.75` 的全部取值时用 `q`。
左端点只能落在 `[0, 0.25]`，右端点只能落在 `[0.75, 1]`。
示例中密度为 `2`，所以合格的区间占 `2 × 0.25 × 0.25 = 0.125`。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## 在融合后检查冲突比例 {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

两个独立来源采用相同的端点分布时，可以用同一个分布对象演示融合。示例中三分之一的
区间对不相交。传 `normalize=False` 时，整个支持域上的非空质量约为 `0.666667`。
默认归一化后该值为 `1.0`，仍可用 `conflict` 查看归一化前的冲突。
高冲突时受浮点精度影响，`conflict` 可能显示为 `1.0`。逐层合并共同度和导数，
分段数取两个来源的较大值。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 检查区间数据的类型 {#usage-dstz.evpiece.continuous._finite}

[`_finite` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

排查端点或密度报错时，先单独检查读入的值。示例把整数 `2` 转成 `2.0`。
如果输入是布尔标记或无穷大，应回到原始记录查明原因。

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### 对单个端点积分 {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

调试端点积分时，先用能手算的单变量函数核对上下界。示例对 `x` 从 0 积到 1，
返回值 `0.5` 等于直线与横轴围成的三角形面积。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### 在积分节点上检查密度 {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

积分器已经确定左右端点的顺序，只需检查回调返回的数值。

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### 处理远离零点的小区间 {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

设原点是一个很大的时间戳。加上测量偏移时若低位被舍入，用相邻坐标
上的密度恢复线性变化。沿左下到右上的对角线划分网格，采样始终满足左端点
小于等于右端点。曲率很大的密度宜先把时间戳换成相对于起点的秒数。

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### 对交集的左端点积分 {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

以 `a` 为局部原点。积分区间的长度直接由端点差给出，只有传入密度函数
时才加回原点。这样即使 `a` 很大，分段节点之间的距离也能保留。

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### 核对狭窄查询区间的质量 {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

直接积分第一组，避免两次近似相等的共同度相减。例中固定左端点为
`0.25`，对右端点从 `0.25` 积到 `0.75`，得到边界密度 `1`。

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### 核对多次融合的局部密度 {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

在交集支持域上选取端点，用 `density` 读取最后一项。两个均匀来源的
未归一密度为 $16x(1-y)$，在 $(0.25,0.75)$ 处为 1。

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### 检查单点查询 {#usage-dstz.evpiece.continuous._interval}

[`_interval` · 查看原理和参数](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

检查单点查询时，将相同的值传给两个端点。示例的两个 `1` 都转为 `1.0`，
区间仍然有效。只有左端点大于右端点时才会触发顺序错误。

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
