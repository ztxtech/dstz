# Построение распределений максимальной энтропии

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Построить эталон максимальной энтропии по собственному правилу событий {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · Принцип и параметры](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

Сначала выберите пространство атомов, затем решите, различает ли событие порядок. В примере булеан порождает два одноэлементных класса и одну комбинацию — всего три события-кандидата.
Внутри каждого одноэлементного класса есть одно состояние, у комбинации их три, поэтому массы по порядку равны 0.2, 0.2 и 0.6.
Если нужно только ограничить диапазон подсчёта внутренних состояний, можно передать функцию фильтрации; события-кандидаты при этом сохранятся.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Вычислить верхнюю границу энтропии Денга для небольшой рамки различения {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · Принцип и параметры](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

Чтобы понять, насколько энтропия Денга распределения далека от верхней границы, сначала постройте эталон с тем же числом атомов, а затем вычислите его энтропию через deng_entropy.
При двух атомах полное множество содержит три непустых подмножества и получает массу 0.6, а два одноэлементных класса делят оставшиеся 0.4 поровну.
При нулевом числе атомов возвращается пустое отображение; перед сравнением убедитесь, что в рамке есть доступные классы.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Построить эталон максимальной энтропии для событий с порядком следования {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · Принцип и параметры](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

Сравнивая перестановочную энтропию результатов упорядочивания, постройте эталонное распределение по числу атомов, которые могут участвовать в упорядочивании.
В примере A перед B и B перед A получают по 0.4, а две одноэлементные перестановки — по 0.1.
Сохраняйте порядок в кортеже при вычислении перестановочной энтропии: преобразование в множество объединит противоположные порядки.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
