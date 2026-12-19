# Построение и обновление функций масс

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Записать массу одного класса и группы кандидатов {#usage-dstz.core.distribution.Evidence}

[`Evidence` · Принцип и параметры](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

Прогноз погоды может прямо поддерживать дождь или лишь устанавливать, что имеет место одно из двух — дождь или ясно. Запишите две массы соответственно на одноточечном множестве и на множестве кандидатов; в примере получаются две записи с суммарной массой 1. Перед объединением свидетельств также нужно проверить, что каждый вес неотрицателен.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Построить распределение свидетельств из существующего отображения {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · Принцип и параметры](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

При импорте сразу нескольких суждений сначала оберните фокальные элементы в элементы, а веса приведите к числам с плавающей точкой. Число 1 в примере означает одну запись. Чтобы проверить нормировку, нужно отдельно вычислить сумму всех весов.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Записывать или обновлять существующий вес по одному элементу {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · Принцип и параметры](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

При поочерёдном чтении результатов датчиков можно сначала создать пустое распределение, а затем присваивать значения с одним и тем же представлением фокального элемента. Пример читает обратно 1.0, показывая, что масса сохранена. Повторное присваивание тому же ключу перезаписывает старое значение; для накопления нужно сначала прочитать старое значение.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Найти вес существующей записи по метке {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · Принцип и параметры](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

При запросе используйте тот же тип метки, что и при записи; сохранять исходный объект ключа не нужно. Пример заново оборачивает строку A и всё равно читает 1.0. Если отсутствующий фокальный элемент следует считать нулём, после проверки типа ключа можно использовать get со значением по умолчанию.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
