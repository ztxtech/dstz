# Обработка дублирующихся источников

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Выделить простые множители поддержки из одной порции свидетельств {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · Принцип и параметры](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

Когда нужно сравнить поддержку, которую два источника дают одному и тому же утверждению, сначала выберите общую рамку и проверьте, что масса полного множества положительна.
В примере канонический вес A равен 0.25, что соответствует множителю, дающему A поддержку 0.75.
При сохранении результата декомпозиции сохраняйте и рамку; если смотреть только на возвращённые ключи, B будет упущен.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Восстановить исходное назначение масс по сохранённым весам {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · Принцип и параметры](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

При чтении результата декомпозиции передавайте вместе с ним исходную полную рамку. В примере пустая таблица весов отдаёт 1.0 целиком полному множеству,
что означает отсутствие смещения в сторону отдельного класса. После добавления веса A, равного 0.25, A в одиночку получает 0.75;
этот пример позволяет проверить, не записали ли при хранении массу поддержки вместо весов.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Объединить отчёты, которые могут многократно ссылаться на одно наблюдение {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · Принцип и параметры](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

Когда два отчёта могут повторно использовать одно и то же наблюдение, сначала проверьте, что оба сохраняют положительную массу на одном и том же полном множестве.
Пример дважды передаёт один и тот же отчёт, и результат совпадает с исходным отчётом, поэтому сравнение даёт True.
Если по этому результату предстоит принимать решение, сначала проверьте, сохраняет ли результат конъюнкции массу пустого множества.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
