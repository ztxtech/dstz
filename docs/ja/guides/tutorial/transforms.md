# 2　質量、共通度と反転

!!! abstract "章の要点"
    - **問題**：質量から累積した界または上集合和が与えられたとき、各集合に独立に配分された質量をどう復元し、二つの証拠の合接を項ごとの演算に変えるか。
    - **誘導**：部分集合和は交集合によって項ごとに分解しない。どの量の組にすれば合接が項ごとの掛け算になるのか。また、この新しい座標と元の質量はどう相互に換算するのか。
    - **方法**：Möbius 反転で界から質量へ戻り、共通度関数で質量から上集合和へ戻る。合接は $Q$ 上で項ごとに掛けてから反転する。
    - **境界**：標準展開式は $m(\varnothing)=0$ を前提とし、空集合を含む質量は 2.5 節で扱う。換算は依然として $2^n$ 項を走査する。

**章の構成**

```mermaid
mindmap
  root((質量、共通度関数と反転))
    2.1 部分集合を上集合に変える
      共通度関数は項ごとに掛ける
      合接が掛け算になる
    2.2 Pl と Q の差
      交わりと包含
      差の最大は 1
    2.3 結合行列
      二つの行列を列ごとに照合する
    2.4 反転による検査
      負の質量の判定
      単調性だけでは足りない
    2.5 空集合を含む二つの約束
      総質量と非空の二つの見方
    境界と代償
      空集合の約束
      走査規模
```

### 前回の復習

第 1 単元は各記録を相容れる天気の組に向け、同じ集合に写る記録の確率を足して質量を得た：0.42 は $\{雨\}$、0.18 は $\{晴\}$、0.40 は $\{雨,晴\}$ に入る。事象を問い合わせるとき、完全に事象の内側にある焦点要素の質量を足すと信念関数の値を、事象と交わる焦点要素の質量を足すと妥当性関数の値を得る。そこで降雨の下界と上界は $\operatorname{Bel}(雨)=0.42$、$\operatorname{Pl}(雨)=0.82$ と読める。

これらの界はどちらも質量表全体から項ごとに累積しており、界を一つ読むたびに焦点要素を走査する。累積した界からは、ある集合が自身にどれだけ配分されたかは見えない。界から質量へ戻るにはもう一度反転が必要で、二つの証拠を合わせるときはさらに交わりを対ごとに求める必要があり、対の数は焦点要素数の二乗で増える。本章が答えるのは、これらの界から各集合に独立に配分された質量を反転できるのか、また二つの証拠の合接を項ごとの演算に変えるような別の量の組に切り替えられるのか、である。

### これまでの限界

二元枠 $\Omega=\{a,b\}$ を例にすると、四つの集合の質量、二つの界、共通度関数は一つの表になる：

| 事象 | 質量 $m$ | 信念関数 Bel | 妥当性関数 Pl | 共通度関数 $Q$ |
| --- | ---: | ---: | ---: | ---: |
| 空集合 | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **単一要素以外の質量は反転が必要**：表の Bel 列は 0、0.4、0.1、1 だけで、単一要素はこの例では Bel から直接読める。しかし $\{a,b\}$ 自身がどれだけ得たかは、$\operatorname{Bel}(\{a,b\})=1$ から二つの単一要素を引いて初めて 0.5 と分かる。
- **項ごとの累積の規模**：原子三つで非空部分集合が 7 個のとき、$3^3-2^3=19$ 組の足し引きが必要になる。
- **原子数の増加**：原子四つで 65 組、八つで 6305 組、二十個で約 $3.5\times10^{9}$ 組になる。
- **単調性は非負質量を保証しない**：2.4 節では単一要素の下界がすべて 0、二元集合の下界が 0.6、全体集合の下界が 1 のとき、逆算した全体集合質量は $1-3\times0.6=-0.8$ になる。
- **対応付けは残る**：二つの証拠を合わせるには対ごとに交わりを求める必要があり、焦点要素数がそれぞれ $p,q$ なら対の数は $pq$ で、同じ規模なら二乗になる（第 4 単元）。

### 本単元の洞察

- **Möbius 反転**：$\operatorname{Bel}(A)$ からすべての非空真部分集合の質量を引き、残りが $m(A)$ である。集合の大きさの昇順に計算する。
- **再帰が閉じる**：$A$ の真部分集合はどれも $A$ より小さいので、各段階は計算済みの項だけを使い、反転の結果は一意に定まる。
- **共通度関数**：$Q(A)=\sum_{B\supseteq A}m(B)$ は和を上集合和に変える。合接は項ごとの掛け算の後に反転すればよい。
- **上集合を取る理由**：交集合が $A$ を含むことは、双方がそれぞれ $A$ を含むことと同値である。部分集合和では同じ結論にならない。

!!! important "核心公式"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### 境界と代償

