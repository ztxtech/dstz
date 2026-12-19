# Пакетная обработка векторов масс

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Преобразовать словарь фокальных элементов в вектор, пригодный для пакетных вычислений {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · Принцип и параметры](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

При подготовке к объединению нескольких записей сначала зафиксируйте одинаковый список атомов для всех записей. В примере синий стоит перед красным,
поэтому масса, поддерживающая только красный, находится по индексу `2`. Следующая запись, даже если в ней есть только синий, должна использовать тот же список.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Прочитать фокальные элементы одного образца из пакетной операции {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · Принцип и параметры](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Выберите одну строку из пакета и восстановите её в порядке атомов, использованном при кодировании. В примере первый элемент `0.25` сохраняется как масса пустого множества.
Если подтверждено, что `1e-14` — ошибка округления, задайте `atol=1e-12`, чтобы отфильтровать её. При обучении декодируйте только после завершения дифференцирования.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Вычислить верхнюю и нижнюю границы поддержки для кандидата {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · Принцип и параметры](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Для одного и того же вектора сначала вычислите `belief` по умолчанию, затем выберите `plausibility`. В примере индекс `1` соответствует
первому атому: явная поддержка для него равна `0.5`, а если учесть массу, которая ещё может его поддержать, получается `0.75`.
Для восстановления масс задайте `inverse=True`, а если полная масса не равна 1, передайте `total_mass`.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Выполнить пакетное суммирование без построения больших матриц {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · Принцип и параметры](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Помещайте массу каждого образца в последнее измерение. Если нужно узнать, какие фокальные элементы содержат заданное множество, выберите `commonality`,
а если нужно учитывать только фокальные элементы, лежащие внутри множества, — `implicability`. Второй пример после прямого и обратного преобразования восстанавливает
`[0.25, 0.75]`; при обращении нужно использовать то же значение `domain`, что и в прямом преобразовании.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Однократно объединить векторы масс, выданные двумя пакетами моделей {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · Принцип и параметры](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

Последние измерения обеих сторон должны использовать один и тот же порядок подмножеств. В примере две модели выбирают только первый и только второй атом соответственно.
Конъюнкция по умолчанию помещает массу по индексу `0`, что означает полный конфликт. После перехода к `disjunctive` масса переходит в последний элемент,
показывая, что оба атома сохранены как кандидаты. При пакетном входе результат для каждой строки читается тем же способом.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
