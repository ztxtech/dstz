---
title: Deng エントロピーの数式と Python による計算 · 証拠理論における不確実性
description: 同じ焦点要素の組を使ってシャノンエントロピー、重み付き Hartley 非特異性、Deng エントロピーを計算し、三つの尺度が候補集合の大きさをどう扱うかを比べ、最大エントロピー分布を導出します。
image: assets/entropy.png
---

# 12 不確実性と情報量

!!! abstract "本章の要点"
    - **問題**：一つの質量関数はどれだけ不確実か。焦点要素ラベルの分散と、焦点要素内部の候補数という二つを同時に表す一つの数が要る。
    - **導きの問い**：焦点要素ラベルの分散と焦点要素内部の候補数は、それぞれどんな量として書けるか。一方をラベルの分散だけを数える項、もう一方を内部の規模だけを数える項にするには、対数の中に何を入れればよいか。内部状態数はいつ部分集合の数で数え、いつ順列の数で数えるか。
    - **方法**：$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$ とし、二つの項を一つの式に足し合わせる。$g(A)$ は利用者が指定する。
    - **境界**：焦点要素は空でなく、質量は正規化され、正の質量をもつ焦点要素について和を取り、対数の底は 2 とする。上限は許される焦点要素の族にも依存する。

**本章の構成**

```mermaid
mindmap
  root((不確実性と情報量))
    12.1 二つの確率問題
      ラベルの分散 H
      内部の規模 N
    12.2 内部状態の数
      非空部分集合を数える
      順序付き事象には順列
    12.3-12.4 最大エントロピーと上限
      質量は状態数に比例
      上限は焦点要素族で変わる
    12.5 分散と温度
      情報量の分散
      温度変換
    境界と代償
      計数の基準を統一する
```

### これまでの復習

最初の十一ユニットでは、証拠を質量関数 $m$ として書きました。質量はいくつかの候補集合（焦点要素）に配分され、各焦点要素の質量の和は 1 です。事象 $A$ を問い合わせるとき、$A$ に完全に含まれる焦点要素の質量を足せば下界 $\operatorname{Bel}(A)$ が、$A$ と交わる焦点要素の質量を足せば上界 $\operatorname{Pl}(A)$ が得られます（第 1 ユニット）。レーダーが雨に 0.6、全体集合に 0.4 を与える場合、雨の下界は 0.6、上界は 1 と読め、地上局は晴れに 0.3、全体集合に 0.7 を与えます。第 4 ユニットでは二つの報告の焦点要素を対ごとに掛け、交差でまとめます。交差が空になる質量を $K=0.6\times0.3=0.18$ と記録し、空でない項をそれぞれ $1-K=0.82$ で割ります。第 7 から第 11 ユニットでは、尤度、規則、関係表、最近傍、ネットワークの出力からそのような表を作ります。

これらの読み取りは、いずれも一つの事象や一組の入力についての計算です。下界と上界は事象ごとに部分集合の表を走査し、衝突質量は対にした後で交差が空になる部分だけを測ります。どれも証拠全体の不確実性を表す一つの数ではありません。質量が複数の焦点要素に散らばっているときは、どの焦点要素に当たったかを当てるのが難しくなります。質量が一つの大きな焦点要素に集中しているときは、その内部のどの候補が当たりかを当てるのが難しくなります。これまで、この二つの不確実性にはそれぞれの定義もなく、一つの式に書き込む方法もありませんでした。焦点要素の内部をいくつの状態で数えるかも定義されていませんでした。

### これまでの限界

- **事象ごとの読み取り**：レーダーが雨に 0.6、全体集合に 0.4 を与えるとき、第 1 ユニットの Bel/Pl からは雨の下界 0.6 と上界 1 しか読めず、事象を一つ読むたびに部分集合の表を走査する必要があります。第 4 ユニットで地上局と統合した後は、空集合の質量が 0.18 です。これらはいずれも証拠全体の不確実性の読み取りではありません。
- **二つの項は逆向き**：すべての質量を $\{甲,乙\}$ に与えると、ラベルの分散は 0、内部の規模は 1 になります。$\{甲\}$ と $\{乙\}$ に 0.5 ずつ分けると、二つの項は 1 と 0 になります（12.1）。二つの項は順位が逆であり、並べて読んでも一つの数は得られません。
- **抽出の対象が違う**：ラベルの分散は焦点要素のラベルを抽出し、内部の規模は焦点要素を引いてからその内部に候補がいくつ残るかを見ます。二つの実験では抽出する対象が違い、一方のより細かい推定から他方を補うことはできません。12.1 の例では二つの尺度の順位が逆になります。
- **内部の数え方がない**：これまでは焦点要素を単なる要素の集合として扱っただけで、大きさ $k$ の焦点要素の内部に区別可能な状態がいくつあるかは定義されていませんでした。12.2 では部分集合の数（$2^k-1$）または順列の数として $g(A)$ に書き込みますが、二つの数え方は違う値を与えます。

