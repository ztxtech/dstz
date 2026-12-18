# Encode and recover permutations with adjacency matrices

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Record a partial ranking in a fixed frame {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

All rankings share the same row and column order. In the example, B precedes A, so row two, column one is 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Restore a ranking from an adjacency matrix {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Pass labels in the row and column order used during encoding. If the matrix has only one active node, decoding gives a one-item permutation.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Filter out invalid permutation encodings {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

In the example both items appear but are not connected, so their order cannot be determined. Call the decoding function directly when the specific reason is needed.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Delete candidates in the middle of a ranking {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

After selecting the first and third items, the new matrix connects them directly at row one, column three.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Distinguish same membership from same order {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

In the example both members occur in the original ranking, but in reverse order. Pass `ordered=False` to check membership only.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Decide which ranking the common candidates should follow {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

The left side puts A before C, while the right side reverses the order. Right intersection yields C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Check labels in a permutation {#usage-dstz.element.adjacency._labels}

[`_labels` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Pass a permutation focal element to this function to read its original order. The frame is checked by the same rules.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Read raw entries of a discrete matrix {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · View principle and parameters](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Check raw values before extracting edges to avoid rounding fractional values and misclassifying a path as valid.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
