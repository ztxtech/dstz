# 按问题选论文

先选一个研究问题，再对照两篇文献的输入、假设和输出。第二列列出精读时需要回答的问题，第三列提供相应练习或原文入口。书名和论文题名用短题表示，完整题名和出版信息见页末[参考文献](#references)。选集的章号与页码可查[逐章导读](classics.md)。想找配套讲义、会议论文集或其他实现，可跳到[课程与软件](#resources)。

## 第一站　下概率与统计推断

| 文献 | 精读问题 | 动手对照 |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | 多值映射的内、外两个逆像怎样给出概率界？ | [用四条记录构造质量](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | 统计推断的样本信息中，哪些部分可以联合起来？ | [对比两种条件化](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | 简单支持、权重、正交和与框架细化之间有什么依赖关系？ | [合取](combination.md)与[规范分解](decomposition.md) |
| [Fagin 与 Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | 对相容概率逐个更新，为何保留了更宽的范围？ | [算出 0.4 与 0.7](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | 样本量和先验强度各怎样影响预测区间？ | [给零计数的候选留位置](possibility.md) |
| [Martin 与 Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | 预测随机集的有效性怎样约束错误断言的支持？ | [从单点 Pl 推导 90% 覆盖率](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | 怎样把推断的可靠性要求带到行动评价中？ | 先算[带伞的最坏期望损失](decisions.md)，再查原文中 Choquet 积分相对哪个基准评价行动 |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | 一个信念函数在信念空间中的位置，和它在概率空间中容许的分布集合有什么区别？ | [列出可信集的四个顶点](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | 端点平面里哪些区域对应包含、相交和覆盖？ | [区间积分](continuous.md) |

**例题。** 设随机区间的端点满足 $0\le l\le r\le1$，联合密度为 2。区间完全落入左半段要求 $0\le l\le r\le1/2$，积分区域是面积为 $1/8$ 的三角形，概率为 $2\times1/8=1/4$。区间覆盖中点要求 $0\le l\le1/2\le r\le1$，积分区域是面积为 $1/4$ 的矩形，概率为 $2\times1/4=1/2$。

## 第二站　信念、可能性与行动

| 文献 | 精读问题 | 动手对照 |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | 可能性分布为什么用最大值评价并集？ | [嵌套集合](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | 一项观察在各个假设下的条件支持怎样转成焦元？ | [似然的乘积构造](possibility.md) |
| [Smets 与 Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | 何时保留空集质量，何时分摊给决策原子？ | [两层判断](decisions.md) |
| [Cobb 与 Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | 归一化单点 Pl 会怎样改变相对赔率？ | [比较两种变换](decisions.md) |
| [Dubois、Prade 与 Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | 一个点概率对应多份质量时，怎样选择嵌套表示？ | [逆 BetP](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | 信念、未分配量与基率怎样共同决定概率期望？ | [改变基率](deep.md#opinion)，一般意见算子读原文 |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | 哪些准则给出唯一行动，哪些只淘汰劣势行动？ | [改变带伞成本](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | 如何在同一模型内区分随机性和概念边界？ | [先求最大值与先求平均值](possibility.md#random-fuzzy) |
| [Denœux，BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | 乘积交的高度如何改变一对焦元被采中的机会？ | [算出交的高度](possibility.md#random-fuzzy)，三种抽样方案读原文 |

## 第三站　冲突、依赖与计算

| 文献 | 精读问题 | 动手对照 |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory，重印版](https://doi.org/10.1142/9789814261302_0033) | 为什么双方极少支持的候选能得到全部条件质量？ | [万分之一的相容项](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | 冲突交给全集时，框架大小如何影响回答？ | [引入第三个候选](conflict.md) |
| [Dubois 与 Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | 如何让相容对取交，冲突对保留局部并集？ | [比较冲突去向](conflict.md) |
| [Kennes 与 Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | 沿一个二进制位累加如何避免显式变换矩阵？ | [乘法与反演](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | 为什么合取乘超集和，析取乘子集和？ | [复算作者稿表 10 中两张矩阵的第七列](transforms.md#smets-table)，再看[矩阵对角化](../matrix.md) |
| [Jousselme、Grenier 与 Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | 如何让相交的不同焦元比完全不相交的更近？ | [比较交并比与距离](conflict.md#redistribution) |
| [Smarandache 与 Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | 要把单对冲突还给双方，计算中必须保留哪些乘积？ | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin 与 Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | 多源冲突中，每个来源各占多少？ | [一次传入多源的 PCR6](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | 只看空集质量会混淆哪几种情况？ | [两份相同的报告](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | 观察到冲突后，哪些建模假设值得重新检验？ | [复查来源](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | 何种分解允许重叠信息只发挥一次作用？ | [多因子分解与谨慎合取](decomposition.md) |
| [Cheng 与 Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | 一个频点包含几个原子的相位贡献？ | [复数频点与反演](spectral.md#fourier) |
| [Cheng 与 Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | 为什么负谱值可以来自非负质量？ | [手填四行符号表](spectral.md) |
| [Landes 与 Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | 提高一项假设的支持度和缩短概率区间，何时会给出不同评价？ | [比较独立雷达与转发记录](lab.md)，两种命题的反例读原文 |
| [Pichon、Landes 与 Destercke，BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | 换成证据模型后，部分可靠的来源如何表示？哪条假设改变了结论？ | 对读上一篇，先算[可靠性折扣](conflict.md) |
| [Dezert 与 Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | 若原命题允许重叠，哪些交集仍能非空？哪些由约束排除？ | [枚举包装状态做对照](conflict.md#overlap)，超幂集的构造读原文 |
| [Shenoy 与 Shafer · Axioms for Probability and Belief-Function Propagation，选集版](https://doi.org/10.1007/978-3-540-44792-4_20) | 局部计算要满足怎样的分配性质？ | [变量消元](networks.md) |
| [Sangalli、Krak 与 de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | 用 Bel 与 Pl 传播得到的保守区间，与直接枚举网络中的相容概率相比会宽多少？ | [三变量链](networks.md)，可信网络的近似算法读原文 |

## 第四站　多属性判断与扩展表示 {#rule-papers}

| 文献 | 精读问题 | 动手对照 |
| --- | --- | --- |
| [Yang 等 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | 什么决定一条规则的激活程度，什么决定它的后件？ | [置信规则库的匹配、激活与合成](reasoning.md#brb) |
| [Yang 等 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | 如何从训练样本估计规则权重、属性权重和后件置信度？ | [从订单评分反推后件](reasoning.md#training) |
| [Zhou 等 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | 新样本到来时，应该增加一条规则还是调整旧规则？ | [重复添加一条规则的影响](reasoning.md#online) |
| [Chang 等 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | 哪些前件和规则需要保留？ | [把一个属性的权重调到零](reasoning.md#activation)，结构搜索读原文 |
| [Liu 等 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | 如何让单条规则保留输入本身的不确定性？ | [传统 BRB 和 EBRB 的前件](reasoning.md#extended) |
| [Yang 与 Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | 重要性与可靠性分别进入哪一项？ | [手算两源特例](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | 如何表达框架之外仍有可能答案？ | [同一张表的两种来历](conflict.md#open-world)，广义组合读原文 |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | 换成复数质量之后，幅值、相位和冲突如何定义？ | [比较求和与取模的次序](conflict.md#complex)，复数组合读原文 |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | 支持只分配了八成时，归一化会抹掉什么信息？ | [复算式 (17) 的积分表示](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | 哪一侧决定交集保留的顺序？ | [交换左右输入](graphset.md) |
| [Wang、Li 与 Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | 顺序冲突怎样产生多个候选结果？ | [两份反向排名](ranking.md) |
| [Cheng 等 2026 · 排列的邻接矩阵表示](https://doi.org/10.1016/j.cja.2026.104569) | 如何从重复评分得到排名，再给候选分配质量？ | [邻接编码与排名](ranking.md) |
| [Zhan、Li 与 Deng 2024 · Random Graph Set，预印本 v2](https://arxiv.org/abs/2402.13058v2) | 哪些性质属于通用模式运算，哪些取决于选择的图算子？ | [直达边与投影](graphset.md)及[未观测的边](graphset.md#partial-graphs) |

## 第五站　信息量与结构计数

| 文献 | 精读问题 | 动手对照 |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | 随机变量的取值是原子、焦元，还是内部状态？ | [比较两次抽样问题](information.md) |
| [Dubois 与 Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | 平均对数基数为什么能量化非特异性？ | [加权 Hartley 度量](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | 为什么大小为二的焦元对应三个非空内部状态？ | [求两原子的最大值](information.md) |
| [Chen 与 Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | 计入有序事件后，内部状态怎样增长？ | [排列熵](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng 与 Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | 为什么长度不同的事件在最优分布下分到不同质量？ | 对照[预印本式 (19)](https://arxiv.org/abs/2203.11941v1)和[最大熵分布](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)，试着[去掉次序](information.md#forget-order) |
| [Zhan 等 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | 改变内部事件生成规则，会改变哪一项规模？ | [推导状态数与熵上界](information.md#maximum)，信息维数读原文 |
| [Zhan、He 与 Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | 两层子集选择与三种编码状态怎样对应？ | [两张真值表](patterns.md#truth) |

## 第六站　从近邻到神经网络

| 文献 | 精读问题 | 动手对照 |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | 一个已知标签的邻居离得越远，哪部分质量会上升？ | [移动查询点](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | 原型位置、可靠度和隶属度分别控制什么？ | [原型质量层](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux 与 Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | 只有对象间距离时，如何学习集合划分？ | 读原文，对照 ECM 的输入要求 |
| [Masson 与 Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | 复合簇与离群点的代价怎样竞争？ | [中点样本](learning.md) |
| [Sensoy 等 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | 同一个预测均值能否来自不同总浓度？ | [分类损失](deep.md) |
| [Amini 等 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | 预测密度是否唯一确定两项方差？ | [固定 Student t 分布](deep.md) |
| [Tong、Xu 与 Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | 神经特征怎样交给原型层，决策层又接受什么？ | [原型输出的维度](learning.md) |
| [Han 等 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | 单类质量和全集质量的比值如何简化组合？ | [六视图训练](../learning.md)与[数据划分](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | 怎样从训练对象的成对关系学习对新对象的映射？ | 读原文，对照[聚类](learning.md) |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | 随机模糊数如何同时描述中心位置和模糊性？ | 读原文，对照[正态逆伽马模型](deep.md) |
| [Shen 等 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | 数据变多时，用作二阶不确定性的量是否按预期变化？ | [同均值、不同浓度](deep.md) |
| [Juergens 等 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | 不同二阶损失的解能否唯一确定？ | 读原文，对照[预测方差分解](deep.md) |
| [He 等 2025 · Co-Evidential Fusion with Information Volume](https://doi.org/10.1016/j.patcog.2025.111639) | 信息量怎样把多路子网络的分割证据变成可信的伪标签？ | [两个视图怎样合并](deep.md#tmc)，再读原文的信息量筛选 |
| [Zhou 等，BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | 若分类通道互斥，网络怎样输出可以重叠的焦元？ | [三分类中的复合焦元](deep.md#power-set)，Power-Set Network 训练读原文 |

## 课程、论文集与软件 {#resources}

信念函数及其应用学会（BFAS）公开了在格拉纳达举办的 BFTA 2025 学校全部 11 讲的课件。按下面的讲次在[课程表](https://www.bfasociety.org/BFTA2025/index.html#programme)里选 PDF。表里的练习使用 DSTZ，可以先做一次，再对照讲义中的定义。

| 想继续追问什么 | 对应讲次 | 带回来的练习 |
| --- | --- | --- |
| 从一条证据到多条证据 | 第 1 讲基础、第 2 讲不一致性、第 3 讲组合 | [相同报告](conflict.md)的距离为什么是零，合取冲突却是 0.5？ |
| 如何避免穷举 | 第 4 讲图模型、第 10 讲近似 | [三变量链](networks.md)中，哪一步可以精确消元？[高冲突抽样](sampling.md)为什么可能漏掉所有相容对？ |
| 上下界的统计意义 | 第 5 讲统计推断、第 6 讲不精确概率 | 用[两种条件化](conditioning.md)指出新消息如何改变样本占比 |
| 描述本身也模糊时 | 第 7 讲随机集与随机模糊集、第 9 讲广义证据理论 | [交换最大值和平均值](possibility.md#random-fuzzy)，写出丢失的联合信息 |
| 训练与选择行动 | 第 8 讲决策、第 11 讲证据机器学习 | [固定分类概率](deep.md#view-conflict)，改变融合规则和人工复核阈值 |

**追踪新论文。** 从 [BFAS 历届会议](https://www.bfasociety.org/#conferences)进入论文集。南京的 [BELIEF 2026 论文集](https://doi.org/10.1007/978-3-032-41960-6)收录 39 篇论文。上表中三篇按会议届次标注，章节于 2026 年 10 月上线，卷册版权年为 2027。与[不精确概率会议 ISIPTA 2025](https://proceedings.mlr.press/v290/)对读时，先查两边对“来源独立”和“可靠”的定义。

**把同一个数算两遍。** [学会软件目录](https://www.bfasociety.org/#software)收录了 TBM、iBelief、pyds 和 evclust 等工具。取[综合实验](lab.md)的两条原始消息，先在 DSTZ 得到空集质量 $K=0.18$，再到 [pyds 的源码](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)找 `conflict`。该函数返回冲突权重 $w=-\ln(1-K)$，这里约为 0.19845。可用 $1-\exp(-w)$ 还原空集质量。想自己做实验，可以从[学会数据集](https://www.bfasociety.org/#datasets)选择问题，或沿用[六视图实验](../learning.md)中的数据划分。

## 用一篇论文扩展教程 {#extend}

阅读新论文时，先将论文的研究问题与现有的[分支实验](index.md#branches)对照。例如，把 AB 和 BA 都写成集合，两个记录就完全相同。要研究次序怎样改变支持度，可以从这对记录开始，分别算出[成员相同和次序相容的支持度](ranking.md)。若两个支持度的差异源于次序，就应在实验中保留原始排列。

从一个能手算的输入起步。写清原文的框架、指标、公式位置、版本以及要复核的输出。用相同输入给出一个对照方法，再改一个条件让两种方法得出不同答案。例如，只有两个互斥原子时，局部并集可能恰好就是全集。加入第三个原子，才容易验证 Yager 和 Dubois–Prade 的差别。

已有实现可沿[函数用法](../functions/index.md)读到 [API 与源码](../../api/index.md)。跨库验证先查[输入与归一化差异](../coverage.md)。待实现方法可从[论文复现入口](../paper.md)给出原作和预期结果，候选补丁仍要经过[原文复核与数值验证](../../development/paper.md)。

## 参考文献（References） {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (2013). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *arXiv*, 1304.1119.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didler Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (2013). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *arXiv*, 1304.1122.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.
72. Yuanpeng He, Lijian Li, Tianxiang Zhan, Chi-Man Pun, Wenpin Jiao, Zhi Jin (2025). [Co-evidential fusion with information volume for semi-supervised medical image segmentation](https://doi.org/10.1016/j.patcog.2025.111639). *Pattern Recognition*, 166, 111639.

[学习路线](index.md) · [研究脉络](traditions.md) · [经典选集逐章导读](classics.md)
