# 信念ルールベースで等級分布を推定する

[`dstz.evpiece.brb` の API](../../../api/evpiece/brb.md)

## 測定値を各段階の一致度に変換する {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · 仕組みと引数を見る](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

各属性は自身の昇順の参照値を使います。例の 70 は 60 と 100 の間にあり、中段と高段の一致度はそれぞれ 0.75 と 0.25 です。ルールの前件に従って対応する列を選びます。

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## 現在の入力がどのルールを活性化するか確認する {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · 仕組みと引数を見る](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

各行が 1 つのルールで、各列が入力とそのルールのある前件との一致度です。例では 2 番目のルールの重みが半分になり、活性化の比が 3 対 2 から 3 対 1 に変わります。

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## 複数の信念ルールから等級分布を推論する {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · 仕組みと引数を見る](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

ルールを同じ順序で行に並べ、後件の各列を同じ等級順に記入します。例では 2 つのルールの活性化度が同じで、最初のルールの信頼度の半分が未割り当てです。出力の最後の項目は、統合後もどの等級にも割り当てられていない割合です。

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
