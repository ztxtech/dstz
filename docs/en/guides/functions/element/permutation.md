# Preserve candidate order

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## List all nonempty rankings of two candidates {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · View principle and parameters](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

When considering both choosing one and choosing both, pass two candidates and keep the defaults.
The example lists four results, where A first and B first count as different rankings.
To represent conflict as well, enable the empty-permutation option.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Filter common candidates in the order of the master list {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · View principle and parameters](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Put the list whose ranking must be preserved on the left; use the other list only for filtering.
In the first example, 3 still comes before 2; in the second, both 1s are removed because the right side does not contain them.
Swapping the two lists may change the order of the retained elements.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Merge two rankings and identify ties {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · View principle and parameters](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

Both rankings must be read repeatedly, so first convert one-shot iterators to tuples.
In the first example, c has an earlier merged position than b, so there is only one result.
In the second, a and b tie, yielding two singleton candidates; account for both results when distributing mass.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Check the label order before expanding permutations {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · View principle and parameters](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

When a ranking mixes wrapped elements and raw labels, check whether the members passed to the permutation constructor have been unwrapped.
The example reads B, A, showing that the first item still comes first after removing its wrapper.
If the input is already a set, the original ranking cannot be recovered from it.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Trace the multiple results produced by tied positions {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · View principle and parameters](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

When debugging order-code intersection, two completely opposite color rankings can trigger the internal grouping step.
Red and blue both fall at position code 1; each choice from the group selects only one color, so the outer call returns two singleton tuples.
This step happens inside the function, and its grouping effect can be checked from the returned candidate orders.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
