# 21　排列编码与排序决策

本章处理带次序的事件及其编码，以及在编码上做的合并、删站与排序。三站的访问顺序是 B → C → A，框架顺序却固定为 A、B、C。以成员为焦元时，集合 {A,B,C} 只记录成员，先后次序与直达关系都读不出来。

本章的做法是按框架顺序把路径写成邻接矩阵：对角线的 1 标出出现过的站，其余 1 标出直达边，解码时沿唯一后继读出 B → C → A。尺寸由坐标固定，解码逐项给出次序，还原出的排列可进入比较与排序。

代价落在坐标与尺寸：矩阵固定占 $n^2$ 个格子，三站时 9 格，其中对角 3 个、直达 2 个记真关系，其余 4 格记的是“没有直达边”，不因记录稀疏而减少；框架改成 BAC 后同一矩阵读成 A → C → B，跨框架比较要先对齐。

### 此前的局限

第 13 单元的排列集把焦元换成排列本身，AB 与 BA 可以分开存放，次序由此进入表示。停住之处在坐标数量：排列长度不同，缺少共用的定宽下标。第 20 单元的频谱为每个焦元指定一个二进制下标，{A,B,C} 独占一格，路径的先后次序在这里没有位置。

两处差别指向同一类缺口。以成员为焦元时，B → C → A 与 C → B → A 都落成集合 {A,B,C}，交集仍是 {A,B,C}，冲突为 0，两份记录被判为一致，“B 在 C 之前”这条已知条件用不上。这一缺失不是精度不足，而是表示里没有可存放它的位置。

Cheng 等的邻接矩阵编码在摘要中指出既有编码的同类局限：以坐标为基础的编码逐个位置记录元素，连续元素之间的局部结构关系不直接进入表示。“哪些站之间有直达段”这类关系因此要在编码之外另行计算。

### 本单元的洞察

关键是把两类信息分置在两类位置上。行与列都由框架顺序固定，对角线的 1 只记该位置的站出现过，其余位置的 1 只记直达关系；对角记录存在，非对角记录相邻，两处合起来决定数组中每个 0 与 1。尺寸由 $n \times n$ 的坐标本身给出，长度 2 与长度 3 的路径共用同一张表，不必按长度分设空间。

还原性来自对角与非对角的区分。对角读出出现过的站，入边为零的位置是起点，沿唯一后继逐格读出，就得到 B → C → A；长度为 $k$ 的路径在表中占 $k$ 个对角 1 与 $k-1$ 个直达 1，三站时的 3 与 2 正是这两个数。解码给出排列元组，21.3 的左右交与正交和、21.4 的评分都在该元组上进行，编码与决策之间只隔一次转换。

表示是封闭的：删站与两条路径的合并结果仍能重新编码为同一尺寸的矩阵，21.2 的 `restrict_adjacency` 先解码、删去一站、再重新编码，结果仍可读成路径。运算实际在解码得到的排列元组上进行（21.3、21.4），矩阵提供固定坐标的存储与输入输出格式。

### 边界与代价

三项前提要先写明。框架顺序是坐标的一部分，必须与矩阵同时保存；同一矩阵在框架 BAC 下读成 A → C → B，跨框架比较要先对齐，换序即换基。矩阵固定占 $n^2$ 格，三站的 9 格里有 4 格记的是“没有直达边”，稀疏性没有被利用，单条记录的存储量随站数的平方增长。编码只接受无重复的有向路径，同一站出现两次或路线分叉的记录不能作为非空排列参与运算。

表达能力也有边界。矩阵记的是哪两个站相连，记不下一个站处于什么状态；同一张图上顶点与边可以全同而判断不同，这是第 22 单元接手的问题。删站后的相邻关系由重新编码得到，原路径上的直达边不保留：21.2 的例子中 BA 在缩减矩阵中相邻，在原图边集里却不是直达边。路径之间的循环与并列关系同样不在排列坐标中，留给第 22 单元处理。

下文先建编码与解码，再算删站后的关系，然后处理次序相反的两份报告，最后从重复评分走到排名。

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

从框架里删去一站不影响其余标签，可原路径经过它，剩下的两站还算不算相邻要重新判定。选择矩阵 `diag([1, 1, 0])` 按框架顺序保留 A、B。`restrict_adjacency` 先解码，再从排列 BCA 中删去 C，最后把子序列 BA 重新编码。这个新矩阵中的 B → A 表示保留站点之间的先后关系。若问原路线上是否有 B → A 的直达边，应查询原图的边集。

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

成员相同、次序相反的两份报告，合并前要先决定按谁的次序排。两份报告分别给 AB 和 BA 全部质量。左交按左侧顺序排列共同成员，右交按右侧顺序排列。Wang 正交和先给共同成员计算位置码。下标从 0 开始，A 的合并位置码为 $\max(0,1)=1$，B 的为 $\max(1,0)=1$。规则要求每个位置码组各选一个成员。本例只有一组，选 A 或选 B 产生两个单项排列，平分这对报告的质量 $1\times1$。[Wang、Li 与 Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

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

前几节的输入都是已经排好的排列，这一节的输入是一串评分，次序要先从数据里生成，而各候选被评的次数并不相同。`sample_rankings` 对每个至少有两次评分的候选计算样本均值和标准误 $s/\sqrt n$，其中 $s$ 为样本标准差，$n$ 为评分次数。以均值为中心、标准误为标准差，独立抽取各候选的正态分数，按分数从高到低排序，用各排列的出现频率估计质量。本例重复评分完全相同，标准误为零，第一位评委每次得到 AB。第二位评委只给 B 打了一次分，无法估计 B 的标准误，因而只生成单项排列 A。

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` 默认给覆盖率和精度各一半权重。两位评委的平均标准误相同，精度均记为 1。第一位覆盖两名候选，可靠度为 1。第二位只覆盖一名，可靠度为 $(1/2+1)/2=0.75$。按可靠度从高到低做左交，AB 与 A 只有共同成员 A，故结果为 A。

**练习。** 再给第二位评委的 B 加一次 10。现在两份排名分别为 AB 和 BA，可靠度同为 1。交换输入顺序后再运行，检查可靠度并列时，左交如何保留排在输入首位的评委给出的次序。[评分融合源码](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

没解决的是判断本身：矩阵记的是哪两个站相连，记不下一个站处于什么状态，同一张图上的两条记录，顶点与边可以全同而判断不同，这是第 22 单元接手的问题。

## 21.5　相关资源 {#resources}

用 [Python 的 `itertools.permutations`](https://docs.python.org/3/library/itertools.html#itertools.permutations) 枚举 `permutations("ABC", 2)`。把六个结果各自编码后再解码，检查 AB 和 BA 在矩阵中的差别。

## 21.6　参考文献（References） {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[下一单元　图特征与模式推理](patterns.md) · [学习路线](index.md)
