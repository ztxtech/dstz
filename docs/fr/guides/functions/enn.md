# Calculer les masses à partir des distances aux prototypes

[`dstz.enn` API](../../api/enn.md)

## Voir la masse de l'ensemble complet lorsque les opinions des prototypes se contredisent {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · Voir le principe et les paramètres](../../api/enn.md#dstz.enn.prototype_masses)

Alignez d'abord l'échelle des caractéristiques des échantillons et des prototypes, puis remplissez l'appartenance, la fiabilité et la précision dans l'ordre des lignes des prototypes.
Dans l'exemple, l'échantillon coïncide avec le premier prototype mais sa fiabilité n'est que de 0,5 : la moitié de la masse reste donc à l'ensemble complet.
En ajoutant un prototype aussi fiable mais qui soutient l'autre classe, les deux classes et l'ensemble complet comptent chacun pour environ un tiers, et le dernier terme représente la masse qui ne permet toujours pas de départager les deux classes.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
