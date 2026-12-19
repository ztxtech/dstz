# Prendre des décisions à partir des preuves

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Décider s'il faut rejeter parmi des candidats ex æquo {#usage-dstz.evpiece.decision.decide}

[`decide` · Voir le principe et les paramètres](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

Lorsqu'une seule classe peut être choisie, vérifiez d'abord si le critère par défaut donne une réponse unique. Dans l'exemple, toute la masse est portée par l'ensemble formé de A et B ; après partage égal, les deux sont ex æquo, et prendre le premier élément de l'ensemble perdrait l'information d'égalité.
Pour conserver une option de rejet, utilisez `bel_reject` ; dans le second exemple, le 0,4 de A est inférieur au 0,6 de son complément, d'où un ensemble vide qui permet d'envoyer cet échantillon en revue.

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

## Restaurer une évidence ensembliste imbriquée à partir de probabilités de classification {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · Voir le principe et les paramètres](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

Après avoir obtenu les probabilités d'un classifieur, vérifiez d'abord que les classes sont exclusives et que leur somme vaut 1.
Dans l'exemple, A et B ont pour probabilités 0,75 et 0,25 ; l'ensemble formé des deux reçoit 0,5, et les 0,5 restants vont seuls à A. Appliquer de nouveau BetP permet de vérifier les probabilités d'origine, mais les mêmes probabilités peuvent provenir d'autres répartitions de masse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
