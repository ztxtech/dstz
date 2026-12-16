# 14　规范分解、内部冲突与证据撤回

!!! abstract "本章要点"
    - **问题**：一张合并表能否拆成唯一一组简单因子，归一化除去的冲突质量落在哪一项。
    - **引导**：两个简单因子的公共函数相乘后，怎样从合并表里回推出各自的权重？只知道至少一条可靠时，析取方向怎样借补集互换？取对数把乘积化为和以后，怎样逐项分离出每个权重？
    - **做法**：取公共函数的对数，用超集 Möbius 反演逐项解出权重 $w(S)$；析取方向把子集换成补集。
    - **边界**：合取要求 $m(\Omega)>0$，析取要求原表空集质量为正；权重可超过 1；撤回还需保存未归一化合取表与公共函数。

**本章结构**

```mermaid
mindmap
  root((规范分解与证据撤回))
    14.1 简单支持函数
      子集带权重
      因子把 w 给全集
    14.2-14.3 对偶与反演
      子集换成补集
      取对数逐项分离
    14.4 归一化痕迹
      空集权重 1/0.7
    14.5-14.6 权重与撤回
      非空子集权重 4/3
      除以公共函数再反演
    边界
      要求 Ω 的质量大于 0
      须留未归一化表
```

### 前文回顾

第 1 单元把完全落在事件内的焦元质量相加得到下界 Bel，把与事件相交的焦元质量相加得到上界 Pl。第 2 单元把质量换成公共函数 $Q(S)=\sum_{T\supseteq S}m(T)$，它把包含 $S$ 的焦元质量相加，使未归一化合取在 $Q$ 上逐项相乘，并给出从界反演回质量的步骤。第 4 单元把两份报告逐对相乘再按交集汇总：雷达给雨 0.6、全集 0.4，地面站给晴 0.3、全集 0.7，配对后空集 0.18、雨 0.42、晴 0.12、全集 0.28；相容条件下非空项除以 $1-K=0.82$，雨的质量变为 $0.5122$。第 5 单元比较空集质量的去向，并在 5.6 节把重复来源拆到简单支持因子上，同一因子取较小权重。

这些单元或者对单份证据做累加/反演，或者正向算出合并表。合并后的表里，不同焦元对的乘积已经加在同一格上，归一化又把空集质量从表里除掉，从表出发分不出各份报告的贡献，也看不出表由几份合成；要逐项解出每个因子并撤回其中一份，还需要一个使合取逐项进行、逆运算有定义的坐标。

### 此前的局限

- **质量坐标**：合取按配对进行，不同因子对同一格的贡献加在一起，从和里分不出单项。
- **看不出份数**：0.6 给 A、0.4 给全集的一份报告，与两份各留 $\sqrt{0.4}$ 给全集的同向报告合出的表相同，从表出发看不出由哪几份合成，也就无从决定撤回哪一份。
- **冲突无痕**：第 4 单元把对不上的部分除以归一化常数并把空集质量记为 $K$，第 5 单元比较空集质量的四种去向；雷达与地面站的空集 0.18、雨 0.42、晴 0.12、全集 0.28 除以 0.82 后雨是 0.5122，归一化后的表里没有空集质量，冲突只剩在其余三格的缩放里。
- **只算过正向**：第 2 单元的公共函数相乘与第 4 单元的交集汇总都从已知报告正向算出合并表，从合并表反推各份报告的因子尚未定义；撤回一份过期报告需要先把它对应因子除走再反演（14.6），此前没有这一步。

### 本单元的洞察

- **公共函数**：$Q(S)=\sum_{T\supseteq S}m(T)$ 表示随机焦元包含 $S$ 的概率；交集包含 $S$ 当且仅当两个焦元都包含 $S$，独立合取使公共函数逐项相乘。
- **取对数的理由**：支持 $T$ 的简单因子在 $S\subseteq T$ 时对 $Q(S)$ 贡献 1，否则贡献 $w(T)$；取对数把乘积化为和，超集 Möbius 反演逐项分离，每项只对应一个子集（14.3）。
- **析取**：取补集互换合取与析取，要求原析取表空集质量为正；取补后它成为合取表全集质量（14.2）。
- **归一化的痕迹**：对非空 $S$ 除以 0.7 只把 $Q(S)$ 同比例放大，$Q(\Omega)/Q(S)$ 保持不变，只有恒为 1 的 $Q(\varnothing)$ 不随之改变，分解因而多出一个广义权重，14.4 节用 $K=0.3$ 核算。

!!! important "核心公式"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### 边界与代价

