# 16　ヒントモデル、認識論理、監査

!!! abstract "章の要点"
    - **問題**：読みと答え集合の対応は機器状態に依存する。この仮定付きの対応を質量として登録するにはどうするか。
    - **誘導**：ある機器仮説の下で、読みはどの答え集合に対応するか。北区画にいると分かることから具体的な拠点が分かると言えるか。同一起源の証憑を二つの独立な証拠として扱うと、監査リスクは過大評価されるか過小評価されるか。
    - **方法**：（仮説、確率、両立する答え集合）の三つ組で登録し、同じ答え集合ごとに確率を足す。認識論理は $\operatorname{Bel}(E)=P(K(E))$ と書く。
    - **境界**：状態確率と両立関係はどちらも別に登録する。情報源の重複除去は名称で行うので、同一起源の改名は見つけられない。

**章の構成**

```mermaid
mindmap
  root((ヒントモデルと監査))
    16.1 ヒントモデル
      仮説に両立関係を対応付ける
      回答集合ごとに足し合わせる
    16.2 認識論理
      A または B を知る
      どちらであるかを知る
    16.3 監査リスク
      独立した証憑を掛ける
      写しは一度だけ数える
    境界と代償
      登録は追加の仮定
      同名のときだけ重複除去する
```

### 前回の復習

第 1 単元は各記録を多値写像 $\Gamma$ で候補集合へ対応させ、同じ集合に対応する記録の確率を足して質量 $m(B)=P\{s:\Gamma(s)=B\}$ を得た。完全に事象の内側に入る質量を足して下界を、事象と交わる質量を足して上界を求め、雨の記録は 0.42 と 0.82 と読まれた。第 4 単元は二つの報告を一対ずつ掛け、共通部分ごとにまとめ、非空項を $1-K$ で割った。第 15 単元は二台の機器の観測を、同じ潜在乱数 $U\in\{1,2,3,4\}$ の四つの等確率値として書いた。A を観測すると両立する 1、2、3 だけを残して等確率に正規化し、$\operatorname{Bel}(\{新\})=2/3$、$\operatorname{Pl}(\{新\})=1$ を得た。

これらの計算はすべて、読みを直接ラベルとして扱った。どの集合を読んだかによってその集合に質量を記録し、読みと答え集合の対応はあらかじめ与えられていた。第 15 単元は、読んだものがそのまま真の行き先だと仮定した。読みが機器を通るときは、機器が正常か停滞かによって同じ読みが異なる答え集合に対応し得るが、停滞側の確率を表に置く場所がなかった。これまでの Bel と Pl は質量を足すだけで、その質量が何通りの証憑から来たかを問わなかった。本章ではまず機器状態と両立関係をヒントモデルとして登録し、続いて監査での情報源の重複を扱う。

### これまでの限界

- **読みを証拠とする**：第 1 から 15 単元では、ラベルが指す集合に質量を記録し（第 1 単元の多値写像と第 4 単元の一対ごとの共通部分）、読みと状態の対応を既知のみなした。
- **0.2 に置き場がない**：北区画を読んだとき、正常と停滞の確率は 0.8 と 0.2 である。読みをそのまま $\{A,B\}$ の質量 1 と記録すると、$\operatorname{Bel}(\text{北区画})$ は 0.8 から 1 に上がり、停滞の 0.2 に別の場所がない。
- **二種類の「知る」を混同する**：0.8 を $\{A,B\}$ に記録すると $\operatorname{Bel}(\{A,B\})=0.8$ だが $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$ である。0.8 を A、B にそれぞれ 0.4 に分けると $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$ になるが、$\operatorname{Bel}(\{A,B\})$ は 0.8 のままである。$\operatorname{Bel}(\{A,B\})$ だけを見てこの二つの登録を区別できず、「$\{A,B\}$ の中にあると確定できる」と「どちらであるか確定できる」を分けるには $K(E)$ が要る。
- **出所を問わない**：$\operatorname{Bel}$ と $\operatorname{Pl}$ は質量を足すだけである。二つの証憑が同一起源なら、同じ 0.2 を二回掛けるとリスクが 0.2 から 0.04 に下がるが、根拠がない。

### 本単元の洞察

- **登録**：ヒントモデル（16.1）は一つの証拠を、確率付きの仮説の集まりとして書き、各仮説に許される答え集合へ対応させる両立関係 $\Gamma$ を付ける。
- **質量は和から得る**：質量はもはや登録の原始量ではなく、同じ答え集合に対応する仮説確率の和である。正常 0.8 は $\{A,B\}$ に、停滞 0.2 は $\{A,B,C\}$ に対応する。まず読みによって登録する状態が決まり、登録後は両立する答え集合ごとに質量を集計する。読みに対応する集合をそのまま焦点要素とはみなさない。
- **読み方**：$K(E)=\{s:\Gamma(s)\subseteq E\}$ は $E$ を確定できる仮説の集合なので、$\operatorname{Bel}(E)=P(K(E))$ である。$\Gamma(\text{正常})=\{A,B\}$ は北区画に含まれるので $\operatorname{Bel}(\text{北区画})=0.8$、$\{A\}$ にも $\{B\}$ にも含まれないので $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$ になる。
- **登録時の細分**：16.2 で北区画の 0.8 をすべて A に割り当てると、`bel(a)` は 0 から 0.8 に上がる。この増加はすべて登録時の追加仮定から生じる。
- **監査**：質量の出所だけを見て $\Gamma$ はたどらない。二つの独立な証憑がそれぞれ全体集合に 0.2 を残すなら、共通部分を取った後も両立する部分は $0.2\times0.2=0.04$ である。写しは出所が重なり一度だけ数えるので、指標は 0.2 のままである（16.3）。

