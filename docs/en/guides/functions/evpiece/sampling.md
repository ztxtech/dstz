# Generate or sample evidence from observations

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Derive set masses from the conditional likelihoods of an observation {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Fill in the likelihood of the observation under each hypothesis; the values do not need to sum to 1.
In the example, A is certain and B has a 0.2 chance of joining, so only the set containing A receives 0.8.
In the second example, turning off normalization exposes 0.75 on the empty set, which is useful for checking the possibility that all hypotheses are rejected.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Draw valid samples directly when non-empty events are rare {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

When only the case that at least one hypothesis holds matters, keep the default normalization setting and record the sample count and seed.
In the example, A has an extremely small raw likelihood, but it is the only hypothesis that can be selected, so all ten valid draws return A
and the conditional frequency is 1.0. To estimate the frequency of all hypotheses being rejected, turn off normalization.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Generate a batch of focal-element samples at target proportions {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Use independent sampling to study random fluctuations, or count allocation to make small batches of demonstration data.
In the first example there is only A, so the drawn set matches the expectation and the output is True.
In the second example, A receives three quarters of the mass, and exactly three of the four slots go to A; the random seed only affects the order of this batch.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## Estimate the intersection of two reports from a finite number of samples {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

To estimate the conflict proportion at the same time, use the default independent sampling and keep the empty set.
In the example both reports support only A, and the intersections of the two sample pairs are all A, so the empirical mass is 1.0.
If compatible samples are rare and only the normalized result is needed, enable normalization and importance sampling together.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Keep undetermined mass from a small number of observations {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Write all possible categories into the count table first, even if a category has not appeared yet.
In the example we observe two rainy days and zero dry days, with prior strength 2, so rain receives 0.5
and the remaining 0.5 stays on the full set. If you drop the dry entry, rain merges with the full set and the result becomes 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Check likelihood values in an external table {#usage-dstz.evpiece.sampling._probability}

[`_probability` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Before sampling, confirm that the input is a number between zero and one; percentages should first be divided by one hundred.
In the example, the integer 1 becomes the float 1.0, meaning selection is certain. Even if a Boolean flag looks equal to 1,
its meaning must first be confirmed; it cannot be passed directly as a probability.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Find which hypotheses need to be drawn randomly {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

First list each hypothesis and its conditional likelihood once, then decide whether only non-empty outcomes matter.
In the example, A is certain and B cannot be selected, so the first item contains only A and the second item is an empty list;
no further hypotheses need to be drawn. If all likelihoods are zero, execution can continue only when the empty set is kept.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Check that sampling candidates correspond to weights {#usage-dstz.evpiece.sampling._population}

[`_population` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

When sampling results look wrong, check that each positive-mass focal element and its weight appear at the same position in the two lists.
In the example there is only one candidate, A, and the second list contains only 1.0, so every draw should hit A.
If you reorder the candidates, move the corresponding weights as well.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Prepare an independent random source for a sampling experiment {#usage-dstz.evpiece.sampling._generator}

[`_generator` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

Exploratory trials can let the system initialize the seed automatically, while reproducible experiments should fix an integer seed and the candidate order.
In the example, True shows that an independent generator has been obtained but no sample has been drawn yet.
Reuse this generator for consecutive draws within one experiment; rebuilding it with the same seed each time replays the start of the sequence.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Check the contribution of each hit in conditional sampling {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · View principle and parameters](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

For a batch of already drawn left focal elements, prepare the right-side candidates and corresponding weights, and choose only from compatible items.
In the example both sides contain only red, and the compatible mass is 1.0, so the weighted count of one hit is also 1.0.
If only part of the right-side mass is compatible with the left side, each hit contributes less than 1, and a final common normalization is still needed.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
