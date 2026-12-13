# 算法验证与复现

先读[迁移对照](../guides/coverage.md)确定版本和数学约定，再用[开发环境](index.md)中的命令运行测试。比较稀疏分布时要逐个对齐焦元。比较向量时还要固定框架中原子的顺序。

对照库只用于研究和测试。`pyds` 使用 BSD 三条款，`pybelief` 和所列 Python `evclust` 使用 MIT，所列 R `ibelief`、`dst` 使用 GPL 2 或更高版本，R `evclust` 使用 GPL 3。DSTZ 独立实现公式，安装基础包不会引入这些库。请根据上游各版本的许可证使用其代码和数据。

## 可以复查的数值比较

- `tests/test_reference.py` 用随机种子 `240213058` 生成 64 对三原子闭世界质量。与 `pybelief` 逐子集对照 Bel、Pl、Q 和五种运算，另比对两种概率变换、开放世界 BetP、冲突质量及两种信息量。
- 同一文件以种子 `20080508` 生成 32 对简单支持函数，和 `pyds` 比较合取、归一化合取、析取、规范权重和谨慎合取，并比较广义贝叶斯、逆 BetP 和 IDM。两组对照的绝对误差限均为 `1e-12`。广义权重大于 1、极小全集质量和完全冲突在本包单独测试。
- `tests/test_markov.py` 用手算、`pyds` 显式析取和单点预测核对复合状态。Python 3.9 起，`pyds` 0.7 的 `markov` 对复合状态使用 `|=` 时会继承字典原地合并。先验 `{a,b}` 质量为 1，确定转移 `a → x` 和 `b → y` 时，上游直接调用得到两个质量各为 1 的单点。DSTZ 按析取语义得到 `{x,y}` 质量为 1。
- `tests/test_sampling.py` 将广义贝叶斯抽样频率与精确分布对照。对似然 `1e-300` 和 `3e-300`，直接计算 `1 − 空集质量` 会丢失精度。实现从后往前递推剩余假设至少有一项入选的概率，首次命中前按这个条件抽样。
- `tests/test_network.py` 将局部消元与二值变量的全联合枚举逐项比较，另测独立分量的冲突。两条非空路径质量分别为 `1e-400` 和 `2e-400` 时，默认模式仍能恢复比例 1 比 2。消元参考 Almond（1989）*Fusion and Propagation of Graphical Belief Models* 第 52–53 页及 R `dst` 的 `peeling.R`，变量次序和[关系表示](architecture.md)由 DSTZ 定义。
- 其他包的对照依据是文档、导出清单及相关源码。`ibelief` 核查 `DST.R`、`ConflictPCR6.R`、`decisionDST.R` 和 `LCPrinciple.R`，`dst` 还核查 `extmin.R` 和 `elim.R`，R `evclust` 核查 `ecm.R`。尚未逐项运行 R 包和 Python `evclust`。

## 按问题读原文

### 冲突、相关来源与分解

