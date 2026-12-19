# Представление и комбинирование непрерывных свидетельств интервалами

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Описать диапазон измерения распределением концов {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

Если каждое измерение даёт только диапазон, сначала определите нижнюю и верхнюю границы всех возможных концов,
затем с помощью функции опишите плотность пар концов. Пример ограничивает концы `[0, 1]`; левый конец не может превышать правый,
поэтому площадь допустимой области равна `0.5`, и равномерная плотность должна быть равна `2`.
`bel(0, 0.5)` возвращает `0.25`, что означает: четверть интервалов целиком лежит в левой половине.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Настроить точность интегрирования гладкой плотности {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

Сначала вычислите со значением по умолчанию `panels=2`, затем удвойте число панелей и сравните, устойчивы ли интересующие результаты запросов.
Каждая панель оценивает ошибку методом Гаусса–Кронрода и адаптивно уточняется. При построении проверяются только выборочные точки и три вершины, поэтому узкие пики или локально отрицательные значения могут остаться незамеченными.
Пример меняет носитель на `[0, 2]`; допустимая площадь пар концов становится `2`, и постоянная плотность `0.5` даёт полную массу `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Различить плотность и массу интервала {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

При проверке пользовательской функции плотности передайте пару концов. Пример возвращает `2.0` в `(0.2, 0.8)`.
Плотность может быть больше 1, хотя вероятность любой отдельной пары концов остаётся нулевой. Чтобы получить массу в диапазоне, используйте `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Вычислить массу, целиком лежащую в целевом диапазоне {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

Используйте `bel`, когда весь диапазон измерения должен лежать внутри допустимого интервала. Пример запрашивает `[-1, 0.5]`;
концы могут лежать только в `[0, 1]`, поэтому эффективный диапазон равен `[0, 0.5]`. Возвращаемые `0.25`
учитывают только интервалы с обоими концами в этом диапазоне; интервалы, пересекающие `0.5`, не учитываются.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Вычислить массу, имеющую хотя бы одну общую точку с запросом {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

Чтобы спросить, может ли диапазон измерения содержать некоторое значение, передайте это значение обоими концами запроса.
В примере половина интервалов покрывает `0.5`, поэтому `pl(0.5, 0.5)` возвращает `0.5`.
Для тех же данных `bel(0.5, 0.5)` равен нулю, потому что непрерывная плотность не имеет массы, сосредоточенной в этой точке.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Запросить массу, содержащую весь целевой интервал {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

Используйте `q`, когда одно измерение должно вмещать все значения от `0.25` до `0.75`.
Левый конец может лежать только в `[0, 0.25]`, правый — только в `[0.75, 1]`.
В примере плотность равна `2`, поэтому подходящие интервалы занимают `2 × 0.25 × 0.25 = 0.125`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Проверить долю конфликта после объединения {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Если два независимых источника имеют одинаковое распределение концов, для демонстрации объединения можно использовать один и тот же объект распределения. В примере треть
пар интервалов не пересекается. При `normalize=False` непустая масса на всём носителе составляет около `0.666667`.
После нормировки по умолчанию это значение равно `1.0`, при этом `conflict` всё ещё показывает конфликт до нормировки.
При большом конфликте из-за точности плавающей точки `conflict` может выглядеть как `1.0`. Общности и производные объединяются уровень за уровнем,
число панелей берётся максимальным из двух источников.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверить типы данных интервала {#usage-dstz.evpiece.continuous._finite}

[`_finite` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

При поиске ошибки в концах или плотности сначала отдельно проверьте входные значения. Пример преобразует целое `2` в `2.0`.
Если на входе логический флаг или бесконечность, вернитесь к исходной записи и выясните причину.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Интегрировать по одному концу {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

При отладке интегрирования по концам сначала проверьте границы с помощью одномерной функции, которую можно вычислить вручную. Пример интегрирует `x` от 0 до 1;
возвращаемое значение `0.5` равно площади треугольника, ограниченного прямой и горизонтальной осью.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Проверить плотность в узлах интегрирования {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

Интегратор уже установил порядок левого и правого концов, поэтому проверять нужно только значение, возвращаемое обратным вызовом.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Обработать малые интервалы вдали от нуля {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Пусть начало координат — очень большая метка времени. Если при добавлении смещения измерения младшие биты округляются,
восстановите линейное изменение по плотностям в соседних координатах. Сетка делится по диагонали от левого нижнего к правому верхнему углу, поэтому выборка всегда удовлетворяет
левый конец ≤ правый конец. Для плотностей с большой кривизной сначала переведите метки времени в секунды относительно начальной точки.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Интегрировать по левому концу пересечения {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

В качестве локального начала координат используется `a`. Длина интервала интегрирования задаётся напрямую разностью концов; начало координат прибавляется обратно только
при передаче интервала в функцию плотности. Так сохраняются расстояния между узлами панелей даже при большом `a`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Проверить массу узкого интервала запроса {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

Интегрируйте первую группу напрямую, чтобы избежать вычитания двух близких общностей. В примере левый конец фиксирован в
`0.25`, а правый интегрируется от `0.25` до `0.75`, что даёт плотность границы `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Проверить локальную плотность после многократного объединения {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Выберите концы внутри носителя пересечения и прочитайте последний элемент через `density`. Ненормированная плотность двух равномерных источников равна $16x(1-y)$, что в $(0.25,0.75)$ равно 1.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Проверить одноточечный запрос {#usage-dstz.evpiece.continuous._interval}

[`_interval` · Принцип и параметры](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

Для одноточечного запроса передайте одно и то же значение обоими концами. В примере оба значения `1` становятся `1.0`,
и интервал остаётся допустимым. Ошибка порядка возникает только тогда, когда левый конец превышает правый.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
