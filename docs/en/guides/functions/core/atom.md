# Define and compare focal elements

[`dstz.core.atom` API](../../../api/core/atom.md)

## Choose identity fields for a custom focal element {#usage-dstz.core.atom.Item}

[`Item` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Item)

When a custom focal element must be used as a dictionary key, first choose the attributes that determine whether two elements are the same, then declare those names in the subclass.
In the example, two elements with the same name are created from a concrete subclass; only one remains in the set, showing that they are treated as the same key.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## Check that a subclass has completed base-class initialization {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

When debugging a custom element with a missing internal attribute, first confirm that the subclass constructor calls the base-class initializer.
In the example, True means the reserved attribute has been cleared; the actual label A should still be read from the public value attribute.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## Confirm which identity fields a subclass declares {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

When designing a new type, list the attributes needed for both comparison and hashing, and do not include mutable information such as display names.
The example reads the default implementation of the abstract property to get an empty tuple, whereas a concrete element returns a list containing value, showing that the subclass has specified the comparison basis.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## Determine whether two records can share a focal element {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

Before merging records from different sources, first normalize the labels on both sides to the same value form.
In the example, two independently created set-valued focal elements compare as equal, so one can look up records written with the other.
If one side uses the string A and the other uses a set containing only A, first normalize the representation.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## Check dictionary keys under different input orders {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

Two records may list the same candidates in different orders; when building an index, wrap them as set-valued focal elements.
The example returns True, meaning that reversing the input order gives the same hash.
Equal hashes can still collide; use equality comparison to decide whether focal elements are equal.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## Distinguish a candidate set from an ordered candidate list {#usage-dstz.core.atom.Element}

[`Element` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element)

Use a set when all that is known is that the answer lies between A and B; use a tuple when the order of the candidates must be recorded.
In the example, swapping the members leaves set-valued focal elements equal but makes permutation focal elements different.
Before building a distribution, first decide whether the task must preserve order.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## Save an existing ranking as a permutation focal element {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

Arrange the ranking as a tuple in order before passing it to the constructor so that a set does not discard positions.
In the tuple read back, B still precedes A.
If a mutable set is used instead, never modify the set in place after the element has been used as a key.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## Diagnose why extra information does not affect deduplication {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

After attaching a note to an element, if two records still merge into the same key, inspect the fields used for comparison.
The example list contains only value, showing that two elements of the same type with the same value remain equal even when their notes differ.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## Display a single weather label in a legend {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

When displaying a predicted class, convert the element to text before passing it to the legend.
The example returns rain without the wrapper class name.
Text with the same name may come from different types, so retain the original element when looking up weights later.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## Identify permutation order in debugging output {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

When inspecting a batch of permutations, first look at how a single element is displayed inside a container.
The parentheses and comma in the example show that the underlying tuple places 2 before 1.
To reconstruct objects from records, use an evidence serialization interface to save type information.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## Count how many candidates a set-valued focal element contains {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

Before splitting mass equally among candidates, represent them as a set and then check the element length.
The 2 in the example means red and blue each occupy one position.
The empty set has length zero; handle conflict before splitting mass equally.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## Read permutation labels one by one in their original order {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

When processing a color ranking in sequence, place the colors in a tuple and iterate over the element.
The example reads red and blue in their original order, while strings and integers give empty lists.
To read a single label, access value directly so that a scalar is not mistaken for an empty focal element.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## Count distinct atoms covered by labels {#usage-dstz.core.atom.atom_set}

[`atom_set` · View principle and parameters](../../../api/core/atom.md#dstz.core.atom.atom_set)

To find all classes involved across several records, first extract the atoms of each value and then take their union.
The example returns True, showing that red participates as one complete label.
If ranks must also be compared, retain the original permutation, because conversion discards order.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
