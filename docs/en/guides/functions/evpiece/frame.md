# Convert between frames

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Map coarse-category reports to a fine-category catalog {#usage-dstz.evpiece.frame.refinement}

[`refinement` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

When an old report gives only the broad category a and the new catalog splits it into 1 and 2, provide the block consisting of these two subcategories for a.
In the example, 1.0 stays on the whole block, indicating that only one of the two is known to hold.
Later it can be combined with fine-category evidence, without manually splitting 0.5 to each subcategory.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Summarize fine-category predictions into broad-category evidence {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

When reporting broad-category results, reuse the catalog from refinement, writing broad categories as keys and sets of subcategories as values.
In the example, fine category 1 is already known to belong to a, so broad category a receives 1.0.
If a focal element spans two broad categories, its mass stays on the set formed by those two broad categories.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Add an unknown second dimension to a univariate report {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

To combine a univariate report with a joint report, first list all possible values of the other dimension and align the column order.
In the example, the known value a is on the left and the right side has only 1, so the singleton set consisting of the pair receives 1.0.
If the right side has other values, include them all in the full set; the entire set of possible pairs shares the original mass.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Extract one column of evidence from a two-column joint record {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

Joint records place pairs inside sets, and then you specify the column to retain.
The example retains the left column, so the singleton set containing a receives 1.0. If you care about the right column, choose coordinate 1 and look up the result using right-column values.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Unify the notation of singleton focal elements before a transformation {#usage-dstz.evpiece.frame._transform}

[`_transform` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

When handling data that mix scalars and sets, you can first use the set constructor as the mapping.
In the example, scalar 1 becomes the set containing only 1, and the mass looked up is still 1.0.
A custom mapping must cover every key; zero-mass entries also go through the mapping check.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Check that each fine category has exactly one owner {#usage-dstz.evpiece.frame._owners}

[`_owners` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Before summarizing fine categories, first list the fine categories contained in each coarse category.
In the example, the reverse lookup maps fine category 1 back to coarse category a, so later categorization can rely on it directly.
If two coarse categories both include 1, fix the partition before coarsening.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Check which subclasses are included when a coarse focal element is expanded {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

When investigating a missing item in a refinement result, pass a focal element containing only a together with its blocks through the outer refinement function.
The example returns True, showing that the expanded set contains both 1 and 2.
If the original focal element contains several coarse categories, the expected result is the union of all corresponding blocks.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Check whether projecting multiple rows removes duplicates correctly {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · View principle and parameters](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Pass two rows whose left column is the same and whose right column differs through the outer marginalization function, keeping the left column.
The example returns True after comparison, showing that only one a remains after projecting the two rows.
Both rows originally belong to the same focal element, so the mass of that focal element should be counted only once.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
