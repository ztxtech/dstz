# Подбор статей по вопросу

Сначала выберите исследовательский вопрос, а затем сопоставьте входные данные, предположения и результаты двух работ. Во втором столбце перечислены вопросы, на которые нужно ответить при внимательном чтении, в третьем — соответствующее упражнение или вход к исходному тексту. Названия книг и статей даны в сокращённом виде; полные названия и выходные данные см. в [списке литературы](#references) в конце страницы. Номера глав и страниц антологии можно найти в [покнижном путеводителе](classics.md). Если нужны учебные материалы, сборники трудов конференций или другие реализации, перейдите к разделу [Курсы и программное обеспечение](#resources).

## Станция 1: нижние вероятности и статистический вывод

| Работа | Вопрос для внимательного чтения | Практическая проверка |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | Как два прообраза многозначного отображения — внутренний и внешний — задают границы вероятности? | [Построить массу по четырём записям](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | Какие части выборочной информации статистического вывода можно объединить? | [Сравнить два способа обусловливания](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | Какие зависимости существуют между простой опорой, весами, ортогональной суммой и уточнением рамки? | [Конъюнкция](combination.md) и [каноническое разложение](decomposition.md) |
| [Fagin и Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | Почему поочерёдное обновление совместимых вероятностей сохраняет более широкий интервал? | [Вычислить 0.4 и 0.7](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | Как объём выборки и сила априорного распределения влияют на интервал прогноза? | [Оставить место кандидатам с нулевым счётом](possibility.md) |
| [Martin и Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | Как обоснованность прогнозирующего случайного множества ограничивает поддержку ошибочных утверждений? | [Вывести 90%-ное покрытие из точечного Pl](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | Как перенести требования надёжности вывода в оценку действий? | Сначала вычислите [наихудшие ожидаемые потери при зонте](decisions.md), затем проверьте по оригиналу, относительно какой опоры интеграл Choquet оценивает действия |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | Чем положение функции доверия в пространстве доверий отличается от множества допустимых распределений в вероятностном пространстве? | [Перечислить четыре вершины кредального множества](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | Какие области плоскости концов соответствуют включению, пересечению и покрытию? | [Интегрирование по интервалам](continuous.md) |

**Пример.** Пусть концы случайного интервала удовлетворяют $0\le l\le r\le1$, а совместная плотность равна 2. Чтобы интервал целиком лежал в левой половине, требуется $0\le l\le r\le1/2$; область интегрирования — треугольник площади $1/8$, вероятность равна $2\times1/8=1/4$. Чтобы интервал покрывал середину, требуется $0\le l\le1/2\le r\le1$; область интегрирования — прямоугольник площади $1/4$, вероятность равна $2\times1/4=1/2$.

## Станция 2: убеждение, возможность и действие

| Работа | Вопрос для внимательного чтения | Практическая проверка |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | Почему распределение возможности оценивает объединение через максимум? | [Вложенные множества](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | Как условная поддержка одного наблюдения при разных гипотезах превращается в фокальные элементы? | [Построение через произведение правдоподобий](possibility.md) |
| [Smets и Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | Когда сохранять массу пустого множества, а когда распределять её по атомам решения? | [Два уровня суждения](decisions.md) |
| [Cobb и Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | Как нормировка точечных Pl изменяет относительные шансы? | [Сравнить два преобразования](decisions.md) |
| [Dubois, Prade и Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | Когда точечной вероятности соответствует несколько масс, как выбрать вложенное представление? | [Обратное BetP](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | Как убеждение, нераспределённая масса и базовая ставка вместе определяют вероятностное ожидание? | [Изменить базовую ставку](deep.md#opinion), общий оператор мнения читайте в оригинале |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | Какие критерии дают единственное действие, а какие лишь отсеивают доминируемые действия? | [Изменить стоимость зонта](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | Как в одной модели различить случайность и границы понятий? | [Сначала максимум и сначала среднее](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | Как высота пересечения произведений меняет вероятность попадания пары фокальных элементов в выборку? | [Вычислить высоту пересечения](possibility.md#random-fuzzy), три схемы выборки читайте в оригинале |

## Станция 3: конфликт, зависимость и вычисления

| Работа | Вопрос для внимательного чтения | Практическая проверка |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, переиздание](https://doi.org/10.1142/9789814261302_0033) | Почему кандидат, который обе стороны поддерживают крайне мало, может получить всю условную массу? | [Совместимое слагаемое порядка 1/10000](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | Когда конфликт передаётся полному множеству, как размер рамки влияет на ответ? | [Ввести третьего кандидата](conflict.md) |
| [Dubois и Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | Как заставить совместимые пары брать пересечение, а конфликтующие — сохранять локальное объединение? | [Сравнить, куда уходит конфликт](conflict.md) |
| [Kennes и Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | Как накопление по одному двоичному разряду позволяет избежать явной матрицы преобразования? | [Умножение и обращение](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | Почему конъюнкция умножает суммы по надмножествам, а дизъюнкция — по подмножествам? | [Пересчитать седьмой столбец двух матриц из таблицы 10 рукописи автора](transforms.md#smets-table), затем посмотрите [диагонализацию матриц](../matrix.md) |
| [Jousselme, Grenier и Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | Как сделать пересекающиеся разные фокальные элементы ближе, чем полностью непересекающиеся? | [Сравнить отношение пересечения к объединению и расстояние](conflict.md#redistribution) |
| [Smarandache и Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | Чтобы вернуть конфликт отдельной пары обеим сторонам, какие произведения необходимо сохранить в вычислении? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin и Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | При конфликте нескольких источников какую долю получает каждый из них? | [PCR6 с передачей нескольких источников сразу](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | Если смотреть только на массу пустого множества, какие несколько случаев смешиваются? | [Два одинаковых отчёта](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | После наблюдения конфликта какие допущения модели стоит проверить заново? | [Перепроверить источники](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | Какое разложение позволяет перекрывающейся информации сработать только один раз? | [Многофакторное разложение и осторожная конъюнкция](decomposition.md) |
| [Cheng и Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | Сколько фазовых вкладов атомов содержит одна частотная точка? | [Комплексные частотные точки и обращение](spectral.md#fourier) |
| [Cheng и Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | Почему отрицательные спектральные значения могут возникать из неотрицательных масс? | [Заполнить вручную таблицу знаков из четырёх строк](spectral.md) |
| [Landes и Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | Когда повышение поддержки одной гипотезы и сужение вероятностного интервала дают разные оценки? | [Сравнить независимый радар и пересланную запись](lab.md), контрпримеры для двух типов утверждений читайте в оригинале |
| [Pichon, Landes и Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | При переходе к модели свидетельств как представить частично надёжный источник? Какое допущение изменило вывод? | Сопоставьте с предыдущей работой и сначала вычислите [дисконтирование надёжности](conflict.md) |
| [Dezert и Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | Если исходные утверждения допускают перекрытие, какие пересечения могут остаться непустыми? Какие исключены ограничениями? | [Перебрать состояния упаковки для сравнения](conflict.md#overlap), построение гиперстепенного множества читайте в оригинале |
| [Shenoy и Shafer · Axioms for Probability and Belief-Function Propagation, издание антологии](https://doi.org/10.1007/978-3-540-44792-4_20) | Какому дистрибутивному свойству должны удовлетворять локальные вычисления? | [Исключение переменных](networks.md) |
| [Sangalli, Krak и de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | Насколько шире консервативный интервал, полученный распространением Bel и Pl, по сравнению с прямым перебором совместимых вероятностей в сети? | [Цепь из трёх переменных](networks.md), приближённые алгоритмы для кредальных сетей читайте в оригинале |

## Станция 4: многокритериальные суждения и расширенные представления {#rule-papers}

| Работа | Вопрос для внимательного чтения | Практическая проверка |
| --- | --- | --- |
| [Yang и др. 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | Что определяет степень активации правила, а что — его заключение? | [Сопоставление, активация и синтез базы доверительных правил](reasoning.md#brb) |
| [Yang и др. 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | Как по обучающим примерам оценить веса правил, веса признаков и доверие к заключениям? | [Восстановить заключения по оценкам заказов](reasoning.md#training) |
| [Zhou и др. 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | Когда приходит новый пример, добавить правило или скорректировать старое? | [Влияние повторного добавления правила](reasoning.md#online) |
| [Chang и др. 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | Какие предпосылки и правила нужно сохранить? | [Свести вес одного признака к нулю](reasoning.md#activation), поиск структуры читайте в оригинале |
| [Liu и др. 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | Как одно правило может сохранить неопределённость самих входных данных? | [Предпосылки традиционной BRB и EBRB](reasoning.md#extended) |
| [Yang и Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | В какой член входят важность и надёжность по отдельности? | [Вручную вычислить частный случай двух источников](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | Как выразить возможность ответа вне рамки? | [Две версии происхождения одной и той же таблицы](conflict.md#open-world), обобщённое соединение читайте в оригинале |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | После перехода к комплексным массам как определяются модуль, фаза и конфликт? | [Сравнить порядок суммирования и взятия модуля](conflict.md#complex), комплексное соединение читайте в оригинале |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | Если поддержка распределена только на восемь десятых, что нормировка стирает? | [Пересчитать интегральное представление формулы (17)](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | Какая сторона определяет порядок, в котором сохраняется пересечение? | [Поменять местами левый и правый вход](graphset.md) |
| [Wang, Li и Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | Как последовательный конфликт порождает несколько кандидатов? | [Два противоположных ранжирования](ranking.md) |
| [Cheng и др. 2026 · Представление перестановки матрицей смежности](https://doi.org/10.1016/j.cja.2026.104569) | Как из повторных оценок получить рейтинг, а затем назначить массу кандидатам? | [Кодирование матрицей смежности и рейтинг](ranking.md) |
| [Zhan, Li и Deng 2024 · Random Graph Set, препринт v2](https://arxiv.org/abs/2402.13058v2) | Какие свойства относятся к общим операциям над паттернами, а какие зависят от выбранного графового оператора? | [Прямые рёбра и проекция](graphset.md) и [ненаблюдённые рёбра](graphset.md#partial-graphs) |

## Станция 5: количество информации и структурный подсчёт

| Работа | Вопрос для внимательного чтения | Практическая проверка |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | Значения случайной величины — это атомы, фокальные элементы или внутренние состояния? | [Сравнить задачи о двух выборках](information.md) |
| [Dubois и Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | Почему средний логарифм мощности измеряет неспецифичность? | [Взвешенная мера Хартли](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | Почему фокальному элементу размера два соответствуют три непустых внутренних состояния? | [Найти максимум для двух атомов](information.md) |
| [Chen и Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | Как растут внутренние состояния при учёте упорядоченных событий? | [Энтропия перестановок](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng и Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | Почему события разной длины получают разную массу в оптимальном распределении? | Сравните с [формулой (19) препринта](https://arxiv.org/abs/2203.11941v1) и [распределением максимальной энтропии](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution), попробуйте [убрать порядок](information.md#forget-order) |
| [Zhan и др. 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | Какая величина масштаба изменится при смене правила порождения внутренних событий? | [Вывести число состояний и верхнюю границу энтропии](information.md#maximum), информационную размерность читайте в оригинале |
| [Zhan, He и Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | Как связаны двухуровневый выбор подмножеств и три состояния кодирования? | [Две таблицы истинности](patterns.md#truth) |

## Станция 6: от соседей к нейронным сетям

| Работа | Вопрос для внимательного чтения | Практическая проверка |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | Если сосед с известной меткой дальше, какая часть массы растёт? | [Сдвинуть точку запроса](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | Что по отдельности контролируют положение прототипа, надёжность и принадлежность? | [Слой масс прототипов](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux и Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | Если известны только расстояния между объектами, как обучить разбиение на кластеры? | Прочитайте оригинал и сравните требования ECM к входу |
| [Masson и Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | Как конкурируют стоимость составного кластера и выброса? | [Средний образец](learning.md) |
| [Sensoy и др. 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | Может ли одно и то же предсказанное среднее получаться при разной общей концентрации? | [Функция потерь классификатора](deep.md) |
| [Amini и др. 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | Однозначно ли предсказанная плотность определяет две дисперсии? | [Фиксированное распределение Стьюдента t](deep.md) |
| [Tong, Xu и Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | Как нейронные признаки передаются слою прототипов и что принимает решающий слой? | [Размерность выхода прототипов](learning.md) |
| [Han и др. 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | Как отношение массы одиночного класса к массе полного множества упрощает комбинирование? | [Обучение на шести представлениях](../learning.md) и [разбиение данных](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | Как по попарным связям обучающих объектов обучить отображение для новых объектов? | Прочитайте оригинал и сравните с [кластеризацией](learning.md) |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | Как случайные нечёткие числа одновременно описывают положение центра и размытость? | Прочитайте оригинал и сравните с [нормальной-обратной гамма-моделью](deep.md) |
| [Shen и др. 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | Когда данных становится больше, ведёт ли себя используемая величина эпистемической неопределённости как ожидается? | [Одно среднее, разная концентрация](deep.md) |
| [Juergens и др. 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | Однозначно ли определяются решения разных функций потерь второго порядка? | Прочитайте оригинал и сравните с [разложением предсказанной дисперсии](deep.md) |
| [Zhou и др., BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | Если каналы классификации взаимоисключающие, как сеть выводит перекрывающиеся фокальные элементы? | [Составные фокальные элементы в трёхклассовой задаче](deep.md#power-set), обучение Power-Set Network читайте в оригинале |

## Курсы, сборники трудов и программное обеспечение {#resources}

Общество функций доверия и их приложений (BFAS) опубликовало материалы всех 11 лекций школы BFTA 2025, прошедшей в Гранаде. Выберите нужную лекцию в [расписании](https://www.bfasociety.org/BFTA2025/index.html#programme) и скачайте PDF. Упражнения в таблице используют DSTZ: сначала выполните их, затем сверьтесь с определениями из конспектов.

| Что хочется исследовать дальше | Соответствующая лекция | Упражнение для возврата |
| --- | --- | --- |
| От одного свидетельства ко многим | Лекция 1: основы; лекция 2: несогласованность; лекция 3: комбинирование | Почему расстояние между [одинаковыми отчётами](conflict.md) равно нулю, а конфликт конъюнкции — 0.5? |
| Как избежать полного перебора | Лекция 4: графические модели; лекция 10: приближение | В [цепи из трёх переменных](networks.md) какой шаг можно исключить точно? Почему [выборка при высоком конфликте](sampling.md) может пропустить все совместимые пары? |
| Статистический смысл верхней и нижней границ | Лекция 5: статистический вывод; лекция 6: неточные вероятности | С помощью [двух способов обусловливания](conditioning.md) покажите, как новое сообщение меняет долю выборки |
| Когда само описание размыто | Лекция 7: случайные множества и случайные нечёткие множества; лекция 9: обобщённая теория свидетельств | [Поменяйте местами максимум и среднее](possibility.md#random-fuzzy) и выпишите потерянную совместную информацию |
| Обучение и выбор действия | Лекция 8: принятие решений; лекция 11: эвиденциальное машинное обучение | [Зафиксируйте вероятности классов](deep.md#view-conflict), измените правило комбинирования и порог ручной проверки |

**Отслеживание новых статей.** В сборники можно попасть через [прошедшие конференции BFAS](https://www.bfasociety.org/#conferences). [Сборник BELIEF 2026](https://doi.org/10.1007/978-3-032-41960-6) в Нанкине содержит 39 статей. Три работы в таблице выше помечены по номеру конференции; главы вышли онлайн в октябре 2026 года, а год copyright тома — 2027. При сопоставлении с [конференцией по неточным вероятностям ISIPTA 2025](https://proceedings.mlr.press/v290/) сначала проверьте, как обе стороны определяют «независимость источников» и «надёжность».

**Вычислить одно и то же число дважды.** [Каталог программного обеспечения общества](https://www.bfasociety.org/#software) включает инструменты TBM, iBelief, pyds и evclust. Возьмите два исходных сообщения из [комплексного эксперимента](lab.md): сначала получите в DSTZ массу пустого множества $K=0.18$, затем найдите `conflict` в [исходном коде pyds](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py). Эта функция возвращает вес конфликта $w=-\ln(1-K)$, здесь примерно 0.19845. Массу пустого множества можно восстановить по $1-\exp(-w)$. Если хотите провести собственный эксперимент, выберите задачу из [наборов данных общества](https://www.bfasociety.org/#datasets) или используйте разбиение данных из [эксперимента с шестью представлениями](../learning.md).

## Расширение учебника одной статьёй {#extend}

При чтении новой статьи сначала сопоставьте её исследовательский вопрос с существующими [экспериментами ветвей](index.md#branches). Например, если записать AB и BA как множества, обе записи полностью совпадут. Чтобы изучить, как порядок меняет поддержку, начните с этой пары записей и отдельно вычислите [поддержку при одинаковых членах и при совместимом порядке](ranking.md). Если различие двух поддержек вызвано порядком, в эксперименте следует сохранять исходные перестановки.

Начните с входа, который можно вычислить вручную. Ясно укажите рамку, показатели, расположение формул, версию и результат, который нужно перепроверить в оригинале. На том же входе приведите контрольный метод, затем измените одно условие, чтобы два метода дали разные ответы. Например, при двух взаимоисключающих атомах локальное объединение может совпасть с полным множеством. Добавьте третий атом — и различие между Yager и Dubois–Prade станет легко проверить.

Для готовых реализаций можно пройти от [использования функций](../functions/index.md) к [API и исходному коду](../../api/index.md). Перед межбиблиотечной проверкой посмотрите [различия во входе и нормировке](../coverage.md). Для методов, ожидающих реализации, [вход для воспроизведения статьи](../paper.md) позволяет указать оригинальную работу и ожидаемый результат; кандидатский патч всё равно должен пройти [сверку с оригиналом и численную проверку](../../development/paper.md).

## Литература {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Учебный маршрут](index.md) · [Исследовательская линия](traditions.md) · [Покнижный путеводитель по классической антологии](classics.md)
