# Research lineages　What readings does the same evidence allow?

Suppose there are one hundred sorting records: forty point to station A, ten point to station B, and the remaining fifty only establish that the parcel is at one of the two stations. The same batch of records can be used to study the actual share of parcels received by station A, the degree of evidential support, and decision probabilities.

- If the candidate set in every record contains the true value, the share actually received by A lies between 40% and 90%.
- The existing records give A direct support of 0.4, while another 0.5 is currently reserved across the two stations.
- If one must price a bet that a parcel is at station A, the equal-split rule gives 0.65.

[![Depot A receives between 40 and 90 parcels out of 100. An equal split gives 65.](../../assets/parcels.png){ .lesson-figure }](../../assets/parcels.png)

If all fifty undecided parcels go to station B, A receives 40. If all go to station A, A receives 90. The decision probability $0.65=0.4+0.5/2$ introduces an equal-split convention. When reading the studies below, use this to identify where each method's mass comes from, how it updates, and what question it ultimately answers.

## From statistical inference to evidential support

**Dempster and random sets.** The 1967 multivalued mapping connects one probability space with candidate answers to another question. For a chosen event, the probability that all candidates fall inside it gives a lower bound, and the probability that at least one candidate falls inside gives an upper bound. Nguyen discusses this construction from the standpoint of random sets. The hint model of Kohlas and Monney lets probabilistic hypotheses constrain answers through a compatibility relation. In the sorting example, all of these readings have to explain how the fifty ambiguous records were formed. [Dempster original](https://doi.org/10.1214/aoms/1177698950) · [Nguyen](https://doi.org/10.1007/978-3-540-44792-4_5) · [Kohlas and Monney](https://doi.org/10.1007/978-3-540-44792-4_26)

**Shafer and belief functions.** The 1976 monograph systematically discusses evidential support, simple support functions, weights, frames of discernment, and their interrelations. Empirical frequency is only one source of mass. An expert can also provide a piece of finite support—for example, assigning 0.8 to A on the basis of one clue and leaving the rest to the full set. Whether this 0.8 can predict the proportion in the next batch of parcels then depends on how the expert obtained and calibrated the judgment. [Shafer monograph](https://doi.org/10.1515/9780691214696) · [Shafer and Tversky on the design of judgments](https://doi.org/10.1007/978-3-540-44792-4_13)

**Imprecise probability and statistical calibration.** Fix a compatible set of additive probabilities, and one can examine the minimum and maximum of any event over this set of distributions. On a finite frame, belief functions give a special class of lower probabilities. Walley studies the prediction range under multinomial counts. Fagin and Halpern ask what happens when a set of probabilities is conditioned separately. The inferential models of Martin and Liu introduce predictive random sets and ask whether, under repeated sampling, the frequency with which a false assertion receives overly strong support can be controlled. The three supply modeling, updating, and calibration problems, respectively. [Count prediction](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Conditional belief](https://arxiv.org/abs/1304.1119) · [Inferential models](https://arxiv.org/abs/1206.4091)

**Try it after reading.** In the [conditioning experiment](conditioning.md), write down explicitly whether the new message filters existing parcels or tightens the compatibility set of every record. After calculating both answers, look again at which space the conditioning event acts on in the original text.

## Smets's question　When do we actually need probabilities

Philippe Smets and Robert Kennes discuss, in the transferable belief model, how to keep undecided support at the belief level and convert it to pignistic probabilities only when action is needed. Allowing the empty set to carry mass leaves a record of conflicting messages in later computations. When interpreting this conflict, one must also investigate whether the frame omitted a candidate, whether the sources are reliable, and whether the observations refer to the same object. The numeric value of the empty-set mass alone cannot determine which cause is responsible. [TBM original](https://doi.org/10.1016/0004-3702%2894%2990026-4) · [Smets's conflict analysis](https://doi.org/10.1016/j.inffus.2006.04.003)

Why keep undecided mass until the decision stage? Suppose station A has two lockers and station B has one. Equal splitting by station gives A half of the undecided mass, for a total probability of 0.65. If we first refine stations into lockers and then split equally by locker, A receives two thirds of the undecided mass, for a total probability of $0.4+0.5\times2/3\approx0.7333$. The two calculations use different units for the equal split. At the decision stage, work by Jaffray, Yager, and others also asks how to bring the possible good and bad outcomes within an entire set into utility evaluation. Reading these rules with real losses in mind shows when a point probability is needed and when retaining several actions is more appropriate. [Decision review](https://arxiv.org/abs/1808.05322) · [Umbrella experiment](decisions.md)

**How can combination operations be simplified?** Smets writes the combination operation given a piece of evidence as a matrix. Conjunction moves to commonality-function coordinates, and disjunction moves to coordinates of cumulative subset mass; the two matrices become diagonal matrices. First read the first body of evidence from the last column of the conjunction matrix in Table 10, then compute the seventh columns of the two matrices by hand. Why is the diagonal element corresponding to the same set 0.15 in one matrix and 0.70 in the other? [Smets 2002](https://doi.org/10.1016/S0888-613X%2802%2900066-X) · [Recomputing Table 10](transforms.md#smets-table)

**What can one body of evidence be decomposed into?** In the [canonical decomposition experiment](decomposition.md), first combine two simple support tables into one, then decompose the two tables before and after normalization separately. The two singleton factors remain as they were, but the empty-set factor changes. Read this experiment together with [Chapter 15 on internal conflict](https://doi.org/10.1007/978-3-540-44792-4_15) and [cautious conjunction](https://doi.org/10.1016/j.artint.2007.05.008), and note what the weights in the two places describe.

## Several lines in French research

**From possibility to fuzzy sets.** Zadeh proposed possibility theory on the basis of fuzzy sets. Dubois and Prade connect set relations, possibility, and belief functions, and discuss information quantity and combination. A finite family of nested focal elements is fully described by its singleton contour. If the content of the evidence is itself a fuzzy concept such as "high" or "close", Yen and later Denœux advance the problem to fuzzy focal elements and random fuzzy sets. The membership degree of a measurement in "high" describes the concept boundary; the probability of drawing a given measurement describes randomness. The two can occur at the same time. [Possibility theory](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Yen](https://doi.org/10.1007/978-3-540-44792-4_21) · [Denœux](https://arxiv.org/abs/2004.11638)

**From sensor conflict to source dependence.** Within the same frame, the intersection of two mutually exclusive answers is empty. Yager moves conflict to the full set, while Dubois and Prade retain a local union in their mixed rule. Smarandache, Dezert, and Martin, Osswald, and others discuss proportional redistribution of conflict. If the same image enters two classifiers, the problem may also lie in reusing evidence. Denœux studies cautious combination starting from non-independent sources. One should check the information sources first, then choose where the conflict goes. [Proportional redistribution](https://arxiv.org/abs/0806.1797) · [Source overlap](https://doi.org/10.1016/j.artint.2007.05.008) · [Comparison experiment](conflict.md)

**From distance to learning.** In related work at Compiègne, Denœux interprets neighbors as sources of evidence and further builds neural networks from prototypes. The ECM of Masson and Denœux lets subsets of clusters compete. NN-EVCLUS learns a mapping from object features to mass assignments, comparing dissimilarities between objects with conflicts between output masses. When reproducing, first ask whether the supervision signal comes from labels, cluster centers, or pairwise relations between objects. [Nearest neighbors](https://doi.org/10.1109/21.376493) · [ECM](https://doi.org/10.1016/j.patcog.2007.08.014) · [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) · [Two interpretations of the same midpoint](learning.md)

## What questions have Chinese scholars and collaborative teams raised

| Research question | A set of works that can be read against one another | How to distinguish them |
| --- | --- | --- |
| Can different attributes have different weights? | The ER rule of Jian-Bo Yang and Dong-Ling Xu; RIMER of Yang, Jun Liu, and others | ER handles weights and reliability at the same time; RIMER also has to match inputs to rule consequents that carry belief distributions. [Multi-attribute experiment](reasoning.md) |
| Do two bodies of evidence really express opposite opinions? | Conflict analysis by Weiru Liu and conflict diagnosis by Smets | The same spread-out mass table conjoined with itself can also give positive mass to the empty set. Comparing decision distributions or checking sources can distinguish different causes. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) |
| How can the semantics of the empty set or of mass be changed? | The generalized evidence theory of Yong Deng and the complex mass of Fuyuan Xiao | The former relaxes the assumption that the frame is complete; the latter changes the numeric domain. When reading, check the definitions of normalization, conflict, and decision separately. [Generalized evidence](https://doi.org/10.1007/s10489-015-0661-2) · [Complex evidence](https://doi.org/10.1007/s10489-019-01617-y) |
| How can choice within a focal element be measured? | Deng entropy, the permutation-set entropy of Chen and Deng, and the generalized information entropy and information dimension of Zhan et al. | Fix the mass distribution, change only the number of internal states represented by one focal element, and then derive the maximum. [Information quantity experiment](information.md) |
| What if order and connectivity matter? | Deng's random permutation set, the orthogonal sum of Wang et al., and the random graph set of Zhan, Li, and Deng | With the same three nodes, first swap the order, then change one edge. Check when two records should be merged into the same focal element. [Graph-set experiment](graphset.md) |
| How do multi-model and multi-view outputs enter a single computation? | The evidential classifier of Tong, Xu, and Denœux and the trusted multi-view classification of Han et al. | One generates mass from prototype distances; the other builds Dirichlet parameters from the nonnegative output of each view. They meet in the subsequent conjunction computation. [Deep learning experiment](deep.md) |

These studies span many countries and teams. When locating papers by author, also watch for authors with the same surname. Anthology editor Liping Liu, conflict researcher Weiru Liu, and Jun Liu, who took part in RIMER, have different bylines in the literature cited above.

## Computational structure and evidential structure

Shenoy and Shafer study how to organize local computations so that the joint space does not have to be expanded explicitly every time. Random graph sets, in turn, take the network itself as a mass-bearing candidate. Here is a test. If the elimination order of the inference graph is changed, the exact result should be mathematically identical. If one edge in a focal-element graph is changed, the answer to "is there a direct connection?" can change completely. [Propagation axioms](https://doi.org/10.1007/978-3-540-44792-4_20) · [Random graph set preprint](https://arxiv.org/abs/2402.13058v2)

Another extension places atomic values on the real line. With an interval $[l,r]$ as a candidate, mass can be distributed over the triangle formed by the endpoints. Bel integrates the part that lies entirely inside the target range, and Pl integrates the part that has a nonempty intersection. Changes in the atom space, in graph structure, and in the numeric domain of mass each have different implementation costs. [Smets's belief functions on the real line](https://doi.org/10.1016/j.ijar.2005.04.001) · [Interval integration example](../evidence.md#interval-evidence)

## When reading the next paper

Read [Chapter 28 of the anthology](https://doi.org/10.1007/978-3-540-44792-4_28) and the [original classification EDL paper](https://arxiv.org/abs/1806.01768v3) together. Fix the number of classes at three, try assigning a share of mass to {甲,乙}, and let 丙 receive support only from the full set. A general belief function can represent this directly, whereas a standard uniformly based EDL classification head has only singletons and the full set. The two can give the same BetP while retaining different joint information. Use the [three-class example](deep.md#power-set) to compute the interval for the two masses assigned to 甲, then read the [Power-Set Network](https://doi.org/10.1007/978-3-032-41960-6_9) proposed by Zhou et al. at BELIEF 2026 to see how it handles composite focal elements.

## Related resources {#resources}

[BFAS past conferences](https://www.bfasociety.org/#conferences) list conference portals by year. Choose a question, such as "how should two reports from the same source be combined?", compare papers from different years, and see what assumptions the authors made about source independence.

## References {#references}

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

[Chapter-by-chapter guide to the classic anthology](classics.md) · [Topic bibliography](papers.md) · [Learning path](index.md)
