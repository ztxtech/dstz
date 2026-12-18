# 研究の系譜　同じ証拠をどう読むか

100件の仕分け記録がある。40件は甲駅を指し、10件は乙駅を指し、残る50件は荷物が甲・乙のどちらかにあることだけを示す。同じ記録群から、甲駅が実際に受け取った割合、証拠による支持の程度、意思決定に用いる確率をそれぞれ調べられる。

- 各記録の候補集合がすべて真値を含むなら、甲が実際に受け取る割合は 40% から 90% の間にある。
- 既存の記録が甲に与える直接的支持は 0.4 で、別の 0.5 は当面二つの駅に留保されている。
- ある荷物が甲駅にあるという賭けに値付けをしなければならないなら、均等分割則から 0.65 が得られる。

[![倉庫 A は 100 個の荷物のうち 40 個から 90 個を受け取る。均等に分けると 65 個になる。](../../assets/parcels.png){ .lesson-figure }](../../assets/parcels.png)

50件の行き先未定の荷物がすべて乙駅に送られたなら、甲が受け取るのは40件である。すべてが甲駅に送られたなら90件である。意思決定確率 $0.65=0.4+0.5/2$ は均等分割の約束を導入している。以下の研究を読むとき、この区別から各手法が質量をどこから得るか、どう更新するか、最終的にどの問いに答えるかを見分けられる。

## 統計的推論から証拠による支持へ

