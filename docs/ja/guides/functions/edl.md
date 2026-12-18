# 分類モデルと回帰モデルを学習する

[`dstz.edl` の API](../../api/edl.md)

## 分類確率と各クラスを直接支持する証拠を区別する {#usage-dstz.edl.Opinion}

[`Opinion` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.Opinion)

分類結果を報告するとき、予測確率と、どのクラスにも割り当てられていない質量を一緒に示せる。
例では、第 1 クラスが直接得る質量は 0.5 で、残り 0.5 は全体集合に残る。
2 クラスがこの質量を均等に分け合うと、第 1 クラスの予測確率は 0.75 になる。

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## 1 回の観測に対する予測標準偏差を計算する {#usage-dstz.edl.Prediction}

[`Prediction` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.Prediction)

次の観測の変動幅を報告するときは、2 つの分散を足してから平方根をとる。
例の予測平均は 5、ノイズ分散は 2、平均の事後分散は 1 なので、予測標準偏差は約 1.732 になる。
平均そのものの標準偏差だけに関心がある場合は、後ろの項だけの平方根をとる。

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## 分類ヘッドの証拠を予測確率に変換する {#usage-dstz.edl.dirichlet}

[`dirichlet` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.dirichlet)

学習時のクラス順に非負の証拠を並べ、数値の大きさを保つ。先に合計を 1 にスケーリングしない。
例では第 1 クラスだけが 2 の証拠を得たが、両クラスが一様事前分布を共有するため、
第 2 クラスの予測確率も 0.25 のままである。1 つのクラスを選ぶときは確率最大の列を取り、
同じ順序でラベルを参照する。

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## 天気の分類結果を証拠融合ルールに渡す {#usage-dstz.edl.to_evidence}

[`to_evidence` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.to_evidence)

バッチから 1 つの予測を取り出し、出力列の順に降雨と無雨のラベルを入れる。
例で参照した 0.5 は 2 つのラベルからなる全体集合に属し、まだ半分の質量が 2 つの天気を
区別できないことを表す。別の気象観測所の結果と融合する前に、双方が同じラベル集合を
使っているか確認する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## 同じサンプルの異なるビューの証拠を統合する {#usage-dstz.edl.fuse_views}

[`fuse_views` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.fuse_views)

同じサンプルの各ビューを行に並べ、同じ列が常に同じクラスに対応することを確かめる。
例では 2 つのビューが第 1 クラスに 2 の証拠を与え、融合すると 6 になる。
第 2 ビューだけが支持するもう一方のクラスは 1 になる。
これらの数は 1 を超え得る。確率を報告するときは融合結果を `dirichlet` に渡す。

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## 証拠 0 のサンプルで分類損失を確認する {#usage-dstz.edl.classification_loss}

[`classification_loss` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.classification_loss)

2 クラス分類の学習をデバッグするときは、最初に証拠 0 と第 1 クラスの one-hot ラベルを使い、
正則化重みを 0 に保つ。既定の二乗誤差は確率の分散を含み、0.6667 を返す。
対数損失では真クラスの確率が半分になり、0.6931 に対応する。
学習エポック間で損失を比較するときは計算方法を固定する。
NumPy で `kind="digamma"` や非ゼロの `kl_weight` を試す前に、リポジトリルートで
`python -m pip install -e '.[edl]'` を実行して SciPy をインストールする。

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## マルチビュー学習における各損失項の合計を確認する {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.multiview_loss)

例は NumPy で digamma 関数を計算する。リポジトリルートで
`python -m pip install -e '.[edl]'` を実行して SciPy をインストールする。
同じサンプルの複数ビューは 1 つの one-hot ラベルを共有するので、ラベルにビューの次元を
追加する必要はない。例では 2 つのビューがどちらも証拠 0 で、それぞれ損失 1 を生じ、
融合結果がさらに 1 を寄与して合計は 3 になる。学習でバッチ平均が必要な場合は、
返された結果をサンプルについて平均する。

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## 回帰ヘッドの生スコアを有効なパラメータに変換する {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.nig_parameters)

ネットワークの最終層は各対象について 4 つの実数を出力する。この 4 列をまとめて変換に渡す。
例では第 1 列の平均 2 を保持する。後ろの 3 列はすべて 0 を入力するので、変換後の
形状パラメータは約 1.6931、精度重みと尺度は約 0.6931 になる。
予測分散と学習損失を計算するときは同じパラメータを共有し、二重変換を避ける。

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## 観測ノイズと平均の不確実性を分けて確認する {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.regression_prediction)

2 つの回帰モデルを比較するときは、同じ単位の対象と変換済みの 4 列パラメータを使って
2 つの分散を別々に確認する。例の 1.0 は平均の事後分散だけを表し、データノイズはさらに
2.0 を寄与する。1 回の観測の予測誤差範囲を評価するには、合計 3.0 の予測分散を使う。

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## 回帰予測が対象値に一致したときの損失を確認する {#usage-dstz.edl.regression_loss}

[`regression_loss` · 仕組みと引数を見る](../../api/edl.md#dstz.edl.regression_loss)

例は NumPy で対数ガンマ関数を計算する。リポジトリルートで
`python -m pip install -e '.[edl]'` を実行して SciPy をインストールする。
パラメータの組ごとに対象値を 1 つ用意し、まず対象値を予測平均にちょうど一致させる。
例では残差が 0 なので証拠ペナルティは消えるが、予測分布には幅があり、
負の対数尤度は 0.9808 になる。正則化係数の効果を見るには、対象値を 1 に変えて、
係数を 0 にした場合と既定値の場合を比較する。

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 回帰パラメータの列順と値の誤りを調べる {#usage-dstz.edl._nig_components}

[`_nig_components` · 仕組みと引数を見る](../../api/edl.md#dstz.edl._nig_components)

外部モデルを組み込むときは、まず変換済みパラメータを 1 行取り、第 3 列に形状パラメータが
入っているか確認する。例で分割した第 3 成分は 2 で、分散計算時に 1 より大きい必要がある
条件を満たす。この列がまだネットワークの生スコアなら、まず nig_parameters で行全体を変換する。

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
