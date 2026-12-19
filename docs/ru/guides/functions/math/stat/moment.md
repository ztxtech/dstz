# Вычисление энтропии, информационного содержания и моментов

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Вычислить взвешенное среднее квадрата количества информации {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

Чтобы фокальные элементы с большим количеством информации сильнее влияли на статистику, выберите количество информации в качестве функции значений и задайте порядок 2.
В примере количества информации трёх фокальных элементов равны 1, 2 и 2; после возведения в квадрат и взвешивания по массе получается 2.5.
Если интересует разброс количества информации вокруг среднего, используйте information_var: она сначала вычитает среднее.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Измерить неопределённость, пока классы-кандидаты не различены {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

Когда запись позволяет лишь утверждать, что класс находится между A и B, вся масса помещается в множество, содержащее оба.
У этого множества три непустых подмножества, поэтому даже при одном фокальном элементе энтропия Deng всё равно около 1.585 бит.
Перед передачей удалите заполнители с нулевой массой, иначе при вычислении количества информации одного фокального элемента возникнет ошибка.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Вычислить максимальную энтропию Deng непосредственно по числу атомов {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

Чтобы сравнить энтропию множественного свидетельства с теоретическим пределом, передайте число атомов всей рамки.
Трём атомам соответствуют 19 равномассовых состояний. Если нужны также оптимальные массы каждого множества,
на небольшой рамке можно вызвать `max_deng_entropy_distribution`.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Сравнить степень распределённости массы между фокальными элементами {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

Если важно лишь, на сколько разных вариантов распределена масса и равномерно ли она распределена, рассматривайте каждый вариант как ключ.
В следующем примере два одноэлементных класса занимают по половине, и энтропия равна 1 бит.
Если всю массу перенести на одно множество из двух классов, здесь останется один вариант и энтропия упадёт до нуля.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Оценить, сколько вариантов всё ещё остаётся у каждого свидетельства {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

Когда разметчик может указать лишь набор альтернативных меток, поместите эти метки в одно множество и сохраните общую массу группы.
В примере вся масса указывает на множество из двух вариантов, и неспецифичность равна 1 бит.
Если разделить её между двумя одноэлементными классами поровну, у каждого свидетельства останется один вариант и показатель станет равен нулю.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Оценить неопределённость в упорядоченных свидетельствах {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

При записи результата упорядочивания храните порядок в кортеже и назначайте разным порядкам отдельные массы.
В примере вся масса приходится на кортеж, где A стоит перед B; эти два атома образуют две одноэлементные и две полные перестановки.
Четырём внутренним состояниям соответствуют 2 бита, поэтому вручную разбивать запись на четыре не требуется.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Вычислить верхнюю границу энтропии с сохранением порядка перестановки {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Передайте общее число атомов, которое может участвовать в упорядочивании. Для трёх атомов число внутренних состояний
по группам длин равно `3 × 1 + 6 × 4 + 6 × 15 = 117`. Чтобы увидеть оптимальные массы каждого порядка,
на небольшой рамке можно вызвать `max_rps_entropy_distribution`.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Проверить, насколько различается количество информации разных фокальных элементов {#usage-dstz.math.stat.moment.information_var}

[`information_var` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

При сравнении двух распределений с близким средним количеством информации сначала убедитесь, что сумма масс каждого равна 1, затем сравните дисперсию количества информации.
В примере количества информации трёх одноэлементных классов равны 1, 2 и 2 бит и отличаются от взвешенного среднего 1.5 на полбита, поэтому дисперсия равна 0.25 бит².
Пустое отображение тоже даёт ноль, поэтому, увидев нулевую дисперсию, сначала убедитесь, что во входе действительно есть данные.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Сравнить количество информации одноэлементного и упорядоченного события {#usage-dstz.math.stat.moment.information_content}

[`information_content` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

Сначала определите, какие внутренние состояния подсчитывать, затем передайте массу этого фокального элемента в исходном распределении.
При одинаковой массе 0.5 у одноэлементного A есть лишь одно внутреннее состояние, и количество информации равно 1 бит.
Если для упорядоченных A и B выбрать генератор перестановок, четыре внутренних состояния увеличат количество информации до 3 бит; при стандартном булеане один порядок не учитывался бы.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Найти фокальные элементы с количеством информации выше среднего {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

Возьмите фокальный элемент и его массу из одного распределения масс, сохранив полное распределение для вычисления среднего.
Если есть только один одноэлементный класс, отклонение равно нулю. Во втором примере количество информации A равно 1 бит, что ниже среднего 1.5, поэтому результат равен минус 0.5 бит.
Если нужно отобрать записи с количеством информации выше среднего, оставьте фокальные элементы с положительным отклонением.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Внутренняя реализация

Эти вспомогательные функции предназначены для чтения исходного кода и отладки.

### Проверить допустимый диапазон входа для максимальной энтропии {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

Сначала подсчитайте по данным число различных атомов, затем вычисляйте верхнюю границу. При одном атоме всё ещё есть одно допустимое состояние,
а для пустой рамки нет непустых фокальных элементов, которым можно назначить положительную массу.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Найти записи с нулевой массой, которые пропускаются при вычислении энтропии {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

При отладке статистических функций перебор этого внутреннего генератора показывает, какие записи действительно участвуют в сумме.
В примере масса A равна нулю, поэтому в выход попадает только B с массой 1, а для пустого отображения записей нет.
При проверке всех данных нужно пройти генератор до конца: недопустимые значения следующих записей обнаруживаются только при чтении.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Проверить число внутренних состояний фокального элемента-перестановки {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · Принцип и параметры](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Передайте число различных атомов в фокальном элементе. Три атома дают 3 одноэлементных перестановки,
6 двухэлементных перестановок и 6 полных перестановок, всего 15.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
