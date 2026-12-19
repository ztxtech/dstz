# Вывод распределений по градациям с помощью базы правил доверия

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Преобразовать измеренное значение в степени соответствия уровням {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · Принцип и параметры](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Каждый признак использует свои возрастающие опорные значения. В примере 70 лежит между 60 и 100,
поэтому степени соответствия среднему и высокому уровням равны 0.75 и 0.25. Столбец выбирается по антецеденту правила.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Проверить, какие правила активированы текущим входом {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · Принцип и параметры](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Каждая строка — правило, каждый столбец — степень соответствия входа одному антецеденту этого правила.
В примере вес второго правила уменьшен вдвое, поэтому отношение активаций меняется с 3 к 2 на 3 к 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Вывести распределение по уровням из нескольких правил доверия {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · Принцип и параметры](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Правила выравниваются по строкам, столбцы консеквентов заполняются в одном порядке уровней. В примере два правила активированы одинаково,
у первого половина уверенности не распределена. Последний элемент выхода — доля, которая после объединения так и не отнесена ни к одному уровню.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
