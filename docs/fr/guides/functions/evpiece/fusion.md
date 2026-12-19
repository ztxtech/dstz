# Comparer et gérer les conflits

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Vérifier si deux sources sont entièrement mutuellement exclusives {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Avant de choisir une combinaison normalisée, aligner les codages des classes et calculer la quantité de conflit.
Dans l'exemple, une source ne connaît que la classe 1 et l'autre que la classe 2 ; le retour 1.0 signifie qu'aucune masse n'est compatible.
La conjonction normalisée n'a alors aucun dénominateur disponible ; on peut réexaminer les observations ou choisir explicitement une règle conservant le conflit.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Renvoyer les jugements inconciliables sur tous les candidats {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

Si l'on souhaite reconsidérer toutes les classes lorsqu'un rapport est contradictoire, passer le cadre complet, y compris les classes dont aucun des deux rapports ne parle.
Dans l'exemple, les classes 1 et 2 sont entièrement en conflit ; l'univers complet contenant 1, 2 et 3 reçoit donc 1.0.
Si le cadre est omis, la classe 3 n'apparaîtrait pas dans le résultat.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Restreindre le désaccord aux candidats en conflit {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

Lorsque deux rapports réduisent tous deux l'ensemble des candidats mais ne concluent pas sur la même classe, on peut conserver toutes les options proposées par cette paire de rapports.
Dans l'exemple, les classes 1 et 2 sont mutuellement exclusives ; l'ensemble qu'elles forment reçoit 1.0.
Même si le catalogue contient aussi la classe 3, cette paire en conflit ne l'introduit pas parmi les candidats.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Répartir le conflit de deux rapports selon leurs soutiens d'origine {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Pour que la masse contestée retourne aux jugements d'origine, conserver la masse initiale attribuée par chaque source à ses éléments focaux.
Dans l'exemple, les deux côtés soutiennent chacun une classe différente avec 1.0 ; les poids étant égaux, la classe 1 reçoit 0.5
et l'autre moitié va à la classe 2. Si trois sources ou plus participent simultanément, les passer en une fois à la règle multi-sources.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Traiter en une fois plusieurs rapports de classification contradictoires {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Passer ensemble toutes les sources à prendre en compte pour éviter qu'une fusion paire par paire modifie la répartition.
Dans l'exemple, deux rapports ne soutiennent que la classe 1 et un autre que la classe 2 ; le premier reçoit donc les deux tiers et la comparaison vaut True.
Passer deux fois le même rapport le compte aussi deux fois ; vérifier les doublons avant l'usage.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Ajuster le poids de l'intersection et de l'union selon l'ampleur du conflit {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Cette règle convient lorsque l'on veut conserver le jugement commun si les rapports concordent et élargir les candidats s'ils divergent beaucoup.
Dans l'exemple, les deux rapports sont entièrement en conflit ; le poids de la partie conjonctive tombe à zéro et l'union des classes 1 et 2 reçoit 1.0.
Si l'aval doit choisir une seule classe, il faut encore choisir un critère de décision.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Établir une référence par moyenne équipondérée de plusieurs rapports de classification {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

Après avoir aligné les classes des rapports, passer chaque source une fois ; un élément focal absent d'une source compte pour zéro.
L'exemple ne fournit qu'un rapport ; la masse de la classe 1 reste donc 1.0, ce qui permet de vérifier l'écriture des clés.
En ajoutant un rapport qui ne soutient que la classe 2, les deux classes se partageraient la masse en parts égales.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Mesurer l'écart entre deux rapports contenant des classes composées {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

Pour comparer les sorties de deux méthodes, conserver les éléments focaux composés et unifier les identifiants de classe afin que des ensembles qui se recoupent manifestent leur similarité.
Dans l'exemple, la distance entre un rapport et lui-même vaut 0.0, ce qui peut servir de contrôle de cohérence.
Pour comparer plusieurs rapports, classer les distances par ordre croissant afin de repérer le résultat le plus proche du rapport de référence.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Restreindre l'ensemble des candidats à l'aide d'une condition confirmée {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Ne retenir une nouvelle information comme événement conditionnant que si elle peut être tenue pour un fait établi.
Dans l'exemple, le rapport d'origine autorise 1 ou 2 ; une fois l'événement 1 confirmé, la masse du singleton 1 devient 1.0.
Si la condition n'intersecte aucun élément focal de masse positive, réexaminer la source de la condition : aucune normalisation directe n'est possible.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Vérifier le format d'une évidence à monde fermé avant fusion {#usage-dstz.evpiece.fusion._closed}

[`_closed` · Voir le principe et les paramètres](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

Lors de l'importation d'un rapport de classification, vérifier d'abord que toutes les classes possibles appartiennent au cadre et que l'ensemble vide n'a pas de masse positive.
Dans l'exemple, l'entrée utilise le scalaire 1 puis la requête utilise l'ensemble singleton ; on lit tout de même 1.0.
Si le rapport d'origine attribue une masse à l'ensemble vide, clarifier d'abord ce que cette masse représente avant de décider d'appliquer les règles du monde fermé.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
