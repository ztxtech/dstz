# Кодирование и восстановление перестановок матрицами смежности

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Записать частичное упорядочение в фиксированной рамке {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

Все упорядочения используют один и тот же порядок строк и столбцов. В примере B стоит перед A, поэтому во второй строке и первом столбце стоит 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Восстановить упорядочение по матрице смежности {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Передайте метки в том порядке строк и столбцов, который использовался при кодировании. Если в матрице только один активный узел, декодирование даёт одноэлементную перестановку.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Отфильтровать недопустимые коды перестановок {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

В примере оба элемента присутствуют, но не соединены, поэтому определить порядок нельзя. Если нужна конкретная причина, вызовите функцию декодирования напрямую.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Удалить кандидатов из середины упорядочения {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

После выбора первого и третьего элементов новая матрица непосредственно связывает их в первой строке и третьем столбце.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Различить одинаковый состав и одинаковый порядок {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

В примере оба элемента присутствуют в исходном упорядочении, но в обратном порядке. Для проверки только состава можно передать `ordered=False`.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Решить, какое упорядочение наследуют общие кандидаты {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

Слева A стоит перед C, а справа порядок обратный. При правом пересечении получаются C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверить метки в перестановке {#usage-dstz.element.adjacency._labels}

[`_labels` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Передайте функции перестановочный фокальный элемент, чтобы прочитать его исходный порядок. Рамка проверяется по тому же правилу.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Прочитать исходные элементы дискретной матрицы {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · Принцип и параметры](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Сначала проверьте исходные значения, а затем извлекайте рёбра, чтобы не принять дробное значение после округления за допустимый путь.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
