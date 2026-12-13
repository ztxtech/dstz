# 算法、文献与功能对照

判断两个包能否互换，先固定辨识框架、空集约定、输入的归一化方式和决策规则。即使函数名相同，输出也可能不同。下面按计算任务对照，并标明验证范围。

## 从现有项目迁移

| 项目与核查版本 | 在 DSTZ 中可以完成 | 仍需单独处理 |
| --- | --- | --- |
| [reineking/pyds 0.7，提交 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel、Pl、Q 及反演，合取、析取、谨慎合取，条件化，规范分解，广义贝叶斯，独立和按次数抽样，条件重要性抽样，BetP 及逆 BetP，IDM 计数估计 | `markov` 转移模型、基于置信区间的直方图估计、直接采样广义贝叶斯、可容概率分布采样 |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | 稀疏质量、位掩码向量、查询、合取、Dempster、Yager、冲突、折扣、条件化、BetP、归一化 Pl、非特异性和 Deng 熵 | `MassFunction` 的对象方法、剪枝阈值及 JSON 字段约定 |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | 质量与 Bel、Pl、Q、子集和、合取权重互转，PCR6、算术平均、折扣及六种决策准则 | 析取分解权重 `v`、完整的组合编号映射、随机质量生成。Florea 权重选择见下文 |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | `extmin` 和 `elim` 对应的二元积框架空延拓与边缘化，细化、粗化、公共函数与 Möbius 反演 | 多变量证据网络的局部消元 `peeling`、关系表与张量列名编码、对数域网络推理 |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) 和 [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | 给定初始中心的全幂集 ECM，输出每个样本的簇子集质量与目标值，可解码为 `Evidence` | RECM、约束聚类、KEVCLUS、BPEC、聚类评价与模型预测等功能需按各版本分别对照 |

对照库只用于研究和测试。`pyds` 使用 BSD 三条款，`pybelief` 和所列 Python `evclust` 使用 MIT，所列 R `ibelief`、`dst` 使用 GPL 2 或更高版本，R `evclust` 使用 GPL 3。DSTZ 独立实现公式，安装基础包不会引入这些库。请根据上游各版本的许可证使用其代码和数据。

### 可以复查的数值比较

- `tests/test_reference.py` 用随机种子 `240213058` 生成 64 对三原子闭世界质量。与 `pybelief` 逐子集对照 Bel、Pl、Q 和五种运算，另比对两种概率变换、开放世界 BetP、冲突质量及两种信息量。
- 同一文件以种子 `20080508` 生成 32 对简单支持函数，和 `pyds` 比较合取、归一化合取、析取、规范权重和谨慎合取，并比较广义贝叶斯、逆 BetP 和 IDM。两组对照的绝对误差限均为 `1e-12`。广义权重大于 1、极小全集质量和完全冲突在本包单独测试。
- 其他包的对照依据是文档、导出清单及相关源码。`ibelief` 核查 `DST.R`、`ConflictPCR6.R`、`decisionDST.R` 和 `LCPrinciple.R`，`dst` 核查 `extmin.R` 和 `elim.R`，R `evclust` 核查 `ecm.R`。尚未逐项运行 R 包和 Python `evclust`。

### 同名参数和数学约定

| 情况 | 本包的口径 |
| --- | --- |
| 合取与归一化 | `conjunctive_rule` 保留冲突。`ds_rule` 对非空项按实际总和归一化，对应 `pyds.combine_conjunctive` 的默认行为。完全冲突时 `ds_rule` 报错 |
| 冲突 | `conflict_mass` 返回闭世界两源的空集质量 K。`pyds.conflict` 返回冲突权重 `−ln(1−K)`，完全冲突为正无穷 |
| 折扣 | `shafer_discounting(ev, 0.8)` 保留 80% 的支持，对应 `pybelief` 的 `discount(0.2)` |
| 公共函数 | 稀疏查询 `q(∅)` 排除空集质量。快速超集和包含空集，故第零项为总质量。不要用前者替代后者做规范分解 |
| 决策 | BetP 默认拒绝空焦元。`normalize_conflict=True` 先移除冲突。`decide` 保留所有并列结果，`bel_reject` 可返回空集合表示拒绝 |
| 信息量 | `pybelief.specificity()` 对应 `nonspecificity`。信息量以 bit 为单位，EDL 损失使用自然对数 |

## 从原有模块到新的计算路径

原有 `Element`、`Evidence`、信任函数、集合合取与析取、DS、折扣、BetP、排列左交、Wang 正交和、矩阵组合与逆组合、Deng 熵及高阶矩仍可从原模块导入。新增算法沿用同一套对象。

| 层次 | 入口 | 验证方法 |
| --- | --- | --- |
| 事件与焦元 | `Element` 包装集合、元组或 [Graph](../api/element/graph.md)。`Evidence` 用浮点数记录质量 | 无边图退化到顶点集合，链交与保序交分别验证 |
| 证据运算 | [combine_focals](../api/evpiece/dual.md) 累加质量乘积。单独选择焦元运算和冲突处理 | 两源手算、交换性适用范围、全冲突、重复来源、非单位权重 |
| 数值表示 | [快速变换](../api/math/matrix/transforms.md) 接受末轴 `2**n` 的批次，原矩阵接口仍可传入显式矩阵 | 对照稀疏查询和显式矩阵，验证往返、梯度、不可逆输入 |
| 后端 | [use_backend](../api/math/backend.md) 管理当前上下文，唯一的数值库适配模块是 `dstz.math.backend` | `tests/test_backend.py` 检查数值、嵌套恢复和依赖边界。稀疏对象使用 Python 浮点数，转换回对象时结束求导 |
| 学习与展示 | [EDL](../api/edl.md)、[原型证据层](../api/enn.md)、[ECM](../api/clustering.md)、[绘图](../api/visualization.md) | 解析特例、梯度与实际训练、聚类中心更新、图中刻度和标记 |

## 按问题读原文

### 冲突、相关来源与分解

- [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) 讨论多值映射诱导的上下概率。Shafer 的 *A Mathematical Theory of Evidence*（1976）第 6 章可结合[框架变换](../api/evpiece/frame.md)阅读。
- [Yager 1987](https://doi.org/10.1016/0020-0255(87)90007-7) 将冲突转给全集。[Dubois 与 Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) 将局部冲突转给对应并集。[PCR5](https://arxiv.org/abs/cs/0408064) 与 [PCR6](https://arxiv.org/abs/0806.1797) 将冲突按比例还给有关焦元。PCR6 直接枚举各来源的焦元组合，逐对折叠一般会改变结果。
- [Florea 对称权重](https://arxiv.org/abs/0806.1640) 的式 (15)–(16) 在完全冲突时取析取。`ibelief` 的规则 7 使用另一组对数权重。`mean_rule` 直接平均质量。[Jousselme 距离](https://doi.org/10.1016/S1566-2535(01)00026-4) 以集合交并比衡量焦元的相似程度。见[融合和度量](../api/evpiece/fusion.md)。
- [Denœux 2008](https://doi.org/10.1016/j.artint.2007.05.008) 讨论来源重叠时的组合。[规范分解](../api/evpiece/decomposition.md) 在对数公共函数上做 Möbius 反演，要求全集有正质量。谨慎合取逐项取权重的最小值。另见 [Kennes 与 Smets 的快速变换](https://arxiv.org/abs/1304.1122)。
- Smets（1993）的 *Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem* 与 Walley（1996）的 *Inferences from Multinomial Data: Learning About a Bag of Marbles* 对应[从似然或计数生成证据](../api/evpiece/sampling.md)。Dubois、Prade 与 Smets（2008）的 *A definition of subjective possibility* 对应[逆 BetP](../api/evpiece/decision.md)。

### 排列、图和信息量

- [Wang、Li 与 Deng 2024](https://doi.org/10.1016/j.fss.2024.109034) 的正交和在出现多个候选次序时平分质量。左右交则分别保留一侧的顺序。
- [Zhan、Li 与 Deng，随机图集，第 4 节](https://arxiv.org/abs/2402.13058v2) 允许按任务定义图运算。本包选用无自环的简单有向图，默认保留共同顶点和共同边。文中式 (21)–(22) 与算法 1 的分母记号和非空质量总和为 1 的要求有歧义。这里按非空质量之和归一化，单位输入下等于 `1−K`。自定义图运算的交换性、结合性由调用方确认。
- [Shannon 熵](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)、[加权 Hartley 非特异性](https://doi.org/10.1016/0165-0114(87)90088-1)、[Deng 熵](https://doi.org/10.1016/j.chaos.2016.07.014) 和 [RPS 熵](https://arxiv.org/abs/2203.11941) 分别统计不同类型的不确定性。见[信息量与矩](../api/math/stat/moment.md)和[最大熵分布](../api/math/stat/distribution.md)。

### 证据学习

| 方法 | 论文及实现依据 | 本包的取舍 |
| --- | --- | --- |
| 分类 EDL | [Sensoy 等 2018](https://arxiv.org/abs/1806.01768v3) 式 (1)–(5)，[作者示例](https://github.com/muratsensoy/muratsensoy.github.io/blob/master/uncertainty.ipynb) | 均匀基率，三种风险任选一种，调用方传 KL 权重。作者示例的 `mse_loss` 按训练步退火 |
| 回归 EDL | [Amini 等 2020](https://arxiv.org/abs/1910.02600) 式 (5)、(7)–(10)，[作者损失函数](https://github.com/aamini/evidential-deep-learning/blob/d1d8e395fb083308d14fa92c5ce766e97b2a066a/evidential_deep_learning/losses/continuous.py) | 单目标正态逆伽马，返回逐样本损失和两项方差。预测密度不能唯一确定方差分解 |
| 原型证据网络 | [Denœux 2000](https://doi.org/10.1109/3468.833094)，[Tong 等第 II-B 节](https://arxiv.org/abs/2103.13549)，[作者代码](https://github.com/tongzheng1992/E-CNN-classifier) `libs` 树 `fe324eb3a873` | 直接接收约束后的参数，每个原型产生一条质量分配，全集交全集只计一次。与稀疏 DS 逐项对照 |
| 多视图 TMC | [Han 等 2021](https://arxiv.org/abs/2102.02051)，[作者模型](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/model.py) | 逐类递推替代两两冲突矩阵，保留各视图及融合损失。[六视图训练示例](learning.md)使用同一份数据划分 |
| 证据聚类 | [Masson 与 Denœux 2008](https://doi.org/10.1016/j.patcog.2007.08.014)，R `evclust` 2.0.3 `R/ecm.R` | 由调用方选初始中心，零距离平分，奇异系统用伪逆取最小位移，以最大坐标变化判断收敛 |

## 下一步的验收标准

1. **库间互操作。** 补足序列化和更多估计方法。用相同框架往返验证零质量原子、空集和复合焦元，再扩大跨库随机对照范围。
2. **大框架和网络推理。** 将局部消元与小规模全联合枚举逐项比较，记录峰值内存、耗时和误差。对图路径先定义重边、权重与冲突语义。
3. **学习与评估。** 扩展到复合焦元输出、关系型证据聚类和更多数据集。在一致划分与计算预算下比较概率校准、拒识表现及预测区间覆盖率，分别报告 CPU 和加速器结果。