!!! important "中心式"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### 境界と代償

- **登録の負担**：0.8 を計算するには、各状態がどれだけの割合を占めるかだけでなく、各状態がどの答えを許すかも与えなければならない。状態確率だけでは足りない（16.1）。
- **どれも仮定である**：北区画の 0.8 を強制的に個々の拠点へ細分する形に替えても、$\operatorname{Bel}(\text{北区画})$ は二つの登録で 0.8 のままだが、$\operatorname{Bel}(A)$ は 0 から 0.8 に変わる（16.2）。
- **出所**：16.3 の重複除去は情報源の名称で行い、同名なら同じ情報源とみなす。名称が違っても実は同一起源の証憑、例えば受領書を写した棚卸表は、なお人手で追跡する必要がある。
- **規模**：機器を一台ずつ増やすと状態と答え集合が組み合わさり、焦点要素は変数の数に応じて急速に増える。次章は階層仮説でこの増加を圧縮する。

!!! warning "陥りやすい誤り"
    読みの「北区画」をそのまま拠点の証拠とみなすことは、機器が正常だと先に決めることに等しい。$\operatorname{Bel}(\text{北区画})$ は 0.8 から 1 に上がる。停滞の質量 0.2 には表の中で置き場所が必要である。
## 16.1　機器状態から拠点集合の質量を導く {#_1}

二つの機器状態はそれぞれ一つの答え集合を与える。次に、各両立関係がどれだけの質量を占め、その質量を最終的にどの集合へ記録するかを決める。Kohlas と Monney のヒントモデルは、確率付きの仮説の集まりと両立関係で証拠を表す。ここでは正常なら A、B だけが残り、停滞なら三つの拠点すべてが可能になる。同じ答え集合に対応する状態確率を足すと、基本信念割当が得られる。[選集第 26 章](https://doi.org/10.1007/978-3-540-44792-4_26)

[![正常なスキャナーは A または B を許す。停滞したスキャナーは C も許す。](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　A または B と知ることから、どちらかと知れるか {#knowledge}

$\{A,B\}$ 上の 0.8 という質量だけでは、A か B のどちらかが確定しているかを示せない。質量を状態へ戻して初めて見える。状態 $s$ が許す答え集合を $\Gamma(s)$ と書く。この有限モデルでは、$K(E)=\{s:\Gamma(s)\subseteq E\}$ が事象 $E$ が成り立つと確定できる全状態を表し、したがって $\operatorname{Bel}(E)=P(K(E))$ である。正常状態では $\{A,B\}$ 全体が北区画に入るが、単点集合 $\{A\}$ にも $\{B\}$ にも含まれない。停滞状態では C も許すので、どちらの状態でも具体的な拠点を確定できない。[選集第 17 章](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

したがって、「北区画にいる」と確定できる状態の確率は 0.8、「A にいる」または「B にいる」と確定できる状態の確率はいずれも 0 である。登録時に「北区画」の項だけを強制的に単一拠点へ細分する、例えば北区画の 0.8 をすべて A に割り当てて全体集合の 0.2 を残すと、再計算した `bel(a, report)` は 0 から 0.8 に上がる。0.8 を A、B の各 0.4 に分けることもでき、このとき `bel(a)` と `bel(b)` はどちらも 0.4 に上がる。この変化も登録時に新たに加えた細分仮定から生じる。[選集第 6 章](https://doi.org/10.1007/978-3-540-44792-4_6) · [第 13 章](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　二つの証憑がある監査リスク {#audit}

$\operatorname{Bel}$ と $\operatorname{Pl}$ は質量を足すだけで、質量が何通りの文書から来たかは問わない。二つの証憑が同一起源なら、結合は同じ 0.2 を二回掛け、むしろリスクを下げてしまう。本例では「貨物が実際に入庫した」ことを確認するため、$\operatorname{Pl}(\text{未入庫})$、すなわち未入庫と両立する総質量で監査リスクを測る。受領書は「入庫済み」に 0.8 を与え、残り 0.2 を全体集合に残す。第二の証憑は受領書の写しであり得るし、同じ質量配分を与える独立取得の現場棚卸表でもあり得る。コードは情報源の名称で重複を除く。

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

証憑の焦点要素が「入庫済み」を含む限り、共通部分は「未入庫」を排除する。二つの独立な証憑は、ともに全体集合の質量を $0.2\times0.2=0.04$ にする。これが結合後のリスク指標である。写しは一度だけ数えるので、リスク指標は 0.2 のままである。どちらの場合も「未入庫」を単独で支持する焦点要素がないので、その Bel はどちらも 0 である。棚卸担当者が受領書を写したなら、たとえ様式番号が違っても同じ情報源へたどるべきである。本例は一つの認定だけを見る。複数勘定が統制手続を共有する場合は、[第 16 章の推論システム](https://doi.org/10.1007/978-3-540-44792-4_16)、[第 23 章の監査リスク](https://doi.org/10.1007/978-3-540-44792-4_23)、[情報源が不確かな配送実験](lab.md#uncertain-source)へ進む。

残るのは規模である。本例の二状態、三拠点では焦点要素が二つしか出ない。機器を一台ずつ増やすと状態と答え集合が組み合わさり、焦点要素は変数の数に応じて急速に増える。次章は階層仮説でこの増加を圧縮する。

## 16.4　関連資料 {#resources}

[BFTA 2025 第 1 講](https://www.bfasociety.org/BFTA2025/index.html#programme)は信念関数を紹介する。各機器状態に対応する可能な答えを集合として列挙し、講義資料の定義で支持度を求める。

## 16.5　参考文献 {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[次の単元　階層仮説とスパース結合](hierarchy.md) · [学習ロードマップ](index.md)
