# 计算熵、信息量与矩

[`dstz.math.stat.moment` 的 API](../../../../api/math/stat/moment.md)

## 计算信息量平方的加权平均值 {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

要让高信息量的焦元在统计中占更大比重，可以选信息量作为取值函数，把阶数设为 2。
示例中三个焦元的信息量分别是 1、2 和 2，比特数平方后按质量加权得到 2.5。
如果关心信息量围绕均值的波动，改用 information_var，它会先减去均值。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## 衡量候选类别尚未区分时的不确定性 {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

当一条记录只能确定类别在 A 和 B 之间时，把质量全部放到包含两者的集合上。
这个集合有三个非空子集，因此即使只有一个焦元，邓熵仍约为 1.585 比特。
输入前先删去零质量占位项，否则计算单个焦元的信息量时会报错。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## 按原子数直接计算最大 Deng 熵 {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

要比较一份集合证据的熵和理论上限，传入整个框架的原子数。
三个原子对应 19 个等质量状态。若还需要每个集合的最优质量，
可在小框架上调用 `max_deng_entropy_distribution`。

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## 比较质量在不同焦元之间的分散程度 {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

如果只关心质量分给了多少个不同的选项、分得是否均匀，就把每个选项作为一个键。
下例两个单类各占一半，熵为 1 比特。
如果把全部质量改放在包含两类的同一个集合上，这里只剩一个选项，熵会降为零。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## 量化每条证据还留下多少选择 {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

当标注者只能给出一组备选标签时，把备选标签放在同一个集合里，保留这组标签的整体质量。
例中全部质量都指向一个二选一的集合，非特异性为 1 比特。
若拆成两个单类各占一半，每条证据都只留下一个选择，这项指标会变成零。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## 评估排序证据中的不确定性 {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

记录排序结果时，用元组保存先后次序，并给相反的次序分别分配质量。
例中全部质量落在 A 排在 B 前的元组上，这两个原子可组成两个单元素排列和两个完整排列。
四种内部状态对应 2 比特，计算时无需手动把这一条记录拆成四条。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## 计算保留排列次序时的熵上限 {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

输入可参与排序的原子总数。三个原子时，按长度分组的内部状态数合计为
`3 × 1 + 6 × 4 + 6 × 15 = 117`。要查看每种次序的最优质量，
可在小框架上调用 `max_rps_entropy_distribution`。

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## 检查不同焦元的信息量相差多大 {#usage-dstz.math.stat.moment.information_var}

[`information_var` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

比较两份平均信息量相近的分布时，先确认各自质量和为 1，再对照信息量方差。
例中三个单类的信息量为 1、2 和 2 比特，与加权均值 1.5 都相差半比特，因此方差为 0.25 平方比特。
空映射也会返回零，所以看到零方差时要先确认输入中确实有数据。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## 比较单类事件和有序事件的信息量 {#usage-dstz.math.stat.moment.information_content}

[`information_content` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

先确定要数哪些内部状态，再传入该焦元在原分布中的质量。
质量同为 0.5，单类 A 只有一种内部状态，信息量为 1 比特。
对有序的 A 和 B 选用排列生成器后，四种内部状态让信息量增至 3 比特，沿用默认幂集会少算一种次序。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## 找出信息量高于分布平均值的焦元 {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

从同一份质量分配中取出焦元和对应质量，并保留完整分布用于计算均值。
只有一个单类时，偏差为零。第二个例子里 A 的信息量为 1 比特，低于均值 1.5，所以结果是负的 0.5 比特。
若要挑出信息量高于平均水平的条目，保留偏差为正的焦元即可。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 检查最大熵的输入范围 {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

从数据中统计不同原子的数量后再计算上限。只有一个原子时仍有一种可行状态，
空框架则没有可分配正质量的非空焦元。

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### 排查熵计算时被跳过的零质量条目 {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

调试统计函数时，遍历这个内部生成器，可以看到哪些条目会真正参与求和。
例中 A 的质量为零，输出只剩质量为 1 的 B，空映射则没有任何输出项。
检查整份数据时要遍历到底，后面条目的非法取值只有读到时才会报错。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### 核对一个排列焦元的内部状态数 {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · 查看原理和参数](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

传入焦元中不同原子的数量。三个原子分别能组成 3 个单元素排列、
6 个双元素排列和 6 个完整排列，合计 15 个。

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
