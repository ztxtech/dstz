---
title: 证据深度学习（Evidential Deep Learning）与不确定性估计
description: 两个分类器给出相同的概率，如何判断哪个证据更充分？用 DSTZ 从网络输出构造 Dirichlet 分布，比较 EDL 损失函数、多视图融合和证据回归。
image: assets/dirichlet.png
---

# 11　证据深度学习

!!! abstract "本章要点"
    - **问题**：softmax 只由两两之差决定，同一对 `[0.5,0.5]` 可以来自完全无知或大量证据，概率向量没有总证据量的位置。
    - **引导**：要给每类保留一份总量，末层应改用哪种非负激活来替代 softmax？怎样从非负输出得到一类支持、一份未决和一个总浓度？换一种损失训练后，同样的预测均值会偏好更大还是更小的浓度？
    - **做法**：给每类非负证据 $e_k$，取 $\alpha_k=e_k+1$、$S=\sum_k\alpha_k$，则 $b_k=e_k/S$、$u=K/S$，$K$ 为类别数。
    - **边界**：把非负输出当作 Dirichlet 参数是建模选择，$e_k$ 该多大由训练目标挑出，换一个损失就换一套标定。

**本章结构**

```mermaid
mindmap
  root((证据深度学习与不确定性))
    11.1 Dirichlet 分布
      非负输出与质量分配
    11.2 损失与校准
      平方误差
      排序与校准
    11.3-11.5 融合
      两个识别器合取
      两视图证据增强
      换规则改冲突去向
    11.6 可表达的焦元
      单点与全集的界
      集合焦元
    11.7 回归的两种方差
      观测噪声与均值方差
```

### 前文回顾

到第 10 单元为止，证据都写成质量表，质量挂在候选集合（焦元）上，再在表上做运算。第 10 单元按 $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ 把查询点 $x$ 到原型（代表点）$v_i$ 的距离折成支持，其中 $\alpha_i$ 是最大支持、$\gamma_i$ 是距离衰减强度；单类 $k$ 按原型对它的隶属度 $u_{ik}$ 分得 $s_i u_{ik}$，其余 $1-s_i$ 留给全集。查询点位于 0 与 2 的中点 1 时两个原型各给本类 0.5、各留 0.5 给全集，按第 4 单元逐对求交并排除空集，甲、乙、全集各得 $0.25/0.75=1/3$。第 5 单元把交集为空的质量分别安置到空集、全集、并集或按比例分回双方；第 6 单元的 BetP 再把非空焦元质量均分给其中每个原子（单个结果），再按非空总量归一，如把 0.40 的一半加到 0.42 上得到 0.62。

这些读法都以一张已经写在固定框架上的质量表为前提；第 10 单元的支持由距离函数直接给出，每个参数都对应可指认的量。网络的末层输出则是 softmax 概率向量，各分量相加为 1；同一对 `[0.5,0.5]` 既可来自完全无知，也可来自大量证据，向量里没有总证据量的位置，两个网络各给一个概率向量时也没有现成的合取运算。

### 此前的局限

- **只答类别相对**：softmax 输出只有相对比例，没有总量一项，分不出完全无知与大量证据（两种情形可对应 $u=1$ 与 $u=0.1$）。
- **第 10 单元读法依赖原型**：原型层靠原型位置与隶属度给出支持，无法直接用于只输出 softmax 概率的网络。
- **两网络无共同刻度**：两个网络各给一个概率向量，`[0.5, 0.5]` 分不出各自支持强弱，概率向量之间也没有合取运算；11.3、11.4 把每份报告读成质量后再融合。

### 本单元的洞察

- **起点**：11.1 去掉末层 softmax，改用非负激活，每类输出一个非负数 $e_k$，取 $\alpha_k=e_k+1$、$S=\sum_k\alpha_k$ 当 Dirichlet 参数。
- **三项同一组输出**：$b_k=e_k/S$ 记相对支持，$u=K/S$ 记尚未承诺，$S$ 记总量。
- **均分回各类**：基率取均匀、初始浓度取 1，均分全集质量即得 Dirichlet 均值：$b_k+u/K=(e_k+1)/S$。
- **逐项可读**：$b_k$ 与 $u$ 直接写回 Bel/Pl，合取规则照常适用，冲突质量也能算出。
- **换算改不了尺度**：softmax 丢掉总量所在的尺度，只依赖两两之差的换算改变不了它。

