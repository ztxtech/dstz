# 他の証拠ライブラリからの移行

まず識別枠組み、空集合の意味、正規化の方法をそろえ、それから二つの出力を比較します。ライブラリがベクトルを返す場合は、原子をどの順序で並べているかも確認します。

## 対応する機能を選ぶ

| プロジェクトと確認したバージョン | DSTZ でできること | 移行時に別途扱う必要があること |
| --- | --- | --- |
| [reineking/pyds 0.7、コミット 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel、Pl、Q と反転、合接、選言、慎重な合接、条件付け、正準分解、一般化ベイズ推定と直接サンプリング、独立サンプリングと回数指定サンプリング、条件付き重要度サンプリング、BetP と逆 BetP、IDM 回数推定、[厳密 Markov 予測](network.md) | 確率的遷移コールバック、信頼区間に基づくヒストグラム推定、容認可能な確率分布からのサンプリング |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | 疎な質量、ビットマスクベクトル、問い合わせ、合接、Dempster、Yager、衝突、割引、条件付け、BetP、正規化 Pl、非特異性、Deng エントロピー | オブジェクトのメソッドと枝刈りしきい値。外部 JSON は [DSTZ 形式](serialization.md)に変換する必要がある |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | 質量と Bel、Pl、Q、部分集合和、合接重みの相互変換、PCR6、算術平均、割引、六つの決定基準 | 選言分解重み `v`、完全な結合番号対応、ランダム質量の生成。Florea 重みの選択は下表を参照 |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | 二項積フレーム上の空延長と周辺化、細分化、粗視化、共通度関数と Möbius 反転、[多変数局所消去](network.md) | 関係表と列名を変数名のタプルと集合の焦点要素に変換する必要がある。現在の消去は初出順に従う |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) と [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | 初期中心を与えた[全冪集合 ECM](learning.md)、各サンプルのクラスター部分集合の質量と目的関数値の出力 | RECM、制約付きクラスタリング、KEVCLUS、BPEC、クラスタリング評価、モデル予測などの機能はバージョンごとに個別に確認する |

## ビットマスクの質量を焦点要素に変換する

`["雨", "晴"]` では、ビットマスク 1 が雨、2 が晴れ、3 が両方からなる全体集合を表します。現れない添字には 0 を入れます。原子の順序を変えると、各添字の意味が変わります。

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

## 同じ名前にある異なる規約

| 項目 | そろえ方 |
| --- | --- |
| 合接 | `conjunctive_rule` は衝突を保持します。`ds_rule` は非空項を実際の合計で正規化し、`pyds.combine_conjunctive` の既定動作に対応します。完全な衝突では `ds_rule` が `ValueError` を送出します |
| 衝突 | `conflict_mass` は閉世界の二つの情報源について空集合の質量 K を返します。`pyds.conflict` は衝突重み `−ln(1−K)` を返し、完全な衝突では正の無限大になります |
| 割引 | `shafer_discounting(ev, 0.8)` は支持の 80% を保ち、`pybelief` の `discount(0.2)` に対応します |
| 共通度関数 | 疎な問い合わせ `q(∅)` は空集合の質量を除きます。高速な上位集合和は空集合を含み、第 0 項が総質量です。正準分解には後者を使います |
| 結合規則 | `florea_rule` は対称重みを用い、完全な衝突では選言の結果を返します。`ibelief` の規則 7 は対数重みを用います |
| 決定 | BetP は既定で空の焦点要素を拒否します。`normalize_conflict=True` は先に衝突を取り除きます。`decide` は同率の結果をすべて残し、`bel_reject` は拒否を表す空集合を返せます |
| 情報量 | `pybelief.specificity()` は `nonspecificity` に対応します。情報量は bit 単位で、EDL 損失は自然対数を用います |

各バージョンの数値比較、既知の差異、論文の出典は[アルゴリズムの検証と再現](../development/validation.md)を参照してください。
