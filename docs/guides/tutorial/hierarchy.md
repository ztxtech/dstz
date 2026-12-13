# 17　层次假设与稀疏合并

四个站点分成两个片区，北区为 A、B，南区为 C、D。分拣系统只允许报告整个区域、一个片区或单个站点。若每天合并上万条报告，中间结果会不会出现系统从来没见过的集合？

## 17.1　先检查哪些交集会出现 {#_1}

把每个树节点写成它下面的叶子集合。同一条祖先链上的两节点取交得到较小的那一个，不同分支的节点取交得到空集。四个叶子通常有 16 个子集，这棵树只需七个非空节点和一个空集。

[![The root covers all depots. The north branch contains A and B, the south branch C and D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

这条性质使精确合取始终落在原来的表中。比较[选集第 12 章](https://doi.org/10.1007/978-3-540-44792-4_12)和[第 18 章](https://doi.org/10.1007/978-3-540-44792-4_18)时，可以先找出作者允许的假设族，再看如何利用树加速。下面用通用稀疏合取核对树上的手算。

## 17.2　用祖先和后代汇总质量 {#_2}

第一台扫描器给北区 0.6，其余留给根节点。第二台给 A 站 0.5、南区 0.2，余下 0.3 留给根。第二台点名 A 时，第一台的两个节点都是 A 的祖先，所有 0.5 都能保留。它点名南区时，只有根节点容许南区，因此留下 $0.4\times0.2=0.08$，另有 0.12 冲突。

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

第三台只知道包裹在 A 或 C。与北区取交得到 A，恰好仍在树上，但两边都没有点名 A。试用刚才的公式，会漏掉整整 0.6。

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
