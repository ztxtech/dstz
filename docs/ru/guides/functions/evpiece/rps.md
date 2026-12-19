# Вычисление поддержки и рейтингов для перестановочных свидетельств

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Просуммировать массы групп-кандидатов без учёта порядка {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

Два ранжирования отличаются только перестановкой A и B; после объединения вся масса оказывается на одном множестве.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Оценить влияние обратного порядка на одно ранжирование {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B, A и A, B имеют всех членов общими, и правдоподобие по носителю равно 1. Относительный порядок двух ранжирований противоречит друг другу,
и правдоподобие по согласию порядка равно 0. Масса засчитывается в последнее, только если общие члены непусты и проекции с двух сторон совпадают.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Сравнить порядок с двух сторон и проверить массу конфликта {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

По умолчанию объединение идёт по левому порядку с нормировкой по непустым событиям. При `normalize=False` конфликт можно прочитать по ключу пустого кортежа.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Оценить распределение ранжирования по нескольким выставленным оценкам {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Передайте повторные оценки, которые один эксперт выставил кандидатам. В примере оценки A и B фиксированы, а у C оценка только одна,
поэтому во всех выборках ранжирование равно A, B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Объединить источники оценок с разным охватом {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Перечислите результаты `sample_rankings` каждого источника в порядке входа. В примере оценки обеих сторон стабильны,
и источник, покрывающий всех кандидатов, получает более высокую оценку. Общий кандидат только A, в итоге остаётся только A.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Получить вероятности кандидатов из противоположных ранжирований {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

Масса A на первом месте равна 0.6, на втором — 0.4. При распределении 0.7 и 0.3 получается 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Убедиться, что распределение можно использовать для вероятностных вычислений {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

После передачи свидетельства функция поэлементно проверяет перестановки, массу пустого события и суммарную массу.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Проверить долю, приходящуюся на каждое место {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · Принцип и параметры](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

В ранжировании из двух элементов первое место сразу получает заданную долю предпочтения. Ранжирование из одного элемента всегда получает всю массу.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
