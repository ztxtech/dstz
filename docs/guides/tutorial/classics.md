# 经典选集逐章导读

2008 年 Springer 出版的 *Classic Works of the Dempster-Shafer Theory of Belief Functions* 收录一篇导论和 29 篇选文。出版社书目把编者列为 Roland R. Yager 和 Liping Liu，第 1、11、24 章的作者栏则采用 Ronald R. Yager。查个人论文时可以使用章节中的署名。[出版社目录](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [导论署名](https://doi.org/10.1007/978-3-540-44792-4_1)

初读可按第 3、5、14、25、28、29 章的顺序学习。以[气象站的记录](bounds.md)为例，每读一章，记录该章处理的对象、引入的假设和计算的结果。例如，记录中有 40% 无法区分雨和晴。研究表示时，需要说明这部分质量属于哪个集合。研究决策时，才需要说明如何用它计算行动的期望损失。最后阅读第 1 章，梳理这些问题的历史联系。

下表按选集章号和书内页码排列。链接指向各章，中文短题提示阅读角度。查找原刊和后续研究可以看[专题书目](papers.md)。练习中的例子由本教程另行设计。研究信念函数分解时，可先用第 15 章的[内部冲突练习](decomposition.md#internal)区分冲突质量和冲突权重，再回到[规范分解](decomposition.md)检查归一化前后的因子。

## 概率、随机集与信念函数

| 章与页码 | 作者与短题 | 读的时候问什么 | 对照练习 |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu、Yager　导论 | 编者为什么把统计推断、人工智能和决策放进同一部书？ | [两份相同的点概率](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster　从样本谈后验推理 | 样本提供了哪些约束，哪些选择还留给推断者？ | [由观测反推参数](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster　多值映射 | 原概率空间中哪两个事件分别诱导下界和上界？ | [三类记录](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster　贝叶斯推断的推广 | 当所有质量都落在单点时，为什么能恢复可加概率？ | [先验与两次观测](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen　随机集 | 随机的是集合还是集合内的某个点？ | [相容概率](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer　Bernoulli 与 Lambert | 早期的支持度问题为何会触及可加性？ | [知道析取与分别知道](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer　概率分配 | 事件上的支持如何追溯到它的证据？ | [质量与信任度](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett　计算方法 | 证据具有什么结构时，可以少枚举一些集合？ | [祖先链上的累加](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer　构造概率 | 对同一条信息，构造不同概率模型各需要什么判断？ | [相同似然下的三种构造](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer　参数模型 | 已知观测模型，怎样把对参数的支持表示出来？ | [机器的参数模型](inference.md) |

**小组讨论。** 将带有仪器编号的观测记录汇总成质量表。分别从原始记录和质量表计算 Bel 和 Pl，核对两组结果。若两份观测来自同一台仪器，汇总后还能从哪些字段识别它们的来源？说明融合前需要保留哪些信息。

## 计算、冲突与知识表示

| 章与页码 | 作者与短题 | 读的时候问什么 | 对照练习 |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager　熵与特异性 | 支持集中在一个大集合时，哪种不确定性还存在？ | [两种熵排序](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon、Shortliffe　层次假设空间 | 如果只承认树上的节点，交集还会落在树上吗？ | [交集封闭的假设树](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer、Tversky　判断的语言与设计 | 换一种方式向专家提问，能获得相同粒度的回答吗？ | [只能填一个站点的问卷](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois、Prade　集合视角 | 哪些集合关系让单点轮廓足以描述联合事件？ | [三个相同的轮廓](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang　证据权重与内部冲突 | 一份支持函数内部的冲突和两个来源之间的分歧怎样区分？ | [从两个简单支持算内部冲突权重](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance、Garvey、Strat　推理系统 | 把来源、假设和关系分开记录后，哪些错误更容易定位？ | [追溯签收单](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini　认知逻辑 | “知道甲或乙”与“知道甲，或者知道乙”有什么区别？ | [知识算子的作用范围](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer、Logan　层次证据的合并 | 树形约束如何减少要保留的中间结果？ | [树上的精确合取与跨区反例](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf、Jaffray　Möbius 反演 | 单调的下界表在什么条件下能反演成非负质量？ | [负质量反例](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy、Shafer　传播公理 | 哪些代数条件让先做局部消元与最后投影等价？ | [三变量推断](networks.md) |

**小组讨论。** 把第 12、18 章的“假设有层次”与第 20 章的“局部因子共享变量”各画成一个小例子。再比较[随机图集](graphset.md)。图的节点分别代表假设、变量，还是被观察的实体？

## 扩展、决策与数据学习

| 章与页码 | 作者与短题 | 读的时候问什么 | 对照练习 |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen　模糊焦元 | “温度偏高”的隶属度与观测来源的质量各在描述什么？ | [模糊与随机](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray　贝叶斯更新 | 逐个更新相容概率会得到什么范围？ | [筛选已送达样本](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava、Shafer　审计风险 | 两份报告若共享一条上游记录，应该在哪里标记？ | [两张凭证的风险计算](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager　不确定条件下的决策 | 决策者对最坏情形的态度会怎样改变选择？ | [带伞成本](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets　析取与广义贝叶斯 | 给定各假设下的观测概率，空集项来自哪一种事件？ | [析取与合取](combination.md#_1) · [入选与落选](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas、Monney　提示模型 | 一个带概率的假设世界怎样限制可能答案？ | [设备状态与相容答案](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova　多个网络分类器 | 哪一步把网络输出解释成可组合的证据？ | [字符识别器组合与现代多视图对读](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets、Kennes　可转移信念模型 | 在哪一层保留空集，在哪一层开始对行动计价？ | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux　近邻分类 | 邻居与待分类样本的距离改变哪一部分质量？ | [按查询点选邻居](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster　逻辑主义统计推断 | 回到第 2 章，样本、未知量和逻辑约束分别扮演什么角色？ | [样本、辅助随机数与逻辑约束](inference.md) |

**跨年代对读。** 读完第 27、29 章，比较[原型网络](learning.md)与[Dirichlet 分类](deep.md)的训练信号、输出形状、质量分配对象和合并假设。若要比较分类性能，使用相同的数据划分、类别定义和评价指标。保留各方法原有的输出表示，并说明如何从中得到类别预测。

## 相关资源 {#resources}

[学会公开课](papers.md#resources)给出了各讲的主题和配套练习。读到第 20 章的传播公理时，可以先用第 4 讲的图模型画出三变量链，再回到书里找出消元依赖的条件。

## 参考文献（References） {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[专题书目](papers.md) · [研究脉络](traditions.md) · [学习路线](index.md)
