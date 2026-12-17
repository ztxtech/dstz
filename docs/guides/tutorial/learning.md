# 10　近邻、原型与聚类

!!! abstract "本章要点"
    - **问题**：质量表事先不存在，要按查询点与样本的关系现算；标签可能齐全，也可能没有。
    - **引导**：一个样本点离查询点越远，它还能提供多少支持？怎样把邻居的支持分成给类别与给全集的两份？没有标签时，还能把样本分成什么样的集合？
    - **做法**：单个邻居只把一部分支持给本类、差额留给全集；代表点换成可训练原型后参数可由训练从样本学习；没有标签时输出集合值的可信划分。
    - **边界**：高斯型指数是设计选择；邻居数与距离尺度按训练集选，换一份数据要重选。

**本章结构**

```mermaid
mindmap
  root((近邻原型与聚类))
    10.1 从邻居得到证据
      单类获取支持
      差额留给全集
      原型可训练
    10.1.1 查询点选邻居
      距离衰减
      换邻居换读数
    10.2 ECM 与可信划分
      子集代表点
      零代价项均分质量
    10.3 变式
      8 列与 4 列对照
    边界
      函数形式与部分参数事先约定
```

### 前文回顾

前八个单元的计算都在一张写在固定框架上的质量表上进行，质量分给若干候选集合（焦元）。第 1 单元把完全落在事件 $A$ 内的焦元质量相加得下界 $\operatorname{Bel}(A)$，把与 $A$ 相交的焦元质量相加得上界 $\operatorname{Pl}(A)$，单站记录给出 0.42 与 0.82；第 4 单元把两张表逐对求交，交集为空的质量记为 $K$，非空项除以 $1-K$；第 6 单元把每个非空焦元的质量均分给其中每个单个结果（原子），再按非空总量归一，把整张表压成各原子的决策概率（本例雨的决策概率为 $0.42+0.40/2=0.62$）。表本身由报告、规则或第 7 单元的构造给出；第 9 单元再把每条关系写成允许行，按共享变量连接、消去变量，算得 $m(\{慢\})=0.8$、$m(\{快,慢\})=0.2$。

这些方法都先要有质量落在哪些候选集合上的记录，样本与查询点的距离并不参与其中。只有样本时，要先按距离决定每个邻居给出多少支持、把差额留在全集，才能得到一张表；没有标签时，连每个类别的隶属度 $u_{ik}$ 都无从写出，也谈不上把“该点属于哪些簇”整体作为质量分配的对象。

### 此前的局限

- **表要事先有**：前八个单元先把质量写成一张表，表由报告、规则或第 7 单元的构造给出（7.3、7.4）；第 9 单元写成只声明所涉变量的关系表，运算仍以表为输入。
- **归一丢掉两样**：点概率把各邻居相似度归一到 1，支持有多强、有多少支持未定都看不出。
- **两种情形同数**：样本位于 0 与 2、标签为甲、乙，查询点 1 两侧各给 0.5，归一后各 0.5，与两个类别各分一半、完全不掌握时的读数相同。
- **承诺多少靠人给**：距离衰减、最大支持、代表点位置与隶属度若全由人给定，公式只是手调的经验公式。
- **无标签缺一层**：原型层要给每类写 $u_{ik}$，没有标签写不出来，“该点属于哪些簇”这一层此前没有构造。

### 本单元的洞察

- **支持留在全集**：原型层算 $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$，单类收到 $s_i u_{ik}$，其余 $1-s_i$ 记到全集。
- **中点求交**：中点处两个原型各支持一半，逐对求交得空集、甲、乙、全集各 0.25，排除空集后三项都是 $0.25/0.75=1/3$。
- **归一除掉空集**：被这次归一化除掉的是空集那 0.25，点概率归一化才会把全集那一项摊进各类。
- **参数可训练**：$\alpha_i$、$\gamma_i$、$v_i$ 与 $u_{ik}$ 都可以作为模型参数由训练从样本学习，本页只演示给定参数后的前向计算；位置 12 处两个原型的支持是 $2^{-144}$ 与 $2^{-100}$，全集质量四位小数下为 1。
- **无标签时**：ECM 给每个非空子集 $A$ 一个代表点 $\bar v_A$，中点处复合簇代表点正好落在 1，代价为零，质量全给 $\{甲,乙\}$。

!!! important "核心公式"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### 边界与代价

- **形式属于设计**：高斯型指数是设计选择；距离尺度与邻居数从训练集选，10.1.1 查询点移到 4 时邻居换成 5 与 2，乙类质量 0.53125（四位显示 0.5312）。
- **另三个约定**：ECM 的 $\alpha$、$\beta$、$\delta$ 事先约定，$\beta>1$ 控制质量的分散程度，$\delta$ 决定离群代价的量级。
- **均分是约定**：零代价项之间均分质量是一条算法约定；输出列数与列序在两节之间并不一致，对照前要核对类别数。
- **需已知标签**：原型层要先有已知标签才写得出 $u_{ik}$；无标签时改用 ECM（10.2）。

!!! warning "容易走偏"
    点概率先把各邻居相似度归一到 1，中点两侧各 0.5 的支持与完全不掌握得到同一组数；排除空集时被除掉的是那 0.25。

## 10.1　从邻居得到一份证据 {#_1}

