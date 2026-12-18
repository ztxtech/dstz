# Compute masses from prototype distances

[`dstz.enn` API](../../api/enn.md)

## Inspect the full-set mass when prototype opinions disagree {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · View principle and parameters](../../api/enn.md#dstz.enn.prototype_masses)

First align the feature scales of samples and prototypes, then fill in memberships, reliability, and precision in the row order of the prototypes.
In the example, the sample coincides with the first prototype but its reliability is only 0.5, so half the mass is left to the full set.
After adding a prototype that is equally reliable but supports another category, the two categories and the full set each account for about one third, with the last entry representing the mass for which the two categories still cannot be distinguished.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
