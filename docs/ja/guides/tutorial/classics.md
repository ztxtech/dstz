# 古典選集の章別ガイド

2008 年に Springer から出版された *Classic Works of the Dempster-Shafer Theory of Belief Functions* には、序論 1 編と選論文 29 編が収められています。出版社の書誌では編者を Roland R. Yager と Liping Liu としていますが、第 1、11、24 章の著者欄では Ronald R. Yager という署名を用いています。個人の論文を調べるときは、章の署名を使えます。[出版社の目次](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [序論の署名](https://doi.org/10.1007/978-3-540-44792-4_1)

初めて読むときは、第 3、5、14、25、28、29 章の順に学ぶとよいでしょう。[気象観測所の記録](bounds.md)を例に、章ごとに、その章が扱う対象、導入する仮定、計算する結果を書き留めます。例えば、記録の 40% は雨と晴れを区別できません。表現を学ぶときは、この質量がどの集合に属するかを説明します。意思決定を学ぶときになって初めて、それを行動の期待損失の計算にどう使うかを説明します。最後に第 1 章を読み、これらの問いの歴史的なつながりを整理します。

下表は選集の章番号と書内のページ順に並べています。リンクは各章を指し、短い見出しは読む際の観点を示します。原論文と後続研究を探すときは[テーマ別書誌](papers.md)を参照してください。演習の例は本チュートリアル用に別途設計したものです。信念関数の分解を学ぶときは、まず第 15 章の[内部衝突の演習](decomposition.md#internal)で衝突質量と衝突重みを区別し、次に[正準分解](decomposition.md)に戻って正規化の前後の因子を確認してください。

## 確率、ランダム集合、信念関数

| 章とページ | 著者と短い題名 | 読むときの問い | 対応する演習 |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu、Yager　序論 | 編者はなぜ統計推論、人工知能、意思決定を同じ一冊に収めたのか？ | [二つの同じ点確率](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster　標本から事後推論へ | 標本はどのような制約を与え、どの選択を推論者に残すのか？ | [観測からパラメータを逆に求める](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster　多値写像 | 元の確率空間のどの二つの事象が、それぞれ下界と上界を導くのか？ | [三種類の記録](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster　ベイズ推論の一般化 | すべての質量が単点上にあるとき、なぜ加法的確率を復元できるのか？ | [事前分布と二回の観測](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen　ランダム集合 | ランダムなのは集合か、それとも集合内の一点か？ | [両立確率](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer　Bernoulli と Lambert | 初期の支持度の問いは、なぜ加法性に触れたのか？ | [選言を知ることと別々に知ること](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer　確率の割り当て | 事象への支持は、その証拠までどうたどれるのか？ | [質量と信念関数](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett　計算法 | 証拠にどのような構造があれば、列挙する集合を減らせるのか？ | [祖先連鎖上の累積](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer　確率の構成 | 同じ情報に対して、異なる確率モデルを構成するにはそれぞれどんな判断が要るのか？ | [同じ尤度の下での三つの構成](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer　パラメータモデル | 観測モデルが既知のとき、パラメータへの支持をどう表すのか？ | [機械のパラメータモデル](inference.md) |

**グループ討論。** 装置番号の付いた観測記録を質量表にまとめます。元の記録と質量表からそれぞれ Bel と Pl を計算し、二組の結果を照合します。二つの観測が同じ装置から来た場合、まとめた後でどの項目からその出所を識別できるか。融合前にどの情報を保つ必要があるか説明してください。

## 計算、衝突、知識表現

| 章とページ | 著者と短い題名 | 読むときの問い | 対応する演習 |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager　エントロピーと特異性 | 支持が一つの大きな集合に集中しているとき、どの不確実性が残るのか？ | [二つのエントロピー順序](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon、Shortliffe　階層仮説空間 | 木のノードだけを認めるなら、交わりも木の上に落ちるのか？ | [交わりについて閉じた仮説木](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer、Tversky　判断の言語と設計 | 専門家への尋ね方を変えると、同じ粒度の答えを得られるのか？ | [一つの地点しか記入できない質問票](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois、Prade　集合論的視点 | どの集合関係があれば、単点上の輪郭だけで結合事象を記述できるのか？ | [三つの同じ輪郭](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang　証拠の重みと内部衝突 | 一つの支持関数の内部にある衝突と、二つの情報源の不一致はどう区別するのか？ | [二つの単純な支持から内部衝突の重みを計算する](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance、Garvey、Strat　推論システム | 情報源、仮説、関係を分けて記録すると、どの誤りを見つけやすくなるのか？ | [受領書をたどる](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini　認識論理 | 「甲または乙を知っている」と「甲を知っている、または乙を知っている」はどう違うのか？ | [知識演算子の作用範囲](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer、Logan　階層証拠の統合 | 木構造の制約は、保つべき中間結果をどう減らすのか？ | [木上の厳密な合接と領域をまたぐ反例](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf、Jaffray　Möbius 反転 | 単調な下界表は、どのような条件で非負の質量に反転できるのか？ | [負の質量の反例](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy、Shafer　伝播の公理 | どの代数的条件があれば、先に局所消去して最後に射影するのと同値になるのか？ | [三変数推論](networks.md) |

**グループ討論。** 第 12、18 章の「仮説に階層がある」場合と、第 20 章の「局所因子が変数を共有する」場合について、それぞれ小さな例を一つ描きます。次に[ランダムグラフ集合](graphset.md)と比較してください。グラフのノードは仮説、変数、それとも観測対象を表すのでしょうか。

## 拡張、意思決定、データからの学習

| 章とページ | 著者と短い題名 | 読むときの問い | 対応する演習 |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen　ファジー焦点要素 | 「温度が高い」の帰属度と、観測源の質量はそれぞれ何を表すのか？ | [ファジーとランダム](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray　ベイズ更新 | 両立確率を一つずつ更新すると、どの範囲が得られるのか？ | [配送済みの標本を選別する](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava、Shafer　監査リスク | 二つの報告が上流の記録を共有するなら、どこに印を付けるべきか？ | [二枚の証憑のリスク計算](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager　不確実性下の意思決定 | 最悪の状況に対する意思決定者の態度は、選択をどう変えるか？ | [傘の費用](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets　選言と一般化ベイズ | 各仮説の下での観測確率が与えられたとき、空集合の項はどの種類の事象から生じるのか？ | [選言と合接](combination.md#_1) · [選抜されると落選する](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas、Monney　ヒントモデル | 確率付きの仮説世界は、可能な答えをどう制限するのか？ | [装置の状態と両立する答え](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova　複数のネットワーク分類器 | どの段階でネットワーク出力が組み合わせ可能な証拠として解釈されるのか？ | [文字認識器の統合と現代のマルチビュー手法との対比](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets、Kennes　移転可能信念モデル | どの層で空集合を保ち、どの層から行動に値付けを始めるのか？ | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux　近傍分類 | 近傍と分類対象の標本との距離は、質量のどの部分を変えるのか？ | [クエリ点による近傍選択](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster　論理主義的統計推論 | 第 2 章に戻ると、標本、未知量、論理制約はそれぞれどんな役割を果たすのか？ | [標本、補助乱数、論理制約](inference.md) |

**時代をまたいだ比較。** 第 27、29 章を読んだら、[プロトタイプネットワーク](learning.md)と [Dirichlet 分類](deep.md)を、学習信号、出力形状、質量を割り当てる対象、統合する仮定の点で比較します。分類性能を比べるなら、同じデータ分割、クラス定義、評価指標を使います。各手法本来の出力表現を保ち、そこからクラス予測をどう得るかを説明してください。

## 関連リソース {#resources}

[学会の公開講座](papers.md#resources)には、各講のテーマと対応する演習があります。第 20 章の伝播公理を読むときは、まず第 4 講のグラフモデルで三変数の鎖を描き、次に本に戻って消去が依存する条件を探してください。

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

[テーマ別書誌](papers.md) · [研究の系譜](traditions.md) · [学習ロードマップ](index.md)
