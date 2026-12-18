# Saving and Restoring Evidence with JSON

## Saving a judgment

Suppose two judgments about the weather are to be handed to another program. `dumps` returns a string, and the receiver uses `loads` to restore the evidence. Chinese labels are directly readable.

```pycon
>>> import json
>>> from dstz import Element, Evidence
>>> from dstz.serialization import dumps, loads
>>> weather = Evidence({Element({'晴'}): 0.6, Element({'晴', '雨'}): 0.3, Element(set()): 0.0})
>>> text = dumps(weather)
>>> json.loads(text)['version']
1
>>> restored = loads(text)
>>> restored[Element({'晴', '雨'})]
0.3
>>> restored[Element(set())]
0.0
>>> restored == weather
True

```

Each record stores only the focal elements already given and finite floating-point weights. Zero, negative, and greater-than-one weights are preserved as they are; missing items are not filled in, and no normalization is performed. Before using the result as a probability assignment, check the range and sum as required by the application.

## Writing to a file and reading it back

Save the text in UTF-8. The temporary directory below is removed automatically when exiting the `with` block.

```pycon
>>> from pathlib import Path
>>> from tempfile import TemporaryDirectory
>>> with TemporaryDirectory() as folder:
...     path = Path(folder) / 'weather.json'
...     written = path.write_text(text, encoding='utf-8')
...     saved = loads(path.read_text(encoding='utf-8'))
>>> saved == weather
True

```

## Distinguishing scalars, sets, permutations, and graphs

In version 1, `records` is an array of `[focal element, weight]` records. A scalar can be a string, an integer, or a finite floating-point number. Arrays represent ordered tuples, objects with a `set` field represent sets, and arrays inside a set represent tuple atoms of a product frame. `set` and `frozenset` are both read back as `set`. Graphs store vertices `vertices` and directed edges `edges` separately, so isolated vertices are preserved. Graphs with features also store a `features` array, each entry `[vertex, value]`. Three-valued integers and continuous measurements can be read back together.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

Reading raises `ValueError` for an unknown version, duplicate focal elements, non-finite values, or an invalid graph. String labels must be encodable as UTF-8. When writing JSON by hand, use floating-point weights such as `1.0`. For format details see [serialization](../api/serialization.md).
