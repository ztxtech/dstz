# 5　衝突、信頼性、重複した情報源

!!! abstract "章の要点"
    - **問題**：対応付けを行った後の空集合質量 0.18 は何を意味するのか、衝突と呼べるのか。情報源が重複していたり枠組みが不完全だったりするとき、同じ表をどう読むべきか。
    - **誘導**：空集合質量にはどのような行き先があり、それぞれは衝突をどこへ運ぶのか。空集合の大きさ、二つの証拠のピグニスティック確率分布（BetP ベクトル）間の距離、Jousselme 距離は、それぞれ何を測るのか。そのどれか一つだけで衝突の存在を判定できるか。同じ記録を二回転送したとき、なぜ独立した情報源として数えてはいけないのか。
    - **方法**：空集合質量の四つの行き先を比較し、Liu の $\operatorname{difBetP}$ と Jousselme 距離でそれぞれ測り、$m(\Omega)>0$ のときは重複した情報源を慎重な合接で重複除去する。
    - **境界**：衝突の測定と処置は分ける。配分は情報源のグループ分けに依存し、割引係数は外部から与える。Dempster の正規化規則は $K=1$ で定義されないが、空集合を残すか別の処置規則を使えば計算できる。

**章の構成**

```mermaid
mindmap
  root((衝突、信頼性と重複情報源))
    5.1 四つの行き先
      空集合に残すか全体集合へ移す
      和集合へ与えるか比例配分する
    5.2 統合順序
      逐次統合で配分が変わる
      複数情報源を一度に渡す
    5.3-5.5 併存、開世界と位相
      併存可能なら衝突は意見対立ではない
      空集合は枠組みの未列挙を表す
      複素質量の和と絶対値を区別する
    5.6-5.7 重複除去と割引
      慎重な合接は小さい方の重みを取る
      重複入力でも増幅しない
      割引は重複除去の代わりにならない
```

### 前回の復習

第 4 単元では、二つの報告の候補集合を一対ずつ掛け合わせ、積を共通部分ごとにまとめた。レーダーは雨に 0.6、全体集合に 0.4 を与え、地上局は晴れに 0.3、全体集合に 0.7 を与える。四つの対のうち共通部分が空になる一対が $K=0.6\times0.3=0.18$ を生み、残る三つは共通部分によって雨 0.42、晴れ 0.12、全体集合 0.28 に振り分けられる。整合する条件の下で非空項を $1-K=0.82$ で割ると、雨の質量は $0.42/0.82\approx0.5122$ になる。第 4 単元では選言規則によって共通部分を和集合に置き換える方法も示し、この例では全体集合 1 だけが得られた。

第 4 単元が示した空集合質量の扱いは二種類だけだった。非正規化合接は空集合に残し、Dempster 規則は空集合項を分子から除いて非空質量の総和 $1-K$ を分母にする。$0.18$ 自体が何を表すのか、衝突と呼べるのか、この二つ以外にどのような配置があるのかは答えていなかった。また、対ごとの積は独立な抽出を前提とするため、重複した情報源や信頼性の影響を置く場所もなかった。本章ではまず空集合質量の四つの行き先を比較し、続いてこうした情報源の問題を扱う。

### これまでの限界

- **衝突の意味と行き先が未定**：第 4 単元は正規化で空集合を除く方法と、非正規化で空集合に残す方法だけを示した。対応付け後の空集合 0.18 が何を表すのか、衝突と呼べるのか、全体集合へ移す、和集合へ与える、比例配分するのがそれぞれいつなのかについて、根拠がなかった。
- **独立性と重複した情報源**：対ごとの積は情報源が独立なときにだけ成り立つ。二台の機器が同じ記録を読むと、同じ支持を二度数えることになる。a と b がそれぞれ 0.5 のとき、Jousselme 距離（および後述の $\operatorname{difBetP}$）は 0 だが、対の衝突は $2\times0.5\times0.5=0.5$ になる。
- **正規化が主張を増幅する**：A は a に 0.99、c に 0.01 を与え、B は b に 0.99、c に 0.01 を与える。整合質量は $1-K=0.0001$ で、正規化すると $m(\{c\})=1$ になる。$K=1$ では分母が 0 になり、規則は定義されない（4.2、4.3）。

