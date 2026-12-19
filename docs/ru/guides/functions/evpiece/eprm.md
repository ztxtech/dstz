# Слияние свидетельств и ранжирование кандидатов операторами шаблонов

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Объединить группу отчётов в порядке источников {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

Сначала приведите все источники к одному пространству событий. При пересечении множеств B в примере конфликтует с A,
поэтому вся оставшаяся масса отходит к A. Оператор может не быть ни коммутативным, ни ассоциативным: третий отчёт
объединяется с уже нормированным результатом первых двух.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Выбрать правило решения для одного и того же результата объединения {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

Для свидетельств над множествами по умолчанию решение принимается по максимальной пигнистической вероятности; в примере через `criterion` выбирается максимальная степень доверия.
Для свидетельств над графами упорядочения передайте `ranking_pattern` и `ranking_decision` соответственно.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Выяснить, какие кандидаты различимы по наблюдённым значениям {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Границами каждого элемента служат его собственные минимум и максимум. В примере оценка 2 встречается дважды, и оба раза попадает одновременно
в A и B, поэтому группа из них получает два. Значение, попавшее во все элементы, по алгоритму 2 пропускается.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Преобразовать несколько наборов оценок в частичный порядок с массами {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

Три одноэлементных группы примера порождают одну и ту же цепочку и дают в сумме 7. Два случая объединения A и B дают
два ребра, ведущих к C. Частоты групп можно сначала посмотреть через `score_interval_counts`.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Объединить упорядочения с расхождением направлений {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

Два графа поддерживают A перед B, один граф — обратное направление; при общем подсчёте остаётся ребро от A к B.
В `pattern_fusion` каждый раз передаются только два графа, каждый круг даёт простой граф, и голоса предыдущего круга обнуляются.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Извлечь локальный порядок, подкреплённый свидетельствами {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

Если A и B оба стоят перед C, но сравнить A и B нельзя, пример сохраняет оба пути.
Если несколько графов одинаково оптимальны, сначала вместе вызовите `ranking_pattern`; изолированные элементы порядок не задают.
И для единственного графа-победителя пути отбираются по началу и концу, чтобы общие рёбра разных путей не складывались в короткий путь.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Отличить граф без рёбер от пустого графа {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

Если в графе остаются вершины, общее объединение сохраняет его. Скаляр 0 тоже является допустимым событием.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Исключить события с нулевой массой перед объединением или решением {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Сначала проверьте всё распределение, чтобы недопустимый вход не был взаимно уничтожен при последующем накоплении произведений.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Найти последний шаг всех параллельных путей наибольшей длины {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Расстояния распространяются в топологическом порядке. Если вершина достижима несколькими маршрутами одинаковой длины, сохраняются все оптимальные предшественники.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Удалить прямые рёбра, перепрыгивающие через промежуточные элементы {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · Принцип и параметры](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

Если уже есть путь A → B → C, ребро, ведущее прямо к C, удаляется. Сначала в топологическом порядке
вычисляется максимальное расстояние от каждого начала, затем оно прослеживается от концов вспять, чтобы не перечислять все пути.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
