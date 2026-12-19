# Utiliser des opérateurs de motifs pour fusionner des preuves et inférer des classements

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Fusionner un groupe de rapports dans l'ordre des sources {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

Mappez d'abord toutes les sources dans le même espace d'événements. Avec l'intersection d'ensembles, B entre en conflit avec A dans l'exemple,
donc toute la masse restante revient à A. L'opérateur peut ne pas satisfaire la commutativité ou l'associativité ; le troisième rapport
est combiné avec le résultat déjà normalisé des deux premiers.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Choisir une règle de décision pour un même résultat fusionné {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

Pour une preuve sur ensembles, la décision par défaut utilise la probabilité pignistique maximale ; l'exemple passe par `criterion` pour choisir la crédibilité maximale.
Pour une preuve de graphe de classement, passez respectivement `ranking_pattern` et `ranking_decision`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Trouver quels candidats une observation peut distinguer {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Chaque élément a pour bornes son propre minimum et son propre maximum. Dans l'exemple ci-dessous, le score 2 apparaît deux fois et touche à chaque fois
A et B en même temps, d'où un compte cumulé de deux pour le groupe formé des deux. Les valeurs qui touchent tous les éléments sont ignorées selon l'algorithme 2.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Transformer plusieurs jeux de scores en un ordre partiel porteur de masse {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

Dans l'exemple, les trois groupes singletons génèrent la même chaîne, cumulant 7. La fusion de A et B compte pour 2
et donne deux arêtes pointant toutes deux vers C. On peut utiliser `score_interval_counts` pour examiner d'abord la fréquence de chaque groupe.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Fusionner des classements qui divergent en direction {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

Deux graphes soutiennent que A précède B et un graphe soutient l'inverse ; les compter ensemble laisse une arête de A vers B.
Dans `pattern_fusion`, on ne passe que deux graphes à la fois ; chaque tour produit un graphe simple et les votes du tour précédent sont remis à zéro.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Extraire les ordres locaux soutenus par la preuve {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

Si A et B précèdent tous deux C sans pouvoir être comparés, l'exemple conserve deux chemins.
Quand plusieurs graphes sont ex æquo comme optimaux, appelez d'abord `ranking_pattern` sur eux ensemble ; un élément isolé ne donne aucun ordre.
Pour un graphe vainqueur unique aussi, on filtre par départ et arrivée, pour éviter que des arêtes partagées par des chemins différents ne forment un raccourci.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Distinguer un graphe sans arête d'un graphe vide {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

Si le graphe a encore des sommets, la fusion générique le conserve. Le scalaire 0 est aussi un événement valide.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Exclure les événements de masse nulle avant la fusion ou la décision {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Vérifiez d'abord toute la distribution pour éviter qu'une entrée invalide ne s'annule lors des accumulations de produits ultérieures.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Trouver la dernière étape des plus longs chemins ex æquo {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Propager les distances dans l'ordre topologique. Si un sommet est atteignable par plusieurs routes de même longueur, tous les prédécesseurs optimaux sont conservés.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Supprimer les raccourcis qui sautent des éléments intermédiaires {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · Voir le principe et les paramètres](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

Si un chemin A → B → C existe déjà, l'arête directe vers C est supprimée. Calculez d'abord la distance maximale depuis chaque départ
dans l'ordre topologique, puis remontez depuis les extrémités, sans énumérer tous les chemins.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
