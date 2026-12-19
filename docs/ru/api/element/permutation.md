::: dstz.element.permutation

## Локальные функции

Эти функции доступны только внутри охватывающей функции. В примерах они вызываются через неё.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Меняет словарь «элемент -> код позиции» на «код позиции -> список элементов».

Если одному коду позиции соответствует несколько элементов, они добавляются в список в порядке вставки в исходный
словарь, чтобы вызывающая сторона могла по нему группировать.

[Смотреть пример использования · Проследить несколько результатов, порождённых ничьими позиций][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Аргументы**

- input_dict (dict): Отображение общих элементов в неотрицательные целые коды позиций, может быть пустым.

**Возвращает**

dict: Новый словарь, ключами которого являются значения исходного словаря, а значениями — списки ключей исходного словаря.

**Исключения**

- TypeError: Код позиции не хешируем.

**Ссылки**

Шаг группировки `order_code_intersection` в `dstz/element/permutation.py @ v0.0.8`.
Через внешнюю функцию наблюдайте кандидатные порядки, когда два элемента принадлежат коду позиции 1.

**Примеры**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
