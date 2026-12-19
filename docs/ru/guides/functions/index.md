# Поиск функций по задаче

[`dstz` API](../../api/index.md)

Найдите нужную задачу в левом столбце и откройте её, чтобы узнать, как подготовить данные, выбрать параметры и прочитать результат. Если имя функции уже известно, перейдите по ссылке API в правом столбце.

Каждый пример выполняется отдельно. `>>>` и `...` — приглашения ввода Python, а строки без приглашения — ожидаемый вывод. Чтобы запустить пример в скрипте, скопируйте только код после приглашений и сохраните отступы в строках продолжения.

В API начните с сигнатуры и таблицы параметров `Parameters`. `required` отмечает аргументы, которые нужно передать; остальные можно опустить, и тогда используется значение из столбца `Default`. `Returns` описывает каждый возвращаемый элемент, `Raises` перечисляет условия ошибок, а `References` указывает на исходную статью или источник. Ссылка «Смотреть пример использования» вернёт к примеру.

- [Эвиденциальная кластеризация](clustering.md) · `dstz.clustering`
- [Представление свидетельств](core/index.md) · `dstz.core`
- [Обучение моделей классификации и регрессии](edl.md) · `dstz.edl`
- [Построение фокальных элементов](element/index.md) · `dstz.element`
- [Вычисление масс по расстояниям до прототипов](enn.md) · `dstz.enn`
- [Комбинирование свидетельств и вывод](evpiece/index.md) · `dstz.evpiece`
- [Численные вычисления](math/index.md) · `dstz.math`
- [Сохранение и загрузка свидетельств](serialization.md) · `dstz.serialization`
- [Построение графиков распределений свидетельств](visualization.md) · `dstz.visualization`

## Эвиденциальная кластеризация