- **对数要有定义**：合取要求 $m(\Omega)>0$，析取要求原表空集质量为正；只把质量分给 A、B 两个单点时 $Q(\Omega)=0$，14.3 的有限权重算法到此为止。
- **权重超过 1**：该子集分到的 $1-w$ 为负，因子不再对应一份报告；14.4 的空集权重 $w(\varnothing)=1/0.7\approx1.4286$，14.5 加入站点 C 后 $w(A)=4/3$，广义因子只承担缩放。
- **撤回要存档**：须留着未归一化的合取表和被撤报告的公共函数；被撤报告的每个 $Q_2(S)$ 须为正，否则逐项除法会出现 $0/0$（14.6）。14.6 中两个各留 $\sqrt{0.4}$ 的同向报告与单份报告给出同一张表，定位过期记录仍得回查来源编号。
- **点值**：整套权重是从一张表算出的点值，报告来自样本时有多准没有交代，参数由样本确定时怎样给出界由第 15 单元接手。

!!! warning "容易走偏"
    把 $w(\varnothing)=1.4286$ 截断或单独写成普通报告会出错：空集分到负数；这个权重在重建时负责缩放，截断它会把原来的冲突重新带回来（14.4）。
## 14.1　两份简单支持合在一起 {#_1}

撤回时要除掉的是单独的一份报告，先看两份这样的报告合起来得到什么表。包裹在 A、B 两个站之一，全集记为 $\Omega$。第一位分拣员给 A 的支持为 0.6，其余留给全集。第二位给 B 的支持为 0.5，其余也留给全集。每份报告只向一个非空真子集和全集分配质量，这样的报告叫**简单支持函数**。用 $w$ 记留给全集的质量，两个因子的 $w$ 分别为 0.4 和 0.5。