### 本ユニットの洞察

- **内部状態の数**：大きさ $k$ の集合には $2^k-1$ 個の空でない部分集合があります。この数を $g(A)$ として $H_g$ の対数の項に書き込むと、第二項の大きさは各焦点要素の $g(A)$ で決まります。
- **二つの項の共存**：$H(m)$ は焦点要素のラベルがどう分布するかを数え、内部の対数の項 $\sum_A m(A)\log_2 g(A)$ は各焦点要素の内部に区別可能な状態がいくつあるかを数えます。$H_g$ に書き込めば二つの項が一つの式で足し合わされ、別に統合関数を選ぶ必要はありません。$N(m)$ は $g(A)=|A|$ としたときの内部の項にすぎず、Deng エントロピーの内部の項とは同じではありません。
- **Deng エントロピー**：$g(A)=2^{|A|}-1$ とします。すべての質量を $\{甲,乙\}$ に与えると $\log_2 3\approx1.585$ ビット、二つの単一要素に分けると $H=1$、$N=0$ となり、二つの項の順位は逆になります。
- **順序のある事象**：代わりに、長さ $k$ の順序のある事象に含まれるすべての空でない部分順列の数 $\sum_{j=1}^k k!/(k-j)!$ を用います。甲、乙、甲乙、乙甲の合計 4 個の内部状態になり、同じ二つの原子から 2 ビットが得られます。
- **最適な分布**：許される焦点要素の族の上で $Z=\sum_A g(A)$、$p_g(A)=g(A)/Z$ とおくと、$H_g$ は $\log_2 Z$ から $m$ と $p_g$ の KL ダイバージェンスを引いたものに等しくなり、最大値は $\log_2 Z$ です。

!!! important "中心の式"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    Deng エントロピーは $g(A)=2^{|A|}-1$、RPS エントロピーは空でない部分順列の数を取ります。

### 境界と代償

- **約束**：正の質量をもつ焦点要素についてのみ和を取ります。シャノンエントロピー、非特異性、順列集合エントロピーは質量 0 の項を自動的に飛ばしますが、`deng_entropy` と `information_var` は入力から質量 0 のプレースホルダ項目を先に取り除く必要があり、そうでなければ `ValueError` を送出します。対数の底は 2、単位はビット、$g(A)$ は利用者が与えます。
- **数え方**：同じ二要素の焦点要素でも、質量がすべてそこに集中するとき、集合で数えれば 1.585 ビット、順列で数えれば 2 ビットです。二つの証拠は同じ数え方のもとでしか比べられません。
- **上限は焦点要素の族に依存**：三つの原子では、集合側の内部状態は合計 19 個、順列側は 117 個で、上限は 4.2479 ビットと 6.8704 ビットです。一つの三要素集合だけを使うと $\log_2 7$ で、集合側の上限 $\log_2 19$ より 1.4406 ビット少なくなります。実際に一部の焦点要素しか現れないときは、許される焦点要素で $Z$ を計算し直します。
- **三つの尺度は重点が異なる**：同じ量の三つの近似ではありません。12.1 の例ではラベルの分散と内部の規模の順位が逆になり、順序のある事象を順列で数えると、同じ二要素の焦点要素のエントロピーが 1.585 ビットから 2 ビットに変わります（12.2）。順列どうしの統合とグラフの焦点要素は次のユニットに残します。

!!! warning "つまずきやすい点"
    部分集合の数や順列の数を取るとエントロピーが変わります。同じ二要素の焦点要素でも、質量がすべてそこに集中するとき、集合で数えれば 1.585 ビット、順列で数えれば 2 ビットです。比べる前に数え方をそろえてください。

## 12.1 二つの異なる確率の問題 {#_1}

二つの尺度はそれぞれ一つの確率実験に対応します。この節ではまず両者を分けます。一方は焦点要素のラベルを抽出し、もう一方は焦点要素を引いてからその内部に候補がいくつ残るかを見ます。焦点要素は空でなく、質量は正規化されていると仮定します。対数の底は 2、単位はビットです。正の質量をもつ焦点要素についてのみ和を取ります。焦点要素のラベルそのものを一回の抽出結果とみなすとき、シャノンエントロピーはラベルの分散を測ります。

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

重み付き Hartley 非特異性は、焦点要素が一つ得られた後に、その中の候補を区別するのに必要な対数の規模を計算します。

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

