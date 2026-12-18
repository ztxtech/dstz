# 問いから論文を選ぶ

まず研究の問いを一つ選び、次に二つの文献の入力・仮定・出力を突き合わせる。第2列は精読時に答えるべき問い、第3列は対応する演習または原文への入口を示す。書名と論文題名は短い題で示し、完全な題名と出版情報はページ末尾の[参考文献](#references)を参照。選集の章番号とページ番号は[章ごとのガイド](classics.md)で確認できる。併せて読む講義資料、会議録、その他の実装を探すときは、[講義とソフトウェア](#resources)へ進む。

## 第1部　下確率と統計的推論

| 文献 | 精読の問い | 手を動かして確認 |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | 多値写像の内側と外側の逆像は、どのように確率の上下界を与えるか？ | [4件の記録から質量を構築](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | 統計的推論における標本情報のうち、どの部分を結合できるか？ | [二つの条件付けを比較](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | 単純支持、重み、直和、枠組みの細分化の間には、どのような依存関係があるか？ | [合接](combination.md)と[正準分解](decomposition.md) |
| [Fagin と Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | 両立する確率を一つずつ更新すると、なぜより広い範囲が保たれるのか？ | [0.4 と 0.7 を計算](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | 標本数と事前の強さは、それぞれ予測区間にどう影響するか？ | [カウント零の候補に居場所を残す](possibility.md) |
| [Martin と Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | 予測ランダム集合の妥当性は、誤った主張への支持をどう制約するか？ | [単点 Pl から 90% の被覆率を導く](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | 推論の信頼性要件を、どう行動評価へ持ち込むか？ | まず[傘を持つ場合の最悪期待損失](decisions.md)を計算し、原文で Choquet 積分がどの基準に対して行動を評価するかを確認する |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | 信念関数の信念空間における位置と、確率空間で許容する分布集合との違いは何か？ | [信用集合の四つの頂点を列挙](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | 端点平面上のどの領域が、包含・交差・被覆に対応するか？ | [区間積分](continuous.md) |

**例題。** ランダム区間の端点が $0\le l\le r\le1$ を満たし、同時密度が 2 であるとする。区間が完全に左半分に収まるには $0\le l\le r\le1/2$ が必要で、積分領域は面積 $1/8$ の三角形、確率は $2\times1/8=1/4$ である。区間が中点を覆うには $0\le l\le1/2\le r\le1$ が必要で、積分領域は面積 $1/4$ の長方形、確率は $2\times1/4=1/2$ である。

## 第2部　信念・可能性・行動

| 文献 | 精読の問い | 手を動かして確認 |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | 可能性分布は、なぜ和集合を最大値で評価するのか？ | [入れ子集合](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | ある観測が各仮説の下で持つ条件付き支持は、どう焦点要素に変わるか？ | [尤度の積による構成](possibility.md) |
| [Smets と Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | 空集合の質量はいつ保持し、いつ決定原子に配分するか？ | [二段階の判断](decisions.md) |
| [Cobb と Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | 単点 Pl を正規化すると、相対オッズはどう変わるか？ | [二つの変換を比較](decisions.md) |
| [Dubois、Prade と Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | 一つの点確率が複数の質量に対応するとき、入れ子表示をどう選ぶか？ | [逆 BetP](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | 信念・未配分質量・基点率は、どう共同で確率期待値を決めるか？ | [基点率を変える](deep.md#opinion)、一般的な意見演算子は原文を読む |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | どの基準が唯一の行動を与え、どの基準が劣位の行動を除くだけか？ | [傘のコストを変える](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | 同一モデル内で、ランダム性と概念の境界をどう区別するか？ | [先に最大値、先に平均値](possibility.md#random-fuzzy) |
| [Denœux、BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | 積の交わりの高さは、一対の焦点要素が選ばれる機会をどう変えるか？ | [交わりの高さを計算](possibility.md#random-fuzzy)、三つの標本化手順は原文を読む |

## 第3部　衝突・依存・計算

| 文献 | 精読の問い | 手を動かして確認 |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory、再録版](https://doi.org/10.1142/9789814261302_0033) | 双方がほとんど支持しない候補が、なぜ条件付き質量のすべてを得られるのか？ | [一万分の一の両立項](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | 衝突を全体集合に渡すとき、枠組みの大きさは答えにどう影響するか？ | [第三の候補を導入](conflict.md) |
| [Dubois と Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | 両立する組に交わりを取らせ、衝突する組に局所和集合を残すには？ | [衝突の行き先を比較](conflict.md) |
| [Kennes と Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | 一つのビットに沿って累積すると、なぜ明示的な変換行列を避けられるのか？ | [乗算と反転](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | 合接が超集合の和を掛け、選言が部分集合の和を掛けるのはなぜか？ | [著者原稿の表 10 にある二つの行列の第 7 列を再計算](transforms.md#smets-table)し、次に[行列の対角化](../matrix.md)を見る |
| [Jousselme、Grenier と Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | 交わる異なる焦点要素を、完全に交わらないものより近づけるには？ | [交差比と距離を比較](conflict.md#redistribution) |
| [Smarandache と Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | 一対の衝突を双方に返すには、計算にどの積を残す必要があるか？ | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin と Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | 多源の衝突では、各情報源がどれだけを担うか？ | [複数源を一度に渡す PCR6](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | 空集合の質量だけを見ると、どのような状況が混同されるか？ | [同一の二つの報告](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | 衝突を観測した後、どのモデル化の仮定を見直す価値があるか？ | [情報源を再点検](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | 重複する情報が一度だけ働くのは、どのような分解か？ | [多因子分解と慎重な合接](decomposition.md) |
| [Cheng と Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | 一つの周波数点は、いくつの原子の位相寄与を含むか？ | [複素周波数点と反転](spectral.md#fourier) |
| [Cheng と Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | 非負の質量から、なぜ負のスペクトル値が生じるのか？ | [4行の符号表を手で埋める](spectral.md) |
| [Landes と Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | 仮説への支持を高めることと確率区間を狭めることが、いつ異なる評価を与えるか？ | [独立したレーダーと転送記録を比較](lab.md)、二つの命題への反例は原文を読む |
| [Pichon、Landes と Destercke、BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | 証拠モデルに移ると、部分的に信頼できる情報源をどう表すか？どの仮定が結論を変えるか？ | 前項と対読し、まず[信頼性の割引](conflict.md)を計算 |
| [Dezert と Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | 元の命題が重なりを許すとき、どの交わりがなお非空になり得るか？どれが制約で排除されるか？ | [ラッパ状態を列挙して対照](conflict.md#overlap)、超冪集合の構成は原文を読む |
| [Shenoy と Shafer · Axioms for Probability and Belief-Function Propagation、選集版](https://doi.org/10.1007/978-3-540-44792-4_20) | 局所計算が満たすべき分配則は何か？ | [変数消去](networks.md) |
| [Sangalli、Krak と de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | Bel と Pl を伝播して得る保守区間は、ネットワーク内の両立確率を直接列挙した場合よりどれだけ広いか？ | [三変数連鎖](networks.md)、信用ネットワークの近似アルゴリズムは原文を読む |

## 第4部　多属性判断と拡張表現 {#rule-papers}

| 文献 | 精読の問い | 手を動かして確認 |
| --- | --- | --- |
| [Yang ら 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | 規則の活性化の度合いを決めるもの、その後件を決めるものは何か？ | [信念ルールベースのマッチング・活性化・統合](reasoning.md#brb) |
| [Yang ら 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | 訓練標本から規則重み・属性重み・後件信念をどう推定するか？ | [注文スコアから後件を逆算](reasoning.md#training) |
| [Zhou ら 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | 新しい標本が来たとき、規則を追加すべきか、既存の規則を調整すべきか？ | [同じ規則を重ねて追加する影響](reasoning.md#online) |
| [Chang ら 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | どの前件と規則を残すべきか？ | [ある属性の重みを零にする](reasoning.md#activation)、構造探索は原文を読む |
| [Liu ら 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | 単一の規則に、入力そのものの不確実性をどう残すか？ | [従来の BRB と EBRB の前件](reasoning.md#extended) |
| [Yang と Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | 重要性と信頼性は、それぞれどの項に入るのか？ | [二源の特例を手計算](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | 枠組みの外にも答えがあり得ることを、どう表すか？ | [同じ表の二つの由来](conflict.md#open-world)、一般化された結合は原文を読む |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | 複素質量に置き換えると、振幅・位相・衝突をどう定義するか？ | [総和と絶対値の順序を比較](conflict.md#complex)、複素結合は原文を読む |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | 支持が八割しか配分されていないとき、正規化はどんな情報を消すか？ | [式 (17) の積分表示を再計算](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | 交わりが残す順序を決めるのはどちら側か？ | [左右の入力を入れ替える](graphset.md) |
| [Wang、Li と Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | 順序の衝突は、どう複数の候補結果を生むのか？ | [逆順の二つの順位](ranking.md) |
| [Cheng ら 2026 · 順列の隣接行列表現](https://doi.org/10.1016/j.cja.2026.104569) | 重複した評点から順位を得て、候補に質量を配分するには？ | [隣接符号化と順位付け](ranking.md) |
| [Zhan、Li と Deng 2024 · Random Graph Set、プレプリント v2](https://arxiv.org/abs/2402.13058v2) | どの性質が汎用のパターン演算に属し、どれが選んだグラフ演算子に依存するか？ | [直接到達辺と射影](graphset.md)および[未観測の辺](graphset.md#partial-graphs) |

## 第5部　情報量と構造の数え上げ

| 文献 | 精読の問い | 手を動かして確認 |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | 確率変数の値は、原子か、焦点要素か、内部状態か？ | [二つの標本化問題を比較](information.md) |
| [Dubois と Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | 平均対数基数は、なぜ非特異性を定量化できるのか？ | [重み付き Hartley 尺度](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | なぜ大きさ二の焦点要素が三つの非空内部状態に対応するのか？ | [二原子の最大値を求める](information.md) |
| [Chen と Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | 順序付き事象を数えると、内部状態はどう増えるか？ | [順列エントロピー](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng と Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | 最適分布の下で、長さの異なる事象が異なる質量を得るのはなぜか？ | [プレプリントの式 (19)](https://arxiv.org/abs/2203.11941v1)と[最大エントロピー分布](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)を対照し、[順序を除く](information.md#forget-order)を試す |
| [Zhan ら 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | 内部事象の生成規則を変えると、どの尺度が変わるか？ | [状態数とエントロピー上界を導出](information.md#maximum)、情報次元は原文を読む |
| [Zhan、He と Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | 二段階の部分集合選択は、三つの符号化状態にどう対応するか？ | [二つの真理値表](patterns.md#truth) |

## 第6部　最近傍からニューラルネットワークへ

| 文献 | 精読の問い | 手を動かして確認 |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | ラベルの既知な近傍が遠ざかるほど、質量のどの部分が増えるか？ | [問い合わせ点を移動](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | 原型の位置・信頼性・帰属度は、それぞれ何を制御するか？ | [原型質量層](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux と Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | 対象間の距離しかないとき、集合分割をどう学習するか？ | 原文を読み、ECM の入力要件と比較する |
| [Masson と Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | 複合クラスタと外れ値のコストは、どう競合するか？ | [中点標本](learning.md) |
| [Sensoy ら 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | 同じ予測平均が、異なる総濃度から生じることはあるか？ | [分類損失](deep.md) |
| [Amini ら 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | 予測密度は、二つの分散を一意に決めるか？ | [Student t 分布を固定](deep.md) |
| [Tong、Xu と Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | 神経特徴はどう原型層に渡され、決定層は何を受け取るか？ | [原型出力の次元](learning.md) |
| [Han ら 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | 単一クラス質量と全体集合質量の比は、結合をどう簡単にするか？ | [6 ビューの訓練](../learning.md)と[データ分割](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | 訓練対象の対ごとの関係から、新しい対象への写像をどう学習するか？ | 原文を読み、[クラスタリング](learning.md)と比較する |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | ランダム曖昧数は、中心位置と曖昧さをどう同時に表すか？ | 原文を読み、[正規逆ガンマモデル](deep.md)と比較する |
| [Shen ら 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | データが増えるとき、二次の不確実性として使う量は期待どおりに変わるか？ | [同じ平均、異なる濃度](deep.md) |
| [Juergens ら 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | 異なる二次損失の解は、一意に決まるか？ | 原文を読み、[予測分散の分解](deep.md)と比較する |
| [Zhou ら、BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | 分類チャネルが排他なら、ネットワークは重なり得る焦点要素をどう出力するか？ | [三クラス分類における複合焦点要素](deep.md#power-set)、Power-Set Network の訓練は原文を読む |

## 講義・会議録・ソフトウェア {#resources}

信念関数とその応用学会（BFAS）は、グラナダで開催された BFTA 2025 スクールの全 11 講の資料を公開している。下の講に合わせて[プログラム](https://www.bfasociety.org/BFTA2025/index.html#programme)から PDF を選ぶ。表の演習は DSTZ を使うので、まず自分で試し、それから資料中の定義と照らし合わせるとよい。

| さらに追いたい問い | 対応する講 | 持ち帰る演習 |
| --- | --- | --- |
| 一つの証拠から複数の証拠へ | 第1講 基礎、第2講 不整合、第3講 結合 | [同一の報告](conflict.md)の距離はなぜ零で、合接衝突はなぜ 0.5 なのか？ |
| 総当たりを避けるには | 第4講 グラフィカルモデル、第10講 近似 | [三変数連鎖](networks.md)では、どの段階を厳密に消去できるか？[高衝突標本化](sampling.md)はなぜ両立する組をすべて見落とし得るのか？ |
| 上下界の統計的意味 | 第5講 統計的推論、第6講 不正確確率 | [二つの条件付け](conditioning.md)を使って、新しいメッセージが標本の比率をどう変えるかを示す |
| 記述自体も曖昧なとき | 第7講 ランダム集合とランダム曖昧集合、第9講 一般化証拠理論 | [最大値と平均値の交換](possibility.md#random-fuzzy)を行い、失われた同時情報を書き出す |
| 訓練と行動選択 | 第8講 意思決定、第11講 証拠機械学習 | [分類確率を固定](deep.md#view-conflict)して、融合規則と人手レビューの閾値を変える |

**新しい論文を追う。** [BFAS の歴代会議](https://www.bfasociety.org/#conferences)から会議録へ入る。南京の [BELIEF 2026 会議録](https://doi.org/10.1007/978-3-032-41960-6)は 39 本の論文を収録している。上の表のうち三つは会議回次で示しており、章は 2026 年 10 月に公開され、巻の著作権年は 2027 年である。[不正確確率会議 ISIPTA 2025](https://proceedings.mlr.press/v290/)と対読するときは、まず双方の「情報源の独立性」と「信頼性」の定義を確認する。

**同じ数値を二度計算する。** [学会のソフトウェア一覧](https://www.bfasociety.org/#software)には TBM、iBelief、pyds、evclust などのツールが載っている。[総合実験](lab.md)の二つの生メッセージを取り出し、まず DSTZ で空集合質量 $K=0.18$ を得て、次に [pyds のソース](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)で `conflict` を探す。この関数は衝突重み $w=-\ln(1-K)$ を返し、ここでは約 0.19845 である。$1-\exp(-w)$ で空集合質量を復元できる。自分で実験するなら、[学会のデータセット](https://www.bfasociety.org/#datasets)から問題を選ぶか、[6 ビュー実験](../learning.md)のデータ分割をそのまま使う。

## 一つの論文でチュートリアルを広げる {#extend}

新しい論文を読むときは、まずその研究の問いを既存の[分岐実験](index.md#branches)と照らし合わせる。例えば AB と BA をどちらも集合として書くと、二つの記録は完全に同じになる。順序が支持度をどう変えるかを調べるなら、この組の記録から始めて、[成員が同じ場合と順序が両立する場合の支持度](ranking.md)をそれぞれ算出する。二つの支持度の差が順序に由来するなら、実験では元の順列を保持すべきである。

手計算できる入力から始める。原文の枠組み、指標、式の位置、バージョン、そして確認したい出力を明記する。同じ入力で比較手法を与え、次に条件を一つ変えて二つの手法が異なる答えを出すようにする。例えば排他な原子が二つしかないとき、局所和集合がちょうど全体集合になることがある。第三の原子を加えると、Yager と Dubois–Prade の違いを確かめやすくなる。

既存の実装は[関数の使い方](../functions/index.md)から [API とソース](../../api/index.md)へたどれる。ライブラリ間の検証では、まず[入力と正規化の違い](../coverage.md)を確認する。これから実装する手法は[論文再現の入口](../paper.md)で原著と期待結果を示し、候補パッチは[原文の再確認と数値検証](../../development/paper.md)を経る必要がある。

## 参考文献 {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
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
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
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

[学習ルート](index.md) · [研究の系譜](traditions.md) · [古典選集の章別ガイド](classics.md)
