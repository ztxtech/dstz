# Генерация множеств и подмножеств

[`dstz.element.combination` API](../../../api/element/combination.md)

## Объединить записи со скаляром и одноэлементным множеством {#usage-dstz.element.combination.focal_set}

[`focal_set` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination.focal_set)

Разные источники данных могут записывать один и тот же цвет строкой или одноэлементным множеством; перед суммированием масс представление можно привести к одному виду.
В примере подтверждается, что red превращается в множество из одного цвета.
При встрече перестановки нужно сначала решить, отбрасывать ли порядок, а затем явно преобразовать её.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## Различить кандидатов, ожидающих разрешения, и одновременно выполняющиеся события {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination.ternary_features)

Зафиксируйте порядок утверждений и для каждого фокального элемента постройте признаки вершин. Если известно, что A и B истинны одновременно, присвойте обоим по 1.
Запись ниже означает, что A и B ещё предстоит различить, а C уже исключено.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## Построить полную трёхзначную таблицу истинности {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

Сначала зафиксируйте порядок утверждений, затем попарно сопоставьте коды строк с утверждениями. Для двух проверок есть девять записей, включая одновременное обнаружение, одновременное исключение и случай, когда хотя бы одна проверка даёт полуистину.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## Проверить, сколько состояний содержит каждый фокальный элемент в распределении максимальной энтропии {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

Зафиксируйте размер рамки и попозиционно исключите −1, оставив атомы, соответствующие 0 и 1.
При двух атомах есть пять равномассовых кодов, из которых три проецируются в одно и то же двухэлементное множество.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## Подготовить буквенные метки для ручных вычислений малого размера {#usage-dstz.element.combination.simple_space}

[`simple_space` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination.simple_space)

При вычислении с тремя взаимоисключающими гипотезами достаточно передать их число, чтобы получить удобные для записи метки.
Пример выводится как A, B, C только после сортировки; сам исходный набор порядка не имеет.
Если использовать его для индексов вектора, сохраните именно этот отсортированный порядок.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## Перечислить события-кандидаты, включая пустое множество {#usage-dstz.element.combination.powerset}

[`powerset` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination.powerset)

При проверке конфликтов, возникающих при комбинировании, поместите два атома в одну рамку и включите опцию пустого множества.
В примере четыре элемента означают по порядку пустое множество, только A, множество из двух и только B.
Первый элемент показывается как пустой кортеж только для сортировки; фактически фокальный элемент по-прежнему хранит множество.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Найти проблему повторной упаковки членов подмножества {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · Принцип и параметры](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

Когда вручную созданные атомы смешаны с элементами, созданными инструментом, можно проверить промежуточные значения до составления подмножества.
В примере с A снимается один слой обёртки, а B остаётся как есть; тогда последующее множество можно напрямую сравнивать с исходными метками.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
