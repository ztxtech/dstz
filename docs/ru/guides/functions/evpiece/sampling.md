# Генерация свидетельств и выборка из наблюдений

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Вычислить массы множеств по условным правдоподобиям наблюдения {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Для каждой гипотезы укажите правдоподобие наблюдения при ней; их сумма не обязана равняться 1.
В примере 甲 обязательна, а 乙 входит с вероятностью 0.2, поэтому множество из одного 甲 получает 0.8.
Во втором примере после отключения нормировки читается 0.75 у пустого множества, что удобно для проверки возможности того, что все гипотезы отпадут.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Извлекать корректные образцы, когда непустые события редки {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

Если интересует только случай, когда выполняется хотя бы одна гипотеза, оставьте нормировку по умолчанию и записывайте число образцов и зерно.
В примере исходное правдоподобие 甲 крайне мало, но это единственная гипотеза, которая может попасть в выборку, поэтому все десять корректных извлечений дают 甲,
и условная частота равна 1.0. Чтобы оценить частоту того, что все гипотезы отпадут, нормировку следует отключить.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Сгенерировать партию фокальных элементов с заданными пропорциями {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Для изучения случайных колебаний используйте независимую выборку, а для небольших демонстрационных данных можно распределять по количеству.
В первом примере единственный кандидат — 甲, извлечённое множество совпадает с ожидаемым, поэтому выводится True.
Во втором примере 甲 получает три четверти массы, и из четырёх мест ровно три достаются 甲; зерно влияет только на порядок этой партии.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## Оценить пересечение двух отчётов конечным числом извлечений {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

Если нужно одновременно оценить долю конфликта, используйте независимую выборку по умолчанию и сохраняйте пустое множество.
В примере оба отчёта поддерживают только 甲, пересечение обеих пар образцов равно 甲, поэтому эмпирическая масса равна 1.0.
Если совместимых образцов мало, а нужно только нормированное значение, можно включить и нормировку, и выборку по важности.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Сохранить ещё не определённую массу при небольшом числе наблюдений {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Сначала внесите в таблицу счётчиков все возможные классы, даже если какой-то класс ещё не появился.
В примере наблюдались два дождя и ноль сухих дней, сила априорного распределения равна 2, поэтому дождь получает 0.5,
а оставшиеся 0.5 остаются полному множеству. Если удалить строку сухих дней, дождь сольётся с полным множеством, и результат станет 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверить значения правдоподобий из внешней таблицы {#usage-dstz.evpiece.sampling._probability}

[`_probability` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Перед выборкой убедитесь, что вход — число от нуля до единицы; проценты сначала делятся на сто.
В примере целое 1 превращается в число с плавающей точкой 1.0, что означает обязательное попадание. Булев признак, даже если он выглядит равным 1,
нужно сначала проверить по смыслу и нельзя передавать как вероятность напрямую.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Найти, какие гипотезы нужно извлекать случайно {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

Сначала выпишите каждую гипотезу и её условное правдоподобие, затем решите, интересуют ли вас только непустые результаты.
В примере 甲 обязательна, а 乙 не может попасть в выборку, поэтому в первом элементе только 甲, второй — пустой список,
и извлекать остальные гипотезы уже не нужно. Если все правдоподобия равны нулю, продолжать можно только при сохранении пустого множества.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Проверить, соответствуют ли кандидаты выборки своим весам {#usage-dstz.evpiece.sampling._population}

[`_population` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

При странном результате выборки проверьте, стоят ли каждый фокальный элемент с положительной массой и его вес на одинаковых местах в двух списках.
В примере единственный кандидат — 甲, второй список содержит только 1.0, и вся выборка должна попадать в 甲.
Если переставляете кандидатов, перемещайте вместе с ними и соответствующие веса.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Подготовить независимый источник случайных чисел для одного эксперимента с выборкой {#usage-dstz.evpiece.sampling._generator}

[`_generator` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

В поисковом эксперименте можно позволить системе инициализировать зерно автоматически, а для воспроизведения следует зафиксировать целое зерно и порядок кандидатов.
В примере True показывает, что независимый генератор получен, но выборка ещё не извлекалась.
При последовательном извлечении внутри одного эксперимента используйте этот же генератор: пересоздание с тем же зерном заново запустит начальную последовательность.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Проверить вклад каждого попадания в условной выборке {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · Принцип и параметры](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

Для партии уже извлечённых левых фокальных элементов подготовьте кандидатов правой стороны и их веса; выбор идёт только из совместимых элементов.
В примере обе стороны содержат только красный, масса совместимости равна 1.0, поэтому взвешенное число одного попадания тоже равно 1.0.
Если с левой стороной совместима лишь часть массы справа, вклад каждого попадания будет меньше 1, и в конце потребуется общая нормировка.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