- **反転の前提**：標準展開式は空集合の項がゼロであることを前提とする。$m(\varnothing)$ を復元するには 2.5 節のように総質量を与え、衝突質量が空集合に残る場合は二つの約束に従って $Q(\varnothing)$ をそれぞれ扱う。
- **部分集合走査の代償**：三つの表現の換算は依然として $2^n$ 項を走査し、$n$ 個の原子に $O(n2^n)$ 回の演算が必要になる。2.5 節の高速変換でも項数は減らない。
- **入力は与件**：反転は質量表が後続のメッセージで変わらないと仮定する。有限な枠では界と質量は反転で互いに換算できるが、有効な質量関数を得るには端点が正しく Möbius 係数が非負であることも要る（2.4 節）。
- **判別を先に**：2.4 節の負値の例は単調性では足りないことを示す。まず Möbius 係数が非負であることを確かめる。

!!! warning "陥りやすい誤り"
    2.4 節の下界は単調だが逆算すると $-0.8$ になる。$m(\varnothing)=0$ を衝突を含む質量表に代入すると $Q(\varnothing)$ を誤って計算する。

## 2.1　部分集合を上集合に変える {#_1}

反転は質量を与えるが、結合はなお対ごとに交わりを求める必要がある。部分集合和は交わりによって項ごとに分解しない。交わりが $A$ の内側に落ちるには、どちらか一方が単独で $A$ の内側にある必要はないからである。共通度関数が問うのは「$A$ を完全に含む候補集合にどれだけの質量が与えられたか」である。和に現れる焦点要素を $B$ と書く。

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

単一要素を問うとき、「交わる」と「含む」は同じである。二つの原子を問うとき、Pl は少なくとも一つが現れることを要求し、$Q$ は両方が現れることを要求する。独立な情報源の正規化前合接では、二つの候補集合の交わりが $A$ を含むことは、双方がそれぞれ $A$ を含むこととちょうど同じである。そこで二つの共通度関数を項ごとに掛け、それから一度反転すればよい。

