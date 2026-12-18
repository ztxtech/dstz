# 다음 시점 예측

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## 현재 상태가 불확실할 때 다음 단계 예측하기 {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · 원리와 인자 보기](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

현재 상태가 a 또는 b라는 것은 알지만 구별할 수 없을 때는 둘을 같은 초점 요소에 넣고 전이표를 각각 제공합니다. 예에서 a는 확정적으로 x로, b는 확정적으로 y로 전이하므로 x와 y를 포함하는 집합이 1.0을 받습니다. 계속 예측하려면 다음 전이표가 x와 y를 모두 다뤄야 합니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