第一行には焦点要素が一つしかないので $H=0$ です。この焦点要素は二つの原子を含むので $N=\log_2 2=1$ です。第二行では二つの焦点要素が等確率で現れるので $H=1$ です。どの焦点要素も原子を一つしか含まないので $N=0$ です。第三列は次の節の Deng エントロピーです。[Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois と Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![シャノンエントロピーと非特異性は、二要素の焦点要素と二つの単一要素を逆の順位で並べる。](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2 内部構造を式に取り込む {#_2}

二つの項が別々のままだと、証拠を評価するには自分で実験を一つ選ばなければなりません。一つの式に書き込むには、まず内部状態の数がどこから来るかを説明する必要があります。大きさ $k$ の集合には $2^k-1$ 個の空でない部分集合があります。Deng エントロピーはこの数を情報量の定義に入れます。選ぶ内部状態の数を $g(A)$ と表し、下の式を展開すると、先ほどのシャノンの項と、内部状態の数の対数を質量で重み付けたものが見えてきます。ここで内部の項 $\sum_A m(A)\log_2 g(A)$ は $g(A)=|A|$ のとき $N(m)$ に等しくなります。Deng エントロピーは $g(A)=2^{|A|}-1$ を取り、その内部の項は $N(m)$ とは異なります。

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

$g(A)=2^{|A|}-1$ とすると、二要素集合の三つの空でない部分集合は、甲、乙の二つの単一要素と集合そのものです。すべての質量がその集合に集中するとき、Deng エントロピーは $\log_2 3\approx1.585$ ビットです。重複する原子のない順序のある事象で、空でない部分順列をすべて数えると、長さ $k$ の事象は $\sum_{j=1}^k k!/(k-j)!$ 個の状態を与えます。甲、乙、甲乙、乙甲で合計四つになるので、2 ビットです。この選択は、尺度が焦点要素の内部の構造をどう見るかを表します。[Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Chen と Deng の順列集合エントロピー](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3 最大エントロピーのとき、焦点要素の質量は内部状態の数に応じてどう変わるか {#_3}

二つの証拠を比べるほかに、この章にはまだ一つの最適化問題が残っています。焦点要素の族が決まったとき、どの質量分布が最も不確実かという問題です。許される有限の焦点要素の族と正の数 $g(A)$ を固定します。$Z=\sum_A g(A)$ とし、$p_g(A)=g(A)/Z$ とおきます。$g(A)=Zp_g(A)$ を代入し直すと

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

が得られます。ここで

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

です。この KL ダイバージェンスは底が 2 で、非負であり、二つの分布が一致するときだけ 0 になります。したがって最大値は $\log_2 Z$ で、最適な質量は状態数に比例します。二つの原子では、三つの空でない集合の焦点要素の $g$ は順に $1$、$1$、$3$ で $Z=5$、順列の重みは $1$、$1$、$4$、$4$ で $Z=10$ です。したがって集合分布の正規化分母は 5、順列分布の分母は 10 です。[最大順列集合エントロピー](https://arxiv.org/abs/2203.11941) · [一般化情報エントロピーと情報次元に関する Zhan らの研究](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4 一つの焦点要素のエントロピーと、枠組み全体の上限 {#maximum}

前節の最適分布は焦点要素の族がすでに決まっていることを前提としています。焦点要素の族を自由にすると、上限は枠組みの規模の関数になります。三つの原子が一つの焦点要素を作り、質量が 1 だとします。この焦点要素は 7 個の空でない部分集合をもち、Deng エントロピーは $\log_2 7$ です。質量を枠組みの任意の空でない部分集合に配分できるとすると、上限はさらにどれだけ上がるでしょうか。

| 焦点要素の大きさ | 集合の数 × 各集合の状態数 | 順列の数 × 各順列の状態数 |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| 合計 | 19 | 117 |

集合の列は別の方法でも数えられます。焦点要素 $S$ を選び、その中から空でない $T$ を選びます。各原子には三つの行き先があります。$S$ の外、$S$ の中かつ $T$ の外、$T$ の中です。$T$ が空の場合を除くと $3^n-2^n$ が得られます。$S$ の外を $-1$（偽）、$S$ の中かつ $T$ の外を $1$（真）、$T$ の中を $0$（半真）と書くと、[最大 Deng エントロピーの三値符号化](../structure.md)の各行に少なくとも一つの 0 が要る理由が分かります。この制約はここでの数え方の問題から来ており、日常の観測を記録するときは全真または全偽の判断を残してかまいません。

三つの確認方法を比べます。まず表の合計の対数を取り、次に原子の数だけを渡して上限を求め、最後に上限に達する分布を生成して項ごとにエントロピーを計算します。

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

一つの三要素集合だけを使うと、集合側の上限より約 1.44 ビット少なくなります。[max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) と [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) を対照し、どちらが冪の差を使い、どちらが長さで再帰するかを見てください。実際に表の一部の焦点要素しか現れないなら、許される焦点要素で $Z$ を計算し直します。

## 12.5 情報量の分散と温度変換 {#temperature}

Deng エントロピーは、各焦点要素の情報量を質量で重み付けた平均です。同じ平均は、項ごとの値が大きく違っても得られます。A と AB がそれぞれ半分の質量をもつとします。空でない部分集合の数で均等に割ると、A の単位質量は $1/2$、AB は $1/6$ です。両者の負の対数を取ると、情報量の差は $\log_2 3$ ビットになります。等しい重みのとき、情報量の分散はちょうどこの差の二乗を四で割ったものです。

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` は、各内部状態の質量をまず $t$ 乗し、次に状態数を掛けて正規化します。したがってこの例では

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

$t=2$ のとき、二つの焦点要素の質量はそれぞれ 0.75 と 0.25 で、単位質量の比は $0.75/(0.25/3)=9$ です。情報量の分散は $0.75\times0.25\times(\log_2 9)^2\approx1.8841$ です。$t=0$ のとき、四つの内部の選択は等しく重み付けされ、情報量の分散は 0 に下がります。先ほどの二つの原子の枠組み全体の最大エントロピー分布を復元するには、単一要素の焦点要素 $\{B\}$ も加える必要があります。それを正の質量で入力に加えてから 0 乗してみてください。[温度変換の論文](https://doi.org/10.1016/j.physa.2026.131662) · [情報量の分散のソース](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6 演習：最大エントロピーを求めてから順序を忘れると何が得られるか {#forget-order}

内部状態をどう数えるかが $g(A)$ を決め、上の上限も決めます。順序のある分布を集合に射影し直すことは、二つの数え方が同じ数を与えるかどうかの確認になります。二つの原子に戻ります。先ほどの `ordered_max` の各順列を集合に変換します。二つの順序が同じ集合に変換されるときは、まず両者の質量を足してから Deng エントロピーを計算します。結果は `unordered_max` のエントロピーに等しくなると予想しますか。

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**解答。** 二つの順序を合わせると内部状態は四つあり、統合後は二要素集合が $8/10$ を占めます。直接集合で数えると、それは $3/5$ しか占めません。差の 0.1320 ビットが、射影した分布の集合側の最適分布に対する KL ダイバージェンスにちょうど一致します。この考えをグラフに広げるには、まず頂点ラベルを区別するか、辺に方向があるか、同型グラフを統合するかを決める必要があります。決め方によって $g(A)$ が変わります。

[情報量の使い方](../functions/math/stat/moment.md)から [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) と [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) に進み、内部状態の数え方を比べてください。続いて [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) を読み、事象生成器がどう重みを決めるかを確かめてください。

シャノンエントロピー、非特異性、Deng エントロピー、RPS エントロピーはここで比べられますが、互いに代わりにはなれません。残る問題は焦点要素そのものにあります。集合の数え方は依然として焦点要素を集合として扱っており、要素には順序もつながりもありません。順列の数え方は内部状態とエントロピーにだけ使い、順列どうしの統合とグラフの焦点要素は次のユニットに残します。

## 12.7 関連リソース {#resources}

- **公開講座**　[MIT 6.441 情報理論の講義ノート](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/)の第 1 章はエントロピーからダイバージェンスまで扱います。2.1 節の不等式を読んだら、最大エントロピーの導出に戻り、等号が成り立つ条件を見つけてください。
- **無料の教科書**　MacKay の [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) の第 2 章は確率から始まります。冒頭の二つの証拠を二つの情報源とみなし、一回の抽出で得られる焦点要素ラベルを記録するのにそれぞれ何ビット要るか考えてみてください。
- **教科書**　[Cover と Thomas の情報理論の教科書](https://doi.org/10.1002/047174882X.ch2)の第 2 章「エントロピー、相対エントロピー、相互情報量」を読んでください。まず質量に従って焦点要素を一つ引き、次にその内部状態から等確率で一つ引きます。エントロピーの連鎖律で導出し、二回の抽出がそれぞれ $H_g$ のどの項に対応するかを見てください。
- **Python で再計算**　[SciPy の `entropy`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) で最後の問題を確認します。二つの分布を甲、乙、甲乙の順に並べ、射影した分布を先に、最大エントロピー分布を次に渡します。`base=2` を指定すると、結果の単位はビットになります。

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8 参考文献（References） {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[次のユニット　集合から順列とグラフ集合へ](graphset.md) · [学習ロードマップ](index.md)
