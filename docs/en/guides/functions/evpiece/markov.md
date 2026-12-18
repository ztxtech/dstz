# Predict the next time step

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Predict the next step when the current state is uncertain {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · View principle and parameters](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

When the current state is known to be a or b but the two cannot be distinguished, place them in the same focal element and provide their transition tables separately. In the example, a deterministically transitions to x and b to y, so the set containing x and y receives 1.0. For the next prediction, the next transition table must cover both x and y.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
