# 建立与更新质量分配

[`dstz.core.distribution` 的 API](../../../api/core/distribution.md)

## 记录单个类别和候选组的质量 {#usage-dstz.core.distribution.Evidence}

[`Evidence` · 查看原理和参数](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

天气预报既可能直接支持下雨，也可能只确定晴雨两种情况之一。
将两部分质量分别记在单点集合和候选集合上，示例得到两条记录，总质量为 1。
组合证据前还需检查每个权重是否非负。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## 从已有映射建立一份证据分布 {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · 查看原理和参数](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

一次导入多条判断时，先把焦元包装为元素，并将权重整理成浮点数。
示例中的 1 表示只有一条记录。
要核对是否归一化，还需另算所有权重之和。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## 逐条写入或更新已有的权重 {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · 查看原理和参数](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

逐个读取传感器结果时，可先建空分布，再用同一种焦元表示逐条赋值。
示例读回 1.0，说明这条质量已保存。
对同一个键再次赋值会覆盖旧值，若要累计应先取出原值。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## 按标签查找已有记录的权重 {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · 查看原理和参数](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

查询时使用与写入时相同的标签类型，无需保留最初创建的键对象。
示例重新包装字符串 A 仍读到 1.0。
若缺失焦元应按零处理，可以在检查键类型后用带默认值的 get。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
