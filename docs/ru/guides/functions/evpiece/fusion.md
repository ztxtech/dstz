# Сравнение источников и обработка конфликтов

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Проверить, полностью ли два источника исключают друг друга {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Прежде чем выбирать нормированное объединение, согласуйте кодировку классов и вычислите величину конфликта.
В примере один источник признаёт только класс 1, другой — только класс 2; возврат 1.0 означает отсутствие совместимой массы.
В этом случае у нормированной конъюнкции нет допустимого знаменателя: проверьте наблюдения или явно выберите правило, сохраняющее конфликт.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Вернуть все кандидаты, когда суждения не удаётся согласовать {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

Если при противоречии отчётов нужно снова рассмотреть все классы, передайте полную рамку, включая классы, которые не упомянул ни один из отчётов.
В примере классы 1 и 2 полностью конфликтуют, поэтому полное множество из 1, 2 и 3 получает 1.0.
Если рамку не указать, класс 3 не появится в результате.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Ограничить разногласие кандидатами, между которыми возник конфликт {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

Когда оба отчёта сужают круг кандидатов, но расходятся в конкретном классе, можно сохранить все варианты, предложенные этой парой отчётов.
В примере классы 1 и 2 взаимно исключают друг друга, и множество из них получает 1.0.
Даже если в каталоге есть класс 3, эта пара с конфликтом не добавит его в кандидаты.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Распределить конфликт двух отчётов обратно по исходной поддержке {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Когда спорная масса должна вернуться к исходным суждениям, сохраняйте исходные массы каждого источника для каждого фокального элемента.
В примере обе стороны с массой 1.0 поддерживают разные классы, веса сторон равны, поэтому класс 1 получает 0.5,
а другую половину получает класс 2. Если одновременно участвуют три и более источника, передавайте их правилу для нескольких источников сразу.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Обработать несколько противоречащих друг другу отчётов классификации за один раз {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Передайте вместе все источники, которые нужно учесть, чтобы попарное объединение не изменило распределение.
В примере два отчёта поддерживают только класс 1, а ещё один — только класс 2, поэтому первые получают две трети,
и сравнение даёт True. Повторная передача одного и того же отчёта тоже учитывается лишний раз, поэтому перед использованием проверьте дубликаты.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Регулировать по степени конфликта вес пересечения и объединения {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Это правило можно применить, когда при согласии отчётов нужно сохранить общее суждение, а при большом расхождении расширить круг кандидатов.
В примере два отчёта полностью конфликтуют, вес части пересечения падает до нуля, и объединение классов 1 и 2 получает 1.0.
Если ниже по потоку нужно выбрать один класс, придётся отдельно выбрать критерий решения.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Построить равновесную среднюю базовую линию для нескольких отчётов классификации {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

Согласуйте классы отчётов и передайте каждый источник по разу; несодержащиеся в источнике фокальные элементы считаются с нулевой массой.
В примере передан только один отчёт, поэтому масса класса 1 остаётся равной 1.0 — по ней можно проверить запись ключа.
Если добавить ещё один отчёт, поддерживающий только класс 2, два класса получат по половине.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Измерить различие двух отчётов с составными классами {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

Сравнивая выводы двух методов, сохраняйте составные фокальные элементы и унифицируйте обозначения классов, тогда перекрывающиеся множества проявят сходство.
В примере расстояние отчёта до самого себя равно 0.0, что можно использовать как проверку согласованности.
Сравнивая несколько отчётов, можно по возрастанию расстояния найти результат, ближайший к эталонному отчёту.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Сузить множество кандидатов по уже подтверждённому условию {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Делайте событие условием только тогда, когда новая информация может считаться установленным фактом.
В примере исходный отчёт допускает 1 или 2; после подтверждения события 1 масса одноточечного множества 1 становится равной 1.0.
Если условие не пересекается ни с одним фокальным элементом с положительной массой, проверьте источник условия — непосредственная нормировка невозможна.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверить формат свидетельства закрытого мира перед объединением {#usage-dstz.evpiece.fusion._closed}

[`_closed` · Принцип и параметры](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

При импорте отчёта классификации сначала убедитесь, что все возможные классы входят в рамку, а пустое множество не имеет положительной массы.
В примере скаляр 1 передаётся на вход, а запрос выполняется по одноэлементному множеству, и всё равно читается 1.0.
Если исходный отчёт отдал массу пустому множеству, сначала выясните, что эта масса означает, а затем решайте, применять ли правила закрытого мира.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
