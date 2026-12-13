# 从其他证据库迁移

先对齐辨识框架、空集含义和归一化方式，再比较两份输出。若一个库给的是向量，还要确认它用什么顺序排列原子。

## 选择对应功能

| 项目与核查版本 | 在 DSTZ 中可以完成 | 迁移时仍需单独处理 |
| --- | --- | --- |
| [reineking/pyds 0.7，提交 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel、Pl、Q 及反演，合取、析取、谨慎合取，条件化，规范分解，广义贝叶斯及直接抽样，独立和按次数抽样，条件重要性抽样，BetP 及逆 BetP，IDM 计数估计，[精确 Markov 预测](network.md) | 随机转移回调、基于置信区间的直方图估计、可容概率分布采样 |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | 稀疏质量、位掩码向量、查询、合取、Dempster、Yager、冲突、折扣、条件化、BetP、归一化 Pl、非特异性和 Deng 熵 | 对象方法和剪枝阈值。外部 JSON 需转换为 [DSTZ 格式](serialization.md) |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | 质量与 Bel、Pl、Q、子集和、合取权重互转，PCR6、算术平均、折扣及六种决策准则 | 析取分解权重 `v`、完整的组合编号映射、随机质量生成。Florea 权重选择见下表 |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | 二元积框架空延拓与边缘化，细化、粗化、公共函数与 Möbius 反演，[多变量局部消元](network.md) | 关系表和列名需转成变量名元组与集合焦元。当前按首次出现次序消元 |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) 和 [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | 给定初始中心的[全幂集 ECM](learning.md)，输出每个样本的簇子集质量与目标值 | RECM、约束聚类、KEVCLUS、BPEC、聚类评价与模型预测等功能需按各版本分别对照 |

## 把位掩码质量转成焦元

在 `["雨", "晴"]` 上，位掩码 1 表示雨，2 表示晴，3 表示两者组成的全集。未出现的下标填零。换一套原子顺序会改变每个下标的含义。

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## 相同名称的不同约定

| 情况 | 如何对齐 |
| --- | --- |
| 合取 | `conjunctive_rule` 保留冲突。`ds_rule` 对非空项按实际总和归一化，对应 `pyds.combine_conjunctive` 的默认行为。完全冲突时 `ds_rule` 抛出 `ValueError` |
| 冲突 | `conflict_mass` 返回闭世界两源的空集质量 K。`pyds.conflict` 返回冲突权重 `−ln(1−K)`，完全冲突为正无穷 |
| 折扣 | `shafer_discounting(ev, 0.8)` 保留 80% 的支持，对应 `pybelief` 的 `discount(0.2)` |
| 公共函数 | 稀疏查询 `q(∅)` 排除空集质量。快速超集和包含空集，第零项为总质量。做规范分解时使用后者 |
| 融合规则 | `florea_rule` 采用对称权重，完全冲突时取析取。`ibelief` 规则 7 使用对数权重 |
| 决策 | BetP 默认拒绝空焦元。`normalize_conflict=True` 先移除冲突。`decide` 保留所有并列结果，`bel_reject` 可返回空集合表示拒绝 |
| 信息量 | `pybelief.specificity()` 对应 `nonspecificity`。信息量以 bit 为单位，EDL 损失使用自然对数 |

各版本的数值对照、已知差异与论文出处见[算法验证与复现](../development/validation.md)。
