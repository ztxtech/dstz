# 用邻接矩阵编码和还原排列

[`dstz.element.adjacency` 的 API](../../../api/element/adjacency.md)

## 在固定框架中记录一份局部排名 {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

各份排名共用同一行列顺序。例中 B 排在 A 前，因此第二行第一列为 1。

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## 从邻接矩阵还原排名 {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

按编码时的行列顺序传入标签。若矩阵只有一个活动节点，解码得到单项排列。

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## 筛掉无效的排列编码 {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

例中两项都出现却没有连接，不能确定先后顺序。需要具体原因时直接调用解码函数。

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## 删除排名中间的候选 {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

选择第一和第三项后，新矩阵在第一行第三列直接连接这两项。

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## 区分成员相同和次序相同 {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

例中两个成员都在原排名中，但顺序相反。只检查成员可传 `ordered=False`。

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## 决定共同候选沿用哪一份排名 {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

左侧把 A 排在 C 前，右侧顺序相反。按右交得到 C、A。

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 检查排列中的标签 {#usage-dstz.element.adjacency._labels}

[`_labels` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

将排列焦元交给此函数，读出其原始顺序。框架也按同一规则检查。

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### 读取离散矩阵的原始条目 {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · 查看原理和参数](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

先检查原始值再提取边，避免将小数取整后误判为合法路径。

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
