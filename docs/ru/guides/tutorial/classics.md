# Путеводитель по главам классического сборника

Изданный Springer в 2008 году сборник *Classic Works of the Dempster-Shafer Theory of Belief Functions* содержит введение и 29 избранных статей. В издательском каталоге редакторами указаны Roland R. Yager и Liping Liu, а в авторстве глав 1, 11 и 24 используется Ronald R. Yager. При поиске личных публикаций можно опираться на подписи в главах.[Каталог издательства](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Подпись введения](https://doi.org/10.1007/978-3-540-44792-4_1)

При первом чтении можно идти в порядке глав 3, 5, 14, 25, 28, 29. На примере [записи метеостанции](bounds.md) после каждой главы фиксируйте, с какими объектами она работает, какие допущения вводит и какой результат получает. Например, в записи 40 % не позволяют различить дождь и ясную погоду. При изучении представления нужно указать, какому множеству принадлежит эта масса. При изучении принятия решений нужно указать, как с её помощью вычислить ожидаемые потери действия. В конце прочитайте главу 1 и проследите исторические связи между этими вопросами.

Таблица упорядочена по номерам глав сборника и страницам книги. Ссылки ведут к главам, а краткие подписи подсказывают угол чтения. Для поиска оригинальных публикаций и последующих работ смотрите [тематическую библиографию](papers.md). Примеры в упражнениях разработаны отдельно для этого курса. Изучая разложение функции доверия, сначала разберите [упражнение о внутреннем конфликте](decomposition.md#internal) из главы 15, чтобы различить массу конфликта и вес конфликта, а затем вернитесь к [каноническому разложению](decomposition.md) и проверьте множители до и после нормировки.

## Вероятность, случайные множества и функции доверия

| Глава и страницы | Авторы и краткая тема | Вопросы при чтении | Парное упражнение |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager — введение | Почему редакторы включили статистический вывод, искусственный интеллект и принятие решений в одну книгу? | [Две одинаковые точечные вероятности](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster — апостериорный вывод по выборке | Какие ограничения задают выборочные данные и какие решения остаются на долю исследователя? | [Восстановление параметров по наблюдениям](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster — многозначное отображение | Какие два события исходного вероятностного пространства порождают нижнюю и верхнюю границы? | [Три типа записей](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster — обобщение байесовского вывода | Почему при всей массе, сосредоточенной на одноэлементных множествах, восстанавливается аддитивная вероятность? | [Априорное распределение и два наблюдения](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen — случайные множества | Случайно множество или отдельная точка внутри множества? | [Совместимые вероятности](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer — Бернулли и Ламберт | Почему ранние вопросы о степени поддержки затрагивают аддитивность? | [Знание дизъюнкции и знание по отдельности](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer — распределение вероятности | Как поддержка события прослеживается до породивших её свидетельств? | [Массы и степени доверия](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett — вычислительные методы | При какой структуре свидетельств можно перебирать меньше множеств? | [Накопление по цепи предков](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer — конструктивная вероятность | Какие суждения нужны для построения различных вероятностных моделей одной и той же информации? | [Три конструкции при одинаковом правдоподобии](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer — параметрические модели | Как представить поддержку параметров при известной модели наблюдений? | [Параметрическая модель машины](inference.md) |

**Групповое обсуждение.** Сведите записи наблюдений с номерами приборов в таблицу масс. Вычислите Bel и Pl отдельно по исходным записям и по таблице масс и сверьте результаты. Если два наблюдения получены одним прибором, по каким полям после сведения ещё можно установить их источник? Объясните, какую информацию нужно сохранять до объединения.

## Вычисления, конфликт и представление знаний

| Глава и страницы | Авторы и краткая тема | Вопросы при чтении | Парное упражнение |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager — энтропия и специфичность | Какая неопределённость сохраняется, когда поддержка сосредоточена на одном большом множестве? | [Два упорядочения по энтропии](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe — иерархическое пространство гипотез | Если признавать только узлы дерева, останется ли пересечение на дереве? | [Дерево гипотез, замкнутое относительно пересечений](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky — язык и дизайн суждений | Можно ли, иначе задавая вопросы эксперту, получить ответы той же зернистости? | [Анкета, допускающая один сайт](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade — теоретико-множественный взгляд | Какие отношения множеств позволяют описать совместное событие одноточечным контуром? | [Три одинаковых контура](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang — веса свидетельств и внутренний конфликт | Как различить конфликт внутри одной функции поддержки и расхождение двух источников? | [Вес внутреннего конфликта по двум простым функциям поддержки](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat — системы рассуждений | Какие ошибки легче локализовать, если отдельно записывать источники, гипотезы и отношения? | [Трассировка квитанций](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini — эпистемическая логика | В чём разница между «знать A или B» и «знать A либо знать B»? | [Область действия оператора знания](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan — объединение иерархических свидетельств | Как древовидные ограничения уменьшают число промежуточных результатов? | [Точная конъюнкция на дереве и контрпример через границы](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray — обращение Мёбиуса | При каких условиях монотонная таблица нижних границ обращается в неотрицательные массы? | [Контрпример с отрицательной массой](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer — аксиомы распространения | Какие алгебраические условия делают локальное исключение эквивалентным конечному проецированию? | [Вывод с тремя переменными](networks.md) |

**Групповое обсуждение.** Нарисуйте небольшой пример «гипотезы образуют иерархию» из глав 12 и 18 и «локальные множители разделяют переменные» из главы 20. Затем сравните с [случайным множеством графов](graphset.md). Что представляют узлы графа: гипотезы, переменные или наблюдаемые сущности?

## Расширения, принятие решений и обучение по данным

| Глава и страницы | Авторы и краткая тема | Вопросы при чтении | Парное упражнение |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen — нечёткие фокальные элементы | Что описывают степень принадлежности «температура повышенная» и масса источника наблюдения? | [Нечёткость и случайность](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray — байесовское обновление | Какой диапазон получится при последовательном обновлении совместимых вероятностей? | [Отбор доставленных образцов](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer — аудиторский риск | Если два отчёта разделяют одну вышестоящую запись, где это отметить? | [Расчёт риска по двум документам](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager — принятие решений в условиях неопределённости | Как отношение лица, принимающего решение, к худшему случаю меняет выбор? | [Стоимость зонта](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets — дизъюнкция и обобщённая байесовская теорема | При заданных вероятностях наблюдений для каждой гипотезы из какого события возникает член пустого множества? | [Дизъюнкция и конъюнкция](combination.md#_1) · [отбор и неотбор](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney — модели подсказок | Как вероятностный мир гипотез ограничивает возможные ответы? | [Состояние устройства и совместимые ответы](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova — несколько сетевых классификаторов | Какой шаг превращает выход сети в комбинируемые свидетельства? | [Комбинирование распознавателей символов и сравнение с современными многовидовыми моделями](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes — модель переносимых доверий | На каком уровне сохранить пустое множество и на каком начать оценивать действия? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux — классификация по ближайшим соседям | Как меняется часть массы при изменении расстояния от соседей до классифицируемого образца? | [Выбор соседей по точке запроса](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster — логицистский статистический вывод | Вернитесь к главе 2: какую роль играют выборка, неизвестные величины и логические ограничения? | [Выборка, вспомогательные случайные числа и логические ограничения](inference.md) |

**Сопоставление разных эпох.** После глав 27 и 29 сравните [прототипную сеть](learning.md) и [классификацию Дирихле](deep.md) по сигналу обучения, форме выхода, объекту распределения массы и допущениям при объединении. Для сравнения качества классификации используйте одно и то же разбиение данных, определение классов и метрику. Сохраняйте исходное представление выхода каждого метода и объясняйте, как из него получить предсказание класса.

## Связанные ресурсы {#resources}

В [открытых лекциях общества](papers.md#resources) приведены темы занятий и прилагаемые упражнения. Дойдя до аксиом распространения в главе 20, сначала изобразите цепочку из трёх переменных с помощью графической модели из занятия 4, а затем вернитесь в книгу и найдите условия, от которых зависит исключение переменных.

## Литература (References) {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Тематическая библиография](papers.md) · [История исследований](traditions.md) · [Учебный маршрут](index.md)