[![二つの非対角の結果がそれぞれ 0.25 を衝突に寄与する。](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` は非正規化合接において共通部分が空になる質量、つまり二つの表の対ごとの積の和を測る。独立性を満たすかどうかは別に判断する必要がある。Jousselme 距離はまず二つの質量ベクトルを比べ、次に共通部分と和集合の比を用いて、重なり合う焦点要素に類似度を与える。Weiru Liu は二つの量を同時に検討する。すなわち、空集合質量と、二つの証拠のピグニスティック確率（BetP、第 6 単元で定義）分布の距離である。

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

ここで $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$ である。二つとも与えられたしきい値を超えたときに限り、衝突と判定する。この例では二つの BetP 分布が同じなので $\operatorname{difBetP}=0$ であり、ここで別に計算した Jousselme 距離も 0 である。対照的に、4.1 のレーダーと地上局の BetP はそれぞれ雨 0.8／晴れ 0.2 と雨 0.35／晴れ 0.65 であり、$\operatorname{difBetP}=0.45$、$K=0.18$ となる。二つの数は異なる側面を見ている。[Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme、Grenier、Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### 本単元の洞察

- **空集合質量には行き先を設定できる**：5.1 では、互いに排他的な単点を支持し共通部分が空になる二つの証拠を用いて四つの行き先を比べる。非正規化合接は空集合に残し、Yager は全体集合に与え、Dubois–Prade は和集合に与え、PCR5 は比例配分する。
- **c の Pl が 1 になるのは Yager だけ**：残る三つでは 0 である。衝突の測定と処置は分かれており、処置だけで結論が変わる。
- **独立性は別に扱う**：転送と複製は独立性を壊す。Denœux の慎重な合接はまず双方を同じ単純支持関数群へ分解し、同じ因子については小さい方の重みを取るので、重複入力が増幅しない（5.6）。
- **三つの層に分ける**：測定、重複除去、割引はそれぞれ役割が異なり、一つの係数で肩代わりすることはできない。

!!! important "重要な結論"
    三者の定義は異なる。同じ二つの報告に対して $K=0.5$ だが、二つの BetP 分布の距離と Jousselme 距離はどちらも 0 である。

### 境界と代償

- **同じ枠組み**：空集合質量と $\operatorname{difBetP}$ はどちらも同じ枠組み上で計算する。重複した情報源では空集合質量が増幅される。二つのピグニスティック確率分布が同じで $\operatorname{difBetP}=0$ のとき、$K=0.5$ は対の結合結果にすぎず、Liu 2006 によれば衝突を構成しない。
- **全情報源を一度に与える**：PCR6 と PCR5 の逐次適用は異なる結果になる。三つの情報源では、そのグループ分けによって衝突がどちらの側へ戻るかが変わる（5.2）。
- **慎重な合接の条件**：分解には同じ枠組みと、全体集合質量が厳密に正であることが必要である。正準重みは 1 を超えることがあり、直接の確率解釈は通常の単純支持関数に限られる（5.6）。
- **割引と空集合**：割引係数はデータから導かれるものではない。空集合は枠組みが列挙しきれていないことを意味する場合もある（5.4 節）。正規化でどの総量を割るかは 6.1 節で扱い、非空総量で BetP を求めて衝突確認用に元の表を残す。
- **引き渡す境界**：本単元は上下界、行き先、判別基準を引き渡し、行動の順位付けは第 6 単元に残す。

!!! warning "陥りやすい誤り"
    同じ記録を二回転送したとき、a、b がそれぞれ 0.5 である対の衝突 $K=0.5$ が表すのは、a と b の排他性と重複計数のみであり、二つの独立な情報源の衝突とは扱えない。この例では $m(\Omega)=0$ なので、本実装では正準分解を直接行えない。このような証拠は一つの写しだけを残すか、専用の規則を使う。割引で $m(\Omega)>0$ にする場合は、証拠を変えたことを明示し、パラメータを報告しなければならず、中立な比較とは呼べない。

## 5.1　一つの衝突、四つの行き先 {#_1}

衝突質量をある集合へ配置するため、まず極端な例を取る。枠組みに a、b、c という三つの排他的な原子があるとする。二つの証拠はそれぞれ a と b を主張する。二つの焦点要素の共通部分は空で、衝突質量は 1 である。次の四つの規則を比べ、どれなら c がなお可能であるかを判断する。

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| 規則 | この一対の衝突の解釈 | 部分的な衝突の場合 |
| --- | --- | --- |
| 非正規化合接 | 両者が同時に成り立たないことを明示する | 空集合に衝突する質量の積をすべて集める |
| Yager | 判断を撤回し、全体集合内をすべて未定にする | 合計した衝突を明示的な全体集合に与える |
| Dubois–Prade 混合規則 | 少なくとも衝突した双方が挙げた候補を残す | 衝突する各対はそれぞれの和集合へ、整合する対は引き続き共通部分を取る |
| PCR5 | 争われた質量を双方へ比例配分する | 二つの質量が $x,y>0$ なら、積 $xy$ のうち $x^2y/(x+y)$ が第一項へ戻る |

四つの結果のうち、衝突を c を含む全体集合に配分するのは Yager 規則だけなので、c の Pl は 1 になる。Dubois–Prade 規則はこの衝突を {a,b} に配分するので、c の Pl は 0 になる。

選言は**すべての**対について和集合を取る。一方を {a,b} に替え、もう一方を {a} のままにすると、選言と Dubois–Prade 混合規則の違いが見える。多情報源の PCR6 は全情報源を一度に渡す必要があり、途中で一度衝突を配分すると結果が変わり得る。[Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois、Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　一度の結合と逐次結合が異なる理由 {#redistribution}

衝突を双方へ戻すとき、各側にどれだけ戻るかは、衝突に関わる情報源の数による。しかも結合の順序がその数を書き換える。三つの独立な情報源が全質量をそれぞれ a、a、b に割り当てるとする。PCR6 は衝突の積を、各情報源が衝突に関与する質量の比例で配分する。三つの質量はいずれも 1 なので、各情報源は $1/3$ を受け取り、そのうち二つが a に対応するので合計 $2/3$ になる。a を支持する二つの報告を先に結合すると、中間結果は a の質量 1 だけを残し、元の情報源の数を表せなくなる。それを b と結合すると双方が $1/2$ ずつ受け取る。二情報源の PCR6 は PCR5 と等価なので、以下では PCR5 を二回適用して逐次結合を示す。

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

後半の四行は、整合する a と ab に置き換えている。共通部分は a を残し、和集合は ab を残し、平均は二つの報告から等確率で一つを選ぶことと同等である。Florea の対称重みは衝突が 0 のとき共通部分を返し、衝突が高まるほど和集合の比重を高める。規則は共通部分と和集合を $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$ と重み付けする。第二の報告を、半分が b、半分が ab になるよう変えると衝突は 0.5 になり、a の質量は $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$ になる。[Florea ら](https://doi.org/10.1016/j.inffus.2008.08.007) · [重みの規約](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

最後の行は、焦点要素がそれぞれ単点である二つの報告を比べている。このとき距離の二乗は 1 から共通部分と和集合の比を引いたものになる。a と ab の共通部分と和集合の比は半分で、a と b では 0 である。異なる二つの集合でも共通の要素があれば、その重なりを距離に表せる。

## 5.3　二つの記述が同時に成り立ち得る場合 {#overlap}

上記の四つの行き先は、a と b が排他的であることを前提としている。二つの記述がもともと併存できるなら、共通部分が空という前提は成り立たず、衝突質量も実際の対立を表さない。a と b を「壊れやすい」と「冷蔵が必要」に置き換える。二つのセンサーがそれぞれ一方を確認する。このとき、共通部分が空という判断はなお成り立つか。

Dezert と Smarandache の DSmT は命題から出発し、共通部分と和集合からなる式を保持できる。自由モデルは二項目の共通部分を残し、混合モデルは領域の制約によって一部の場合を排除できる。原著を読むときは、まずモデルがどの共通部分を空と定めているかを見つけ、次に結合規則を見る。[DSmT 入門](https://arxiv.org/abs/0903.0279) 下の例では、まず命題を排他的な包装状態に細分化し、細分化した枠組み上で通常の集合の共通部分と Dempster 規則を使って計算する。DSmT の自由モデルと混合モデルの結合式はこのページでは展開しない。

この小例では、四つの排他的な包装状態で理解できる。三つには支持があり、第四の「どちらでもない」は二つのセンサーがともに排除して質量 0 になる。各原子は完全な記述であり、二つのセンサーがそれぞれ二つを残す。これなら通常の集合演算で対照できる。

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

第四の状態「どちらでもない」はコードの枠組みに現れず、質量 0 を与えたのと同じである。業務規則が本当に「両方」を禁止するなら、この状態を外せば衝突は 1 に戻る。この例で結果を変えているのは、どの状態を許すかである。前節の PCR5 は、与えられた枠組みの中で既に生じた衝突を配分している。

## 5.4　候補の漏れがあり得るとき、空集合は何を表すか {#open-world}

空集合の質量にはもう一つの由来がある。不可能と判断したのではなく、枠組みが列挙していないという意味である。二人の仕分け担当者は a、b から拠点を選ぶが、実際にはまだ登録されていない拠点がある。総質量 1 の二つの表を考える。第一は一つの情報源から来て、枠組み外の可能性に 0.2 を残す。第二は閉世界の二つの情報源から来て、一方は a だけを支持し、他方は b に 0.2 を与えて残りを保持する。合接によってこの二つの由来を区別できるか。

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

[一般化証拠理論](https://doi.org/10.1007/s10489-015-0661-2)の開世界解釈では、第一の表の空集合項は枠組みの不完全さを表す。第二の表の 0.2 は排他的な報告までたどれる。二つの表は正質量の項が同じでも、扱いは収集過程に依存する。追加の拠点 c が確認済みなら、枠組みを明示的に広げ、この項を c に割り当て、「a または b にある」の上界を問い合わせられる。この例は表現と意味だけを比べる。`conflict_mass` と Jousselme 距離は閉世界入力を要求する。開世界の表でこの二つを計算するには、先に枠組みを広げるか、空集合項を別に扱う必要がある。[第 6 単元](decisions.md)は空集合項を残した表で、非空総量によって正規化した BetP を求め、対照として分母を 1 にした 0.56 も別に挙げる。

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　D 数は未配分の割合をどう保持するか {#d-numbers}

二組の評者が同じ 100 点満点の評価表で 60 点と 90 点を付ける。甲組は二つの点数の支持をそれぞれ 0.4 とし、0.2 を未配分にする。乙組は二つにそれぞれ 0.5 を与える。与えられた支持だけの重み付き平均は、どちらも 75 点になる。この平均から、どちらの組が意見を残したかを読み取れるか。

[D 数の原著](https://arxiv.org/abs/1405.3175v1)の定義 9 は、総量が 1 未満であることを許し、候補記述が重なることも許す。ここでは式 (16) の数値単点の場合を取り、空集合項を 0 にする。式 (17) の積分表示は $I(D)=\sum_i b_i v_i$ で、$b_i$ は点数、$v_i$ はその点数に割り当てた支持量である。

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

三列は順に未配分割合、積分値、配分済みの割合で計算した平均である。甲組の積分値は乙組の 75 点より 15 点低い。これは乙組との算術的な比較にすぎず、たまたま $0.2\times75$ に等しいだけで、未配分割合そのものがある点数を与えているわけではない。最初の二列を残して初めて、「全員が 60 点を付けた」場合と「支持の八割だけを配分し、配分部分の平均が 75 点」の場合を区別できる。

## 5.5　質量そのものが位相を持つ場合 {#complex}

これまでの節は質量を実数とし、項ごとに加算できると暗黙に仮定してきた。[複素信念割当](https://doi.org/10.1007/s10489-019-01617-y)では、質量を大きさと位相を持つ複素数として表す。Python の複素数で二要素の例を作り、空集合質量を 0、二つの単点の虚部を互いに打ち消す。「先に和を取ってから絶対値を取る」場合と「先に絶対値を取ってから和を取る」場合を確認する。

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

二つの複素質量はどちらも絶対値が 1 未満だが、絶対値の和は $1.4142>1$ なので、絶対値をそのまま確率として加えることはできない。二つとも実数 0.5 に替えると位相差が消え、二つの順序が一致する。ここでは Python で複素質量の制約を確かめている。DSTZ の `Evidence` は実数の質量を保持する。[フーリエ変換](spectral.md#fourier)に現れる複素数は、実質量に周波数因子を掛けて生じる。

## 5.6　一度の転送はどれだけ信頼を増やすか {#_2}

ここで重複した情報源の帰結が表れる。合接は二つの報告が独立であることを要求するが、転送や複製はまさにこの条件を壊す。新しい報告が a に 0.6 を割り当て、残りを全体集合に残すとする。二つの独立な情報源がともにこう報告するなら、a を確認できないのは双方とも全体集合に判断を残した場合だけなので、a を明示的に支持する質量は $1-0.4^2=0.84$ になる。同じメッセージが二回転送されただけなら、情報源の記録だけで重複を除く材料が得られる。

情報源が部分的に重なる場合、Denœux の慎重な合接はまず双方を同じ単純支持関数群へ分解する。この例では一つの因子だけで足りる。その因子は全体集合に質量 $w=0.4$、$\{a\}$ に質量 $1-w=0.6$ を与える。独立した合接は二つの重みを掛け合わせ、慎重な合接は同じ因子について小さい方の重みを取る。同じ重みを重複して入力しても、最小値はその重み自身のままである。

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

最後の行は信頼性割引を示す。情報源が信頼できる確率を 0.8 とし、信頼できないときは全体集合だけを支持するとする。割引後の a の質量は $0.8\times0.6=0.48$、全体集合の質量は $0.8\times0.4+0.2=0.52$ になる。割引は個々の情報源の信頼性を表す。慎重な合接は複数情報源の情報の重なりを扱う。一般の正準重みは 1 を超えることがあり、直接の確率解釈は通常の単純支持関数に限られる。DSTZ の現在の分解は同じ枠組みと、全体集合質量が厳密に正であることを要求する。[Denœux の非独立情報源の結合](https://doi.org/10.1016/j.artint.2007.05.008)

一つの合接結果から複数の単純支持を逆に求めるには、[正準分解、内部衝突、証拠の撤回](decomposition.md)へ進む。

## 5.7　変形：写しへの信頼性割引は重複除去の代わりになるか {#_3}

原本と信頼性 0.8 の写しを独立な情報源として合接すれば、重複除去の代わりになるか。

**解答。** 割引は信頼性を扱い、重複除去は重複を扱う。二つは交換できない。原本と信頼性 0.8 の写しを独立な情報源として合接すると、a の質量は $1-0.4\times0.52=0.792$ で、原本の 0.6 よりなお高い。[割引の方法](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting)と[慎重な合接のソース](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)を見て、それぞれ信頼性の掛け算と重みの最小値の位置を確かめる。4.1 のレーダー 0.6 と地上局 0.3 に戻ると、衝突 0.18 は双方の質量比で戻され、雨が $0.18\times0.6/0.9=0.12$、晴れが 0.06 を得る。整合項を加えるとそれぞれ 0.54、0.18 になり、全体集合は 0.28 のままである。[PCR5 ソース](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

これらの結果はまだ行動の順位付けには使えない。Yager 規則では c の Pl が 1 であり、PCR5 が戻すのは質量であって取捨ではなく、割引係数も外部から与えなければならない。第 6 単元はこうした上下界から出発し、比較可能な数へ変換する。

## 5.8　関連資料 {#resources}

[BFTA 2025 第 2 講・不整合の測定](https://www.bfasociety.org/BFTA2025/index.html#programme)は公開講義を提供している。本章の二つの完全に同じ報告を使い、どの指標が 0 でどれが 0 でないかを項ごとに確認し、違いを説明する。

## 5.9　参考文献 {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[次の単元　信念から行動へ](decisions.md) · [学習ロードマップ](index.md)
