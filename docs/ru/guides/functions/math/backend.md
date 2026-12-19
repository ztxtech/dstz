# Переключение бэкендов массивов

[`dstz.math.backend` API](../../../api/math/backend.md)

## Узнать, какая библиотека будет использована в следующих вычислениях {#usage-dstz.math.backend.get_backend}

[`get_backend` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.get_backend)

Если тип массива не совпадает с ожидаемым, можно сначала запросить бэкенд в том блоке кода, где выполняются вычисления.
Пример возвращает `'numpy'`, значит, сейчас используется NumPy. Если обучению нужно сохранить градиенты PyTorch,
перед вызовом числовых функций переключитесь через `use_backend('torch')`.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Переключить бэкенд только для одного вычисления {#usage-dstz.math.backend.use_backend}

[`use_backend` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.use_backend)

Поместите преобразование массивов, вычисление модели и вычисление потерь в один блок `with`. Пример печатает `numpy`,
то есть внутри блока используется NumPy. Для тензоров PyTorch передайте `'torch'`, для массивов JAX — `'jax'`.
Выход из блока восстанавливает прежнюю настройку, а уже созданные массивы сохраняют свой тип.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Писать одну и ту же последовательность операций с массивами для нескольких бэкендов {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.array_namespace)

При расширении численных алгоритмов вызывайте функции текущего бэкенда через `arrays` внутри блока `with`.
В примере `(1,)` создаёт вектор из одного элемента, который после преобразования в список равен `[1.0]`.
Если используется JAX, поместите в блок и последующие операции, которым нужна двойная точность.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Поместить входные данные на то устройство, где находится модель {#usage-dstz.math.backend.as_array}

[`as_array` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.as_array)

Целые числа из списка можно передавать напрямую: `[0, 1]` из примера превращается в `[0.0, 1.0]` двойной точности.
Если модель находится на устройстве PyTorch, отличном от устройства по умолчанию, переключитесь на `'torch'` и передайте `like=features`,
чтобы новый массив оказался на том же устройстве, что и тензор признаков.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Подготовить фиксированную базисную матрицу для правил преобразования {#usage-dstz.math.backend.constant}

[`constant` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.constant)

Передавайте по строкам списки чисел одинаковой длины. В примере одна внешняя строка с двумя элементами, поэтому форма равна `(1, 2)`.
Здесь всегда получается массив NumPy. Чтобы вычислять вместе с тензорами модели, переведите его в текущий бэкенд через `as_array`.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Вычислить логарифм гамма-функции в потерях на свидетельствах {#usage-dstz.math.backend.special_functions}

[`special_functions` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.special_functions)

При написании потерь классификации или регрессии сначала выберите бэкенд, совпадающий с моделью, а затем возьмите из этого модуля `gammaln` или `digamma`.
Пример проверяет себя на `1.0`: значение гамма-функции равно 1, поэтому её логарифм равен `0.0`.
Если бэкенд по умолчанию сообщает об отсутствии SciPy, установите `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Проверить неположительные числа перед взятием логарифма {#usage-dstz.math.backend.checked}

[`checked` · Принцип и параметры](../../../api/math/backend.md#dstz.math.backend.checked)

Постройте массив условия из самого входа и передайте возвращённое значение в последующие вычисления. В примере единственное значение `1.0` больше нуля,
поэтому исходное значение сохраняется. При немедленном вычислении ноль вызывает заданное сообщение об ошибке, а при трассировке JAX следует проверять `NaN` в результате.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