**Dempster とランダム集合。** 1967年の多値写像は、一つの確率空間と別の問いの候補解答を結び付ける。選んだ事象について、すべての候補がその中に収まる確率が下界を与え、少なくとも一つの候補が収まる確率が上界を与える。Nguyen はこの構成をランダム集合の観点から論じた。Kohlas と Monney のヒントモデルは、確率を伴う仮説が適合関係を通じて解答を制限する。仕分けの例では、これらの読み方のいずれも、50件の曖昧な記録がどのように生じたかを説明しなければならない。[Dempster 原文](https://doi.org/10.1214/aoms/1177698950) · [Nguyen](https://doi.org/10.1007/978-3-540-44792-4_5) · [Kohlas と Monney](https://doi.org/10.1007/978-3-540-44792-4_26)

**Shafer と信念関数。** 1976年の単著は、証拠による支持、単純支持関数、重み、識別枠組みとそれらの相互関係を体系的に論じている。経験頻度は質量の一つの由来にすぎない。専門家は有限の支持を与えることもできる。例えば、ある手掛かりから甲に 0.8 を与え、残りを全体集合に残す。その 0.8 で次の荷物の割合を予測できるかどうかは、専門家がその判断をどう得て校正したかによる。[Shafer の単著](https://doi.org/10.1515/9780691214696) · [Shafer と Tversky の判断設計](https://doi.org/10.1007/978-3-540-44792-4_13)

**不正確確率と統計的校正。** 両立する加法確率の集合を固定すると、任意の事象についてこの分布集合上の最小値と最大値を調べられる。有限枠組みでは、信念関数は特殊な下確率のクラスを与える。Walley は多項カウントの下での予測範囲を研究した。Fagin と Halpern は、確率の集合をそれぞれ条件化すると何が得られるかを問うた。Martin と Liu の推論モデルは予測ランダム集合を導入し、反復標本抽出の下で、誤った主張が過度に強い支持を受ける頻度を制御できるかを問う。三者はそれぞれモデル化、更新、校正の問題を与えている。[カウント予測](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [条件付き信念](https://arxiv.org/abs/1304.1119) · [推論モデル](https://arxiv.org/abs/1206.4091)

**読んだら試す。** [条件化の実験](conditioning.md)で、新しいメッセージが既存の荷物を選別するのか、各記録の適合集合を締め付けるのかを明示的に書き出せ。二つの答えを計算した後、原文で条件事象がどの空間に作用しているかを見直せ。

## Smets の問い　確率はいつ必要か

Philippe Smets と Robert Kennes は移転可能信念モデルで、未決の支持を信念の層に残し、行動が必要になったときに初めてピグニスティック確率へ変換する方法を論じている。空集合に質量を認めると、矛盾するメッセージを以降の計算に記録として残せる。このコンフリクトを解釈するときは、枠組みが候補を落としていないか、情報源が信頼できるか、観測対象が同一かを併せて調べる必要がある。空集合の質量の値だけから原因を判定することはできない。[TBM 原文](https://doi.org/10.1016/0004-3702%2894%2990026-4) · [Smets のコンフリクト分析](https://doi.org/10.1016/j.inffus.2006.04.003)

なぜ意思決定の段階まで未決の質量を残すのか。甲駅に二つのロッカーがあり、乙駅に一つあるとしよう。駅単位で均等分割すると、甲は未決質量の半分を得て、総確率は 0.65 になる。先に駅をロッカーへ細分化し、ロッカー単位で均等分割すると、甲は未決質量の三分の二を得て、総確率は $0.4+0.5\times2/3\approx0.7333$ になる。二つの計算は等分の単位が異なる。意思決定の段階では、Jaffray や Yager らの研究も、集合全体の中で起こりうる良い結果と悪い結果を効用評価にどう持ち込むかを問うている。実際の損失を念頭にこれらの規則を読むと、点確率が必要なときと、複数の行動を残す方が適切なときが見えてくる。[意思決定のレビュー](https://arxiv.org/abs/1808.05322) · [傘の実験](decisions.md)

**組み合わせ演算をどう簡略化するか？** Smets は、一つの証拠が与えられたときの組み合わせ操作を行列として書く。合接は共通度関数の座標へ、選言は累積部分集合質量の座標へ移り、二つの行列はそれぞれ対角行列になる。まず表10の合接行列の最後の列から最初の証拠を読み取り、次に二つの行列の第7列を手で計算せよ。同じ集合に対応する対角要素が、一方では 0.15、もう一方では 0.70 になるのはなぜか。[Smets 2002](https://doi.org/10.1016/S0888-613X%2802%2900066-X) · [表10の再計算](transforms.md#smets-table)

**一つの証拠は何に分解できるか？** [正準分解の実験](decomposition.md)では、まず二つの単純支持表を一つに合成し、次に正規化前後の二つの表をそれぞれ分解する。二つの単点因子は変わらないが、空集合因子は変化する。この実験を[第15章の内部コンフリクト](https://doi.org/10.1007/978-3-540-44792-4_15)および[慎重な合接](https://doi.org/10.1016/j.artint.2007.05.008)と照らし合わせ、二か所の重みがそれぞれ何を表すかに注意せよ。

## フランスの研究にあるいくつかの流れ

**可能性からファジィ集合へ。** Zadeh はファジィ集合を基礎に可能性理論を提唱した。Dubois と Prade は集合の関係、可能性、信念関数を結び付け、情報量と組み合わせを論じた。有限個の入れ子になった焦点要素は単点輪郭で完全に記述できる。証拠の内容自体が「高い」「近い」のようなファジィ概念なら、Yen とのちの Denœux は問題をファジィ焦点要素とランダムファジィ集合へ進めた。ある測定値が「高い」に属する度合いは概念の境界を表し、どの測定値が選ばれるかの確率はランダム性を表す。両者は同時に現れうる。[可能性理論](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Yen](https://doi.org/10.1007/978-3-540-44792-4_21) · [Denœux](https://arxiv.org/abs/2004.11638)

**センサのコンフリクトから情報源の依存へ。** 同じ枠組みの中で、互いに排他的な二つの答えの交わりは空である。Yager はコンフリクトを全体集合へ移し、Dubois と Prade は混合則で局所的な和集合を残す。Smarandache、Dezert、および Martin、Osswald らはコンフリクトの比例再配分を論じる。同じ画像が二つの分類器に入る場合、問題は証拠の再利用にあるかもしれない。Denœux は独立でない情報源を出発点に慎重な合成を研究した。まず情報源を調べ、そのうえでコンフリクトの行き先を選ぶべきである。[比例再配分](https://arxiv.org/abs/0806.1797) · [情報源の重複](https://doi.org/10.1016/j.artint.2007.05.008) · [比較実験](conflict.md)

**距離から学習へ。** Compiègne の関連研究で、Denœux は近傍を証拠の情報源と解釈し、さらに原型からニューラルネットワークを構成した。Masson と Denœux の ECM はクラスタの部分集合を競わせる。NN-EVCLUS は対象の特徴から質量割当への写像を学習し、対象間の非類似度と出力質量間のコンフリクトを比較する。再現するときは、教師信号がラベルから来るのか、クラスタ中心から来るのか、対象間の対関係から来るのかをまず問う。[近傍法](https://doi.org/10.1109/21.376493) · [ECM](https://doi.org/10.1016/j.patcog.2007.08.014) · [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) · [同じ中点の二つの解釈](learning.md)

## 中国の研究者と共同チームが提起した問い

| 研究課題 | 読み比べられる研究群 | 見分け方 |
| --- | --- | --- |
| 属性ごとに異なる重みを設定できるか？ | Jian-Bo Yang、Dong-Ling Xu の ER 規則、Yang、Jun Liu らの RIMER | ER は重みと信頼性を同時に扱い、RIMER は入力と信念分布を持つ規則の後件をさらに照合する必要がある。[多属性の実験](reasoning.md) |
| 二つの証拠は本当に意見が対立しているのか？ | Weiru Liu のコンフリクト分析と Smets のコンフリクト診断 | 同じ分散した質量表を自身と合接しても空集合に正の質量が生じうる。意思決定分布を比較するか情報源を検査すれば、異なる原因を区別できる。[Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) |
| 空集合や質量の意味論をどう変えるか？ | Yong Deng の一般化証拠理論、Fuyuan Xiao の複素質量 | 前者は枠組みが完備であるという仮定を緩め、後者は数値領域を変える。読むときは正規化、コンフリクト、意思決定の定義をそれぞれ確認する。[一般化証拠](https://doi.org/10.1007/s10489-015-0661-2) · [複素証拠](https://doi.org/10.1007/s10489-019-01617-y) |
| 焦点要素内部の選択をどう計量するか？ | Deng エントロピー、Chen と Deng の順列集合エントロピー、Zhan らの一般化情報エントロピーと情報次元 | 質量分布を固定し、一つの焦点要素が表す内部状態の数だけを変えて最大値を導く。[情報量の実験](information.md) |
| 順序と接続関係に意味がある場合は？ | Deng のランダム順列集合、Zhen Li らの直交和、Zhan、Li、Deng のランダムグラフ集合 | 同じ三つのノードで、まず順序を入れ替え、次いで一つの辺を変える。二つの記録が同じ焦点要素に統合されるべき条件を検証する。[グラフ集合の実験](graphset.md) |
| 複数モデル・複数ビューの出力を同じ計算に入れるには？ | Tong、Xu、Denœux の証拠分類器、Han らの信頼できるマルチビュー分類 | 一方は原型距離から質量を生成し、他方は各ビューの非負出力から Dirichlet パラメータを構成する。共通するのは後段の合接計算である。[深層学習の実験](deep.md) |

これらの研究は多くの国とチームにまたがる。著者名で論文を探すときは、同姓の著者にも注意が必要である。選集の編者 Liping Liu、コンフリクトを研究する Weiru Liu、RIMER に関わった Jun Liu は、上記の文献でそれぞれ異なる署名をしている。

## 計算構造と証拠構造

Shenoy と Shafer は、毎回結合空間を明示的に展開せずに済むよう、局所計算をどう組織するかを研究した。ランダムグラフ集合は、ネットワークそのものを質量を持つ候補として扱う。ここで一つの検証ができる。推論グラフの消去順序を変えても、厳密な結果は数学的に同じになるはずである。焦点要素グラフの一つの辺を変えれば、「直接つながっているか」の答えは大きく変わりうる。[伝播の公理](https://doi.org/10.1007/978-3-540-44792-4_20) · [ランダムグラフ集合のプレプリント](https://arxiv.org/abs/2402.13058v2)

別の拡張は原子値を実軸に置く。区間 $[l,r]$ を候補とすると、質量は端点が作る三角形上に分布できる。Bel は目標範囲に完全に収まる部分を積分し、Pl は交わりを持つ部分を積分する。原子空間の変化、グラフ構造の変化、質量の数値領域の変化は、それぞれ実装コストが異なる。[実数上の Smets の信念関数](https://doi.org/10.1016/j.ijar.2005.04.001) · [区間積分の例](../evidence.md#interval-evidence)

## 次の論文を読むとき

[選集第28章](https://doi.org/10.1007/978-3-540-44792-4_28)と[分類 EDL の原文](https://arxiv.org/abs/1806.01768v3)を読み比べよ。クラス数を3に固定し、{甲,乙} に質量の一部を割り当て、丙は全体集合からのみ支持を受けるようにする。一般の信念関数はこれを直接表せるが、標準的な一様基率の EDL 分類ヘッドが持つのは単点と全体集合だけである。両者は同じ BetP を出しつつ、異なる同時情報を保持できる。[三クラスの例](deep.md#power-set)で甲に与えた二つの質量の区間を計算し、次に Zhou らが BELIEF 2026 で提案した [Power-Set Network](https://doi.org/10.1007/978-3-032-41960-6_9)を読み、複合焦点要素をどう扱うかを見よ。

## 関連リソース {#resources}

[BFAS の歴代会議](https://www.bfasociety.org/#conferences)は年ごとに会議の入口を並べている。「同じ情報源からの二つの報告をどう合成するか」のような問いを一つ選び、異なる年の論文を比べ、著者が情報源の独立性についてどのような仮定を置いたかを見よ。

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

[古典選集の章別ガイド](classics.md) · [テーマ別文献リスト](papers.md) · [学習ロードマップ](index.md)
