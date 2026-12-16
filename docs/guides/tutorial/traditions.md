# 研究脉络　同一份证据有哪些读法

设有一百份分拣记录，四十份指向甲站，十份指向乙站，另外五十份只能确定包裹在甲乙之一。同一批记录可以用来研究甲站的实际收件比例、证据支持度和决策概率。

- 如果记录中的候选集都包含真值，甲实际收到的比例介于 40% 和 90% 之间。
- 现有记录给甲的直接支持是 0.4，另有 0.5 暂时保留在两个站点上。
- 如果必须给一件包裹在甲站的赌注定价，采用均分规则得到 0.65。

[![Depot A receives between 40 and 90 parcels out of 100. An equal split gives 65.](../../assets/parcels.png){ .lesson-figure }](../../assets/parcels.png)

若五十份去向未定的包裹全部送往乙站，甲站收到 40 件。若全部送往甲站，甲站收到 90 件。决策概率 $0.65=0.4+0.5/2$ 引入了均分约定。阅读下列研究时，可以据此辨认每种方法的质量来源、更新方式和最终要回答的问题。

## 从统计推断到证据支持

**Dempster 与随机集。** 1967 年的多值映射把一个概率空间和另一个问题的候选答案联系起来。对选定事件，所有候选都落在里面的概率给出下界，至少一个候选在里面的概率给出上界。Nguyen 从随机集角度讨论这种构造。Kohlas 与 Monney 的提示模型让带概率的假设通过相容关系限定答案。在分拣例子里，这几种读法都要交代五十份模糊记录是怎样形成的。[Dempster 原文](https://doi.org/10.1214/aoms/1177698950) · [Nguyen](https://doi.org/10.1007/978-3-540-44792-4_5) · [Kohlas 与 Monney](https://doi.org/10.1007/978-3-540-44792-4_26)

**Shafer 与信念函数。** 1976 年的专著系统讨论证据支持、简单支持函数、权重、辨识框架及其相互关系。经验频率只是质量的一种来源。专家也可以给出一份有限支持，例如根据一条线索把 0.8 给甲，其余留给全集。此时能否用这 0.8 预测下一批包裹的比例，还取决于专家如何得到并校准这一判断。[Shafer 专著](https://doi.org/10.1515/9780691214696) · [Shafer 与 Tversky 的判断设计](https://doi.org/10.1007/978-3-540-44792-4_13)

**不精确概率与统计校准。** 固定一组相容的加性概率，可以考察任一事件在这组分布上的最小值与最大值。信念函数在有限框架上给出一类特殊下概率。Walley 研究多项计数下的预测范围。Fagin 与 Halpern 追问一组概率分别条件化后得到什么。Martin 与 Liu 的 inferential models 则引入预测随机集，关心在重复抽样下，错误断言得到过强支持的频率能否受控。三者分别给出了建模、更新和校准问题。[计数预测](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [条件信念](https://arxiv.org/abs/1304.1119) · [推断模型](https://arxiv.org/abs/1206.4091)

**读后动手。** 在[条件化实验](conditioning.md)里，明确写出新消息是筛选现有包裹，还是收紧每条记录的相容集合。算出两个答案后，再看原文中条件事件作用于哪个空间。

## Smets 的问题　什么时候才需要概率

Philippe Smets 与 Robert Kennes 在可转移信念模型中讨论了怎样在信念层保留未决支持，到了需要行动时才转换为赌徒概率。允许空集有质量，能让相互矛盾的消息在后续计算中留下记录。解释这份冲突时，还要调查框架是否遗漏候选、来源是否可靠、观测对象是否一致。仅看空集的数值，无法判断是哪一个原因。[TBM 原文](https://doi.org/10.1016/0004-3702%2894%2990026-4) · [Smets 的冲突分析](https://doi.org/10.1016/j.inffus.2006.04.003)

为何要保留未决质量直到决策阶段？假设甲站有两个柜子，乙站有一个。按站点均分，甲站分得未决质量的一半，总概率为 0.65。先将站点细化为柜子，再按柜子均分，甲站分得未决质量的三分之二，总概率为 $0.4+0.5\times2/3\approx0.7333$。两次计算使用了不同的等分单位。在决策阶段，Jaffray、Yager 等人的研究还会问如何把一整个集合内可能发生的好坏结果带入效用评价。带着实际损失读这些规则，能看出何时需要一个点概率，何时保留多个行动更合适。[决策综述](https://arxiv.org/abs/1808.05322) · [带伞实验](decisions.md)

**如何简化组合运算？** Smets 把给定一份证据后的组合操作写成矩阵。合取换到公共函数坐标，析取换到累加子集质量的坐标，两个矩阵分别变成对角矩阵。先从表 10 中合取矩阵的最后一列读出第一份证据，再手算两张矩阵的第七列。同一个集合对应的对角元素为什么一个是 0.15，另一个是 0.70？[Smets 2002](https://doi.org/10.1016/S0888-613X%2802%2900066-X) · [复算表 10](transforms.md#smets-table)

**一份证据能拆成什么？** 在[规范分解实验](decomposition.md)里，先把两张简单支持表合成一张，再把归一化前后的两张表分别分解。两个单点因子原样保留，空集因子却发生了变化。结合这个实验对读[第 15 章的内部冲突](https://doi.org/10.1007/978-3-540-44792-4_15)与[谨慎合取](https://doi.org/10.1016/j.artint.2007.05.008)，留意两处权重分别描述什么。

## 法国研究中的几条路线

**从可能性到模糊集合。** Zadeh 以模糊集合为基础提出可能性理论。Dubois 和 Prade 将集合关系、可能性与信念函数联系起来，讨论信息量与组合。有限的嵌套焦元可由单点轮廓完整描述。若证据内容本身是“偏高”“较近”这样的模糊概念，Yen 与后来的 Denœux 又把问题推进到模糊焦元和随机模糊集。一条测量落入“偏高”的隶属度描述概念边界，抽到哪条测量的概率描述随机性。两者可以同时出现。[可能性理论](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Yen](https://doi.org/10.1007/978-3-540-44792-4_21) · [Denœux](https://arxiv.org/abs/2004.11638)

**从传感器冲突到来源依赖。** 在同一框架内，两个互斥答案的交集为空。Yager 把冲突移至全集，Dubois 与 Prade 在混合规则里保留局部并集。Smarandache、Dezert 及 Martin、Osswald 等讨论冲突的比例再分配。若同一图像进入两个分类器，问题也可能出在重复使用证据。Denœux 从非独立来源出发研究谨慎组合。应先查信息来源，再选冲突去向。[比例再分配](https://arxiv.org/abs/0806.1797) · [来源重叠](https://doi.org/10.1016/j.artint.2007.05.008) · [对比实验](conflict.md)

**从距离到学习。** 在 Compiègne 的相关工作中，Denœux 把邻居解释为证据来源，进一步用原型构建神经网络。Masson 与 Denœux 的 ECM 让簇的子集参与竞争。NN-EVCLUS 学习从对象特征到质量分配的映射，比较对象间的不相似度和输出质量间的冲突。复现时要先问监督信号来自标签、簇中心，还是对象间的成对关系。[近邻](https://doi.org/10.1109/21.376493) · [ECM](https://doi.org/10.1016/j.patcog.2007.08.014) · [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) · [同一个中点的两种解释](learning.md)

## 中国学者与合作团队提出了哪些问题

| 研究问题 | 一组可对读的工作 | 用什么区分它们 |
| --- | --- | --- |
| 不同属性可以有不同权重吗？ | Jian-Bo Yang、Dong-Ling Xu 的 ER 规则，Yang、Jun Liu 等人的 RIMER | ER 同时处理权重和可靠性，RIMER 还要把输入匹配到带信念分布的规则后件。[多属性实验](reasoning.md) |
| 两份证据真的意见相反吗？ | Weiru Liu 的冲突分析与 Smets 的冲突诊断 | 同一份分散的质量表与自身合取也可能给空集正质量。再比较决策分布或检查来源，能区分不同成因。[Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) |
| 如何改变空集或质量的语义？ | Yong Deng 的广义证据理论，Fuyuan Xiao 的复数质量 | 前者放宽框架完备性的假设，后者改变数值域。阅读时分别检查归一化、冲突和决策定义。[广义证据](https://doi.org/10.1007/s10489-015-0661-2) · [复数证据](https://doi.org/10.1007/s10489-019-01617-y) |
| 如何计量焦元内部的选择？ | Deng 熵、Chen 与 Deng 的排列集熵、Zhan 等的广义信息熵与信息维数 | 固定质量分布，只改变一个焦元代表的内部状态数，再推导最大值。[信息量实验](information.md) |
| 如果先后与连接关系有意义呢？ | Deng 的随机排列集、Wang 等的正交和、Zhan、Li 与 Deng 的随机图集 | 同样三个节点，先交换次序，再改一条边。检验何时两条记录应当合并成同一焦元。[图集实验](graphset.md) |
| 多模型、多视图输出如何进入同一套计算？ | Tong、Xu 与 Denœux 的证据分类器，Han 等的可信多视图分类 | 一个用原型距离生成质量，一个用每个视图的非负输出构造 Dirichlet 参数。共同处在后续的合取计算。[深度学习实验](deep.md) |

这些研究跨越多个国家和团队。按作者找文章时还要留意同姓作者。选集编者 Liping Liu、研究冲突的 Weiru Liu 和参与 RIMER 的 Jun Liu 在上述文献中各有不同的署名。

## 计算结构与证据结构

Shenoy 和 Shafer 研究怎样把局部计算组织起来，避免每次都显式展开联合空间。随机图集则把网络本身作为有质量的候选。这里可以做一个检验。若更换推理图的消元顺序，精确结果在数学上应相同。若更换焦元图中的一条边，对“是否直达”的判断完全可能改变。[传播公理](https://doi.org/10.1007/978-3-540-44792-4_20) · [随机图集预印本](https://arxiv.org/abs/2402.13058v2)

另一种扩展把原子取值放到实轴上。以区间 $[l,r]$ 作候选时，质量可以分布在端点构成的三角形上。Bel 对完全落入目标范围的部分积分，Pl 对有交集的部分积分。原子空间的变化、图结构的变化、质量数值域的变化各有不同的实现代价。[Smets 的实轴信念函数](https://doi.org/10.1016/j.ijar.2005.04.001) · [区间积分实例](../evidence.md#interval-evidence)

## 读下一篇论文时

选[选集第 28 章](https://doi.org/10.1007/978-3-540-44792-4_28)和[分类 EDL 原文](https://arxiv.org/abs/1806.01768v3)对读。把类别数固定为三，尝试分给 {甲,乙} 一份质量，让丙只从全集获得支持。一般信念函数能直接表示，标准均匀基率 EDL 分类头只有单类和全集。两者可以给出同一个 BetP，却保留了不同的联合信息。用[三分类例子](deep.md#power-set)算出两份质量给甲的区间，再读 Zhou 等在 BELIEF 2026 提出的 [Power-Set Network](https://doi.org/10.1007/978-3-032-41960-6_9)，看它如何处理复合焦元。

## 相关资源 {#resources}

[BFAS 历届会议](https://www.bfasociety.org/#conferences)按年份列出会议入口。选一个问题，例如“相同来源的两份报告怎样合并”，对照不同年份的论文，看看作者对来源独立性分别作了什么假设。

## 参考文献（References） {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
3. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
8. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
9. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
10. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
11. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
12. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
13. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
14. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
15. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
16. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
19. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
20. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
21. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
22. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
23. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
24. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
25. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
26. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
27. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
28. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
29. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
30. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
31. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
32. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
33. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
34. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
35. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
36. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
37. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
38. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
39. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
40. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
41. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
42. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
43. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
44. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.

[经典选集逐章导读](classics.md) · [专题书目](papers.md) · [学习路线](index.md)
