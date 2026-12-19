::: dstz.evpiece.frame

## Локальные функции

Эти функции доступны только внутри охватывающей функции. В примерах они вызываются через неё.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Объединяет детальные блоки, выбранные грубым фокальным элементом.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[Смотреть пример использования · Проверить, какие подклассы входят в раскрытый грубый фокальный элемент][usage-dstz.evpiece.frame.refinement.expand]

**Аргументы**

- atoms (set): Множество грубых атомов, может быть пустым. Каждый атом должен быть ключом внешнего `mapping`.

**Возвращает**

set: Множество детальных атомов.

**Исключения**

- ValueError: Отображение не покрывает грубый фокальный элемент.

**Ссылки**

Shafer (1976), DOI 10.1515/9780691214696-008.
В этом пакете `refinement` из `dstz/evpiece/frame.py @ v0.0.8` передаёт `expand` в `_transform`.

**Примеры**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Извлекает из пары компонент, указанный внешним `axis`.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[Смотреть пример использования · Проверить, правильно ли выполняется дедупликация после проекции нескольких строк][usage-dstz.evpiece.frame.marginalization.project]

**Аргументы**

- atoms (set): Множество пар в пространстве произведения, может быть пустым.

**Возвращает**

set: Множество значений координаты без повторов.

**Исключения**

- TypeError: Есть атом, не являющийся парой.

**Ссылки**

В этом пакете `marginalization` из `dstz/evpiece/frame.py @ v0.0.8` использует `project`
для проверки ширины строк, а `_transform` затем суммирует массы проекций.

**Примеры**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
