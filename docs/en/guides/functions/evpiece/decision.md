# Make decisions from evidence

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Decide whether to reject among tied candidates {#usage-dstz.evpiece.decision.decide}

[`decide` · View principle and parameters](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

When only one class may be selected, first check whether the default criterion gives a unique answer. In the example, all mass lies on the set consisting of A and B; after equal splitting the two tie, and taking the first set entry would lose the tie information. To retain a rejection option, use `bel_reject`; in the second example, A's 0.4 is lower than its complement's 0.6, so an empty set is returned and the sample can be sent for review.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## Recover nested set evidence from classification probabilities {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · View principle and parameters](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

After obtaining probabilities from a classifier, first verify that the classes are mutually exclusive and sum to 1. In the example, A and B have probabilities 0.75 and 0.25, respectively; the set containing both receives 0.5, and the remaining 0.5 goes to A alone. Applying BetP again verifies the original probabilities, but the same probabilities may arise from other mass assignments.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