| Задача | API |
| --- | --- |
| [Найти образец, лежащий точно посередине между центрами двух кластеров][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Проверить результат назначения кластеров на двух известных центрах][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Определение и сравнение фокальных элементов

| Задача | API |
| --- | --- |
| [Выбрать поля идентичности для пользовательского фокального элемента][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Проверить, выполнил ли подкласс инициализацию базового класса][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Убедиться, какие поля идентичности объявил подкласс][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Определить, могут ли две записи использовать общий фокальный элемент][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Сверить ключи словаря при разном порядке ввода][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Различить множество кандидатов и упорядоченный список кандидатов][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Сохранить готовый рейтинг как перестановочный фокальный элемент][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Выяснить, почему дополнительная информация не влияет на дедупликацию][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Показать отдельную метку погоды в легенде][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Распознать порядок перестановки в отладочном выводе][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Посчитать, сколько кандидатов содержит множественный фокальный элемент][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Читать метки перестановки по одной в исходном порядке][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Посчитать различные атомы, покрытые метками][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Построение и обновление функций масс

| Задача | API |
| --- | --- |
| [Записать массу одного класса и группы кандидатов][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Построить распределение свидетельств из существующего отображения][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Записывать или обновлять существующий вес по одному элементу][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Найти вес существующей записи по метке][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Обучение моделей классификации и регрессии

| Задача | API |
| --- | --- |
| [Разделить вероятности классификации и свидетельства в пользу отдельных классов][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Вычислить стандартное отклонение прогноза для одного наблюдения][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Перевести свидетельства классификационной головы в предсказанные вероятности][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Передать результат классификации погоды правилам объединения свидетельств][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Объединить свидетельства одного примера из разных представлений][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Проверить функцию потерь классификации на примере с нулевыми свидетельствами][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Сверить сумму всех членов потерь при многовидовом обучении][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Превратить сырые оценки регрессионной головы в допустимые параметры][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Найти ошибку в порядке столбцов и значениях регрессионных параметров][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Раздельно посмотреть неопределённость шума наблюдений и среднего][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Проверить потери при попадании регрессионного прогноза в цель][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Кодирование и восстановление перестановок матрицами смежности

| Задача | API |
| --- | --- |
| [Проверить метки в перестановке][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Записать частичное упорядочение в фиксированной рамке][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Прочитать исходные элементы дискретной матрицы][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Восстановить упорядочение по матрице смежности][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Отфильтровать недопустимые коды перестановок][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Удалить кандидатов из середины упорядочения][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Различить одинаковый состав и одинаковый порядок][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Решить, какое упорядочение наследуют общие кандидаты][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Генерация множеств и подмножеств

| Задача | API |
| --- | --- |
| [Объединить записи со скаляром и одноэлементным множеством][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Найти проблему повторной упаковки членов подмножества][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Различить кандидатов, ожидающих разрешения, и одновременно выполняющиеся события][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Построить полную трёхзначную таблицу истинности][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Проверить, сколько состояний содержит каждый фокальный элемент в распределении максимальной энтропии][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Подготовить буквенные метки для ручных вычислений малого размера][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [Перечислить события-кандидаты, включая пустое множество][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Построение и объединение ориентированных графов

| Задача | API |
| --- | --- |
| [Записывать отношения между кандидатами ориентированными рёбрами][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Проверить, сохраняются ли вершины без рёбер][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Превратить шаги операций в зависимости между соседними шагами][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Сверить разные суждения об одной и той же вершине в двух графах][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Найти совпадающие направления в двух процессах][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Собрать шаги, встречающиеся в нескольких записях][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Сохранение порядка кандидатов

| Задача | API |
| --- | --- |
| [Проверить порядок меток перед разворотом перестановок][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [Перечислить все непустые ранжирования двух кандидатов][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Отфильтровать общих кандидатов в порядке основного списка][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Объединить два ранжирования и выявить ничьи][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Проследить несколько результатов, порождённых ничьими позиций][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Вычисление масс по расстояниям до прототипов

| Задача | API |
| --- | --- |
| [Посмотреть массу полного множества, когда мнения прототипов противоположны][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Вывод распределений по градациям с помощью базы правил доверия

| Задача | API |
| --- | --- |
| [Преобразовать измеренное значение в степени соответствия уровням][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Проверить, какие правила активированы текущим входом][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Вывести распределение по уровням из нескольких правил доверия][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Представление и комбинирование непрерывных свидетельств интервалами

| Задача | API |
| --- | --- |
| [Проверить типы данных интервала][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Описать диапазон измерения распределением концов][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Настроить точность интегрирования гладкой плотности][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Интегрировать по одному концу][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Различить плотность и массу интервала][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Проверить плотность в узлах интегрирования][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Обработать малые интервалы вдали от нуля][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Вычислить массу, целиком лежащую в целевом диапазоне][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Вычислить массу, имеющую хотя бы одну общую точку с запросом][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Запросить массу, содержащую весь целевой интервал][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Интегрировать по левому концу пересечения][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Проверить массу узкого интервала запроса][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Проверить локальную плотность после многократного объединения][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Проверить долю конфликта после объединения][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Проверить одноточечный запрос][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Принятие решений на основе свидетельств

| Задача | API |
| --- | --- |
| [Решить, следует ли отказаться от решения среди равных кандидатов][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Восстановить вложенное свидетельство из вероятностей классификации][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Обработка дублирующихся источников

| Задача | API |
| --- | --- |
| [Выделить простые множители поддержки из одной порции свидетельств][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Восстановить исходное назначение масс по сохранённым весам][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Объединить отчёты, которые могут многократно ссылаться на одно наблюдение][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Комбинирование свидетельств на множествах, перестановках и графах

| Задача | API |
| --- | --- |
| [Объединить два отчёта с помощью собственной операции над множествами][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Исключить конфликт из результата объединения и перераспределить массу][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Принять решение по совместимой части двух независимых отчётов][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Сохранить возможные классы, которые поддерживает хотя бы один источник][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Сохранить долю противоречий при объединении отчётов][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Извлечь структуру, которую совместно поддерживают два графа отношений][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Отобрать по первому ранжированию варианты, общие для обеих сторон][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Отфильтровать варианты по старому списку и сохранить новое ранжирование][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Разобраться с вариантами, порядок которых в двух ранжированиях противоречит друг другу][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Слияние свидетельств и ранжирование кандидатов операторами шаблонов

| Задача | API |
| --- | --- |
| [Отличить граф без рёбер от пустого графа][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Исключить события с нулевой массой перед объединением или решением][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Объединить группу отчётов в порядке источников][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Выбрать правило решения для одного и того же результата объединения][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Выяснить, какие кандидаты различимы по наблюдённым значениям][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Преобразовать несколько наборов оценок в частичный порядок с массами][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Найти последний шаг всех параллельных путей наибольшей длины][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Удалить прямые рёбра, перепрыгивающие через промежуточные элементы][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Объединить упорядочения с расхождением направлений][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Извлечь локальный порядок, подкреплённый свидетельствами][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Преобразование между рамками различения

| Задача | API |
| --- | --- |
| [Привести к одному виду точечные фокальные элементы перед преобразованием][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Проверить, что у каждого тонкого класса есть ровно один владелец][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Отобразить отчёт по грубым классам на детальный каталог классов][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Проверить, какие подклассы входят в раскрытый грубый фокальный элемент][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Свести прогнозы по детальным классам в свидетельство о крупных классах][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Дополнить одномерный отчёт неизвестным вторым измерением][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Извлечь свидетельство по одному столбцу из совместной записи по двум столбцам][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Проверить, правильно ли выполняется дедупликация после проекции нескольких строк][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Сравнение источников и обработка конфликтов

| Задача | API |
| --- | --- |
| [Проверить формат свидетельства закрытого мира перед объединением][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Проверить, полностью ли два источника исключают друг друга][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Вернуть все кандидаты, когда суждения не удаётся согласовать][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Ограничить разногласие кандидатами, между которыми возник конфликт][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Распределить конфликт двух отчётов обратно по исходной поддержке][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Обработать несколько противоречащих друг другу отчётов классификации за один раз][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Регулировать по степени конфликта вес пересечения и объединения][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Построить равновесную среднюю базовую линию для нескольких отчётов классификации][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Измерить различие двух отчётов с составными классами][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Сузить множество кандидатов по уже подтверждённому условию][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Прогнозирование следующего шага времени

| Задача | API |
| --- | --- |
| [Предсказать следующий шаг, когда текущее состояние не определено][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Вывод маргинальных распределений из многомерных зависимостей

| Задача | API |
| --- | --- |
| [Проверка имён столбцов переменных перед соединением таблиц][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Объединение нескольких путей, ведущих к одному отношению][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Согласование общих столбцов двух отчётов датчиков][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Поиск причины, почему одноимённые столбцы не нашли совпадающих строк][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Проверка совместимой массы после удаления последнего столбца][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Вывод состояния дороги по отношению погоды и покрытия][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Вычисление поддержки и рейтингов для перестановочных свидетельств

| Задача | API |
| --- | --- |
| [Убедиться, что распределение можно использовать для вероятностных вычислений][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Просуммировать массы групп-кандидатов без учёта порядка][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Оценить влияние обратного порядка на одно ранжирование][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Сравнить порядок с двух сторон и проверить массу конфликта][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Оценить распределение ранжирования по нескольким выставленным оценкам][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Объединить источники оценок с разным охватом][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Проверить долю, приходящуюся на каждое место][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Получить вероятности кандидатов из противоположных ранжирований][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Генерация свидетельств и выборка из наблюдений

| Задача | API |
| --- | --- |
| [Проверить значения правдоподобий из внешней таблицы][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Найти, какие гипотезы нужно извлекать случайно][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Вычислить массы множеств по условным правдоподобиям наблюдения][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Проверить, соответствуют ли кандидаты выборки своим весам][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Подготовить независимый источник случайных чисел для одного эксперимента с выборкой][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Извлекать корректные образцы, когда непустые события редки][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Сгенерировать партию фокальных элементов с заданными пропорциями][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Проверить вклад каждого попадания в условной выборке][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Оценить пересечение двух отчётов конечным числом извлечений][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Сохранить ещё не определённую массу при небольшом числе наблюдений][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Дисконтирование и преобразование в вероятности

| Задача | API |
| --- | --- |
| [Распределить поддержку составного события по отдельным классам][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Собрать встретившиеся классы из имеющихся отчётов][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Уменьшить точечную поддержку в соответствии со степенью доверия к источнику][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [Посмотреть, какую совместимую поддержку получил каждый класс][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Распределить вероятности пропорционально совместимой поддержке классов][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Сравнить веса после преобразования у фокальных элементов разного размера][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Вычислить правдоподобие утверждения по трёхзначным записям][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Переключение бэкендов массивов

| Задача | API |
| --- | --- |
| [Узнать, какая библиотека будет использована в следующих вычислениях][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Переключить бэкенд только для одного вычисления][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Писать одну и ту же последовательность операций с массивами для нескольких бэкендов][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Поместить входные данные на то устройство, где находится модель][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Подготовить фиксированную базисную матрицу для правил преобразования][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Вычислить логарифм гамма-функции в потерях на свидетельствах][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Проверить неположительные числа перед взятием логарифма][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Вычисление границ доверия и правдоподобия

| Задача | API |
| --- | --- |
| [Оценить верхнюю границу поддержки, которую может получить класс-кандидат][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Найти свидетельства, одновременно допускающие несколько классов-кандидатов][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Проверить явную поддержку, уже полученную отдельным классом][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Построение матриц преобразований

| Задача | API |
| --- | --- |
| [Расширить преобразование одного атома на всю рамку][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [Понять, какие массы складываются при конъюнкции][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Проверить, включает ли сумма по подмножествам для дизъюнкции пустое множество][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Комбинирование и обратное извлечение свидетельств с помощью матриц

| Задача | API |
| --- | --- |
| [Поиск нулевых компонент при обратном объединении][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Проверка, можно ли принять результат обращения как распределение масс][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Проверка преобразования, выбранного правилом объединения][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Проверка правила объединения на выбранной вручную матрице][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Сохранение расхождения двух устройств][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Отзыв одного устройства из результата конъюнкции][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Объединение элементов-кандидатов, которые поддерживает хотя бы одно устройство][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Восстановление другого свидетельства из объединения кандидатов][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Поиск атомов по индексу

| Задача | API |
| --- | --- |
| [Восстановление элементов-кандидатов по индексу вектора][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Вычисление и обращение спектров Фурье и Уолша–Адамара

| Задача | API |
| --- | --- |
| [Посмотреть отклик одного свидетельства в нескольких точках частоты][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Восстановить массу каждого фокального элемента из комплексных отсчётов][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Вычислить сразу все точки частоты из нуля и π][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Пакетная обработка векторов масс

| Задача | API |
| --- | --- |
| [Преобразовать словарь фокальных элементов в вектор, пригодный для пакетных вычислений][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Прочитать фокальные элементы одного образца из пакетной операции][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Вычислить верхнюю и нижнюю границы поддержки для кандидата][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Выполнить пакетное суммирование без построения больших матриц][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Однократно объединить векторы масс, выданные двумя пакетами моделей][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Построение распределений максимальной энтропии

| Задача | API |
| --- | --- |
| [Построить эталон максимальной энтропии по собственному правилу событий][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Вычислить верхнюю границу энтропии Денга для небольшой рамки различения][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Построить эталон максимальной энтропии для событий с порядком следования][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Вычисление энтропии, информационного содержания и моментов

| Задача | API |
| --- | --- |
| [Вычислить взвешенное среднее квадрата количества информации][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Измерить неопределённость, пока классы-кандидаты не различены][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Проверить допустимый диапазон входа для максимальной энтропии][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Вычислить максимальную энтропию Deng непосредственно по числу атомов][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Найти записи с нулевой массой, которые пропускаются при вычислении энтропии][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Сравнить степень распределённости массы между фокальными элементами][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Оценить, сколько вариантов всё ещё остаётся у каждого свидетельства][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Проверить число внутренних состояний фокального элемента-перестановки][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Оценить неопределённость в упорядоченных свидетельствах][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Вычислить верхнюю границу энтропии с сохранением порядка перестановки][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Проверить, насколько различается количество информации разных фокальных элементов][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Сравнить количество информации одноэлементного и упорядоченного события][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Найти фокальные элементы с количеством информации выше среднего][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Сохранение и загрузка свидетельств

| Задача | API |
| --- | --- |
| [Восстановление составных меток, пригодных как ключи словаря][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Проверка представления неупорядоченного фокального элемента перед записью][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Сохранение пустого распределения в читаемый текст][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Обнаружение повторяющихся имён полей при разборе][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Восстановление участников множества из вложенных массивов][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Чтение внешнего свидетельства и проверка веса отдельной записи][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Построение графиков распределений свидетельств

| Задача | API |
| --- | --- |
| [Проверить направление ранжирования и связи на графе][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Сопоставить интервал и вероятность решения для суждения о погоде][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
