# Remise (discounting) et conversion en probabilité

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Répartir le support d'événements composés entre les catégories individuelles {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

Lorsqu'il faut calculer l'espérance de gain de chaque catégorie, on peut d'abord répartir également entre ses membres la masse de chaque élément focal composé.
Dans le premier exemple, A possède déjà 0,4 et reçoit 0,3 de plus ; A et B obtiennent donc respectivement 0,7 et 0,3.
Le second exemple retire d'abord 0,8 de conflit ; A représente 1,0 du reste, et le rapport doit indiquer, en même temps que le résultat, la quantité de conflit retirée.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Organiser les catégories apparues dans les rapports existants {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

Lors de l'importation des données, vérifiez d'abord si les catégories composées sont représentées par des ensembles. Dans l'exemple, l'ensemble donne deux catégories, A et B, alors que la chaîne AB n'en donne qu'une seule. Si le catalogue métier contient aussi des catégories jamais apparues, les opérations qui nécessitent ensuite le cadre complet doivent s'appuyer directement sur ce catalogue.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Réduire le support d'un singleton selon la confiance accordée à la source {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

Si l'on décide de conserver 80 % du support d'une source, fixez la fiabilité à 0,8 et vérifiez que l'ensemble complet contient toutes les catégories possibles.
Dans l'exemple, A passe de 0,6 à 0,48 ; la masse d'origine de l'ensemble complet est mise à l'échelle puis 0,2 s'y ajoute, ce qui donne 0,52.
La part ajoutée représente le fait que la catégorie n'est pas encore déterminée ; elle ne peut pas être attribuée entièrement à B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## Voir quel support compatible reçoit chaque catégorie {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

Pour écarter les catégories déjà exclues par les rapports, inspectez une à une les plausibilités des singletons.
Dans l'exemple, le rapport ne soutient que le rouge ; une requête par l'ensemble singleton contenant red renvoie 1.0.
Si plusieurs catégories apparaissent ensemble dans un même élément focal, leurs valeurs peuvent être élevées en même temps : ne les additionnez pas directement comme une probabilité totale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Répartir la probabilité proportionnellement au support compatible de chaque catégorie {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

Lorsqu'on veut que chaque membre d'un élément focal composé contribue d'abord par tout son support, calculez les plausibilités des singletons puis normalisez-les ensemble.
Dans l'exemple, A a une plausibilité de 1 et B de 0,5 ; la probabilité de A vaut donc environ 0,667.
Pour lire une valeur, utilisez une clé enveloppant le scalaire A ; elle diffère de la clé d'ensemble utilisée pour interroger la fonction de contour.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Comparer les poids transformés d'éléments focaux de tailles différentes {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

Lorsque éléments focaux singletons et composés ont la même masse et que l'on veut mettre en avant les éléments focaux dont le support est plus concentré après répartition entre le nombre de sous-ensembles, choisissez un exposant supérieur à 1.
Dans l'exemple, les deux éléments focaux comptent chacun pour la moitié au départ ; avec l'exposant 2, le singleton A compte pour 0,75 et l'élément focal composé pour 0,25.
Le 0,75 obtenu est encore une masse d'élément focal : pour obtenir des probabilités de classe, il faut encore une transformation probabiliste.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Calculer la plausibilité d'une proposition à partir d'enregistrements ternaires {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · Voir le principe et les paramètres](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Chaque enregistrement utilise le même ensemble de sommets et attribue à chacun vrai, faux ou semi-vrai. Projetez d'abord ces enregistrements sur des ensembles, puis utilisez `pl` pour accumuler la masse qui intersecte la cible. Ni l'une ni l'autre des deux lignes ci-dessous n'exclut A.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
