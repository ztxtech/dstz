# 21　排列编码与排序决策

三站的访问顺序是 B → C → A，数据库的列却固定为 A、B、C。怎样存下这条路径，让另一个人能逐项还原？

## 21.1　先定坐标，再填相邻关系 {#adjacency}

行和列都按框架 `ABC` 排列。对角线上的 1 表示该站出现过。其余位置的 1 表示从行对应的站直接走到列对应的站。B 后面是 C，在第 2 行第 3 列写 1。C 后面是 A，在第 3 行第 1 列写 1。

[![The route B to C to A has two off-diagonal entries at row B column C and row C column A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

```pycon
>>> import dstz
>>> frame = ('A', 'B', 'C')
>>> matrix = dstz.encode_adjacency('BCA', frame)
>>> matrix.tolist()
[[1.0, 0.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 1.0]]
>>> event = dstz.decode_adjacency(matrix, frame)
>>> isinstance(event, dstz.Element), event.value
(True, ('B', 'C', 'A'))
>>> ''.join(event.value)
'BCA'
>>> dstz.decode_adjacency(matrix, 'BAC').value
('A', 'C', 'B')

```

最后一次矩阵完全相同，标签却换了顺序。传给别人时要把框架顺序一起保存。`event` 可以直接作 `Evidence` 的键，`.value` 取出排列元组。若站名包含多个字符，输入时就用 `('北站', '西站', '东站')` 这样的序列。[编码和解码源码](../../api/element/adjacency.md) · [Cheng 等，邻接矩阵表示](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　删除 C，B 和 A 还相邻吗 {#cb-a}

若只保留 B、A 两站的先后，删掉 C 后要把 B 和 A 接起来。若问原路线上有没有直达边 B → A，答案仍为否。把同一条记录分别解释成排列和交通图，试着预测下面两个结果。

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3　同意成员，却不同意顺序 {#_1}

两份报告分别坚持 AB 和 BA。左交保留左侧顺序，右交保留右侧顺序。Wang 正交和比较两侧位置码，每个成员取两侧位置码的较大值。这里两项落在同一个位置码上，一次只能选一项，于是产生两个等重的单项排列。[Wang、Li 与 Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

```pycon
>>> from dstz import Element, Evidence, rps_left_rule, rps_right_rule
>>> from dstz.evpiece import wang_orthogonal_rule, rps_marginal
>>> ab, ba = Element(('A', 'B')), Element(('B', 'A'))
>>> left, right = Evidence({ab: 1.0}), Evidence({ba: 1.0})
>>> for rule in (rps_left_rule, rps_right_rule, wang_orthogonal_rule):
...     print(sorted((''.join(k.value), p) for k, p in rule(left, right).items()))
[('AB', 1.0)]
[('BA', 1.0)]
[('A', 0.5), ('B', 0.5)]

```

若一批报告中 70% 排 AB，30% 排 BA，成员都出现的支持为 1，要求次序相容时只有 0.7。做决策时再给前排 70% 权重，A 最终得到 $0.7\times0.7+0.3\times0.3=0.58$。

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　从重复评分到排名 {#scores}

换成评委打分。`sample_rankings` 对有至少两次评分的候选，按均值与标准误独立抽正态分数，按高到低排序。先让标准误为零。第二位评委只给 B 打了一次分，因此只剩 A 参与组合。

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

**练习。** 再给第二位评委的 B 加一次 10。现在两份排名成员完整，可靠度相同。交换输入顺序后再运行，检查同分时按输入顺序做左组合会让谁排在前面。[评分融合源码](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

## 21.5　相关资源 {#resources}

用 [Python 的 `itertools.permutations`](https://docs.python.org/3/library/itertools.html#itertools.permutations) 枚举 `permutations("ABC", 2)`。把六个结果各自编码后再解码，检查 AB 和 BA 在矩阵中的差别。

## 21.6　参考文献（References） {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[下一单元　图特征与模式推理](patterns.md) · [学习路线](index.md)