- [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) 讨论多值映射诱导的上下概率。Shafer 的 *A Mathematical Theory of Evidence*（1976）第 6 章可结合[框架变换](../api/evpiece/frame.md)阅读。
- [Yager 1987](https://doi.org/10.1016/0020-0255(87)90007-7) 将冲突转给全集。[Dubois 与 Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) 将局部冲突转给对应并集。[PCR5](https://arxiv.org/abs/cs/0408064) 与 [PCR6](https://arxiv.org/abs/0806.1797) 将冲突按比例还给有关焦元。PCR6 直接枚举各来源的焦元组合，逐对折叠一般会改变结果。
- [Florea 对称权重](https://arxiv.org/abs/0806.1640) 的式 (15)–(16) 在完全冲突时取析取。`ibelief` 的规则 7 使用另一组对数权重。`mean_rule` 直接平均质量。[Jousselme 距离](https://doi.org/10.1016/S1566-2535(01)00026-4) 以集合交并比衡量焦元的相似程度。见[融合和度量](../api/evpiece/fusion.md)。
- [Denœux 2008](https://doi.org/10.1016/j.artint.2007.05.008) 讨论来源重叠时的组合。[规范分解](../api/evpiece/decomposition.md) 在对数公共函数上做 Möbius 反演，要求全集有正质量。谨慎合取逐项取权重的最小值。另见 [Kennes 与 Smets 的快速变换](https://arxiv.org/abs/1304.1122)。
- Smets（1993）的 *Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem* 与 Walley（1996）的 *Inferences from Multinomial Data: Learning About a Bag of Marbles* 对应[从似然或计数生成证据](../api/evpiece/sampling.md)。Dubois、Prade 与 Smets（2008）的 *A definition of subjective possibility* 对应[逆 BetP](../api/evpiece/decision.md)。

### 排列、图和信息量

- [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) 提出随机排列集。左右交分别保留一侧的顺序。[Wang、Li 与 Deng 2024](https://doi.org/10.1016/j.fss.2024.109034) 的新正交和在出现多个候选次序时平分质量。
- [Zhan、Li 与 Deng，随机图集预印本 v2](https://arxiv.org/abs/2402.13058v2) 第 4.2、4.3 节讨论图集和图运算。本包选用无自环的简单有向图，默认保留共同顶点和共同边。第 3.5 节式 (21)–(22) 与算法 1 的分母记号和非空质量总和为 1 的要求有歧义。这里按非空质量之和归一化，单位输入下等于 `1−K`。自定义图运算的交换性、结合性由调用方确认。可在[图集实验](../guides/tutorial/graphset.md)复算孤立点和空图的质量。
- [Shannon 熵](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)、[加权 Hartley 非特异性](https://doi.org/10.1016/0165-0114(87)90088-1)、[Deng 熵](https://doi.org/10.1016/j.chaos.2016.07.014) 和 [RPS 熵](https://arxiv.org/abs/2203.11941) 分别统计不同类型的不确定性。见[信息量与矩](../api/math/stat/moment.md)和[最大熵分布](../api/math/stat/distribution.md)。

### 证据学习

| 方法 | 论文及实现依据 | 本包的取舍 |
| --- | --- | --- |
| 分类 EDL | [Sensoy 等 2018](https://arxiv.org/abs/1806.01768v3) 式 (1)–(5)，[作者示例](https://github.com/muratsensoy/muratsensoy.github.io/blob/master/uncertainty.ipynb) | 均匀基率，三种风险任选一种，调用方传 KL 权重。作者示例的 `mse_loss` 按训练步退火 |
| 回归 EDL | [Amini 等 2020](https://arxiv.org/abs/1910.02600) 式 (5)、(7)–(10)，[作者损失函数](https://github.com/aamini/evidential-deep-learning/blob/d1d8e395fb083308d14fa92c5ce766e97b2a066a/evidential_deep_learning/losses/continuous.py) | 单目标正态逆伽马，返回逐样本损失和两项方差。预测密度不能唯一确定方差分解 |
| 原型证据网络 | [Denœux 2000](https://doi.org/10.1109/3468.833094)，[Tong 等第 II-B 节](https://arxiv.org/abs/2103.13549)，[作者代码](https://github.com/tongzheng1992/E-CNN-classifier) `libs` 树 `fe324eb3a873` | 直接接收约束后的参数，每个原型产生一条质量分配，全集交全集只计一次。与稀疏 DS 逐项对照 |
| 多视图 TMC | [Han 等 2021](https://arxiv.org/abs/2102.02051)，[作者模型](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/model.py) | 逐类递推替代两两冲突矩阵，保留各视图及融合损失。[六视图训练示例](../guides/learning.md)使用同一份数据划分 |
| 证据聚类 | [Masson 与 Denœux 2008](https://doi.org/10.1016/j.patcog.2007.08.014)，R `evclust` 2.0.3 `R/ecm.R` | 由调用方选初始中心，零距离平分，奇异系统用伪逆取最小位移，以最大坐标变化判断收敛 |

## 六视图手写数字实验

按[训练教程](../guides/learning.md)下载数据并运行 `example.multiview`。脚本以 SHA-256 校验原文件。六组特征的维数依次是 240、76、216、47、64、6。沿用 1,600 个训练样本和 400 个测试样本，每类在测试集占 40 个。作者的 `data.py` 分别缩放两份数据，本例只用训练集的最小值和极差变换两份数据。

| 配置 | 单次 CPU 运行结果 |
| --- | --- |
| Python 3.12.13、PyTorch 2.15.0、双精度、随机种子 42 | 390 / 400 正确，准确率 97.5% |
| Adam，学习率 0.01，批次 128，20 轮 | 平均全集质量 0.2341，多类 Brier 分数 0.1338 |

Brier 分数先按类别求预测概率与独热标签的平方误差之和，再对样本取平均。单个种子用于核对训练流程。比较模型优劣还需要一致的预处理、多次独立训练、对照组和校准评估。

## 后续验证

1. **库间互操作。** 对照外部 JSON 字段和更多计数估计方法，用相同框架验证零质量原子、空集和复合焦元。
2. **大框架和网络推理。** 比较不同消元顺序的峰值内存、耗时和误差。对图路径先定义重边、权重与冲突语义。
3. **学习与评估。** 扩展到复合焦元输出、关系型证据聚类和更多数据集。在一致划分与计算预算下比较概率校准、拒识表现及预测区间覆盖率，分别报告 CPU 和加速器结果。
