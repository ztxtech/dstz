# Process mass vectors in batches

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Convert a focal-element dictionary into a vector suitable for batch computation {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · View principle and parameters](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

When preparing to merge several records, first fix the same atom list for all records. In the example, blue comes before red, so mass supporting only red appears at index `2`. Even if the next record contains only blue, it must use the same list.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Read the focal elements of one sample from a batch operation {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · View principle and parameters](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Select one row from a batch and restore it using the atom order from encoding. The example retains the first entry `0.25` as empty-set mass. If `1e-14` is known to be rounding error, set `atol=1e-12` to filter it. During training, decode only after differentiation is complete.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Compute lower and upper bounds of support for one candidate {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · View principle and parameters](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Use the same vector first for the default `belief` and then for `plausibility`. In the example, index `1` corresponds to the first atom; its direct support is `0.5`, and including mass that may still support it gives `0.75`. To recover masses, set `inverse=True` and pass `total_mass` when the total mass is not 1.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Batch-sum without constructing a large matrix {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · View principle and parameters](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Put each sample's masses in the last dimension. Choose `commonality` for focal elements containing a given set, and `implicability` to count only focal elements inside that set. The second example transforms back and forth to recover `[0.25, 0.75]`; inversion must use the same `domain` as the forward computation.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Combine mass vectors from two batches of models at once {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · View principle and parameters](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

Both sides' last dimension must use the same subset order. In the example, the two models select only the first and second atoms respectively. Default conjunction puts the mass at index `0`, representing complete conflict. With `disjunctive`, the mass moves to the last entry, indicating that both atoms remain candidates. For batch inputs, read each row the same way.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
