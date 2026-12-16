# 21　排列编码与排序决策

!!! abstract "本章要点"
    - **问题**：三站的访问顺序为 B → C → A，框架固定为 A、B、C，如何把次序与成员一起编码并支持删站与还原，次序冲突合并与排序又要在什么输入上完成。
    - **引导**：固定框架下，每个站是否出现、从哪个站直达哪个站，能不能各占一个格子？删掉一站后，新的相邻关系从哪里读出？两份次序不同的报告怎样比较？
    - **做法**：按框架顺序把路径写成邻接矩阵，对角 1 记出现过的站，其余 1 记直达边，解码沿唯一后继读出排列。
    - **边界**：矩阵固定占 $n^2$ 格，三站时 9 格；框架换序即换基，只接受无重复的有向路径。

**本章结构**

```mermaid
mindmap
  root((排列编码与排序决策))
    21.1 先定坐标再填相邻
      框架固定行列
      对角与非对角分置
    21.2 删除一站
      先解码再重新编码
      相邻关系重新判定
    21.3 次序不同的报告
      左交与右交
    21.4 从评分到排名
      样本均值与标准误
      可靠度与左交
    边界
      存储随站数平方增长
      矩阵记不下顶点状态
```

### 前文回顾

第 13 单元把焦元从集合换成排列与有向图：长度为 $k$、内部无重复的排列有 $n!/(n-k)!$ 种；两个排列合并时，左交保留第一份记录的顺序、右交保留第二份记录的顺序，例如对 (A,B,C) 与 (C,A) 做左交得 (A,C)，做右交得 (C,A)。第 20 单元给每个集合焦元固定一个二进制下标，A 占最低位，按顺序存空集、A、B、AB，对每个查询集合 $S$ 把与 $S$ 重合奇数个原子的焦元质量取负、偶数个取正相加，得到 $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$，例如质量向量 [0.0, 0.3, 0.2, 0.5] 的谱为 [1.0, −0.6, −0.4, 0.0]。

排列焦元与第 20 单元的集合下标各缺一块定宽坐标：排列焦元的长度可以不同，两站的 AB 与三站的 BCA 不能放进同一张定宽表；集合下标虽然固定，却只认成员，B → C → A 与 C → B → A 同落成 {A,B,C}，先后次序没有位置。把出现过的站和站与站之间的直达关系一并写进行列由框架固定的表，使还原次序与删站都能读出；次序冲突的合并与评分排序整理成可计算的流程，此前没有定义。

### 此前的局限

- **排列集缺定宽下标**：第 13 单元把焦元换成排列，AB 与 BA 可分开，但排列长度可以不同（如 AB 与 BCA），缺按框架分配位置的共用定宽下标。
- **频谱只认集合**：第 20 单元给每个焦元指定二进制下标，{A,B,C} 独占一格，先后次序没有位置。
- **次序丢失**：B → C → A 与 C → B → A 同落成 {A,B,C}，冲突为 0，两份一致。
- **不是精度不足**：表示里没有存放“B 在 C 之前”的位置，这条已知条件用不上。
- **既有编码的局限**：Cheng 等指出逐位置记录元素的编码（例如用各位置上的元素列表记录排列）不含连续元素间的局部结构关系。

### 本单元的洞察

- **两类信息分置**：行列由框架顺序固定，对角线 1 只记该位置的站出现过，其余 1 只记直达关系。
- **尺寸由坐标给出**：$n \times n$ 坐标自带尺寸，长度 2 与 3 的路径共用同一张表，不必按长度分设空间。
- **还原来自唯一后继**：对角读出活动节点，非空路径中恰有一个零入度起点，沿唯一后继读出排列。
- **对角与非对角计数**：长度为 $k$ 的路径占 $k$ 个对角 1 与 $k-1$ 个直达 1，三站时为 3 与 2。
- **删站后仍可重新编码**：21.2 的 `restrict_adjacency` 先解码删站再编码；21.3、21.4 的合并与边际计算同样在排列元组和评分上完成。

!!! important "关键结论"
    对角与非对角分置两类信息，解码沿唯一后继读出排列；尺寸由 $n \times n$ 的坐标本身给出。

### 边界与代价

- **框架须保存**：框架顺序是坐标的一部分，同一矩阵在 BAC 下读成 A → C → B，换框架先对齐。
- **存储平方增长**：矩阵固定占 $n^2$ 格，三站的 9 格里有 4 格记“没有直达边”，稀疏性未利用。
- **路径限制**：只接受无重复的有向路径，同站出现两次或路线分叉的记录不能作为非空排列参与运算。
- **删站不保留直达边**：21.2 的例子中 BA 在缩减矩阵中相邻，在原图边集里却不是直达边。
- **判断与循环不在编码内**：矩阵记不下站的状态；含环、分叉或重复节点的邻接矩阵不能解码为非空排列，第 22 单元合并排序图时用 `ranking_pattern` 处理反向边和环；顶点状态以及单个线性排列无法表达的并列/偏序留给第 22 单元，排列坐标只表示线性无重复路径。

!!! warning "容易走偏"
    同一矩阵在框架 BAC 下读成 A → C → B；矩阵必须与框架一起保存，跨框架比较前先对齐。

## 21.1　先定坐标，再填相邻关系 {#adjacency}

集合里没有行列之分，要让 B → C → A 落进固定尺寸的数组，先得给每个站分配一个行列位置。行和列都按框架 `ABC` 排列。对角线上的 1 表示该站出现过。其余位置的 1 表示从行对应的站直接走到列对应的站。B 后面是 C，在第 2 行第 3 列写 1。C 后面是 A，在第 3 行第 1 列写 1。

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

