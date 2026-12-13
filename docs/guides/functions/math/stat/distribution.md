# 构造最大熵分布

[`dstz.math.stat.distribution` 的 API](../../../../api/math/stat/distribution.md)

## 按自定义事件规则构造最大熵基准 {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · 查看原理和参数](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

先选原子空间，再决定事件是否区分顺序。示例用幂集生成两个单类和一个组合，共三个候选事件。
两个单类内部各有一种状态，组合有三种，所以质量依次为 0.2、0.2 和 0.6。
如果只想限制内部状态的计数范围，可以传入筛选函数，候选事件仍会保留。

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## 给小规模识别框架计算邓熵上限 {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · 查看原理和参数](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

要判断一份分布的邓熵离上限还有多远，先按相同的原子数构造基准，再用 deng_entropy 计算基准的熵。
两个原子时，全集包含三个非空子集，因此获得 0.6 的质量，两个单类平分剩余的 0.4。
原子数为零时返回空映射，比较前要先确认框架中有可选类别。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## 为有先后次序的事件建立最大熵参照 {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · 查看原理和参数](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

比较排序结果的排列熵时，按可参与排序的原子数生成参照分布。
下例中 A 在 B 前和 B 在 A 前各占 0.4，两个单元素排列各占 0.1。
保留元组中的顺序再计算排列熵，转成集合会把相反次序合并。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
