# Build and update mass functions

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Record the mass of a single category and a candidate group {#usage-dstz.core.distribution.Evidence}

[`Evidence` · View principle and parameters](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

A weather forecast may directly support rain, or may only establish that one of rain and clear weather holds. Record the two masses on a singleton and a candidate set, respectively; the example obtains two records with total mass 1. Before combining evidence, also check that every weight is nonnegative.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Build an evidence distribution from an existing mapping {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · View principle and parameters](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

When importing several judgments at once, first wrap focal elements as elements and organize weights as floats. The 1 in the example represents a single record. To check normalization, also compute the sum of all weights separately.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Write or update an existing weight one entry at a time {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · View principle and parameters](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

When reading sensor results one by one, create an empty distribution first, then assign each using the same focal-element representation. The example reads back 1.0, showing that the mass has been saved. Assigning an existing key again overwrites the old value; to accumulate, read the old value first.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Look up the weight of an existing record by label {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · View principle and parameters](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

Use the same label type for querying as for writing; there is no need to retain the originally created key object. The example rewraps the string A and still reads 1.0. If a missing focal element should be treated as zero, check the key type and then use get with a default value.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