点概率先把距离折成一个数再归一到 1，支持强弱和剩余的无知都在这一步丢掉；要留住它们，得让每个邻居只提供一部分支持，其余记到全集上。Denœux 在 1995 年给出一种近邻分类方法。每个选中的有标签邻居向自己的类别提供有限支持，离查询点越远，支持通常越弱。剩余质量留在全集。再将多条支持合并，就能看到类别证据和保留的无知各有多少；这里把每个邻居（或原型）当作独立来源，沿第 4 单元的合取规则合并，若共享训练记录或特征提取器，需要另行处理依赖。把近邻换成可训练的代表点，原型的位置、可靠度以及对各类的隶属度都可以成为模型参数。[近邻原文](https://doi.org/10.1109/21.376493) · [原型网络](https://doi.org/10.1109/3468.833094)

用 $x$ 表示输入特征、$v_i$ 表示原型位置、$\alpha_i\in[0,1]$ 表示最大支持、$\gamma_i\ge0$ 表示距离衰减强度。DSTZ 的原型层计算

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

用 $u_{ik}$ 表示原型 $i$ 对类别 $k$ 的隶属度，各类之和为 1。单类收到 $s_i u_{ik}$，全集收到 $1-s_i$。让两边最大支持均为 1，衰减强度取 $\ln 2$。中点离两边的距离都是 1，所以每个原型给自己的类别一半质量。

[![The two prototype support curves meet at position 1 with support 0.5 each.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

输出三列依次为甲、乙和全集。中点处，两份证据各有两个质量为 0.5 的焦元。逐对求交得到空集、甲、乙和全集，质量各为 0.25。排除空集后，每项质量为 $0.25/0.75=1/3$。在位置 12，两个原型的支持分别为 $2^{-144}$ 和 $2^{-100}$，全集质量保留四位小数后为 1。这里给定了原型，若要复现近邻分类实验，还要从训练集选邻居、估计距离尺度并选取邻居数。

### 10.1.1　让查询点自己选邻居 {#knn}

把第三个训练点放在 5，标签为乙。查询点在 1 时，最近的两个训练点仍然是 0 和 2。让它向右移动到 4，邻居换成 5 和 2。沿用前面的距离衰减，每次只合并入选的两份简单支持。

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

查询点为 4 时，两个乙类邻居的距离为 1 和 2，支持分别为 $2^{-1}=0.5$ 和 $2^{-4}=1/16$。两者没有冲突，全集质量为 $(1-0.5)(1-1/16)=0.46875$，因此乙的质量为 0.53125。多数投票只记录两票都属于乙，距离衰减还反映了两个邻居与查询点的远近。[选集第 29 章](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2　把簇的集合也当成候选 {#_2}

上一节的原型要先有一个已知标签才写得出 $u_{ik}$，没有标签时这一步无从下手，只能把“这个点属于哪些簇”整体当作待定的集合。Masson 和 Denœux 的 evidential c-means（ECM）给每个样本分配一份簇子集质量，合称**可信划分**（credal partition）。每个非空子集 $A$ 的代表点 $\bar v_A$ 是其中各簇中心的平均值。用 $\alpha$ 惩罚过大的集合，$\beta>1$ 控制质量的分散程度，$\delta$ 是离群代价对应的距离。对一个样本，目标函数中的贡献为

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

ECM 交替更新样本质量和簇中心。固定中心时，每个样本在全幂集各子集（含空集）上的质量非负且总和为 1；空集质量表示离群程度。若各项代价系数 $c_A$ 都为正，最小化 $\sum_A c_A m_x(A)^\beta$ 要求 $c_A m_x(A)^{\beta-1}$ 对所有 $A$ 相等，因此质量正比于 $c_A^{-1/(\beta-1)}$。若存在零代价项，程序在这些项之间均分质量。

取样本 0、1、2，初始中心为 0 和 2。默认参数为 $\alpha=1,\beta=2,\delta=10$。对中点 1，按空集、甲、乙、甲乙的顺序，四项代价系数为 100、1、1、0；复合簇的中心为 $(0+2)/2=1$，其代价系数 $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$，只有它的代价为零。

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

同一个中点，原型层留下三分之一的全集质量，ECM 把质量 1 给 $\{甲,乙\}$；两个簇时它同时就是簇框架全集。原型层合并的是两个带标签代表点给出的支持，ECM 比较的是各个子集代表点到样本的距离。ECM 的空集还承担离群代价，这和两台传感器交集为空的成因不同。[ECM 原文](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3　变式　增加一个远处的簇 {#_3}

前面两节各自按辨识框架排出输出列，原型层只列单类与全集，ECM 把空集和全部非空子集都列出；同一份数据在两种输出之间对照时，列数与列序并不一致。若第三个簇丙离中点很远，模型能否只给甲、乙组成的集合分配质量？

**解答。** 三个簇时，全幂集 ECM 有 8 列，仍可把质量专门给 {甲,乙}，排除丙。此时原型层输出只有 4 列，其中最后一列同时包含甲、乙、丙。这 4 列依次表示甲、乙、丙和全集。二元框架的幂集向量也有 4 列，首列却是空集。读取前需要核对类别数和列顺序。

沿[原型层用法](../functions/enn.md#usage-dstz.enn.prototype_masses)进入 [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) 的 API 源码，查看 `single` 与 `whole` 两个内部变量。再到 [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) 的 API 源码中查看子集代价和零距离分支。若手头只有成对距离，可以从 [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) 和 [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) 了解另一种构造。

训练能定下最大支持、衰减、原型位置与隶属度等参数；高斯型指数与 ECM 代价函数是设计选择，距离尺度、邻居数及 ECM 的 $\alpha$、$\beta$、$\delta$ 要按数据重选。原型层的每个参数都对应一个可指认的量，下一章的输入却来自网络，那里输出的数值能否当作证据、能支持到什么程度，得另找检验的办法。

## 10.4　相关资源 {#resources}

[BFTA 2025 第 11 讲 · 证据机器学习](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。对照近邻法与原型法，找出距离增大时转移到全集的质量。

## 10.5　参考文献（References） {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[下一单元　证据深度学习](deep.md) · [学习路线](index.md)
