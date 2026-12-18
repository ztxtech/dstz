---
title: Python で信念関数 Bel、妥当性関数 Pl、ピグニスティック確率 BetP を計算する
description: 気象観測所が雨に与えた支持は 0.42 なのに、なぜ上界は 0.82 まで届くのか。DSTZ で信念区間を計算して描画し、2 つの予報が衝突するときの融合結果を比べます。
image: assets/rain-bounds.png
---

# 1 つの予報から証拠を読み解く

明日の可能性が「雨」か「雨なし」の 2 つだけだとします。気象観測所は雨に 0.42、雨なしに 0.18 の支持を与え、残りの 0.40 は 2 つのうちどちらかに属するとは分かるものの、どちらかは確定できていません。この最後の部分をどう使えばよいでしょうか。

## まだ区別できない部分をまず残す

すべての可能な状況からなる集合を**識別枠組み**と呼び、Ω と書きます。正の質量を受け取る各集合を**焦点要素**と呼びます。`m(Ω) = 0.40` と書くと、まだ区別できない部分を別に残したことになります。これを 2 つの天気に等分するのは、後で意思決定をするときに選べる手順です。

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` は雨を完全に支持する質量だけを足し、0.42 を得ます。`Pl` は雨を排除しない 0.40 も数えるので、0.82 を得ます。ピグニスティック確率 `BetP` はその 0.40 を等分し、雨に 0.20 を加えます。ここでは `BetP` がちょうど区間の中点にありますが、原子が 3 つ以上になるとそうとは限りません。

[![雨は信念 0.42、妥当性 0.82、ピグニスティック確率 0.62。](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

描画拡張 `python -m pip install -e '.[plot]'` をインストールし、次の 1 行を実行します。

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![上の図は 3 つの焦点要素の質量を、下の図は Bel から Pl までの線分を示し、ひし形は BetP です。](evidence.png)

`figure.savefig("forecast.svg")` でベクター画像を書き出せます。拡張子は `.pdf` や `.png` に変えても構いません。衝突を含む合接の結果を渡すと、図は空集合の質量を示し、BetP を省きます。`Evidence` の値は浮動小数点数で表すので、確定的な証拠には `1.0` と書いてください。

## 2 つの予報が衝突するとき、質量はどこへ行くか {#forecast-conflict}

別の 2 つの情報源をとります。レーダーは雨に質量 0.6、地上局は雨なしに質量 0.3 を与え、双方とも残りの質量を全体集合に与えます。1 対ずつの共通部分をとると、4 項だけです。

[![各セルの面積は二つの情報源の質量の積に等しい。](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| レーダー | 地上局 | 共通部分 | 質量の積 |
| --- | --- | --- | ---: |
| 雨 | 雨なし | 空集合 | 0.18 |
| 雨 | Ω | 雨 | 0.42 |
| Ω | 雨なし | 雨なし | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- Dempster 則は空でない質量を 0.82 で割ります。完全に衝突するときは正規化できる質量がなく、関数は `ValueError` を送出します。
- Yager は衝突した 0.18 を全体集合に与えます。枠組みに雪も含まれるなら、`frame={"rain", "dry", "snow"}` を明示的に渡す必要があります。
- Dubois–Prade は衝突した各ペアをその 2 つの焦点要素の和集合に与えます。枠組みに雪があっても、この衝突ペアは依然として `{rain, dry}` にだけ与えられます。
- 2 情報源の PCR5 は 0.6 と 0.3 の比に従って 0.18 を 0.12 と 0.06 に分け、それぞれ双方に足し戻します。

各報告に焦点要素が千個もあるなら、すべてのペアを列挙しなければならないのでしょうか。[Smets の行列法と高速結合](matrix.md)は同じ予報を使って、共通部分の計算を要素ごとの積に書き換える方法と、結果からこの 0.18 の衝突を復元する方法を示します。

## 2 つの予報が実は同じレーダーから来た場合

同じメッセージが 2 回転送されたとき、独立な証拠としてそのまま融合すると、雨への支持が 0.6 から 0.84 に膨らみます。慎重な合接はまず証拠を単純支持因子に分解し、各因子の小さい方の重みをとります。同じ入力を再度融合しても結果は変わりません。

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

ここでの重み 0.4 は、この因子が全体集合に残す質量を表します。一般に、標準重みは 1 を超えることがあります。現在の実装は、双方が同じ枠組みにあり、全体集合の質量がどちらも厳密に正であることを要求します。慎重な合接は空集合の衝突を保持します。

## 枠組みを変える

予報が天気だけを知っていて、風力をまだ観測していないなら、各天気の原子をすべての風力レベルと組にします。これを**空延長**と呼びます。天気の座標へ射影し直すと、元の分布が復元されます。

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

積の枠組みでは、`Element({("rain", "calm")})` は 1 つの組の原子からなる集合を表します。`Element(("rain", "calm"))` と直接書くと順序付きの置換を表し、意味が異なります。

## 手元に尤度しかない場合

同じ観測の条件付き尤度が、雨の日には 0.6、晴れの日には 0.3 だとします。一般化ベイズ定理は、雨の単点に未正規化の質量 `0.6 × (1 − 0.3) = 0.42` を、空集合に質量 `0.4 × 0.7 = 0.28` を与えます。空でない項を残して正規化すると、雨の単点の質量は `0.42 / 0.72` です。

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

厳密法は不確かな仮説のすべての組合せを列挙します。枠組みが大きいときは直接サンプリングできます。既定では空でない集合だけを抽出し、`normalize=False` を渡すと空集合も度数に数えます。`seed` を固定すると 1 回のサンプリングを再現できますが、サンプリング誤差はなくなりません。

## 区間観測の積分と融合 {#interval-evidence}

予報が可能な降水量の区間 $[l,r]$（単位はミリメートル）を与えるとします。左端点と右端点自体にも不確実性があります。2 つの端点の同時密度を $f(l,r)$ と書き、単位は 1 平方ミリメートル当たりです。$0\leq l\leq r\leq 1$ の三角形の上で、定数密度 2 の積分はちょうど 1 になります。

目標の範囲 $[a,b]$ に対して、信念 `bel` は完全にその中に落ちる区間を足し上げます。下の式は目標が台の内側にあると仮定しています。

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

妥当性関数 `pl` は目標と交わる区間を、共通度関数 `q` は目標全体を覆う区間を足し上げます。同じ予報モデルの下では、2 つの独立な観測を、それぞれ三角形から 1 組の端点を取ることと見なせます。融合では 2 つの区間の共通部分をとります。

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

2 つの観測では、`1/3` の質量が空の共通部分に落ちます。既定では空でない共通部分だけを正規化し、`conflict` は今回の正規化前の衝突量を記録します。完全に衝突するときは `normalize=False` を渡して元の結果を確認できます。

さらに 3 つ目の独立な観測を加えます。3 つの区間に共通の交点があるのは、3 つの左端点がすべて 3 つの右端点より前に並ぶときかつそのときに限り、端点が等しい確率は 0 です。6 つの端点を小さい順に並べたとき、最初の 3 つが異なる観測に由来する確率は $(4/5)(2/4)=2/5$ です。3 つの観測の総衝突を求めるには、各段階で元の質量を保持します。

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

最後の行は、まず最初の 2 つの空でない結果を正規化します。3 つ目を加えるとき、整合の条件付き確率は $(2/5)/(2/3)=3/5$ で、この段階の衝突は $2/5$ です。

ここでは [Smets の実軸上の信念関数](https://doi.org/10.1016/j.ijar.2005.04.001)を使います。`IntervalEvidence` は有限範囲上の滑らかな端点密度に適用されます。単点や対角線全体に集中する質量は別にモデル化する必要があります。数値積分は既定で各次元を 2 区間から始め、7 点 Gauss 公式と 15 点 Kronrod 公式の推定を比べ、差が大きいときは区間を半分に分けます。細い山は標本点の間に落ちる可能性があるので、初期区間数 `panels` を増やして結果が安定するかを確かめてください。

タイムスタンプを扱うときは、まず共通の開始時刻を引いて、経過秒数で端点を表すことを勧めます。積分器は局所座標で区間を分けます。開始点を足し戻すときにオフセットが丸められるなら、隣り合う浮動小数座標での密度を線形補間します。山が隣り合う浮動小数点の間隔より細かいと、コールバック関数でその山を表すのは難しくなります。

次に[焦点要素の構造と数値バックエンド](structure.md)を学ぶか、この予報で[路面状況を推論する](network.md)ことができます。
