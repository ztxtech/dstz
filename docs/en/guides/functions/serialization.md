# Save and load evidence

[`dstz.serialization` API](../../api/serialization.md)

## Save an empty distribution as readable text {#usage-dstz.serialization.dumps}

[`dumps` · View principle and parameters](../../api/serialization.md#dstz.serialization.dumps)

Before any observation has arrived, you can save an empty distribution and continue adding records after reading it back later. In the example, the version is 1 and the records array is empty, indicating that no focal elements were written. When saving to a file, write the returned string using UTF-8.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## Read external evidence and verify an individual weight {#usage-dstz.serialization.loads}

[`loads` · View principle and parameters](../../api/serialization.md#dstz.serialization.loads)

After receiving an evidence file, first read the entire file as UTF-8, then pass the text to the parser. The example looks up the string label 甲 and finds 0.5, showing that the original weight was preserved. To use it as a complete probability assignment, also verify the other half of the mass that is missing.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Restore composite labels usable as dictionary keys {#usage-dstz.serialization._label}

[`_label` · View principle and parameters](../../api/serialization.md#dstz.serialization._label)

When reading a label made of a region and a number from JSON, enable decoding to accept arrays. The example preserves the order of 甲 and the number 2, and the resulting tuple can be placed directly in a set. When writing in the opposite direction, pass a tuple and keep the default options.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### Inspect the representation of unordered focal elements before writing {#usage-dstz.serialization._encode}

[`_encode` · View principle and parameters](../../api/serialization.md#dstz.serialization._encode)

When comparing two exported records, first inspect how sets become objects with type tags. In the example, the two input numbers appear under the `set` field and are ordered as 1, 2 by their encoded text. Text ordering for multi-digit numbers may differ from numeric ordering.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### Detect duplicate field names during parsing {#usage-dstz.serialization._object}

[`_object` · View principle and parameters](../../api/serialization.md#dstz.serialization._object)

When inspecting external JSON, first make the parser retain the original key-value pairs so a later value for a duplicate field does not overwrite an earlier one. In the example, the version field appears only once, so it can be restored as a dictionary. If it appears repeatedly, an error is raised even if both entries contain 1.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### Restore nested arrays as set members {#usage-dstz.serialization._members}

[`_members` · View principle and parameters](../../api/serialization.md#dstz.serialization._members)

When reading product-space labels, the outer array lists members and each inner array represents one composite label. The example restores only one tuple made of 1 and 2. To represent two independent atoms, place them side by side in the outer array.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
