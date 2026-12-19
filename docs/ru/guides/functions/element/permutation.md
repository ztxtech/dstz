# Сохранение порядка кандидатов

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## Перечислить все непустые ранжирования двух кандидатов {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · Принцип и параметры](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

Когда нужно учитывать и выбор одного, и выбор обоих, передайте двух кандидатов и оставьте настройки по умолчанию.
Пример перечисляет четыре результата, причём A впереди и B впереди считаются разными.
Если нужно также представить конфликт, включите опцию пустой перестановки.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Отфильтровать общих кандидатов в порядке основного списка {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · Принцип и параметры](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Список, ранжирование которого нужно сохранить, поместите слева; другой список используется только для фильтрации.
В первом примере 3 всё ещё стоит раньше 2, во втором оба вхождения 1 удаляются, так как правой стороной они не приняты.
При перестановке двух списков порядок сохранённых элементов может измениться.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Объединить два ранжирования и выявить ничьи {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · Принцип и параметры](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

Оба ранжирования нужно читать многократно, поэтому сначала преобразуйте одноразовые итераторы в кортежи.
В первом примере объединённая позиция c раньше, чем у b, поэтому результат только один.
Во втором примере a и b попадают в ничью, получаются два одноэлементных кандидата; при распределении массы нужно учитывать оба результата.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверить порядок меток перед разворотом перестановок {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · Принцип и параметры](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

Когда в ранжировании смешаны обёрнутые элементы и исходные метки, проверьте, распакованы ли члены, переданные конструктору перестановок.
Пример возвращает B, A, показывая, что первый элемент после снятия обёртки всё ещё стоит первым.
Если вход уже является множеством, восстановить исходное ранжирование по нему невозможно.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Проследить несколько результатов, порождённых ничьими позиций {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · Принцип и параметры](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

При отладке пересечения по порядковым кодам два полностью противоположных ранжирования цветов могут вызвать внутренний шаг группировки.
Красный и синий оба попадают в код позиции 1, из группы каждый раз выбирается только один цвет, поэтому внешний вызов даёт два одноэлементных кортежа.
Этот шаг происходит внутри функции, эффект группировки можно проверить по возвращаемым кандидатным порядкам.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