[![Bel は {a} の部分集合を和する。Q は {a} の上集合を和する。二つの和は 0.4 と 0.9 である。](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

ベクトルの添字は二進順に並ぶ。最下位ビットが a、二桁目が b なので、添字 3 は全体集合を表す。最後の行は、二つの質量表が同じで互いに独立な証拠の正規化前合接を正確に計算している。単一要素 a を例にすると、交わりが a を含む質量は $0.9^2=0.81$ で、交わりが全体集合となる $0.5^2=0.25$ を引くと $0.56$ になる。互いに排反な単一要素の組合せは二つとも $0.4\times0.1$ を寄与するので、空集合質量は 0.08 である。二つのメッセージが同じ情報源を共有する場合は[重複した証拠](conflict.md)を見よ。

## 2.2　ウォームアップ　一つの事象の Pl と共通度はどれだけ離れ得るか {#pl}

Bel、Pl、$Q$ はいずれも質量から累積され、和の条件がわずかに違うだけである。Bel は焦点要素が完全に $A$ の内側にあることを、Pl は焦点要素が $A$ と交わることを要求し（この二つの界の差は $A$ の外の原子を含む焦点要素から生じる）、$Q$ は焦点要素が $A$ を含むことを要求する（Pl との差は $A$ の一部だけを覆う焦点要素から生じる）。非空の事象 $A$ について、Pl と $Q$ の差は最大どれだけになるか。三つの原子を a、b、c の順に並べ、二つの焦点要素 {a,b} と {a,c} に質量 0.3 と 0.7 を割り当てる。$A=\{b,c\}$ とする。各焦点要素 $B$ について $B\subseteq A$、$B\cap A\ne\varnothing$、$B\supseteq A$ を順に確認し、それに従って Bel、Pl、$Q$ を計算する。

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**解答。** 二つの焦点要素はともに事象 $A$ の外にある a を含むので $\operatorname{Bel}(A)=0$。それぞれ b と c を通じて $A$ と交わるので $\operatorname{Pl}(A)=0.3+0.7=1$。二つの焦点要素はともに $A$ の要素の一つを欠くので $Q(A)=0$。この例では $A=\{b,c\}$ が非空で、Pl と $Q$ の差は最大値 1 に達する。$A=\varnothing$ のときは 2.5 節の約束に従って別に計算する。

さらに、すべての質量を {b,c} に与えるメッセージを加え、合接と選言をそれぞれ試す。前者は交わりを残し、後者は和集合を残す。二つの集合の和集合がある集合の内側に落ちるには、両方がその内側に落ちる必要がある。したがって選言で掛けるのは部分集合和（`implicability`）、すなわち $I(A)=\sum_{B\subseteq A}m(B)$ である。これは空集合の項も数えており、$m(\varnothing)=0$ のときだけ Bel と一致する。

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

最初の行の二項はそれぞれ b と c に与えられる。二行目はどの焦点要素から始めても、和集合が全体集合になる。`extra` の質量を単一要素 b に移した場合、合接後に空集合に落ちるのはどれだけか。{a,c} だけがそれと交わらないので、衝突は 0.7 である。

## 2.3　Smets の二つの結合行列を再計算する {#smets-table}

合接を $Q$ 上の項ごとの掛け算として書くには、外部の照合が必要である。以下では二つの結合行列を列ごとに再計算する。合接行列の対角線は項ごとに $Q$ に等しく、選言行列の対角線は項ごとに部分集合和に等しくなるはずである。元のデータは [Smets の行列論文](https://doi.org/10.1016/S0888-613X%2802%2900066-X) から取り、[著者稿の第 10 節の表 10](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18) の二つの行列と照合する。合接行列 $S$ の最後の列は選言行列 $G$ の最初の列と同じである。行番号の昇順でこの列を `published` に保存し、第一の証拠の質量ベクトルとする。八つの位置は順に空集合、a、b、ab、c、ac、bc、abc で、bc は集合 {b,c} の略記である。

なぜこの二列を読むのか。行列の第 $j$ 列は、第二の証拠がすべての質量を第 $j$ 集合に置いたときの結合結果を与える。任意の集合は全体集合と交わっても空集合と和を取っても自身になる。単位行列の八行を順に第二の証拠として使えば、八組の結果を一度に計算できる。配列インターフェースは一行ごとに一組を出力するので、転置すれば原文と列ごとに照合できる。

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**第七列の手計算。** 添字 6 は bc に対応する。合接で bc に残る質量は bc と abc から来て、$0.13+0.02=0.15$ で、$Q(bc)$ に等しい。選言で bc に残る質量は空集合、b、c、bc から来て、$0.10+0.20+0.27+0.13=0.70$ である。空集合の 0.10 を除いて初めて $\operatorname{Bel}(bc)=0.60$ になる。bc と交わる質量には ab、ac、abc も数える必要があるので、$\operatorname{Pl}(bc)=0.85$ である。

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

最後の二つの確認は、bc についての推論をすべての集合に適用したものである。原文の表 11、12 に進むか、[行列法と高速結合](../matrix.md) と [combine_vectors ソース](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) を照合し、合接と選言が異なる変換方向を選ぶ行を見つける。

## 2.4　表を逆から検査する {#_2}

反転にはもう一つの使い方がある。ある組の下界が与えられたとき、逆算した質量に負の値があれば、その数値群はどの非負の配分からも生じ得ない。A、B、C の三つの単一要素の下界をすべてゼロ、任意の二つを合わせた下界を 0.6、全体集合の下界を 1 とする。この下界の組は集合が大きくなるにつれて単調だが、非負の質量から生成できるだろうか。

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**解答。** 三つの二元集合がそれぞれ 0.6 を必要とするので、全体集合に残るのは $1-3\times0.6=-0.8$ だけである。単調性だけでは表が質量関数で表せることを保証できない。有限な枠の上では、端点が正しく Möbius 係数がすべて非負であるときに初めて正規化された信念関数が得られる。さらに単一要素の下界を 0.2 に変えても、各二元集合が独占的に 0.2 を必要とし、全体集合はなお 0.2 足りない。

## 2.5　空集合を含む二つの約束 {#_3}

反転の展開式は $m(\varnothing)=0$ を前提とするが、実際のデータでは空集合が衝突質量を帯びることが多い。空集合の項をどの約束で計算するかを先に明らかにする必要がある。ベクトルインターフェースの `powerset_transform` はすべての項を保持するので、$Q(\varnothing)$ は総質量に等しい。DSTZ の疎な [q](../../api/math/func.md#dstz.math.func.q) は非空の焦点要素だけを累積する。下の例で両者の差はまさに衝突である。`belief_transform` は与えられた総質量を使って空集合の項を復元し、総質量の既定値は 1 である。総質量が 1 でないときは `total_mass=` で渡す。

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

[belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) から [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) をたどる。各回は二進の一桁だけを扱い、順方向に足し、逆方向に引く。$n$ 個の原子には $O(n2^n)$ 回の演算が必要で、$2^n$ 個の数も保存する。焦点要素が少なければ疎な表を直接走査できる。[Chateauneuf と Jaffray、選集第 19 章](https://doi.org/10.1007/978-3-540-44792-4_19) · [高速変換の原文](https://arxiv.org/abs/1304.1122)

未解決なのは規模と前提である。三つの表現の換算はなお $2^n$ 項の上で項ごとに行い、空集合の項はなお所属する約束に従って別に扱う必要がある。これらの結論はすべて証拠がすでに与えられていると仮定している。新しいメッセージが届いた後で質量をどう更新するかは、次の章が引き継ぐ問題である。

## 2.6　関連資料 {#resources}

[BFAS ソフトウェア一覧](https://www.bfasociety.org/#software) は複数の信念関数実装を挙げている。その TBM ツールボックスで表 10 を再計算する前に、空集合の位置、部分集合の順序、行と列の方向を合わせておく。

## 2.7　参考文献 {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[次の単元　事象を知った後で](conditioning.md) · [学習ロードマップ](index.md)
