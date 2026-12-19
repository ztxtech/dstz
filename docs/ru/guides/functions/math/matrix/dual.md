# Комбинирование и обратное извлечение свидетельств с помощью матриц

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Проверка правила объединения на выбранной вручную матрице {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

Передайте `fod` порядок атомов матрицы без изменений. В примере `get_qfrm(2)` проверяет конъюнкцию: сначала получаем конфликт `0.75` и `0.25`, оставшиеся для `A`, затем ставим результат первым и передаём `mul=False`, чтобы отозвать второе свидетельство. Второе свидетельство оставляет `0.25` полному множеству, поэтому все суммы по надмножествам положительны, и после отзыва первое свидетельство восстанавливается. Если бы оно поддерживало только `B`, после конъюнкции нельзя было бы различить, поддерживало ли первое свидетельство `A` или пустое множество. При `0/0` можно получить лишь решение-кандидат.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Сохранение расхождения двух устройств {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

Когда два устройства независимо судят об одном объекте, сначала можно вычислить конъюнкцию и посмотреть, сколько свидетельств противоречат друг другу. В примере первое поддерживает только `A`, а второе отдаёт `0.75` за `B`, а оставшуюся часть за `A` или `B`. Пустое множество в результате с массой `0.75` — это конфликт, а масса, оставшаяся для `A`, равна `0.25`. Для дальнейшей нормировки по непустой массе используется `dstz.ds_rule`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Отзыв одного устройства из результата конъюнкции {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

Когда устройство нужно перекалибровать, можно сначала убрать свидетельство, которое оно давало ранее. Передайте результат конъюнкции, сохранивший конфликт, в `ev1`, а свидетельство исходного устройства — в `ev2`. В примере восстанавливается масса `1.0`, которую другое устройство давало для `A`. Здесь `ev2` отдаёт `0.25` полному множеству, и все суммы по надмножествам ненулевые. Если какая-то сумма по надмножествам равна нулю, даже при сохранении конфликта одну и ту же таблицу могут порождать несколько свидетельств. Если сохранён только нормированный результат, исходное количество конфликта уже потеряно. В обоих случаях рекомендуется пересчитать из исходных данных.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Объединение элементов-кандидатов, которые поддерживает хотя бы одно устройство {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

Когда известно только, что надёжно хотя бы одно устройство, но нельзя определить, какое именно, можно сохранить кандидатов с обеих сторон. В примере первое выбирает только `A`, а второе — `B` или допускает оба. После объединения масса `{'A', 'B'}` равна `1.0`, что означает неразличимость этих двух кандидатов; по этому нельзя утверждать, что они делят массу поровну.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Восстановление другого свидетельства из объединения кандидатов {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

Когда известны исходное распределение одного источника и результат дизъюнкции обоих, передавайте их в порядке «результат, известный источник». В примере у известного источника есть масса пустого множества `0.25`, сохраняющая информацию, нужную для различения другого свидетельства, поэтому восстанавливается масса `1.0` для `A`. Если сумма по подмножествам известного источника содержит ноль, лучше одновременно сохранить исходную запись.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Поиск нулевых компонент при обратном объединении {#usage-dstz.math.matrix.dual._combine}

[`_combine` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

При отладке `matrix_rule` сначала посмотрите два преобразованных массива. Положите объединённое значение слева, известный множитель справа и передайте `False`. В примере первый член вычисляется как `0.5`, а во втором оба числа равны нулю, поэтому возвращённый ноль — лишь значение-кандидат. Имея исходные свидетельства, вызывайте соответствующую функцию обратного объединения напрямую.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Проверка, можно ли принять результат обращения как распределение масс {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

При проверке результата обращения передайте исходный порядок атомов. Две позиции примера обозначают пустое множество и `{'A'}`; возвращённое распределение сохраняет только второе с массой `1.0`. Если отрицательное значение выходит за допуск, проверьте матрицу и известный множитель; взятие модуля изменит распределение масс.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Проверка преобразования, выбранного правилом объединения {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · Принцип и параметры](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

При отладке стандартного правила сначала проверьте его на свидетельстве, поддерживающем только `A`. Для конъюнкции используйте `commonality` и передайте `True`: оба входа определяют `A`, и результат должен остаться прежним. В рабочих данных можно прямо использовать `conjunctive_rule` или `disjunctive_rule`, которые сами выбирают преобразование.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