解码时先从对角线找出出现过的站，再忽略对角线，寻找没有入边的站。本例只有 B 没有入边，沿唯一的后继依次得到 C、A。非空排列要求所有出现的站构成一条无重复的有向路径。把框架改为 `BAC` 后，第 2、3、1 个位置分别代表 A、C、B，所以同一矩阵解码为 A → C → B。保存矩阵时也要保存框架顺序。

`event` 可以直接作 `Evidence` 的键，`.value` 取出排列元组。若站名包含多个字符，输入时就用 `('北站', '西站', '东站')` 这样的序列。[编码和解码源码](../../api/element/adjacency.md) · [Cheng 等，邻接矩阵表示](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　删除 C，B 和 A 还相邻吗 {#cb-a}

从框架里删去一站不影响其余标签，可原路径经过它，剩下的两站还算不算相邻要重新判定。选择矩阵 `diag([1, 1, 0])` 按框架顺序保留 A、B。`restrict_adjacency` 先解码，再从排列 BCA 中删去 C，最后把子序列 BA 重新编码成与输入同阶的矩阵，未选中的 C 对应行列全为 0。这个新矩阵中的 B → A 表示保留站点之间的先后关系。若问原路线上是否有 B → A 的直达边，应查询原图的边集。

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> reduced.tolist()
[[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.0]]
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3　同意成员，却不同意顺序 {#_1}

下面在解码后的排列元组上合并。`adjacency_rule` 接收的也是排列分布的 `Evidence`：它先编码成邻接矩阵做左交或右交，再解码回排列并合并质量；若证据已经以邻接矩阵保存，需要先解码成排列元组。成员相同、次序相反的两份报告，合并前要先决定按谁的次序排。两份报告分别给 AB 和 BA 全部质量。左交按左侧顺序排列共同成员，右交按右侧顺序排列。Wang 正交和先给共同成员计算位置码。下标从 0 开始，A 的合并位置码为 $\max(0,1)=1$，B 的为 $\max(1,0)=1$。规则要求每个位置码组各选一个成员。本例只有一组，选 A 或选 B 产生两个单项排列，平分这对报告的质量 $1\times1$。[Wang、Li 与 Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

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

现在用一份质量分配表示一批报告，其中 70% 排 AB，30% 排 BA。查询 AB 时，`pl_sup` 累加与查询至少有一个共同成员的排列质量，故为 $0.7+0.3=1$。`pl_oc` 还要求共同成员的相对次序一致，只有 AB 满足，故为 0.7。

怎样把排列质量分给单个候选？对长度为 2 的排列，`orness` 就是第一名的权重。取 0.5 时两名平分质量。取 0.7 时，A 在 AB 中排第一、在 BA 中排第二，所得分数为 $0.7\times0.7+0.3\times0.3=0.58$。这里报告比例与位置权重恰好相同，前者来自数据，后者由决策者指定。

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　从重复评分到排名 {#scores}

前几节的输入都是已经排好的排列，这一节的输入是一串评分，次序要先从数据里生成，而各候选被评的次数并不相同。`sample_rankings` 对每个至少有两次评分的候选计算样本均值和标准误 $s/\sqrt n$，其中 $s$ 为样本标准差，$n$ 为评分次数。以均值为中心、标准误为标准差，独立抽取各候选的正态分数，按分数从高到低排序，用各排列的出现频率估计质量；同分时保留评分字典的迭代顺序。默认 `samples=1000`；不同 `seed` 的抽样序列不同，可能改变非零标准误时的频率估计，给定 `seed` 可复现。它返回二元组 `(排列证据, 标准误字典)`。本例重复评分完全相同，标准误为零，第一位评委每次得到 AB。第二位评委只给 B 打了一次分，无法估计 B 的标准误，因而只生成单项排列 A。

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` 默认给覆盖率和精度各一半权重：覆盖率为有效候选数除以框架候选数，有效候选指评分次数至少两次的候选。先对每个来源，把该来源有效候选的标准误取算术平均，记为 $\bar e_i$；再在来源之间取 $e_{\max}=\max_i\bar e_i$、$e_{\min}=\min_i\bar e_i$。当 $e_{\max}=e_{\min}$ 时所有来源的精度都记为 1，否则 $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$（并列最低的平均标准误得精度 1，并列最高得 0）。两位评委的平均标准误相同，精度均记为 1。第一位覆盖两名候选，可靠度为 1。第二位只覆盖一名，可靠度为 $(1/2+1)/2=0.75$。按可靠度从高到低做左交，AB 与 A 只有共同成员 A，故结果为 A。

**练习。** 再给第二位评委的 B 加一次 10。现在两份排名分别为 AB 和 BA，可靠度同为 1。交换输入顺序后再运行，检查可靠度并列时，左交如何保留排在输入首位的评委给出的次序。[评分融合源码](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

没解决的是判断本身：矩阵记的是哪两个站相连，记不下一个站处于什么状态，同一张图上的两条记录，顶点与边可以全同而判断不同，这是第 22 单元接手的问题。

## 21.5　相关资源 {#resources}

用 [Python 的 `itertools.permutations`](https://docs.python.org/3/library/itertools.html#itertools.permutations) 枚举 `permutations("ABC", 2)`。把六个结果各自编码后再解码，检查 AB 和 BA 在矩阵中的差别。

## 21.6　参考文献（References） {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[下一单元　图特征与模式推理](patterns.md) · [学习路线](index.md)
