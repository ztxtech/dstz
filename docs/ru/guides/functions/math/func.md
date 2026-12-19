# Вычисление границ доверия и правдоподобия

[`dstz.math.func` API](../../../api/math/func.md)

## Оценить верхнюю границу поддержки, которую может получить класс-кандидат {#usage-dstz.math.func.pl}

[`pl` · Принцип и параметры](../../../api/math/func.md#dstz.math.func.pl)

При отборе классов-кандидатов поместите нужные классы в одно множество и посмотрите, какая масса с ним совместима. В примере масса 0.4 поддерживает только A, а остальные 0.6 пока не определены между A и B, поэтому B может получить не более 0.6. Чтобы увидеть долю, уже явно поддерживающую B, запросите доверие для того же множества.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Найти свидетельства, одновременно допускающие несколько классов-кандидатов {#usage-dstz.math.func.q}

[`q` · Принцип и параметры](../../../api/math/func.md#dstz.math.func.q)

Чтобы узнать, сколько свидетельств всё ещё допускают и A, и B, поместите оба в одно множество запроса. В первом примере условию удовлетворяет только фокальный элемент, покрывающий оба класса, поэтому получается 0.6. Во втором примере запрос пустого множества суммирует все непустые фокальные элементы и даёт 0.75; оставшиеся 0.25 — масса, уже назначенная пустому множеству.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## Проверить явную поддержку, уже полученную отдельным классом {#usage-dstz.math.func.bel}

[`bel` · Принцип и параметры](../../../api/math/func.md#dstz.math.func.bel)

Если для решения требуется, чтобы не менее половины массы явно поддерживало A, поместите в множество запроса только A. В примере масса 0.6 допускает и B, поэтому явно отнести к A можно только 0.4, что пока не достигает условия решения. В этот момент можно сохранить оба класса-кандидата и ждать новых свидетельств.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
