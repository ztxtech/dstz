::: dstz.element.permutation

## 局部函数

这些函数仅在外层函数内可用。示例通过外层函数调用。

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

把“元素 -> 位置码”的字典翻转为“位置码 -> 元素列表”。

同一个位置码对应多个元素时，这些元素按它们在原字典中的插入顺序追加到
列表里，供调用方据此分组。

[查看用法 · 追查并列位置产生的多条结果][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Args**

- input_dict (dict): 公共元素到非负整数位置码的映射，可为空。

**Returns**

dict: 新字典，键是原字典的值，值是由原字典的键组成的列表。

**Raises**

- TypeError: 位置码不可哈希。

**References**

`dstz/element/permutation.py @ v0.0.8` 中 `order_code_intersection` 的分组步骤。
通过外层函数观察两个元素同属位置码 1 时的候选顺序。

**Examples**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
