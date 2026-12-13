# 17　层次假设与稀疏合并

四个站点分成两个片区，北区为 A、B，南区为 C、D。分拣系统只允许报告全部站点、一个片区或单个站点。反复对报告中的焦元取交集，会产生这七种集合以外的非空集合吗？

## 17.1　先检查哪些交集会出现 {#_1}

把每个树节点表示为以它为根的子树中所有叶子的集合。任意两个节点要么一个包含另一个，要么互不相交。前一种情形的交集是较小的集合，后一种的交集为空。四个站点共有 $2^4=16$ 个子集，合取时只需记录七个节点和表示冲突的空集。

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

假设两台扫描器独立提供证据。第一台给北区 0.6、根节点 0.4。第二台给 A 站 0.5、南区 0.2、根节点 0.3。按两侧质量的乘积计算每对焦元的贡献。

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

第三台扫描器报告包裹在 A 或 C，全部质量给 $\{A,C\}$。这个集合与北区有交集，却互不包含。交集恰好是 $\{A\}$，两份报告都没有给它直接分配质量。代入上式，两份报告在 A 上的直接质量均为零，公式给出的结果也为零，实际贡献却是 $0.6\times1=0.6$。因此，只检查交集是否在树上还不够，还需检查参与合取的两个集合是否嵌套或互斥。

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

这时可以回到[逐对求交](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)。若节点代表天气、道路等不同变量，改读[局部消元](networks.md)，那里利用的是各因子共享哪些变量。

## 17.4　相关资源 {#resources}

[BFTA 2025 第 4 讲 · 图模型与局部计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。对照假设树和变量图，分别写出一个节点代表的对象。

## 17.5　参考文献（References） {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[下一单元　近似计算与高冲突抽样](sampling.md) · [学习路线](index.md)