!!! important "核心公式"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### 边界与代价

- **两组证据的损失**：11.2 节对两种证据输出 $(0,0)$ 与 $(9,9)$（预测概率都为 `[0.5,0.5]`）算平方误差损失，分别为 0.6667 与 0.5238。
- **较小 $u$ 未定**：较小 $u$ 是否更可靠，要在留出集上按排序与校准另行核对（11.2 节）。
- **平方误差的偏好**：同一均值下，平方误差损失会奖励较大的浓度；训练正则、证据激活函数与测试集偏移都会影响观察到的 $u$（11.2 节）。
- **范围与训练**：分类头只收单点和全集时，不能直接把质量给 $\{甲,乙\}$；若仍要求保持相同的预测概率，只能把质量拆回单点，于是单点上下界被收紧（11.6 节）；共享特征提取器时，增强需数据依据（11.4 节）。

!!! warning "容易走偏"
    同一对 `[0.5,0.5]` 可以来自 $u=1$ 与 $u=0.1$；只按 $u$ 排序请求复核前，先确认留出集上的错误率确实随 $u$ 变化。

## 11.1　从非负输出到 Dirichlet 分布 {#dirichlet}

概率向量里没有总量，末层于是去掉 softmax，改用 ReLU、Softplus 等非负激活，每类输出一个非负数。在 Sensoy 等人的分类模型中，网络给 $K$ 个类别各输出一个非负数 $e_k$。这里 $K$ 表示类别数。采用均匀基率和单位初始浓度，每个类别的 Dirichlet 参数为 $\alpha_k=e_k+1$，总浓度为 $S=\sum_k\alpha_k$。Dirichlet 分布描述的是整个类别概率向量的分布。它的均值为

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

把单类质量写成 $b_k=e_k/S$，把全集质量写成 $u=K/S$。均分全集质量后，正好得到相同的均值。

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

