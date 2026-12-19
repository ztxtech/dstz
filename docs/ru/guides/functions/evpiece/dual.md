# Комбинирование свидетельств на множествах, перестановках и графах

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Объединить два отчёта с помощью собственной операции над множествами {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

Если уже есть правило для двух множеств, сначала убедитесь, что оно всегда возвращает один результат.
В примере отчёт, поддерживающий только A, объединяется с самим собой, результат совпадает с исходным отчётом, поэтому выводится True.
Если операция может дать пустое множество, позже придётся отдельно решить, что делать с его массой.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Принять решение по совместимой части двух независимых отчётов {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

Сначала согласуйте классы в двух отчётах, затем проверьте, какова масса взаимно исключающих исходов.
В примере прямое противоречие A и B составляет 0.4, оставшиеся 0.6 используются как знаменатель,
поэтому индивидуальная поддержка A меняется с 0.4 на примерно 0.667. Если конфликт нужно анализировать отдельно, сначала сохраните ненормированный результат конъюнкции.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Сохранить возможные классы, которые поддерживает хотя бы один источник {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

Когда известно лишь, что верен хотя бы один из двух отчётов, можно взять объединение каждой пары множеств-кандидатов.
В примере по обе стороны по две равновесные одноточечные массы; четыре пары дают по 0.25, и только при выборе B с обеих сторон остаётся одноточечное множество B.
Остальные три члена остаются составными событиями, и всю их массу нельзя записывать на один из классов.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Сохранить долю противоречий при объединении отчётов {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

Сравнивая, согласуются ли два наблюдения, сохраняйте все пересечения и сначала смотрите на пустое множество в выводе.
В примере каждый из двух отчётов даёт половину массы множествам A и B, эта пара даёт конфликт 0.25,
а остальные три члена — по 0.25. Когда для решения нужно исключить конфликт, нормируйте непустую часть.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Извлечь структуру, которую совместно поддерживают два графа отношений {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

Сначала согласуйте обозначения узлов и направление рёбер; пересечение графов по умолчанию сохраняет общие для обеих сторон вершины и рёбра.
В примере оба графа состоят только из вершины a без рёбер, результат объединения совпадает с исходным графом, поэтому возвращается True.
Если нужно узнать и массу случая, когда общих вершин нет, отключите нормировку.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Отобрать по первому ранжированию варианты, общие для обеих сторон {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Пометьте доверенное ранжирование слева, а справа дайте только список отобранных вариантов.
В примере 1 исключается, 3 по-прежнему стоит перед 2, а единственная оставшаяся перестановка получает 1.0.
Если взять порядок с правой стороны, два варианта поменяются местами в ранжировании.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Отфильтровать варианты по старому списку и сохранить новое ранжирование {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Слева поместите старый список, справа — новейшее ранжирование; каждое ранжирование записывается упорядоченным кортежем.
В примере оба списка содержат одни и те же элементы в обратном порядке, результат равен правому ранжированию, поэтому сравнение даёт True.
Если нужно сохранить старое ранжирование, используйте правило левого пересечения.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Разобраться с вариантами, порядок которых в двух ранжированиях противоречит друг другу {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

Когда в сортировке должны участвовать оба ранжирования, кортеж сохраняет исходные позиции. В первом примере сортировка сделана для наглядности состава:
результат с b и c занимает примерно 0.783; чтобы увидеть реальный порядок, читайте кортеж напрямую.
Во втором примере два ранжирования противоположны, коды позиций a и b совпадают, каждый образует отдельного кандидата и получает поровну по 0.5.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Исключить конфликт из результата объединения и перераспределить массу {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · Принцип и параметры](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

Если исходную величину конфликта нужно сохранить для анализа, сначала запишите массу пустого ключа, а затем передайте пустой ключ того же типа, что и фокальные элементы.
В примере после удаления 0.75 остаётся только A, и исходные 0.25 нормируются к 1.0.
Эта операция изменяет переданную таблицу на месте, поэтому исходный конфликт потом из таблицы не прочитать.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
