---
title: PyTorch で証拠に基づく分類・回帰モデルを訓練する
description: DSTZ と PyTorch を使って雨の有無と降雨量を予測し、証拠分類ヘッドの訓練、二つのビューの融合、回帰モデルの出力からの予測不確実性の推定を行います。
image: assets/forecast-density.png
---

# 証拠に基づく分類・回帰モデルの訓練

[天気予報](evidence.md)の例を続けます。ここでは気象観測所が一組のセンサー読み取り値を返し、雨が降るかを予測するネットワークを訓練します。モデルは各クラスの支持量を示すとともに、まだ区別できない部分を残す必要があります。

リポジトリのルートで `python -m pip install -e '.[edl,torch,jax]'` を実行すると、このページのすべての例を実行できます。Python 3.12 を推奨します。PyTorch のテンソル計算だけなら `.[torch]` で足ります。NumPy の例の特殊関数と MAT データの読み込みには SciPy が必要で、6 ビューの実験だけを再現する場合は `.[edl,torch]` をインストールしてください。

## 同じ予測確率が異なる証拠に対応する

ネットワークは各クラスについて非負の数 `e` を出力します。一様な基準率のもとで、K 個のクラスにそれぞれ単位の事前分布を加えると、集中度 `α = e + 1` が得られます。総強度 `S = sum(α)` が、全体集合に残る質量を決めます。

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

二つの予測はどちらも雨の確率を 75% としています。第一の証拠は質量の半分を全体集合に残し、第二の証拠は六分の一だけを残します。確率だけを保存すると、この違いが失われます。

[![Beta(3, 1) と Beta(9, 3) は平均 0.75 を共有する。第二の分布のほうが集中している。](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

二分類では、雨の確率という一つの成分を取り出せば、Beta 分布でその密度を描けます。破線は二つの予測が共有する平均を示します。

| 量 | 数式 | 使われる場所 |
| --- | --- | --- |
| 単一クラスの質量 `belief` | `e / S` | あるクラスを支持する部分 |
| 全体集合の質量 `uncertainty` | `K / S` | まだどのクラスにも割り当てていない部分 |
| 予測確率 `probability` | `α / S` | 全体集合の質量を一様に配分した後の判断 |

## 古典的な DST に接続する

別の独立した機器が `[0, 2]` を出力し、雨が降らない方向に傾いています。二つの機器の証拠を質量割り当てに変換し、Dempster の結合を行います。

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

二つの意見は相反するので、衝突質量は `0.5 × 0.5 = 0.25` です。残りの三つの焦点要素はそれぞれ三分の一を得ます。`plot_evidence(result)` で区間を確認できます。グラフの焦点要素に因果辺や経路を表させたい場合は、辺とグラフ演算を別途与える必要があります。分類スコア自体にはその情報がありません。

## PyTorch で分類ヘッドを訓練する

`classification_loss` は**非負の証拠**と、同じ形状のワンホットラベルを必要とします。ネットワークの生の出力に Softplus を適用します。戻り値はバッチ次元を保持するので、集約の方法は呼び出し側が決めます。

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` は予測分散を含む期待二乗誤差、`"log"` は負の対数周辺尤度、`"digamma"` は交差エントロピーの期待値です。三つから一つを選びます。`kl_weight` の既定値は 0 です。`min(1.0, epoch / 10)` を渡すと、最初の十エポックで誤ったクラスへの証拠に対するペナルティを徐々に増やせます。一回のステップで損失が下がるかを確認すれば勾配のつながりを確かめられますが、汎化性能は別にホールドアウトデータで測る必要があります。

## 二つのビューを一緒に訓練する

異なるセンサーの証拠を `(..., ビュー数, クラス数)` の形で積み重ねます。すべてのビューでクラスの順序をそろえる必要があります。`fuse_views` は単一クラスと全体集合だけを使い、べき集合の列挙を省きます。二つのビューの場合、各クラスについて `e₁ + e₂ + e₁ e₂ / K` を計算します。これは Dempster の結合後の単一クラス質量と全体集合質量の比から導けます。

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` は各ビューと融合結果の `digamma` リスクに KL 正則化を加えます。入力は同じ標本に対する異なる測定であるべきです。同じ機器の出力を二回複製すると、Dempster の結合は支持量を二重に数えます。重なりうる情報源については、推論の段階で[慎重な合接](evidence.md)と比べてください。

### 6 ビューの手書き数字で一度訓練する

[TMC の著者リポジトリにある元の MAT ファイル](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat)をダウンロードし、リポジトリのルートで次のコマンドを実行します。最後の引数はファイルパスに置き換えてください。スクリプトはデータのダイジェストを検証します。データはパッケージに同梱されていません。

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

六組の特徴は同じ数字から得られたものです。各組は一つの線形層と Softplus で十クラスの証拠を生成します。実行が終わると、`accuracy` は予測が正しかった割合、`uncertainty` は平均の全体集合質量、`brier` は予測確率と真のラベルの二乗誤差を表します。データの分割、前処理、および比較用の結果については[アルゴリズムの検証と再現](../development/validation.md)を参照してください。

## 回帰ヘッドで降雨量を予測する

分類ヘッドを四つの出力に置き換え、`nig_parameters` を通して正規・逆ガンマ分布の `(γ, ν, α, β)` を得ます。`γ` は予測平均、`ν` はその平均の精度の重み、`α` と `β` はそれぞれ逆ガンマ分布の形状と尺度です。`ν > 0`、`α > 1`、`β > 0` が必要です。

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

最初の例では目標値がちょうど平均に等しいので、誤差正則化はゼロになり、Student t の負の対数尤度は `ln(8/3)` です。単位がミリメートルの場合、データのノイズ分散 `β / (α − 1)` と平均の事後分散 `β / (ν (α − 1))` はどちらも 1 平方ミリメートルで、予測分散は 2 平方ミリメートルです。同じ予測密度が異なるパラメータの組み合わせから生じることがあります。実際の応用では予測区間のカバレッジも確認すべきであり、この二つの値だけでモデルがキャリブレーションされているとは判断できません。

## JAX に切り替える、またはプロトタイプで分類ヘッドを置き換える

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` は標本と各プロトタイプの距離に応じて支持を減衰させ、Dempster の規則で融合します。上の出力はすでに質量です。最初の二項が二つのクラスに、最後の項が全体集合に対応します。この配列の末尾軸の長さは `K + 1` で、分類ヘッドの `K` 個の証拠値や、完全なべき集合の `2**K` 個の成分とは意味が異なります。

訓練の間はテンソルのまま扱います。`to_evidence` は単一の標本を Python の浮動小数点数に変換するので、訓練後の解釈や判断に適しています。JAX のコンパイルでは無効な値が `NaN` として伝播するため、データの入口で先に入力を確認してください。[アルゴリズムと出典](../development/validation.md)には、論文、著者のコード、本パッケージの実装範囲がまとめられています。

## クラスラベルがない場合

証拠 C 平均クラスタリング（ECM）は、一つの標本を複数のクラスタからなる集合に割り当てることを許します。二つの初期中心を 0 と 2 に置くと、中間の標本 1 はちょうど二つの中心の平均に位置します。

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

この標本の質量はすべて複合的な焦点要素にあります。最初の列は空集合で、外れ値の部分を表します。`delta` が大きいほど、質量を空集合に渡す代償が高くなります。完全べき集合 ECM は標本ごとに `2**クラスタ数` の値を保存し、クラスタ数が少ない場合に適しています。実際のデータでは複数の初期中心を比較し、`objective` と `converged` を合わせて結果を判断してください。
