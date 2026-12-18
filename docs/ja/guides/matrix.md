# Smets の行列法と高速結合

レーダーは雨を予報し、地上局は晴れを予報する。[二つの予報の共通部分表](evidence.md#forecast-conflict)では 0.18 の衝突を計算した。四つのマスしかなければ、一マスずつ埋めるのが簡単である。二つの報告がそれぞれ 1,024 個の焦点要素を持つと、百万以上のマスを埋めることになる。結果の各項を直接計算できないだろうか。

Smets の方法は問いを変える。各集合 $A$ に対して、まず共通部分が $A$ を**含む**かどうかを問い、次に共通部分が**ちょうど $A$ に等しい**質量を復元する。前の問いは二つの情報源がそれぞれ答えられ、最後に同じ位置の数を掛け合わせる。

## まず照合用の答えを残す

二つの情報源が独立で、同じ時刻・場所の天気を語ると仮定する。レーダーは雨に 0.6、地上局は晴れに 0.3 を与え、残りの質量はそれぞれ全体集合に残す。$R$ を雨、$D$ を晴れ、$\Omega=\{R,D\}$ とする。既定の NumPy バックエンドで各コードを順に実行する。

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

四つの位置は順に空集合、雨、晴れ、全体集合である。`conjunctive_rule` は一対ずつ共通部分を求め、同じ共通部分になる積を足し合わせる。「雨と晴れが出会う」一対だけが共通部分を持たないので、第一項は $0.6\times0.3=0.18$ である。二つの質量ベクトルは同じ `frame` を使わなければならず、そうでないと雨と晴れの位置がずれる。

## なぜ共通度関数にするとそのまま掛け算になるか

[![公共性を行ごとに掛け、反転すると質量 0.18、0.42、0.12、0.28 が得られる。](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

二つの報告が与える候補集合を $B,C$ とする。共通部分に指定の集合 $A$ を含ませるには、双方が $A$ を含む必要がある。

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

一つの報告のうち $A$ を含む焦点要素の質量をすべて足すと、共通度関数 $q(A)$ が得られる。独立性により、各対の焦点要素の同時質量は二つの積になる。したがって、全対にわたる和を分けられる。

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

例えば、レーダーが与える二つの焦点要素はどちらも雨を許すが、地上局では全体集合だけが雨を許す。合接後に雨を許す質量は $1\times0.7=0.7$ で、そこには二種類の天気を許す 0.28 も含まれる。

| 含まれるべき集合 | レーダー $q_1$ | 地上局 $q_2$ | 双方が含む $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| 空集合 | 1 | 1 | 1 |
| 雨 | 1 | 0.7 | 0.7 |
| 晴れ | 0.4 | 1 | 0.4 |
| 全体集合 | 0.4 | 0.7 | 0.28 |

## この表を行列で表す

質量 $m$ を列ベクトルとみなす。行列 $M_q$ の行は問い合わせる集合を表し、列は質量を提供する焦点要素を表す。列の集合が行の集合を含むなら 1、そうでなければ 0 を書く。第二行は雨と全体集合を選び、先ほどの「雨を許す」をちょうど計算する。

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` は行列の各行と質量ベクトルの内積を取る。結合では `q1 * q2` で**要素ごとの積**（Hadamard 積、$\odot$）を計算し、集合ごとに一つの答えを残す。二つの一次元ベクトルの内積 `q1 @ q2` は四項を足し合わせ、得られる 2.38 からはもう雨と晴れを区別できない。

### 共通度関数から質量を復元する

表の下から上へ計算する。全体集合にはより大きな上位集合がないので、質量は 0.28 である。雨だけを支持する質量は $0.7-0.28=0.42$、晴れだけを支持する質量は $0.4-0.28=0.12$ になる。総量 1 からこの三項を引くと、空集合に 0.18 が残る。この段階をメビウス反転と呼ぶ。

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

コードでは $M_qm_{\cap}=q_{\cap}$ を直接解く。`matrix_rule` は変換、掛け算、求解を一回の呼び出しにまとめる。

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

合接はまず衝突を保持する。Dempster 規則で正規化するには、非空質量を非空総量 0.82 で割り、空集合を 0 にする。完全な衝突では非空総量が 0 になり、`ds_rule` は `ValueError` を送出する。

表の第一行に注意する。すべての集合は空集合を含むので、ベクトル変換の $q(\varnothing)$ は**総質量**であり、合接後も 1 のままである。衝突は `raw[0]` で読む。DSTZ のスカラー照会 [`q`](../api/math/func.md#dstz.math.func.q) は非空の焦点要素だけを足すので、この例で空集合を照会すると 0.82 が返る。

### Smets の結合行列はどう対角化されるか

レーダーの報告を固定し、「レーダーとの合接」を表す操作を行列 $S_1$ と書く。Smets はこれを Dempster 特化行列と呼ぶ。地上局が全質量を第 $j$ 集合に与えたなら、合接後その質量はどこへ行くか。第 $j$ 列が答えを与える。式中の $\operatorname{diag}(q_1)$ は $q_1$ の各項を対角線上に置き、他を 0 にする。

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

添字 2 は晴れに対応する。雨だけを支持するレーダーの 0.6 は晴れと交わると空集合へ落ち、残る 0.4 は晴れに残る。地上局は実際に晴れへ 0.3 を与えるので、この列は $0.3\times0.6=0.18$ の衝突に寄与する。

質量座標では、一つの列が質量を複数の位置へ分けられる。共通度関数座標では、$M_q S_1 M_q^{-1}$ は対角線上にだけ値を持つ。第 $j$ 成分は自分の係数 $q_1[j]$ だけを掛けられる。これが要素ごとの積の行列表現である。

## 和集合を取るときはどの行列に替えるか

選言規則は、各対の焦点要素の質量をその和集合に与える。和集合を $A$ の内側に収めるには、双方とも $A$ の内側に収まる必要がある。そこで空集合質量も含む部分集合和 $b$（implicability）に替える。同じ部分集合順序の下で、部分集合和行列 $M_b$ はちょうど $M_q$ の転置になる。

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

今回は四つの対すべての和集合が全体集合になる。衝突を含む入力を替えるときは、$b(A)$ と信念 $\operatorname{Bel}(A)$ を区別する。両者は $m(\varnothing)$ だけ異なる。`powerset_transform(..., domain="implicability")` を使えばこの項を保持できる。

## 高速化はどの段階で省くか

明示的な行列は各係数の確認に便利である。実際に一括計算するとき、`powerset_transform` は行列に繰り返し現れる構造を使い、二進ビットごとに加減算する。レーダーベクトルを例にすると、まず雨のビットを処理し、次に晴れのビットを処理する。各ラウンドでは、そのビットだけが異なる二つの位置を一対にする。

| 段階 | 空集合 | 雨 | 晴れ | 全体集合 |
| --- | ---: | ---: | ---: | ---: |
| 初期質量 | 0 | 0.6 | 0 | 0.4 |
| 雨を含む成分を、雨を含まない対応成分へ加える | 0.6 | 0.6 | 0.4 | 0.4 |
| 晴れを含む成分を、晴れを含まない対応成分へ加える | 1 | 1 | 0.4 | 0.4 |

第二ラウンドが終わると、四つの位置はちょうど `Mq @ left` の結果になる。反転では各対の加算を減算に替える。複数の報告を同時に扱うには、部分集合を最後の次元に置く。下の各報告は一行を占めるので、行列積を確認するときは右側から転置 `Mq.T` を掛ける。

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

$n$ 個の原子があるとき、高速変換一回は $n$ ラウンドを行い、各ラウンドで $2^{n-1}$ 個の位置を更新する。正変換二回、逆変換一回、その間の $2^n$ 回の乗算を合わせて時間は $O(n2^n)$、各ベクトルは $O(2^n)$ の空間を使う。

10 個の原子を例にすると、二つの完全な質量表を対ごとに列挙するには $4^{10}=1\,048\,576$ 対を調べる。数学的な手順で数えると、三回の変換で合計 15,360 回の加減算を行い、二つの共通度関数の間では対応する成分の乗算が 1,024 回だけで済む。実際の時間はバックエンド、配列の読み書き、バッチサイズにも左右される。例えば NumPy 実装では各ラウンドで符号因子も掛ける。冒頭の二つの予報はそれぞれ二つの焦点要素しか持たないので、四回の共通部分を直接求めるのが便利である。

### 練習　三つ目の独立報告が届いたとき

三つ目の情報源が雨に 0.5、全体集合に 0.5 を与える。まず衝突を予測する。元の 0.18 は空集合に残り、元々晴れだけを支持する 0.12 の半分も雨と出会うので、衝突は 0.24 に上がるはずである。最終結果だけが欲しければ、共通度関数空間で掛け続け、最後に一度だけ反転すればよい。

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

ここで `axis=0` は情報源に沿って掛け、全部分集合を保持する。同じ予報を転送すると同じ情報源の支持をもう一度数えるので、この方法を使う前にメッセージの情報源を確認する。

## 周波数が 0 と π のとき何が読み取れるか

部分集合順序 `∅, A, B, AB` をそのまま使う。原点では全質量の符号が同じなので、スペクトル値は 1 になる。
A の周波数を π にすると、A を含む二項の符号が変わる。下の例では A を含む質量が
`0.3 + 0.5 = 0.8` なので、その周波数での値は `0.2 - 0.8 = -0.6` になる。

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

これらの頂点だけで全質量を復元できる。中間周波数の位相も見たいなら、原子順に格子を並べ、各軸を 0 から始めて一周期分を等間隔に取り、2π の重複を省く。`indexing="ij"` は第一軸が A、第二軸が B になることを保証する。

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

原点におけるフーリエ変換の混合偏導関数に $i^{|S|}$ を掛けると、$S$ を含む焦点要素質量の和 $q(S)$ がちょうど得られる。
したがって `powerset_transform(m)` で原点の混合モーメントを一度にすべて計算できる。二つの証拠の Walsh–Hadamard スペクトルを掛けて反転すると対称差が得られる。双方とも A だけを支持するなら、排他的論理和は質量を空集合に置き、同値は全体集合に置く。

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

[Fourier transform of basic probability assignment，式 (22)–(24)、(28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) と [Walsh-Hadamard Transform of Basic Probability Assignment，例 2、命題 8](https://doi.org/10.1007/978-3-032-41960-6_30) を参照。

## インターフェースの選択と原著の読み方

| 手元のデータ | 開始点 |
| --- | --- |
| 焦点要素が少ない辞書 | [一対ずつの共通部分](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule)で衝突を保持する |
| 行列を行ごとに確認したい | [変換行列の構築](functions/math/matrix/const.md)と [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule)を使う |
| 符号化済みの二組のベクトル | [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors)で合接または選言を行う |
| 複数の独立報告から最終質量だけが必要 | [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform)で変換し、情報源に沿って掛けてから一度反転する |

- P. Smets（2002），[The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X)。[著者公開稿](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18)の第 3 節は高速変換を扱い、第 10.1 節の表 11、12 がそれぞれ合接行列と選言行列の対角化を与える。論文の `QfrM` と `BfrM` はここでの $M_q$ と $M_b$ に対応する。
- R. Kennes と P. Smets（UAI 1990），[Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122)。高速変換と [`powerset_transform` の実装](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)を比べ、各ラウンドがどう部分集合を組にするか観察する。
