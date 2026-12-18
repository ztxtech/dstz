# Infer grade distributions with a belief rule base

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Convert a measured value into matching degrees for each level {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · View principle and parameters](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Each attribute uses its own reference values in ascending order. In the example, 70 lies between 60 and 100, giving matching degrees of 0.75 and 0.25 for the middle and high levels, respectively. Select the corresponding column according to the rule antecedent.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Inspect which rules are activated by the current input {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · View principle and parameters](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Each row is a rule, and each column is the matching degree of an input to one antecedent of that rule. In the example, the second rule's weight is halved, changing the activation ratio from 3 to 2 into 3 to 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Infer a grade distribution from multiple belief rules {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · View principle and parameters](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Align rules by row and fill consequent columns in the same grade order. In the example, the two rules have equal activation, and half of the first rule's belief is unassigned. The final output entry is the share that remains unassigned to any grade after merging.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
