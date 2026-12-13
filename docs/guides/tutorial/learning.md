# 10　近邻、原型与聚类

沿一条直线放两个样本，位置分别是 0 和 2。左边的标签是甲，右边是乙。新样本落在 1，离两边一样远。我们想区分两件事。附近是否有支持各类的样本？数据是否只能把这个点定位到两个簇的集合？

## 10.1　从邻居得到一份证据 {#_1}

Denœux 在 1995 年给出一种近邻分类方法。每个选中的有标签邻居向自己的类别提供有限支持，离查询点越远，支持通常越弱。剩余质量留在全集。再将多条支持合并，就能看到类别证据和保留的无知各有多少。把近邻换成可训练的代表点，原型的位置、可靠度以及对各类的隶属度都可以成为模型参数。[近邻原文](https://doi.org/10.1109/21.376493) · [原型网络](https://doi.org/10.1109/3468.833094)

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

中点有四对等重的候选集，冲突拿走四分之一，剩下三项平分。远处的点 12 几乎收不到支持。四舍五入后看成全集质量 1。这里给定了原型，若要复现近邻分类实验，还要从训练集选邻居、估计距离尺度并选取邻居数。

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

第二次只有乙获得直接支持，仍有 $0.5\times(1-1/16)=0.46875$ 留在全集。若只数票，两票全投给乙，就看不出较远的那一票有多弱。这里手选衰减参数，便于把选邻与合并两步分别核对。[选集第 29 章](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2　把簇的集合也当成候选 {#_2}

Masson 和 Denœux 的 evidential c-means（ECM）给每个样本分配一份簇子集质量，合称**可信划分**（credal partition）。每个非空子集 $A$ 的代表点 $\bar v_A$ 是其中各簇中心的平均值。用 $\alpha$ 惩罚过大的集合，$\beta>1$ 控制质量的分散程度，$\delta$ 是离群代价对应的距离。对一个样本，目标函数中的贡献为

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

把 0、1、2 都放进数据集。初始中心正好在 0 和 2，复合簇的中心正好在 1。把中点的全部质量分给复合簇，代价为零。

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

**解答。** 三个簇时，全幂集 ECM 有 8 列，仍可把质量专门给 {甲,乙}，排除丙。此时原型层输出只有 4 列，其中最后一列同时包含甲、乙、丙。若把 4 列按二元框架的幂集向量读取，程序可能接受形状，列的含义却全错了。

沿[原型层用法](../functions/enn.md#usage-dstz.enn.prototype_masses)看 [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) 的 `single` 和 `whole`。再用[聚类示例](../functions/clustering.md#usage-dstz.clustering.evidential_cmeans)定位 [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) 的子集代价和零距离分支。若手头只有成对距离，可以从 [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) 和 [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) 了解另一种构造。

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
