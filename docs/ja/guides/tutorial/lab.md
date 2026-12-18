# 総合実験　転送された予報

明日、屋外配送があります。屋根付きの車両に替えると費用が 7.5 単位増えます。オープン車は雨なら 10 失い、雨でなければ 0 です。意思決定者は BetP で期待費用を計算します。レーダーと地上局がそれぞれ一つの観測を提供し、プラットフォームがレーダーの生記録を転送しました。三つのメッセージをすべて独立観測として扱うと、車両の選択はどう影響を受けるでしょうか。

[![レーダー報告 R7 は、直接とプラットフォーム経由の二回届きます。地上局報告 S3 は一度届きます。](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

本実験では、重複観測が判断に及ぼす影響を三つに分けて検証します。

1. 独立した二つの記録から、衝突、雨天の上下界、期待費用を求めます。
2. プッシュを三つ目の独立情報源として数えると、車両選択は変わるでしょうか。
3. 最終的な質量ベクトルだけを見て、どのメッセージが複製か見抜けるでしょうか。

## ステップ 1　まず情報源と枠組みを固定する

ここでは二つの元の観測の生成過程を独立とみなし、枠組みは雨と晴れです。各メッセージについて、チャネル、元の観測番号、質量表を順に記録します。元の観測番号で重複を除くときは、まず同じ番号の下で質量表が一致するか確認します。

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## ステップ 2　別の計算経路で結果を確認する

疎な経路は焦点要素ごとに交差を取ります。ベクトル経路は二進添字で並べ、共通度関数の積によって合接を実現します。ここにある三つの結合関数は、いずれも二つの入力を一度に受け取ります。`reduce` は最初の二つをまとめ、続いて残りの観測を順に合流させます。項目ごとの対照では、空集合を含む四つの成分をすべて比較します。

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

二つのベクトルは同じ長さですが、各位置がどの天気を表すかも確認する必要があります。レーダーの順序を雨、晴れのまま保ち、地上局の順序だけを晴れ、雨に変えて、合接を再計算します。

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

順序を入れ替えると、地上局が晴れに割り当てていた 0.3 が雨への支持として解釈されます。もともと排他だった二つの項が同じ結果を指すようになり、衝突は 0.18 から 0 に下がります。このとき雨の質量は $1-0.4\times0.7=0.72$ です。これは、ベクトル演算が各情報源に同じ原子順序を要求することを示します。

## ステップ 3　判断を変えるメッセージを追う

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

同じレーダー記録を二つの独立証拠としてまとめると、雨の質量は 0.6 から $1-0.4^2=0.84$ に増えます。さらに地上局の観測をまとめると、衝突は 0.18 から 0.252 に変わります。雨の未正規化質量は $0.84\times0.7=0.588$、全体集合は $0.16\times0.7=0.112$ です。BetP は $(0.588+0.112/2)/0.748$ です。同じ記録を一回余分に数えるだけで、期待費用が 7.5 を超えます。

## ステップ 4　証拠と出所の記録を一緒に読む

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

ここではグラフの辺が「どの元の記録がどのメッセージを生んだか」を記録します。本当に独立な二台の機器が偶然まったく同じ数を報告することもあり、最終ベクトルからこの二つの場合を区別できません。重複除去の根拠は観測識別子から来ます。出所の関係自体も不確かなら、[グラフ集合の実験](graphset.md)のように候補の出所グラフに質量を割り当てられますが、それぞれのグラフの下で依存をどう扱うかも別に説明する必要があります。

## 変式　別のレーダーが偶然同じ値を出した

今回はプラットフォームから、別のレーダー R8 の独立観測が届きます。その質量は偶然 R7 と同じです。前の四ステップの変数をそのまま使い、今回の四つの成分と車両選択を予測してください。

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

今回の費用は、ステップ 3 で複製を誤って数えたときに求めた 8.61 とちょうど同じです。違いは収集記録に戻って探す必要があります。R8 には独自の測定過程があり、プラットフォームが R7 を転送した場合は伝送チャネルが一つ増えただけです。現実には番号が異なっていても、二台の機器が上流データを共有していないか確認する必要があります。

## 発展　出所グラフにも不確実性があるとき、いつ車を替えるか {#uncertain-source}

プラットフォームは観測番号を失いました。ログは、R7 の転送か独立した R8 の二通りにしか解釈できません。意思決定には、プラットフォームのメッセージが R8 から来た確率を推定し、車両選択が変わる臨界確率を求める必要があります。

出所確率を推定するには、追加の収集記録かモデルが必要です。以下ではまず臨界確率を求めます。上の `provenance` を転送の場合に使い、R8 を表す別のグラフを作ります。二つのグラフを互いに排反で網羅的な完全な場合とし、それぞれの質量を、記録を読んだ後にその場合へ割り当てる確率とします。各グラフの下では、前に求めた条件付き期待費用を使います。

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

$p$ を R8 の場合の確率とします。オープン車の期待費用は $(1-p)C_2+pC_3$ で、$C_2$ と $C_3$ はそれぞれ二回と三回の独立観測から得られます。これを 7.5 に等しくして、丸めていない費用から臨界点を求めます。

[![プラットフォームが独立観測を持つ確率が 0.3767 のところで期待費用が交わります。](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

$p$ が丸めていない臨界値にちょうど等しいとき、二台の車の期待費用は同じです。上のコードは等しいときにオープン車を選びます。

**区間決定。** ログが $p$ を $[0.3,0.4]$ にしか限定できないなら、この範囲は臨界点をまたぎます。二台の車はそれぞれ、両立可能な確率の一部でより安くなります。[最悪期待損失の最小化](decisions.md)の基準を使うと、オープン車の最悪費用は約 7.54、屋根付き車は常に 7.5 なので、屋根付き車を選びます。さらに $p$ が 0.3 以下だと確認できれば、区間全体でオープン車がより安くなります。

ここでは二つのグラフの下での費用を重み付き平均しています。二つの[グラフの交わり](graphset.md#partial-graphs)を直接求めると、プラットフォームへ向かう二本の辺はどちらも消え、共通の記録だけが残るため、どちらの費用を使うべきか読み取れません。

**ソースを読むときに確認する三つのこと。** [合接がどう累積するか](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)、[ベクトルがどう掛けられて反転するか](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)、[BetP が空集合をどう扱うか](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)。他の研究の実装を確認するには、[原論文と再現実験](../../development/validation.md)から続けてください。

## 関連リソース {#resources}

[BFTA 2025 第 2 講・不整合の測定](https://www.bfasociety.org/BFTA2025/index.html#programme)は公開講義資料を提供しています。プラットフォームが転送した報告を一回数え、次に二回数えてみてください。空集合の質量と最終的な行動がどう変わるかを比べます。

## 参考文献（References） {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[論争から研究の系譜を読む](traditions.md) · [古典選集の章別ガイド](classics.md) · [学習ロードマップ](index.md)
