# 18　近似计算与高冲突抽样

!!! abstract "本章要点"
    - **问题**：焦元各有一万个时配对约一亿对，能否在给定精度内用抽样估计合取结果。
    - **引导**：一亿对无法逐对遍历时，怎样用交集频率估计各交集的质量？一百次都抽不到相容对时，能否判定完全冲突？相容配对稀少或只知道入选概率时，怎样改变抽法让样本不落在空集？
    - **做法**：两侧按质量独立抽焦元并累加交集频率；冲突稀少时先抽定一侧，再从相容侧抽取。
    - **边界**：样本量与种子须随结论报出；$K$ 接近 1 时交集非空成为稀有事件。

**本章结构**

```mermaid
mindmap
  root((近似计算与高冲突抽样))
    18.1 交集频率估计
      独立抽取两侧焦元
      空集指示变量
    18.2 高冲突与条件抽样
      一百次全冲突
      按条件概率抽并乘回权重
    18.3 入选概率
      默认生成非空集合
    边界
      样本量与种子随结论报出
      仅适用于可编号焦元
```

### 此前的局限

- **配对数平方增长**：八个焦元 64 对，一万个焦元一亿对，逐对遍历没有省略余地。
- **交集分组不可合并**：$m_{\cap}(S)$ 由交集为 $S$ 的配对相加，跳过一对就少一项。
- **冲突质量**：$K$ 只来自交集为空的配对，数清贡献仍要检查全部配对。
- **配对数绕不过**：逐个配对随焦元数平方增长，换到公共函数坐标后才消去（第 20 单元）。
- **近似缺口**：误差须与样本量一起报出；冲突极稀有以致没有相容配对时仍要给出数值。

### 本单元的洞察

- **频率即估计**：每对按 $m_1(X)m_2(Y)$ 出现，交集为 $S$ 的频率在期望意义下估计 $m_{\cap}(S)$。
- **冲突指示**：交集为空记 1，否则记 0；10000 次抽样中 2946 次冲突，$\hat K=0.2946$。
- **标准差**：单次指示变量方差为 $K(1-K)$，样本均值标准差为 $\sqrt{K(1-K)/10000}\approx0.00458$；样本量四倍才减半。
- **条件抽取**：先按 $m_1$ 抽 $X$，再按 $m_2(Y)/\operatorname{Pl}_2(X)$ 抽右侧（$\operatorname{Pl}_2(X)=0$ 时跳过），交集累加 $\operatorname{Pl}_2(X)$ 后除以总权重。
- **入选概率**：两项入选概率降到 0.01 时，独立抽取以 $0.99^2=0.9801$ 的概率得到空集；条件抽取每次得到非空集合（18.3）。

!!! important "关键结论"
    按质量独立抽焦元，交集频率的期望即 $m_{\cap}(S)$；10000 次抽样的 $\hat K=0.2946$ 须与样本量、种子一起报出。

### 边界与代价

- **随机误差**：种子一换 0.2946 就会动，样本量与种子须随结论报出，核对带容差。
- **稀有事件**：同样一万次抽样中稀有事件少、相对误差放大；$K$ 接近 1 时稀有的事件变为非空交集，18.2 用一百次算例说明。
- **左右依赖与高冲突**：原方向一百次全为空集与交换左右后一百次全跳过的概率都为 0.9048；前者归一化用的条件频率没有样本，后者累计权重为零，抛出 `ValueError`，精确相容质量仍为 0.001。
- **焦元可编号**：一万个焦元可逐个编号；区间焦元没有有限编号（18.3、第 19 单元）。

!!! warning "容易走偏"
    种子与样本量不随结论报出，0.2946 这类读数无法复算；$K$ 接近 1 时一百次可能一次相容交集都抽不到。

## 18.1　从交集频率估计冲突 {#_1}

一亿对无法逐对遍历，这里把它换成有限次独立抽样，每次按质量分配各抽一个焦元，用[第 14 单元](decomposition.md)的四格表检验这种抽样方法。向量依次记录空集、A、B、AB 的质量。只有左侧抽到 A、右侧抽到 B 才会冲突，概率为 $0.6\times0.5=0.3$。A 与全集相交得到 A，概率也为 0.3。左侧抽到全集时，交集由右侧决定，B 和 AB 各得 $0.4\times0.5=0.2$。

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

