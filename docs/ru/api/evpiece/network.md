::: dstz.evpiece.network

## Локальные функции

Эти функции доступны только внутри охватывающей функции. В примерах они вызываются через неё.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Сохраняет пары строк, у которых значения общих столбцов совпадают.

Пусть $S$ — общие столбцы, $E$ — столбцы, уникальные для правой стороны, а $\Vert$ обозначает конкатенацию. Правая таблица индексируется по общим столбцам.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[Смотреть пример использования · Поиск причины, почему одноимённые столбцы не нашли совпадающих строк][usage-dstz.evpiece.network._join.connect]

**Аргументы**

- rows (set): множество кортежей левого фокального элемента; каждая строка упорядочена по столбцам левой таблицы.
- candidates (set): множество кортежей правого фокального элемента; каждая строка упорядочена по столбцам правой таблицы.

**Возвращает**

set: Множество объединённых строк; при отсутствии совпадений пусто.

**Исключения**

- IndexError: В строке отсутствует общий столбец или столбец, который нужно добавить.

**Ссылки**

`_join` из `dstz/evpiece/network.py @ v0.0.8` передаёт позиции столбцов обеих сторон, а `connect` добавляет только столбцы, уникальные для правой стороны, избегая дублирования одноимённых столбцов.

**Примеры**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
