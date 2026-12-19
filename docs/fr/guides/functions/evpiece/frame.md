# Convertir entre cadres

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Projeter un rapport de classification grossière sur un catalogue fin {#usage-dstz.evpiece.frame.refinement}

[`refinement` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

Quand l'ancien rapport ne donne que la grande classe a et que le nouveau catalogue la scinde en 1 et 2, fournissez pour a le bloc formé de ces deux sous-classes.
Dans l'exemple, 1.0 reste sur le bloc entier, ce qui signifie qu'on sait seulement que l'une des deux est vraie.
On peut ensuite combiner avec des preuves fines, sans avoir à répartir soi-même la moitié de la masse sur chaque sous-classe.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Regrouper des prédictions fines en preuve sur les grandes classes {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

Pour rapporter un résultat au niveau grossier, reprenez le catalogue du raffinement et écrivez les grandes classes comme clés et les ensembles de sous-classes comme valeurs.
Dans l'exemple, la catégorie fine 1 permet déjà de conclure qu'elle appartient à a ; la grande classe a reçoit donc 1.0.
Si un élément focal traverse deux grandes classes, la masse reste sur l'ensemble formé de ces deux grandes classes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Compléter un rapport monovariable par la dimension inconnue {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

Pour combiner un rapport monovariable avec un rapport joint, listez d'abord toutes les valeurs possibles de l'autre dimension et alignez l'ordre des colonnes.
Dans l'exemple, la valeur connue a est à gauche et il n'y a que 1 à droite ; l'ensemble singleton formé du couple reçoit donc 1.0.
Si la droite comporte d'autres valeurs, il faut toutes les inclure dans l'ensemble complet ; le groupe de combinaisons possibles partage alors la masse d'origine.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Extraire la preuve d'une colonne à partir d'un enregistrement joint à deux colonnes {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

Dans un enregistrement joint, placez les couples dans des ensembles puis indiquez la colonne à conserver.
L'exemple conserve la colonne de gauche : l'ensemble singleton contenant a reçoit donc 1.0. Si la colonne de droite vous intéresse, choisissez la coordonnée 1 puis interrogez le résultat avec les valeurs de la colonne de droite.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Unifier l'écriture des éléments focaux singletons avant une transformation {#usage-dstz.evpiece.frame._transform}

[`_transform` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

Lorsqu'on traite des données mêlant scalaires et ensembles, on peut d'abord utiliser le constructeur d'ensemble comme application.
Dans l'exemple, le scalaire 1 devient l'ensemble {1} et la masse retrouvée reste 1.0.
En remplaçant l'application par la vôtre, couvrez toutes les clés : les entrées de masse nulle passent aussi par le contrôle de l'application.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Vérifier qu'une catégorie fine n'a qu'un seul rattachement {#usage-dstz.evpiece.frame._owners}

[`_owners` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Avant d'agréger les catégories fines, listez d'abord les catégories fines que contient chaque catégorie grossière.
Dans l'exemple, la table inverse renvoie la catégorie fine 1 vers la catégorie grossière a, ce qui permet ensuite de classer directement.
Si deux catégories grossières listent toutes deux 1, corrigez d'abord cette partition avant le grossissement.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Vérifier quelles sous-classes contient un élément focal grossier une fois développé {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

Lorsqu'on cherche pourquoi un résultat de raffinement omet un terme, passez à la fonction de raffinement externe un élément focal réduit à a avec ses blocs.
L'exemple renvoie True : l'ensemble développé contient bien à la fois 1 et 2.
Si l'élément focal d'origine contient plusieurs grandes classes, le résultat attendu est l'union de tous les blocs correspondants.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Vérifier que la projection de plusieurs lignes dédoublonne correctement {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · Voir le principe et les paramètres](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Passez à la fonction de marginalisation externe deux lignes de même colonne gauche et de colonnes droites différentes, en conservant la colonne gauche.
L'exemple renvoie True : après projection, il ne reste qu'un seul a.
Les deux lignes appartenaient au même élément focal ; sa masse ne doit donc être comptée qu'une fois.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
