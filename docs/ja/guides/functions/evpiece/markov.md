# 次の時刻を予測する

[`dstz.evpiece.markov` の API](../../../api/evpiece/markov.md)

## 現在の状態が不確かなとき次のステップを予測する {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · 仕組みと引数を見る](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

現在の状態が a か b のどちらかだが区別できないときは、両方を同じ焦点要素に入れ、遷移表をそれぞれ用意します。例では a が確実に x へ、b が確実に y へ遷移するので、x と y を含む集合が 1.0 を得ます。続けて予測するときは、次の遷移表が x と y の両方を覆う必要があります。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
