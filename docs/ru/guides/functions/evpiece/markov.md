# Прогнозирование следующего шага времени

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Предсказать следующий шаг, когда текущее состояние не определено {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · Принцип и параметры](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

Если известно, что текущее состояние — a или b, но их нельзя различить, поместите оба в один фокальный элемент и задайте по таблице переходов для каждого.
В примере a детерминированно переходит в x, а b — в y, поэтому множество, содержащее x и y, получает 1.0.
При следующем прогнозе новая таблица переходов должна покрывать и x, и y.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
