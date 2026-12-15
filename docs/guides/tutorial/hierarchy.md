# 17　层次假设与稀疏合并

设四个站点记作 A、B、C、D，北区由 A、B 组成，南区由 C、D 组成，允许作为焦元的只有全集、两个片区与四个单点共 7 个。一般的合取规则不设这个限制：候选是全部 $2^4=16$ 个子集，任取两个求交，结果仍在这 16 个之内，规则本身不必检查交集是否还在允许的族内。

本章说明：若这 7 个集合能排成一棵树的节点，则该族在求交下封闭，合取可以沿祖先链累加，候选由 $2^n$ 个子集降为 $2n-1$ 个节点。17.1 核对哪些交集会出现，17.2 给出沿链汇总质量的公式，17.3 指出跨区报告在哪一步使节点公式失效。

### 此前的局限

此前的合取规则定义在幂集上，不附带对允许族的检查：每一对焦元求交一次，结果仍落在幂集内。四个站点的幂集有 $2^4=16$ 个元素。若可用的只有全集、北区、南区与四个单点共 7 个，直接沿用这条规则要在 7 个焦元之间两两配对，共 49 对，而任一交集是否仍属于允许的族，规则本身不检查。

另一条路是求交之后再检查结果是否属于允许的族：判定本身只是一次查表，代价仍在配对上，并随焦元数的平方增长。四个站点时 49 对还能逐行核对，焦元数翻倍，配对数翻四倍。

因此要答的是两件事：允许族须具备什么结构，才能使求交不越出族外；在这个结构下，每个交集的质量能否不必逐对累加。

### 本单元的洞察

把允许族中的每个集合写成树中一个节点及其全部叶子。这样得到的族满足一条性质：任取两个节点，要么一个包含另一个，要么互不相交；前者的交集是较小的节点，后者的交集为空集。求交封闭在这 7 个节点与空集之内，16 个子集压缩为 7 个节点加一个空集；$n$ 个叶子对应 $2n-1$ 个节点，与站点数成线性关系。

封闭性只保证交集仍在表内，没有说明它该收多少质量。把分布沿祖先链写成累计量即可定出这一项：记 $Q_i(X)$ 为第 $i$ 份报告沿祖先链累加到根、含 $X$ 本身的质量，交集恰为 $X$ 要求至少一侧选中 $X$，扣掉两侧同时选中它的重复项，得到 $m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$。这一式依赖节点之间的嵌套关系，跨区报告不具备该关系，公式随即失效。

这一构造把每个节点的计算降为三次乘法和两次加减，父节点的累计值沿树向下传递，每条边只走一次，不必再出现 7 个节点两两配对的 49 对。

### 边界与代价

两项构造都以报告本身就是节点为前提。一条报告说包裹在 A 或 C 时，$\{A,C\}$ 与北区有交集却互不包含，17.2 的公式给出的贡献为 0，实际值为 $0.6\times1=0.6$。按树写的公式不能替代逐对求交。树的结构一旦变动，新增片区或跨片区关联都会改变节点集合，封闭性与累计量都要重算。

代价还落在规模上：节点数由 $2^n$ 降到 $2n-1$，逐对合并的配对数按节点数的平方增长，节点本身仍可能多到无法配对。17.3 用跨区报告定位公式失效的确切一步，第 18 单元改用抽样估计交集与冲突。

## 17.1　先检查哪些交集会出现 {#_1}

利用树之前先要确认：任取两个允许的焦元求交，结果是否仍落在族内。把每个树节点表示为以它为根的子树中所有叶子的集合。任意两个节点要么一个包含另一个，要么互不相交。前一种情形的交集是较小的集合，后一种的交集为空。四个站点共有 $2^4=16$ 个子集，合取时只需记录七个节点和表示冲突的空集。

[![The root covers all depots. The north branch contains A and B, the south branch C and D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

这条性质使精确合取始终落在原来的表中。比较[选集第 12 章](https://doi.org/10.1007/978-3-540-44792-4_12)和[第 18 章](https://doi.org/10.1007/978-3-540-44792-4_18)时，可以先找出作者允许的假设族，再看如何利用树加速。下面用通用稀疏合取核对树上的手算。

## 17.2　沿祖先链汇总质量 {#_2}

封闭性只保证交集还在表内，没有说明它该收多少质量：7 个节点两两配对仍是 49 对。假设两台扫描器独立提供证据。第一台给北区 0.6、根节点 0.4。第二台给 A 站 0.5、南区 0.2、根节点 0.3。按两侧质量的乘积计算每对焦元的贡献。

- A 同时属于北区和根节点，故 A 的质量为 $(0.6+0.4)\times0.5=0.5$。
- 南区与根节点相交得到南区，质量为 $0.4\times0.2=0.08$。南区与北区不相交，冲突质量为 $0.6\times0.2=0.12$。
- 第二台给根节点的 0.3 分别与第一台的北区和根节点相交，得到北区的 $0.6\times0.3=0.18$ 和根节点的 $0.4\times0.3=0.12$。

归一化时，非空交集的总质量为 $1-0.12=0.88$，所以 A 的质量为 $0.5/0.88\approx0.5682$。

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

对任一非空节点 $X$，写 $Q_i(X)$ 为第 $i$ 份报告沿祖先链累加到根的质量，含 $X$ 本身。要让交集恰好是 $X$，至少一边要选中 $X$。扣掉两边都选中它的重复项，就得到

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

沿树从根向下传递父节点的累计值，每条边只需走一次。上面的 `q` 逐项查询便于核算；要发挥树的速度优势，可以把父节点的结果存起来。[第 8 章的计算问题](https://doi.org/10.1007/978-3-540-44792-4_8)也可以这样读，先找输入结构，再估计实际需要计算的项数。

## 17.3　一条跨区报告会破坏哪一步 {#_3}

17.1 的结论靠的是节点之间的嵌套或互斥，17.2 的公式把这一条写进了每一项。第三台扫描器报告包裹在 A 或 C，全部质量给 $\{A,C\}$。这个集合与北区有交集，却互不包含。交集恰好是 $\{A\}$，两份报告都没有给它直接分配质量。代入上式，两份报告在 A 上的直接质量均为零，公式给出的结果也为零，实际贡献却是 $0.6\times1=0.6$。因此，只检查交集是否在树上还不够，还需检查参与合取的两个集合是否嵌套或互斥。

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

这时可以回到[逐对求交](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)。若节点代表天气、道路等不同变量，改读[局部消元](networks.md)，那里利用的是各因子共享哪些变量。

没解决的是规模与条件：封闭性由树担保，跨区报告一出现，节点上的公式就要退回逐对求交；节点数本身也可能大到逐对合并做不完，下一章改用抽样估计交集与冲突。

## 17.4　相关资源 {#resources}

[BFTA 2025 第 4 讲 · 图模型与局部计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。对照假设树和变量图，分别写出一个节点代表的对象。

## 17.5　参考文献（References） {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[下一单元　近似计算与高冲突抽样](sampling.md) · [学习路线](index.md)