输入的两行证据分别为 $(0,0)$ 和 $(9,9)$，加上单位初始浓度后得到 $(1,1)$ 和 $(10,10)$。两行总浓度分别为 2 和 20，故全集质量分别为 $2/2=1$ 和 $2/20=0.1$。第一行的概率向量均匀分布在二分类线段上，第二行集中在中点附近。它们都给甲 50% 的预测概率。若只拿到一条类别标签，按边际似然 $p(y\mid\alpha)=\alpha_y/S$ 给这两次预测打分，两组都是 $1/2$，分数一样。将较小的 $u$ 解释为更可靠，还需要独立验证。[Sensoy、Kaplan 与 Kandemir 2018，式 (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) is uniform. Beta(10, 10) concentrates around the same mean of 0.5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

横轴表示模型给甲类的概率，纵轴表示概率密度。二分类时，甲类概率的边缘分布就是图中的 Beta 分布。

### 11.1.1　主观逻辑里的基率 {#opinion}

二元意见把支持、反对、未决量写成 $(b,d,u)$，三者之和为 1。若把未决部分按基率 $a$ 分给甲，投影概率为 $b+au$。比较两份等分后都给甲 0.5 的意见。把甲的基率从 0.5 调到 0.8，谁受影响更大？[Jøsang，Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

投影概率的改变量为 $(0.8-0.5)u$。两份意见的未决量分别为 1 和 0.1，因此改变量分别为 0.3 和 0.03。这里固定意见只改变投影约定。上面 `edl.dirichlet` 使用的是每个类别各加 1 的均匀初始浓度（$\alpha_k=e_k+1$）。

## 11.2　换一个损失会怎样 {#loss}

11.1 把 $u$ 读成证据不足的程度，而 $e_k$ 该多大由训练目标决定，换一个损失就换一套标定，所以要拿另一个目标函数来对照。假设真实类别是甲，标签向量 $y=(1,0)$。对预测概率求期望平方误差时，每类贡献包含均值偏差平方和 Dirichlet 方差。记 $\mu_k=\alpha_k/S$。

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

两次预测的第一项都是 0.5，第二项分别为 $0.5/3$ 和 $0.5/21$。这里使用 `mse`，关闭 KL 正则。

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

同一均值下，这个目标会奖励较大的浓度。训练时加什么正则、证据激活函数怎样选、测试集如何偏移，都可能影响观察到的 $u$。要检查它能否识别错误，可固定训练集和模型，按 $u$ 从低到高排序，在留出集上画出保留样本比例与错误率的关系，再与按最大预测概率从高到低排序比较。概率校准则要另查同一概率区间内的正确率。[Shen 等对 EDL 的分析](https://arxiv.org/abs/2402.06160) · [Juergens 等对二阶损失的分析](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　两个识别器如何给出一份判断 {#classifiers}

单个模型的证据有了，两份报告还要并成一份，而概率向量之间没有合取运算。[选集第 27 章](https://doi.org/10.1007/978-3-540-44792-4_27)讨论字符识别中的分类器组合。假设两套识别器都读到字符甲，分别用支持度为 0.8、0.6 的简单支持函数表示两份报告。若来源独立，两份报告都保留全集的质量为 $0.2\times0.4=0.08$。其余三种交集都是甲，因此甲的质量为 $1-0.08=0.92$。

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

如果两套识别器共享同一份预处理结果，一块污渍可能让它们同时出错。先在有污渍的样本上比较联合误判频率与两个误判频率的乘积，再判断独立假设是否合理。下一节改用现代多视图模型，直接从每个视图的证据量构造质量。

## 11.4　两个视图怎样合并 {#tmc}

逐项求交也能合，代价是配对数随两边焦元数相乘，类别一多就要全部枚举。保留单点和全集时，可以在张量里直接算出融合后的证据。设两视图的第 $k$ 类证据分别为 $e_k$ 和 $f_k$。合取后的单类质量来自“单类与同一单类”“单类与全集”“全集与单类”三项。由 $b_k=e_k/S$ 和 $u=K/S$ 可知，证据量可以从质量比 $K b_k/u$ 恢复。把上述三项之和除以两个全集质量的乘积，归一化因子相消。再乘类别数，得到

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

两个视图分别支持甲、乙时，各类的交叉项 $e_k f_k/K$ 都为零，融合证据为 $(2,2)$。最后一行重复输入同一视图，甲的证据增至 $2+2+2\times2/2=6$。若两个视图共享特征提取器，需检查这种增强是否有数据依据。可以把复制视图作为对照，比较真实第二视图带来的增益。[Han 等的 TMC](https://arxiv.org/abs/2102.02051) · [六视图数据与训练实现](../learning.md)

### 11.4.1　训练时只看融合结果会漏掉什么 {#joint-loss}

刚才两份意见分别支持甲和乙。按上一节的证据向量 $[2,0]$、$[0,2]$ 各加 1，两个视图的浓度向量是 $\alpha=[3,1]$、$[1,3]$；融合证据 $[2,2]$ 加 1 得 $\alpha=[3,3]$。假设真值是甲，按 [Han 等，式 (8)–(11)](https://arxiv.org/abs/2102.02051v1) 暂时关闭 KL 正则。每份意见的损失是 $\psi(S)-\psi(\alpha_{\text{甲}})$。参数为正整数时，利用 $\psi(i+1)-\psi(i)=1/i$，只需把从 $\alpha_{\text{甲}}$ 到 $S-1$ 的倒数相加。

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

只看融合损失 0.7833，分辨不出哪个视图把证据给了错误类别。联合训练把三个损失都计入，第二个视图贡献最大。可在[多视图训练示例](../learning.md)中用 `multiview_loss` 加回 KL 正则。

## 11.5　换一条融合规则，分类概率会变吗 {#view-conflict}

换融合规则改变的是冲突质量落在哪里，而均分全集后的决策概率可能对此没有反应。回到两个意见相反的视图。每个视图把一半质量给自己支持的类别，另一半留在全集。四对交集中有一对为空，冲突量是 0.25。若采用 Yager 规则，把这部分转给全集，再看两个模型的输出。

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

Dempster 规则把三项非空质量各除以 0.75，全集质量为 $0.25/0.75=1/3$。Yager 规则将冲突加到全集上，全集质量为 $0.25+0.25=0.5$。两种结果中甲、乙的质量都对称，均分全集质量后甲的决策概率都为 0.5。若系统在全集质量超过 0.4 时请求人工复核，只有第二个结果会进入复核。这个阈值是练习的假设。回看[第 5 单元的组合规则](conflict.md)，找出 0.25 的冲突分别进入了哪里。

## 11.6　三分类中，网络能单独表达“甲或乙”吗 {#power-set}

每类一个证据加上全集，能放质量的地方只有单点与全集，要给“甲或乙”就得容许焦元不是单点。第三个类别丙加入后，想给“甲或乙”一份 0.6 的质量，其余 0.4 留在全集。换成只允许单类和全集的分类头，能在保留预测概率的同时，保留原来的上下界吗？

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

第二份把 0.6 平分给甲和乙，保持全集质量为 0.4。按 $e_k=K b_k/u$ 反推，两类的证据量均为 $3\times0.3/0.4=2.25$。甲的决策概率仍为 $0.3+0.4/3\approx0.4333$，但甲的下界升至 0.3，上界降至 $0.3+0.4=0.7$。若保留第一份的三个单点下界，第二份的三个单点质量就必须全为零，只能把 1 给全集，又会把丙的预测概率推到三分之一。这个矛盾来自允许输出的焦元。带着这个例子读 Zhou 等在 BELIEF 2026 提出的 Power-Set Network，检查分类通道如何对应到可以相交的焦元，以及作者如何评价不确定性筛查。[论文摘要与原文](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　回归变式　同一个预测分布能拆成两种方差吗 {#regression}

连续输出没有类别可分配证据，而预测方差把观测噪声与均值的不确定混在一起。在正态逆伽马模型中，参数依次是位置 $\gamma$、均值精度权重 $\nu$、形状 $\alpha$ 和尺度 $\beta$。预测分布是自由度 $2\alpha$ 的 Student t 分布，位置为 $\gamma$，尺度平方为 $\beta(1+\nu)/(\nu\alpha)$。令 $\gamma=0,\alpha=2$，试两组不同的 $\nu,\beta$。

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**解答。** 两组自由度都是 4，尺度平方都是 1。自由度为 $d>2$ 时，Student t 分布的方差等于尺度平方乘以 $d/(d-2)$，因此本例总方差均为 2。数据噪声方差 $\beta/(\alpha-1)$ 和均值方差 $\beta/[\nu(\alpha-1)]$ 的分拆却不同。两组参数给出完全相同的预测分布，却有不同分拆，说明仅凭预测分布或同一观测的似然不能唯一确定方差分解，必须借助重复测量、改变训练样本量或额外假设；要检验拆分，可以在固定输入上做重复测量，再改变训练样本数观察两项的响应。[Amini 等 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　预测分布相同，回归损失也相同吗 {#der-loss}

沿用上面的两组参数。预测密度相同，两者对同一观测的负对数似然也相同。[Amini 等，式 (8)–(10)](https://arxiv.org/abs/1910.02600v2) 还加上 $\lambda |y-\gamma|(2\nu+\alpha)$。取 $\lambda=1$，看看正则项能否区分它们。

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

预测恰好命中时，两组参数的损失相同。绝对偏差为 1 时，正则项分别为 4 和 8，第二组的总损失高出 4。可在[回归训练示例](../learning.md)中用 `regression_loss` 对照正则系数为 0 和 1 时的总损失。

从[分类输出用法](../functions/edl.md#usage-dstz.edl.dirichlet)进入 [dirichlet](../../api/edl.md#dstz.edl.dirichlet)、[classification_loss](../../api/edl.md#dstz.edl.classification_loss) 和 [fuse_views](../../api/edl.md#dstz.edl.fuse_views)。训练期间保留后端张量。`to_evidence` 将单个样本转成 Python 浮点数，适合推断后的查询。回归参数对应的两项方差可在 [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction) 核对。

两处代价：证据量级由损失定，$u$ 要在留出集上按排序与校准去查；分类头只收单点和全集时，不能直接表示“甲或乙”，同样预测概率下单点上下界被收紧。下一章处理度量：质量在焦元标签上的分散与焦元内部的候选数怎样合成一个不确定性的数。

## 11.8　相关资源 {#resources}

用 [PyTorch 的 Dirichlet 分布](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet)做一次对照。将浓度向量和它的十倍分别传给 `Dirichlet`，比较两个对象的 `mean` 和 `variance`。均值相同，哪一组样本更集中？

## 11.9　参考文献（References） {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[下一单元　不确定性与信息量](information.md) · [学习路线](index.md)
