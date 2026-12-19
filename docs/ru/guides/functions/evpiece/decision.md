# Принятие решений на основе свидетельств

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Решить, следует ли отказаться от решения среди равных кандидатов {#usage-dstz.evpiece.decision.decide}

[`decide` · Принцип и параметры](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

Когда можно выбрать только один класс, сначала посмотрите, даёт ли критерий по умолчанию единственный ответ. В примере вся масса лежит на множестве из A и B;
после равного деления они равны, и выбор первого элемента множества потерял бы информацию о ничьей.
Чтобы сохранить вариант отказа, используйте `bel_reject`: во втором примере 0.4 для A ниже 0.6 для его дополнения,
поэтому возвращается пустое множество и эту запись можно отправить на проверку.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## Восстановить вложенное свидетельство из вероятностей классификации {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · Принцип и параметры](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

Получив вероятности от классификатора, сначала проверьте, что классы взаимоисключают друг друга и сумма вероятностей равна 1.
В примере вероятности A и B равны 0.75 и 0.25; множество из обоих получает 0.5,
а оставшиеся 0.5 отдаются только A. Повторный расчёт BetP проверяет исходные вероятности, но те же вероятности могут получаться и из другого распределения масс.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
