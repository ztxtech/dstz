---
title: 动手学证据理论 · Dempster–Shafer 理论与 Python 实践
description: 从两份降雨概率相同的预报学起，动手计算信任函数、融合冲突证据，再用 Python 实现多视图融合。课程提供算例、练习和论文导读。
image: assets/two-stations.png
---

# 动手学证据理论

两座气象站都预报明天的降雨概率为 50%。它们对下雨和无雨的区分能力相同吗？先比较生成预报时使用的两份记录。表中每行的数值之和为 1，每一列表示分配给相应判断的支持量，称为**质量**。

| 气象站 | 明确支持下雨 | 明确支持无雨 | 只能说两者都有可能 |
| --- | ---: | ---: | ---: |
| 甲 | 0.5 | 0.5 | 0 |
| 乙 | 0 | 0 | 1 |

两站都将最后一列的质量平分给下雨和无雨。甲站得到 $0.5+0/2=0.5$，乙站得到 $0+1/2=0.5$。如果只能补充一次观测，哪一站还有未分配到具体天气的质量？

[![Both stations report a probability of 0.5. The compatible rain probabilities are 0.5 at A and 0 to 1 at B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

把最后一列全部分给无雨，就得到降雨概率的下界。全部分给下雨，就得到上界。图中色带下方的线段表示这两个界之间的范围。甲站的两个端点重合，乙站的区间覆盖了从 0 到 1 的全部取值。

## 用 Python 验证概率界

在仓库根目录运行 `python -m pip install -e .`，打开 Python。按顺序输入 `>>>` 后的代码，续行提示符 `...` 也可以略去。每页从新会话开始，页内代码逐段接着运行。基础练习只用 NumPy 和 DSTZ。[安装说明](../index.md)列出了绘图、训练和其他后端所需的扩展。

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

每个数对依次给出降雨概率的下界和上界。甲站的区间宽度为 0，乙站为 1。若目标是进一步区分两种天气，应优先为乙站补充观测。均分规则给出了一个可用于决策的数值，也使两份记录在区分能力上的差异从这个数值中消失了。

要从代码解释乙站的两个端点，先读[如何查询支持度](../functions/math/func.md)，再展开 [bel](../../api/math/func.md#dstz.math.func.bel) 和 [pl](../../api/math/func.md#dstz.math.func.pl) 的源码。例中用“晴”代表所有无雨情形。乙站唯一的候选集 `{雨, 晴}` 同时包含两种天气，无法确定下雨，因此 `bel` 计入 0。这个集合与 `{雨}` 有交集，下雨仍有可能，因此 `pl` 计入全部质量 1。

直接读仓库里的 Markdown 时，也可以在刚才的 Python 会话中输入 `import inspect`，再运行 `print(inspect.getsource(bel))` 查看本机实际调用的函数。想把一整页的输入和预期输出逐条核对，在仓库根目录运行下面的命令，把 `lab.md` 换成任一含 Python 示例的单元文件即可。

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

## 按目标选一条路

| 从哪里开始 | 建议顺序 | 学完可以自己检查的结果 |
| --- | --- | --- |
| 第一次接触证据理论 | [上下概率](bounds.md) → [两源融合](combination.md) → [决策](decisions.md) → [综合实验](lab.md) | 手算出冲突和两种决策，解释它们为何不同 |
| 已经学过概率论 | [上下概率](bounds.md) → [反演](transforms.md) → [条件化](conditioning.md) → [可能性与似然](possibility.md) | 构造同一份证据在两种更新语义下的不同答案 |
| 做信息融合与推理 | [两源融合](combination.md) → [冲突与依赖](conflict.md) → [多属性评价](reasoning.md) → [局部传播](networks.md) | 识别重复来源，区分可靠性和重要性，追踪边缘分布 |
| 做机器学习 | [决策](decisions.md) → [近邻、原型与聚类](learning.md) → [深度学习](deep.md) → [训练实战](../learning.md) | 从网络输出复算质量，设计独立的校准检验 |
| 研究新的事件表示 | [信息量](information.md) → [排列与图集](graphset.md) → [综合实验](lab.md) | 解释去掉次序怎样改变最大熵分布，算出来源图的概率怎样影响决策 |
| 写综述或准备组会 | [研究脉络](traditions.md) → [经典选集逐章导读](classics.md) → [按问题选论文](papers.md) | 对照两篇原作，指出它们在哪个假设上分开 |

## 按研究分支找实验 {#branches}

| 方向 | 可以动手比较的两个问题 |
| --- | --- |
| 随机集、基本信念分配与不精确概率 | [从观测得到上下概率](bounds.md) · [逐个更新相容概率](conditioning.md) |
| 统计推断与参数模型 | [由样本反推机器](inference.md) · [用计数预测下一次观测](possibility.md) |
| 知识表示与审计 | [提示模型和认知逻辑](hints.md#knowledge) · [追溯共享凭证](hints.md#audit) |
| 信念函数的表示与分解 | [从公共函数反演质量](transforms.md) · [规范分解与撤回](decomposition.md) |
| 证据距离、冲突与多源融合 | [距离为零时的冲突](conflict.md) · [混合规则与 PCR5](conflict.md#_1) · [多源冲突再分配](conflict.md#redistribution) |
| 广义证据理论与复数信念分配 | [框架外的质量](conflict.md#open-world) · [相位与幅值](conflict.md#complex) |
| D 数与不完全分配 | [比较积分值和已分配部分的均分](conflict.md#d-numbers) |
| 来源依赖与可靠性 | [谨慎合取和折扣](conflict.md) · [内部冲突权重](decomposition.md#internal) |
| 可转移信念模型与决策 | [BetP 和最坏损失](decisions.md) · [主观逻辑的基率](deep.md#opinion) |
| 可能性、模糊集与连续证据 | [随机模糊集的隶属度](possibility.md#random-fuzzy) · [实轴上的区间密度](continuous.md) |
| 证据推理与置信规则库（BRB） | [从输入到后件合成](reasoning.md#brb) · [扩展置信规则库](reasoning.md#extended) |
| 置信规则库学习 | [从样本拟合后件](reasoning.md#training) · [分布与混合输出](reasoning.md#distribution-training) · [分层规则的传递](reasoning.md#hierarchical) · [在线增添规则](reasoning.md#online) |
| 层次假设、证据网络与动态模型 | [树上合并](hierarchy.md) · [变量消元与 Markov 预测](networks.md) |
| 数值计算与近似推理 | [组合矩阵](transforms.md#smets-table) · [条件重要性抽样](sampling.md) |
| 频谱分析 | [Walsh–Hadamard 符号表](spectral.md) · [傅里叶采样与反演](spectral.md#fourier) |
| 信息度量与熵 | [Shannon 熵、非特异性与 Deng 熵](information.md) · [温度变换和信息量方差](information.md#temperature) |
| 证据分类、神经网络与聚类 | [选邻与原型](learning.md#knn) · [复合簇与离群点](learning.md) |
| 证据深度学习 | [Dirichlet 分类与证据回归](deep.md) · [多视图融合](deep.md#view-conflict) |
| 随机排列集 | [邻接矩阵与排序决策](ranking.md) · [去掉次序后的熵](information.md#forget-order) |
| 随机图集与证据模式推理 | [图交与未观测的边](graphset.md#partial-graphs) · [三值特征与评分图](patterns.md) |

## 按顺序自学

| 单元 | 要回答的问题 | 对应实现 |
| --- | --- | --- |
| [1　从多值映射到上下概率](bounds.md) | 一个观测为什么可以支持整个集合？ | `bel`、`pl` |
| [2　质量、公共函数与反演](transforms.md) | 能从一张上下界表还原原始质量吗？ | `q`、`belief_transform` |
| [3　得知一个事件以后](conditioning.md) | 先筛掉不可能的世界，还是逐个更新概率？ | `conditioning`、`refinement` |
| [4　两条消息如何合并](combination.md) | 乘积、交集和归一化各引入哪个假设？ | `conjunctive_rule`、`ds_rule` |
| [5　冲突、可靠性与重复来源](conflict.md) | 两份相同的意见也能产生冲突吗？ | `conflict_mass`、`cautious_rule` |
| [6　从信念到行动](decisions.md) | 保留空集质量以后，如何决定是否带伞？ | `pignistic_probability_transformation`、`decide` |
| [7　可能性、似然与计数](possibility.md) | 相同的单点支持能对应几份证据？ | `inverse_pignistic`、`generalized_bayes`、`from_histogram` |
| [8　多属性评价与置信规则库（BRB）](reasoning.md) | 权重和可靠性相同的数字代表什么？ | `shafer_discounting`、`rule_activation`、`brb_inference` |
| [9　多变量传播与状态预测](networks.md) | 从降雨推到路面，什么时候消去天气？ | `infer_marginal`、`markov_predict` |
| [10　近邻、原型与聚类](learning.md) | 样本落在两个簇中间，怎样表达犹豫？ | `prototype_masses`、`evidential_cmeans` |
| [11　证据深度学习](deep.md) | 同样的分类概率，模型还能输出多少信息？ | `dirichlet`、`fuse_views`、`regression_prediction` |
| [12　不确定性与信息量](information.md) | 焦元的数量、大小和内部结构各贡献多少？ | `nonspecificity`、`deng_entropy`、`rps_entropy` |
| [13　从集合到排列与图集](graphset.md) | 去掉一个中间节点会产生一条新边吗？ | `rps_left_rule`、`Graph.intersection`、`graph_rule` |
| [14　规范分解、内部冲突与证据撤回](decomposition.md) | 两个简单支持合并后，能找回原来的因子吗？ | `canonical_weights`、`from_canonical_weights` |
| [15　从样本推断参数](inference.md) | 两台机器的似然已知，为何还能构造三份不同的质量表？ | `generalized_bayes`、`ds_rule` |
| [16　提示模型、认知逻辑与审计](hints.md) | 知道包裹在北区，能否说知道它在哪个站？ | `Evidence`、`bel`、`pl` |
| [17　层次假设与稀疏合并](hierarchy.md) | 跨区的报告会让哪项树上运算失效？ | `conjunctive_rule`、`q` |
| [18　近似计算与高冲突抽样](sampling.md) | 抽到一百次冲突，能断言两份报告完全矛盾吗？ | `monte_carlo_conjunctive`、`monte_carlo_bayes` |
| [19　连续证据与区间交叠](continuous.md) | 随机区间恰好等于一个点和覆盖这个点，概率差多少？ | `IntervalEvidence` |
| [20　质量向量的两种频谱](spectral.md) | 负谱值从哪里来，哪些频点足以还原质量？ | `walsh_hadamard_transform`、`fourier_transform` |
| [21　排列编码与排序决策](ranking.md) | 成员相同、次序相反的两份排名怎样合并？ | `encode_adjacency`、`wang_orthogonal_rule` |
| [22　图特征与模式推理](patterns.md) | 两张结构相同的图能表达不同判断吗？ | `ternary_mass`、`pattern_fusion`、`eprm` |
| [综合实验　一次被转发的预报](lab.md) | 能否从决策结果追溯到最初的来源？ | 对照稀疏、向量与图三种表示 |

学习每个单元时，先根据题设手算一个中间量，再运行代码核对。做变式题时只改变一个条件，指出它影响了公式中的哪一项。例如，在第 4 单元中去掉两份报告唯一的共同候选，观察归一化分母如何变化。

每页末尾的[参考文献](#references)列出原文，点击题名即可查阅。更多配套资料见[学会公开课、论文集与软件](papers.md#resources)。读到课程还没讲过的研究方向，可以从[一篇论文和一个算例](papers.md#extend)开始扩展教程。想把方法加入 DSTZ，可按[论文复现流程](../paper.md)提交。已有代码的数值对照见[算法验证与复现](../../development/validation.md)。

## 相关资源 {#resources}

[BFTA 2025 公开课](https://www.bfasociety.org/BFTA2025/index.html#programme)的第 1 讲介绍信念函数，第 2、3 讲讨论冲突与组合。读到第 12 单元时，可以跟着[信息论讲义和 Python 算例](information.md#resources)复算熵与 KL 散度。

## 参考文献（References） {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
