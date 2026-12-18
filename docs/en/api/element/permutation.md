::: dstz.element.permutation

## Local functions

These functions are available only inside the enclosing function. The examples call them through that function.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Flip an “element -> position code” dictionary into “position code -> element list.”

When several elements share a position code, append them to the list in their original insertion order in the source dictionary so the caller can group them accordingly.

[View usage · Trace the multiple results produced by tied positions][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Arguments**

- input_dict (dict): Mapping from common elements to nonnegative integer position codes; may be empty.

**Returns**

dict: New dictionary whose keys are the source dictionary's values and whose values are lists of the source dictionary's keys.

**Raises**

- TypeError: A position code is unhashable.

**References**

The grouping step of `order_code_intersection` in `dstz/element/permutation.py @ v0.0.8`.
Observe the candidate orders when two elements share position code 1 through the outer function.

**Examples**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