每次交集为空记 1，否则记 0。10000 次独立抽样中有 2946 次冲突，样本均值 $\hat K=0.2946$。单次指示变量的方差为 $K(1-K)$，因此样本均值的标准差为 $\sqrt{K(1-K)/10000}\approx0.00458$。这次估计比精确值低 0.0054，约为 1.18 个标准差。若想把标准差减半，需要四倍样本量。固定种子可以复现本次估计。

## 18.2　一百次都冲突，能判定完全冲突吗 {#_2}

归一化的分母是交集非空的那部分样本，一旦一个都抽不到，条件频率就无从计算，这里先算清这种情形有多常见。左侧只支持 A，右侧给 B 的质量为 0.999，给全集的质量为 0.001。只有右侧抽到全集时交集才非空。因此，即使存在相容的焦元对，连续一百次冲突的概率仍为 $0.999^{100}\approx0.9048$。

[![With conflict probability 0.999 per draw, all 100 draws conflict with probability 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

归一化要求以交集非空为条件。这批样本的非空计数为零，无法计算条件频率。可以先按 $m_1$ 抽左焦元 $X$，再从右侧与 $X$ 相交的焦元中抽取 $Y$。候选的总质量为 $\operatorname{Pl}_2(X)$，故每个候选的抽取概率变为 $m_2(Y)/\operatorname{Pl}_2(X)$。

为恢复原来各对焦元的相对权重，每次给交集累加 $\operatorname{Pl}_2(X)$，最后除以累计总权重。若 $\operatorname{Pl}_2(X)=0$，跳过本次抽样。本例中 $X$ 恒为 A，右侧只有全集可选。100 次抽样给 A 累加 $100\times0.001=0.1$，占总权重的 100%。

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**为什么要乘回相容质量？** 设左侧对 A、B 两个单点各分配 0.5，右侧分别分配 0.9、0.1。给定左侧单点后，右侧只能抽取同一个单点。若只统计次数，A 和 B 的频率都趋近于 0.5。乘回相容质量后，二者每次抽样的期望贡献分别为 $0.5\times0.9=0.45$ 和 $0.5\times0.1=0.05$。归一化后得到 0.9 和 0.1，与精确计算一致。

**回到高冲突例子，交换左右后会怎样？** 先抽到 B 的概率为 0.999，此时另一侧只有 A，相容概率为零。100 次抽样全部被跳过的概率仍约为 0.9048。此时累计权重为零，归一化没有定义，函数会抛出 `ValueError`。本例的精确相容质量仍为 0.001。精确合取满足交换律，条件抽样的效率却与先抽哪一侧有关。可在[条件抽样源码](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)中找出跳过不相容左焦元的位置。

## 18.3　只知道各假设的入选概率 {#_3}

空集还会以另一种方式消耗样本：入选概率都很小时，独立抽到的多半是空集。要从入选概率估计单点集的质量，先得让每次抽样都落在非空集合上。[广义贝叶斯构造](possibility.md)假定 A、B 分别以 0.6、0.3 的概率独立入选同一个随机集合。至少一个入选的概率为 $1-0.4\times0.7=0.72$。只有 A 入选的概率为 $0.6\times0.7=0.42$，以集合非空为条件，单点集 A 的质量为 $0.42/0.72\approx0.5833$。

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` 默认直接生成非空集合。本例先以 $0.6/0.72$ 的概率选入 A。若 A 已入选，B 仍以 0.3 的概率入选。若 A 未入选，B 必须入选。两项入选概率都降到 0.01 时，独立抽取会以 $0.99^2=0.9801$ 的概率得到空集，直接按条件抽取仍能每次得到非空集合。[Smets 的广义贝叶斯定理](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [抽样用法](../functions/evpiece/sampling.md)

代价是随机误差，样本量加到四倍，标准差才减半，种子与样本量都得写进结论。焦元个数的问题还留着：一万个焦元能逐个编号、按质量抽取，区间焦元没有有限个编号，抽样分布本身要先定义。下一单元处理连续证据与区间交叠。

## 18.4　相关资源 {#resources}

[BFTA 2025 第 10 讲 · 信念函数的近似计算](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。固定抽样预算，记录冲突升高时还剩多少个有效样本。

## 18.5　参考文献（References） {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[下一单元　连续证据与区间交叠](continuous.md) · [学习路线](index.md)
