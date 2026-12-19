# Дисконтирование и преобразование в вероятности

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Распределить поддержку составного события по отдельным классам {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

Когда нужно вычислить ожидаемую выгоду для каждого класса, можно сначала поровну разделить массу составного фокального элемента между его членами.
В первом примере у A уже есть 0.4, и к ним добавляется 0.3, поэтому A и B получают 0.7 и 0.3 соответственно.
Во втором примере сначала исключается конфликт 0.8, а A в остатке получает 1.0; при изложении результата следует также указать, сколько конфликта было исключено.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Собрать встретившиеся классы из имеющихся отчётов {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

При импорте данных сначала проверьте, что составные классы представлены множествами. В примере множество даёт два класса A и B, а строка AB — только один класс. Если в бизнес-каталоге есть ещё никогда не встречавшиеся классы, то для последующих операций с полной рамкой следует использовать сам бизнес-каталог.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Уменьшить точечную поддержку в соответствии со степенью доверия к источнику {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

Если решено сохранить восемь десятых поддержки некоторого источника, задайте доверие 0.8 и проверьте, что полное множество содержит все возможные классы.
В примере A уменьшается с 0.6 до 0.48, а исходная масса полного множества после масштабирования получает ещё 0.2 и в итоге равна 0.52.
Добавленная часть означает неопределённость класса, и её нельзя целиком отнести к B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## Посмотреть, какую совместимую поддержку получил каждый класс {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

Чтобы отсеять классы, исключённые отчётом, можно по отдельности посмотреть правдоподобие одиночек.
В примере отчёт поддерживает только красный, и запрос по одноэлементному множеству с red даёт 1.0.
Если несколько классов одновременно входят в один фокальный элемент, их значения могут быть одновременно высокими, и складывать их как полную вероятность нельзя.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Распределить вероятности пропорционально совместимой поддержке классов {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

Если нужно, чтобы составной фокальный элемент сначала отдавал полную поддержку каждому члену, вычислите правдоподобие одиночек и затем нормируйте их вместе.
В примере правдоподобие A равно 1, B — 0.5, поэтому вероятность A приблизительно 0.667.
Для доступа к значению используйте ключ — скаляр A в обёртке, он отличается от ключа-множества при запросе контурной функции.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Сравнить веса после преобразования у фокальных элементов разного размера {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

Когда масса точечного и составного фокальных элементов одинакова и нужно выделить фокальный элемент, поддержка которого после деления на число подмножеств более сконцентрирована, можно выбрать показатель больше 1.
В примере два фокальных элемента изначально занимали по половине; при показателе 2 точечный A занимает 0.75, а составной — 0.25.
Здесь 0.75 по-прежнему масса фокального элемента; если нужны вероятности классов, требуется ещё преобразование вероятностей.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Вычислить правдоподобие утверждения по трёхзначным записям {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · Принцип и параметры](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Каждая запись использует один и тот же набор вершин и задаёт истину, ложь или полуистину для каждой из них. Сначала такие записи проектируются на множества, а затем через `pl` складываются массы, пересекающиеся с целью. Обе строки ниже не исключают A.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
