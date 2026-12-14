# 10　近邻、原型与聚类

直线上放两个样本，位置 0 和 2，标签分别是甲、乙。新点落在 1，离两边一样远：两侧样本各能为自己的类别提供多少支持，该不该就此定下来？前面九章的质量都有人事先给定：气象站记录、设备报告、专家打分、关系表，有了质量，合并与推理都是现成的。这一章没有报告，只有样本。

中点两个邻居各给 0.5 的支持，哪一类都不该就此定下来。点概率的输出里没有留给全集的一项：两份支持按比例归一就是 0.5 对 0.5，与一张直接把甲、乙各写 0.5 的表同值。各押一半和两边都说不准是同一个数，输出里仍看不出支持强弱。

中点处的失效提出两条要求：距离越远支持越弱，弱支持必须表现为质量留在全集，而不是被归一到 1；最大支持、衰减强度、原型位置和对各类的隶属又要能从样本里定，否则只是一条手调的经验公式。

近邻法按距离给支持，剩余质量留在全集；近邻换成可训练原型后，位置、最大支持、衰减与隶属都成为参数；没有标签时把分配当作集合值，按代价挑最低的一份。代价是高斯型指数这一形式属于设计选择，不是从数据推出的；距离度量与初值会改变结论，聚类的代价函数同样要事先约定。

本章先回答中点两侧各提供多少支持、该不该就此定下来，再处理无标签时的划分。原型层还能逐项解释，网络输出没有这么直白，那是下一章的问题。

## 10.1　从邻居得到一份证据 {#_1}

点概率先把距离折成一个数再归一到 1，支持强弱和剩余的无知都在这一步丢掉；要留住它们，得让每个邻居只提供一部分支持，其余记到全集上。Denœux 在 1995 年给出一种近邻分类方法。每个选中的有标签邻居向自己的类别提供有限支持，离查询点越远，支持通常越弱。剩余质量留在全集。再将多条支持合并，就能看到类别证据和保留的无知各有多少。把近邻换成可训练的代表点，原型的位置、可靠度以及对各类的隶属度都可以成为模型参数。[近邻原文](https://doi.org/10.1109/21.376493) · [原型网络](https://doi.org/10.1109/3468.833094)

用 $x$ 表示输入特征、$v_i$ 表示原型位置、$\alpha_i$ 表示最大支持、$\gamma_i$ 表示距离衰减强度。DSTZ 的原型层计算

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

ECM 交替更新样本质量和簇中心。固定中心时，每个样本的质量非负且总和为 1。若各项代价系数 $c_A$ 都为正，最小化 $\sum_A c_A m_x(A)^\beta$ 要求 $c_A m_x(A)^{\beta-1}$ 对所有 $A$ 相等，因此质量正比于 $c_A^{-1/(\beta-1)}$。若存在零代价项，程序在这些项之间均分质量。

取样本 0、1、2，初始中心为 0 和 2。默认参数为 $\alpha=1,\beta=2,\delta=10$。对中点 1，按空集、甲、乙、甲乙的顺序，四项代价系数为 100、1、1、0。复合簇的中心为 $(0+2)/2=1$，只有它的代价为零。

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

同一个中点，原型层留下三分之一的全集质量，ECM 给全集 1。原型层合并的是两个带标签代表点给出的支持，ECM 比较的是各个子集代表点到样本的距离。ECM 的空集还承担离群代价，这和两台传感器交集为空的成因不同。[ECM 原文](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3　变式　增加一个远处的簇 {#_3}

前面两节各自按辨识框架排出输出列，原型层只列单类与全集，ECM 把空集和全部非空子集都列出；同一份数据在两种输出之间对照时，列数与列序并不一致。若第三个簇丙离中点很远，模型能否只给甲、乙组成的集合分配质量？

**解答。** 三个簇时，全幂集 ECM 有 8 列，仍可把质量专门给 {甲,乙}，排除丙。此时原型层输出只有 4 列，其中最后一列同时包含甲、乙、丙。这 4 列依次表示甲、乙、丙和全集。二元框架的幂集向量也有 4 列，首列却是空集。读取前需要核对类别数和列顺序。

沿[原型层用法](../functions/enn.md#usage-dstz.enn.prototype_masses)看 [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) 的 `single` 和 `whole`。再用[聚类示例](../functions/clustering.md#usage-dstz.clustering.evidential_cmeans)定位 [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) 的子集代价和零距离分支。若手头只有成对距离，可以从 [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) 和 [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) 了解另一种构造。

本章把质量从样本里引出来：距离决定支持强度，其余质量留在全集，最大支持、衰减、原型位置与隶属都可训练，无标签时分配由代价挑出。训练能定下这些参数，高斯型指数这一形式与聚类的代价函数却是事先约定，换一份数据就要重选。原型层的每个参数都对应一个可指认的量，下一章的输入却来自网络，那里输出的数值能否当作证据、能支持到什么程度，得另找检验的办法。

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
