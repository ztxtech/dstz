# Traiter les sources en double

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Extraire les facteurs de support simple d'une seule preuve {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · Voir le principe et les paramètres](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

Pour comparer le soutien que deux sources donnent à la même proposition, choisissez d'abord un cadre commun et vérifiez que la masse de l'ensemble complet est positive.
Dans l'exemple, le poids canonique de A vaut 0.25, ce qui correspond à un facteur donnant à A un soutien de 0.75.
Pour enregistrer le résultat de la décomposition, enregistrez aussi le cadre ; regarder seulement les clés renvoyées omettrait B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Restaurer l'affectation de masse d'origine à partir des poids enregistrés {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · Voir le principe et les paramètres](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

Lors de la lecture d'un résultat de décomposition, repassez le cadre complet d'origine avec lui. Dans l'exemple, une table de poids vide donne 1.0 en entier à l'ensemble complet,
ce qui signifie qu'aucune catégorie singulière n'est privilégiée. En ajoutant le poids 0.25 de A, A reçoit seul 0.75 ;
cet exemple permet de vérifier si l'enregistrement a confondu par erreur masse de soutien et poids.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Fusionner des rapports qui peuvent citer plusieurs fois la même observation {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · Voir le principe et les paramètres](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

Quand deux rapports peuvent réutiliser la même observation, vérifiez d'abord qu'ils conservent tous deux une masse positive sur le même ensemble complet.
L'exemple passe deux fois le même rapport ; le résultat égale le rapport d'origine, donc la comparaison vaut True.
Si le résultat doit guider une décision, vérifiez d'abord si le résultat conjonctif conserve une masse sur l'ensemble vide.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
