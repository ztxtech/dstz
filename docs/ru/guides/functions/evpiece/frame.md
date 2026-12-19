# Преобразование между рамками различения

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Отобразить отчёт по грубым классам на детальный каталог классов {#usage-dstz.evpiece.frame.refinement}

[`refinement` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

Старый отчёт указывал только крупный класс a; если новый каталог делит его на 1 и 2, задайте для a блок из этих двух подклассов.
В примере 1.0 остаётся на всём блоке, что означает лишь знание, что верен один из двух.
После этого свидетельство можно объединить с детальным, не деля массу пополам между двумя подклассами вручную.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Свести прогнозы по детальным классам в свидетельство о крупных классах {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

При представлении результатов по крупным классам используйте тот же каталог, что и при уточнении: крупный класс — ключ, множество подклассов — значение.
В примере детальный класс 1 уже определённо относится к a, поэтому крупный класс a получает 1.0.
Если один фокальный элемент охватывает два крупных класса, масса сохраняется на множестве из этих двух крупных классов.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Дополнить одномерный отчёт неизвестным вторым измерением {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

Чтобы объединить одномерный отчёт с совместным, сначала перечислите все возможные значения второго измерения и согласуйте порядок столбцов.
В примере известное значение a слева, а справа только 1, поэтому одноэлементное множество из пары получает 1.0.
Если справа есть и другие значения, включите их все в полное множество: весь набор возможных комбинаций делит исходную массу.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Извлечь свидетельство по одному столбцу из совместной записи по двум столбцам {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

В совместной записи пары помещаются в множество, после чего указывается столбец, который нужно сохранить.
В примере сохраняется левый столбец, поэтому одноэлементное множество с a получает 1.0. Если важен правый столбец, выберите координату 1 и запрашивайте результат по значению правого столбца.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Привести к одному виду точечные фокальные элементы перед преобразованием {#usage-dstz.evpiece.frame._transform}

[`_transform` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

При работе с данными, где смешаны скаляры и множества, в качестве отображения можно сначала использовать конструктор множества.
В примере скаляр 1 превращается в множество из одного 1, а найденная масса по-прежнему равна 1.0.
Своё отображение должно покрывать все ключи: при проверке отображения проходят и элементы с нулевой массой.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Проверить, что у каждого тонкого класса есть ровно один владелец {#usage-dstz.evpiece.frame._owners}

[`_owners` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Перед агрегацией тонких классов сначала перечислите для каждого грубого класса входящие в него тонкие.
В примере таблица обратного поиска указывает для тонкого класса 1 грубый класс a, по ней потом можно напрямую относить классы.
Если 1 попал сразу в два грубых класса, сначала исправьте разбиение, а затем выполняйте огрубление.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Проверить, какие подклассы входят в раскрытый грубый фокальный элемент {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

При поиске пропусков в результате уточнения передайте во внешнюю функцию уточнения фокальный элемент из одного a и его разбиение.
В примере возвращается True: значит, в раскрытом множестве есть и 1, и 2.
Если исходный фокальный элемент содержит несколько крупных классов, ожидаемый результат должен быть объединением всех соответствующих блоков.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Проверить, правильно ли выполняется дедупликация после проекции нескольких строк {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · Принцип и параметры](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Передайте во внешнюю функцию маргинализации две строки с одинаковым левым и разным правым столбцом и сохраните левый столбец.
В примере сравнение даёт True: после проекции от двух строк остаётся один a.
Обе строки изначально входили в один фокальный элемент, поэтому массу этого фокального элемента следует учитывать только один раз.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
