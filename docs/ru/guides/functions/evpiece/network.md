# Вывод маргинальных распределений из многомерных зависимостей

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Вывод состояния дороги по отношению погоды и покрытия {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · Принцип и параметры](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Составьте строки из погоды и покрытия в порядке имён столбцов; несколько неразличимых строк помещаются в один фокальный элемент. В примере и при дожде, и при снеге покрытие мокрое, поэтому при запросе только покрытия мокрое получает 1.0. Если после добавления других отчётов нужно увидеть противоречащие доли, отключите нормировку и посмотрите массу пустого множества.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверка имён столбцов переменных перед соединением таблиц {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · Принцип и параметры](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

При импорте таблицы отношений поместите имена столбцов в кортеж в исходном порядке и сначала проверьте повторяющиеся и пустые столбцы. В примере погода и состояние дороги — два допустимых имени, поэтому возвращаемое значение равно None, а проверка даёт True. Далее также проверьте число и порядок столбцов в фактических строках данных.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Объединение нескольких путей, ведущих к одному отношению {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · Принцип и параметры](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

При поиске причины итоговой массы вывода сначала убедитесь, хранит ли таблица обычные массы или натуральные логарифмы масс. В примере в пустую таблицу записывается один обычный путь, после чего таблица даёт 0.5. В логарифмическом режиме все пути нужно сначала прологарифмировать; простое суммирование значений таблицы перестанет представлять общую массу.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Согласование общих столбцов двух отчётов датчиков {#usage-dstz.evpiece.network._join}

[`_join` · Принцип и параметры](../../../api/evpiece/network.md#dstz.evpiece.network._join)

Одна и та же физическая величина должна иметь одинаковые имена столбцов и единицы в обеих таблицах, чтобы сопоставиться по значению. В примере обе стороны поддерживают только температуру 30; после соединения остаются тот же столбец, та же строка и единичная масса, поэтому сравнение истинно. Если имена двух столбцов различаются, соединение будет считать их разными переменными.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Поиск причины, почему одноимённые столбцы не нашли совпадающих строк {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · Принцип и параметры](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Передайте во внешнюю функцию соединения два отчёта только со столбцом температуры и сохраните исходные массы, чтобы увидеть конфликт. В примере с одной стороны только 30, с другой только 31, поэтому ни одна строка не удовлетворяет обеим записям и получается пустое множество. Сначала проверьте единицы и точность измерения, а затем судите, действительно ли два наблюдения взаимоисключающи.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Проверка совместимой массы после удаления последнего столбца {#usage-dstz.evpiece.network._project}

[`_project` · Принцип и параметры](../../../api/evpiece/network.md#dstz.evpiece.network._project)

Когда группа переменных не связана с запросом, можно указать пустой кортеж как целевые столбцы и проверить, сколько совместимой массы осталось. В примере строка с температурой 30 после проекции превращается в пустой кортеж, и множество, содержащее её, по-прежнему имеет массу 1.0. Отличайте таблицу с одной строкой из нуля столбцов от пустого отношения без строк: последнее обозначает конфликт.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
