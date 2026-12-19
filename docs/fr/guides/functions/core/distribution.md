# Construire et mettre à jour les fonctions de masse

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Enregistrer la masse d'une catégorie unique et d'un groupe candidat {#usage-dstz.core.distribution.Evidence}

[`Evidence` · Voir le principe et les paramètres](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

Une prévision météorologique peut soutenir directement la pluie, ou seulement établir que l'un des deux cas pluie et beau temps se produit. Enregistrez les deux masses respectivement sur un singleton et sur l'ensemble candidat ; l'exemple obtient deux enregistrements de masse totale 1. Avant de combiner des preuves, vérifiez aussi que chaque poids est non négatif.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Construire une distribution d'evidence à partir d'un mappage existant {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · Voir le principe et les paramètres](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

Lors de l'import de plusieurs jugements à la fois, enveloppez d'abord les éléments focaux en éléments et rangez les poids en flottants. Le 1 de l'exemple représente un seul enregistrement. Pour vérifier la normalisation, calculez aussi séparément la somme de tous les poids.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Écrire ou mettre à jour un poids existant une entrée à la fois {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · Voir le principe et les paramètres](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

Lorsqu'on lit les résultats de capteurs un par un, créer d'abord une distribution vide, puis affecter chaque valeur avec la même représentation d'élément focal. L'exemple relit 1.0, ce qui montre que la masse a été enregistrée. Affecter une seconde fois la même clé écrase l'ancienne valeur ; pour cumuler, lire d'abord l'ancienne valeur.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Rechercher le poids d'un enregistrement existant par étiquette {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · Voir le principe et les paramètres](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

Utiliser le même type d'étiquette pour la requête que pour l'écriture ; il n'est pas nécessaire de conserver l'objet clé créé initialement. L'exemple réenveloppe la chaîne A et relit quand même 1.0. Si un élément focal absent doit être traité comme zéro, vérifiez le type de clé puis utilisez get avec une valeur par défaut.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