[![The two supports assign 0.30 to conflict, 0.30 to A, 0.20 to B and 0.20 to the full frame.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

四格依次是空集、A、B、全集。假设两份报告独立，逐对取交并将相应质量相乘。A 来自第一份支持 A、第二份保留全集，质量为 $0.6\times0.5=0.3$。两份报告分别支持 A 和 B 时，交集为空，冲突质量也为 $0.6\times0.5=0.3$。

## 14.2　合取与析取的分解方向 {#dual}

合取分解假定两份报告都成立，只知道其中至少有一条可靠时，合并换成析取规则，因子也要按析取方向重算。析取规则对每对焦元取并集，两个方向靠取补集互换。为验证析取与合取的对偶关系，先对上例两个简单支持的焦元分别取补集，全集就变成空集。新因子只把质量给一个真子集和空集。按德摩根律，先合取再取补，等于分别取补再析取。保留空集项才能验证这件事。

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

二元框架的补集对应下标 0 与 3、1 与 2 互换。要找这张析取表的因子，可以先把各焦元逐项换成补集，做下一节的合取分解，再把因子的集合取补。这里要求原析取表的空集质量为正，它恰好变成合取表的全集质量。[Smets 的析取规则](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3　从合取结果反推规范因子 {#_2}

上一节只说明两个方向可以互换，还没有从一张表解出权重的算法。换到[公共函数](transforms.md)坐标。全集记为 $\Omega$。这里采用含空集质量的超集和，$Q(\varnothing)=1$。公共函数 $Q(S)=\sum_{T\supseteq S}m(T)$ 表示随机焦元包含 $S$ 的概率。交集包含 $S$ 当且仅当两个焦元都包含 $S$，所以独立合取使公共函数逐项相乘。本例 $Q(A)=m(A)+m(AB)=0.5$，同理 $Q(B)=0.4$。

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

为什么 A 的因子用 $Q(A)$ 作分母？在全集与 A 两个坐标上，支持 B 的因子都贡献 0.5，相除就消掉了它。支持 A 的因子在两处分别贡献 0.4 和 1，所以 $w(A)=Q(\Omega)/Q(A)=0.2/0.5$。同理 $w(B)=0.2/0.4$。权重为 1 的因子把全部质量留给全集，返回表可省略它。

一般地，支持 $T$ 的简单因子在 $S\subseteq T$ 时对 $Q(S)$ 贡献 1，否则贡献 $w(T)$。因此 $Q(S)$ 是所有支持集 $T$ 不包含 $S$（即 $S\not\subseteq T$）的因子权重之积。取对数把乘积化为和，再用超集 Möbius 反演分离各项。对每个真子集 $S$（包括空集；取 $S=\varnothing$ 得 $w(\varnothing)$）有

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

固定框架后，$m(\Omega)>0$ 保证每个对数有定义。对数底数任意固定，换底只改变中间量，不改变 $w$；代码与下文用自然对数 $\ln$。权重由 $Q(S)$ 唯一确定（忽略权重为 1 的中性因子）；这是规范因子唯一，原始报告的份数仍不能由表判定（14.6）。若只给 A、B 两个单点分配质量，$Q(\Omega)=0$，这套有限权重算法就到了边界。对照 [canonical_weights 源码](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)里的 `log` 和 `inverse=True`。[Denœux，非独立证据的组合](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4　归一化以后，内部冲突去了哪里 {#internal}

14.3 的反演用的是 14.1 那张还带着空集 0.3 的合取表，系统存下来的却是归一化后的版本：空集项被去掉，其余三格同除以 0.7。这样除一遍之后，解出的权重会跟着变吗？

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

对非空 $S$，$Q(S)$ 同时放大为原来的 $1/0.7$ 倍，因此 $Q(\Omega)/Q(A)$ 和 $Q(\Omega)/Q(B)$ 保持不变。$Q(\varnothing)$ 仍为 1，于是分解多出一个广义因子 $w(\varnothing)=1/0.7$。若把它单独写成普通报告，空集就要分到负数。这个大于 1 的权重在重建时负责缩放，截断它会把原来的冲突重新带回来。

对这里由两个普通简单支持经合取（Dempster 规则归一化）构造的可分离支持函数（由若干简单支持因子合成的支持函数），空集因子的对数权重 $\ln w(\varnothing)=-\ln(1-K)$（文献中常称冲突权重），其中 $K=0.3$ 来自构造它的两个因子。若把归一化结果的两份副本当作独立报告，只有 A 与 B 的两种交叉配对产生冲突，空集质量为 $2\times(3/7)\times(2/7)=12/49\approx0.244898$。读[选集第 15 章 Zhang](https://doi.org/10.1007/978-3-540-44792-4_15)时，留意把这个定义推广到一般支持函数需要什么条件。

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5　没有空集质量，权重也能大于 1 吗 {#1}

上一节大于 1 的权重落在空集上，还能读成冲突的去处。表里没有空集质量时，权重还会超过 1 吗？加入站点 C，把质量三等分给 AB、AC、ABC。所有焦元都含 A，彼此相交。试着只用支持 AB 和 AC 的普通因子来解释它。只要两个因子分别支持 AB 和 AC，就会有质量落到单点 A，但原表中单点焦元 $\{A\}$ 的质量 $m(\{A\})=0$（尽管三个焦元都含 A，$\operatorname{Pl}(\{A\})=1$，而 $\operatorname{Bel}(\{A\})=0$）。

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

代入反演式得 $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$。取 14.5 中权重各为 $1/2$、分别支持 AB 和 AC 的两个普通因子，合取后会给 A 留下 $1/4$；若把支持 A、权重 $w(A)=4/3$ 的广义因子乘进公共函数，所有 $S\not\subseteq A$ 的 $Q(S)$ 都乘 $4/3$（包括 $Q(B)$、$Q(C)$、$Q(BC)$，以及反演中实际用到的 $Q(AB)$、$Q(AC)$、$Q(ABC)$）。反演后 $AB$、$AC$、$ABC$ 的质量各由 $1/4$ 变为 $1/3$，$A$ 由 $1/4$ 降为 0，$B$、$C$、$BC$ 与空集仍为 0。这个例子里，大于 1 的权重直接出现在非空子集上。

## 14.6　撤回已知报告，再试一份副本 {#_3}

撤回一条过期报告，等于把它的因子从合并结果里除掉，这要求手上还留着未归一化的合取表。保留原始合取时，可以逐项除以已知报告的公共函数，然后反演。第二位分拣员的全集质量为 0.5，所有除数都为正。例如，撤回第二份报告后，$Q_1(A)=0.5/0.5=1$，$Q_1(AB)=0.2/0.5=0.4$，因此 $m_1(A)=1-0.4=0.6$。若把第二份报告改为全部质量分给 B，则 $Q_2(A)=Q_2(AB)=0$：第一份的 A 与第二份的 B 相交为空，第一份的 AB 与 B 相交得 B；若第一份还含支持 B 的质量，它也会落入 B 格，因此仅凭合取表无法区分 B 与 AB 的原份额。在这个极端例子里两处都出现 $0/0$，代码取 0 后返回的并不是第一份报告。下面代码仍用 14.1 的原表 `raw` 与第二份报告 `second`（全集质量 0.5），所以可以正常撤回第二份报告、还原第一份报告。

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

谨慎合取对同一因子取较小权重，已有的 0.4 再遇到 0.4 仍是 0.4。若按独立合取重复计入第一份报告，原先支持 B 的质量中有 $0.2\times0.6=0.12$ 转入空集，冲突质量增至 $0.3+0.12=0.42$。**能否根据分解找出哪条是重复记录？** 两个各留 $\sqrt{0.4}$ 给全集的同向报告，合取后也会留下 0.4。要定位哪条记录过期，仍得查来源编号。

留下的缺口有两处：认不出被合并进来的是哪几份报告，只得回查来源编号；权重是从一张表算出的点值，报告若来自样本，它有多准没有交代。参数由样本确定时怎样给出界，下一章接手。

## 14.7　相关资源 {#resources}

[BFTA 2025 第 3 讲 · 合并信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用同一份报告的两份副本比较谨慎合取和独立合取。

## 14.8　参考文献（References） {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[撤回的矩阵实现](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [下一单元　从样本推断参数](inference.md) · [学习路线](index.md)
