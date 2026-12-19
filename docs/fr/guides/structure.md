# Ensembles, permutations, graphes et backends numériques

Avec les mêmes trois atomes A, B et C, un ensemble exprime quels membres sont présents, une permutation exprime en plus leur ordre, et un graphe peut exprimer des bifurcations et des convergences. Déterminez d'abord la signification de chaque élément focal, choisissez ensuite l'opération entre éléments focaux, puis décidez comment traiter un résultat vide.

## Chaque élément focal a sa propre table de vérité

Deux capteurs surveillent trois interrupteurs, A, B et C. Le premier enregistrement indique seulement que l'un de A et B est activé ; le second confirme que A et B sont tous deux activés. Les deux enregistrements excluent C. Écrire uniquement les interrupteurs concernés sous la forme `{A, B}` effacerait la différence entre les deux enregistrements.

[![La ligne « A ou B » a pour caractéristiques (0, 0, −1) et pour masse 0,2. La ligne « A et B » a pour caractéristiques (+1, +1, −1) et pour masse 0,8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

Selon la convention du ternaire équilibré de la section 2.4 de [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913), `−1` signifie faux, `0` signifie à moitié vrai et `1` signifie vrai. Lorsqu'on sait seulement qu'un jugement n'a pas atteint `1`, il garde deux possibilités, `0` et `−1`. L'exemple suivant réunit l'état à départager du tableau 2 et l'état de simultanéité de l'équation (14).

| Enregistrement | A | B | C | Masse attribuée à l'ensemble de l'enregistrement |
| --- | ---: | ---: | ---: | ---: |
| A, B à départager | 0 | 0 | −1 | 0,2 |
| A, B activés simultanément | 1 | 1 | −1 | 0,8 |

Dans un ensemble de graphes aléatoires, chaque ligne est un graphe. Le même ensemble de sommets est utilisé ici, et `features` enregistre les jugements de cette ligne. Modifier la valeur d'un sommet permet d'attribuer une masse à ce graphe de façon indépendante. Les sommets sans observation peuvent omettre leur caractéristique, tandis qu'un `0` explicite a un sens propre.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` convertit les éléments focaux ensemblistes selon le modèle de croyance transférable (TBM). Le membre d'un élément focal singleton reçoit `1`, chaque membre d'un élément focal à plusieurs éléments reçoit `0`, et les autres propositions du cadre reçoivent `−1`. Pour exprimer une « occurrence simultanée », donnez directement la ligne comme dans `both`.

La première ligne de l'équation (14) de l'article laisse aussi C à moitié vrai, avec le code `(0, 0, 0)`. En projetant cette ligne et la deuxième ligne sur les ensembles, on voit que la masse `0,2` est attribuée à `{A, B, C}`.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

L'intersection de graphes détermine quels sommets et quelles arêtes sont conservés. La manière de combiner deux jugements sur un sommet commun est spécifiée par `feature_rule`. Seul dans cet exemple, on convient de prendre la plus petite des deux valeurs. Après l'intersection du premier et du deuxième enregistrement, A et B conservent des valeurs intermédiaires. `graph_rule` additionne les masses des résultats identiques.

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

L'opération reçoit un sommet, une valeur de gauche et une valeur de droite ; différents sommets peuvent donc avoir des règles différentes. Pour choisir une règle selon l'élément focal, lisez les `features` des deux graphes dans l'`operation` passé à `graph_rule`, puis appelez l'intersection ou l'union de graphes. Si les deux côtés fournissent des valeurs différentes sans règle spécifiée, `ValueError` est levée. Lorsqu'un seul côté fournit une valeur, cette valeur est conservée si le sommet reste dans le résultat.

Les caractéristiques en virgule flottante peuvent enregistrer des mesures continues. Si l'observation elle-même est une plage dont les deux bornes sont incertaines, on peut [intégrer des densités sur des éléments focaux d'intervalle](evidence.md#interval-evidence).

### Calculer la vraisemblance à partir d'enregistrements ternaires

Dans le tableau 5 de l'article, A et B indiquent respectivement la détection d'une fissure et d'un défaut de revêtement. Les deux champs de chaque enregistrement de détection utilisent `1`, `−1` et `0` pour signifier détecté, exclu et en attente. Chaque ligne a sa propre probabilité. Pour calculer la vraisemblance d'une fissure, rassemblez dans un ensemble, pour chaque ligne, les champs dont la valeur est `0` ou `1`, puis additionnez les probabilités des ensembles identiques.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

Les trois dernières lignes conservent toutes A et B, pour une masse totale de `0,85`. En ajoutant les `0,10` qui ne conservent que A, on obtient `Pl(A) = 0,95`. Cette étape regroupe trois types d'enregistrements dans un même ensemble ; lorsqu'il faut distinguer détecté et en attente, les `records` d'origine restent disponibles.

Le même lot d'enregistrements permet aussi de vérifier le code préfixe ternaire du tableau 6. Calculez la longueur moyenne du code à partir de la probabilité d'apparition de chaque ligne, en chiffres ternaires par enregistrement. En divisant l'entropie de Shannon exprimée en bits par `log₂ 3`, on obtient l'entropie dans la même unité.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## Laisser les éléments focaux décider comment intersecter

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

L'intersection de graphes conserve les sommets communs et les arêtes communes. Le premier graphe n'a pas l'arête `A → C` ; après intersection, il ne reste que deux sommets isolés. L'intersection à gauche des permutations, elle, élimine B et rend A et C adjacents dans le résultat. Cette différence montre que les deux types d'intersection ne sont pas interchangeables.

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

1. **Comment combiner deux éléments focaux ?** `combine_focals` transmet les valeurs brutes de deux éléments focaux à `operation`, ce qui donne un résultat par paire. L'exemple ci-dessus utilise `Graph.intersection` pour l'intersection de graphes.
2. **Comment fusionner deux masses ?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) multiplie les masses de chaque paire d'éléments focaux, puis additionne les produits des résultats identiques. Pour changer la façon de combiner les masses, il faut écrire une fonction de calcul de masse distincte.

Une paire de permutations peut produire plusieurs ordres candidats ; `wang_orthogonal_rule` répartit également le produit des masses de cette paire entre les candidats. `graph_rule` normalise par défaut par la somme des masses des graphes non vides ; transmettez `normalize=False` pour conserver le conflit. Un graphe n'est pas vide tant qu'il lui reste des sommets.

## Représenter les permutations par des matrices d'adjacence

La diagonale indique quels éléments sont apparus, tandis que les termes hors diagonale ne relient que deux éléments adjacents. Si l'on retire B de `A → B → C`, la permutation impose encore que A précède C ; la restreindre à A et C exige donc de reconnecter le chemin.

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

Les deux permutations contiennent A et C, donc la plausibilité de l'ensemble de support vaut 1. Si l'on exige en plus que leur ordre relatif concorde, il ne reste que 0,7.
Lorsque plusieurs groupes de scores sont donnés, on peut utiliser [sample_rankings, fuse_rankings et rps_marginal](functions/evpiece/rps.md) pour générer des preuves de permutation à partir d'observations, les fusionner selon leur fiabilité, puis attribuer les masses par position. Ici, les scores élevés passent en premier. [Cheng et al., définitions 9–12 et section 6.2](https://doi.org/10.1016/j.cja.2026.104569)

## Déduire un ordre sur un graphe à partir d'intervalles de score

Dans le premier groupe, les plages de A et B se recouvrent en 2 ; le second groupe les sépare. `score_evidence` génère une preuve de graphe à partir du recouvrement des intervalles. Ici, les flèches vont du score faible au score fort, et `ranking_decision` renvoie un chemin du faible au fort.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

Pour consulter les différents graphes et leurs masses avant la décision, appelez `pattern_fusion([group1, group2], ranking_pattern)`.
La fonction fusionne les paires dans l'ordre donné et divise à chaque étape par la masse totale des événements non vides. En cas de conflit total, elle lève `ValueError`.
Voir [Fusion de motifs et décision](functions/evpiece/eprm.md) et [Zhan et al., section 3.5 et algorithmes 1–5](https://arxiv.org/abs/2402.13058v2) pour les conventions exactes.

## Étendre les ensembles de graphes aléatoires avec NetworkX

Dans un ensemble de graphes aléatoires (Random Graph Set, RGS), un graphe est un élément focal et la masse est attribuée à l'ensemble du graphe. `A → B → C` et `A → C` permettent tous deux d'atteindre C depuis A. Pour que la fusion conserve cette accessibilité commune, il suffit de passer à l'`operation` de `graph_rule` une fonction qui reçoit deux graphes et en renvoie un.

La dépendance facultative NetworkX de cet exemple s'installe avec `python -m pip install networkx`. Ajoutez d'abord tous les sommets au graphe orienté, puis les arêtes, afin de conserver les sommets isolés et l'orientation des arêtes. Utilisez [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) pour ajouter des arêtes entre les paires de sommets accessibles ; `reflexive=None` évite les boucles sur soi.

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

Les trois colonnes donnent respectivement les masses brutes du graphe `A → C` à une seule arête, du graphe réduit aux deux sommets isolés A et C, et du graphe vide.

Dans la première ligne, les flèches représentent des liaisons directes. L'arête n'est conservée que si les routes directes des deux sources se recoupent, ce qui donne la masse `0.4 × 0.75 = 0.30`. L'intersection de la chaîne avec la route directe ne laisse que deux sommets isolés, d'où `0.6 × 0.75 = 0.45`. Dans la deuxième ligne, les flèches représentent l'accessibilité, y compris par B ; la masse de `A → C` vaut donc `0.30 + 0.45 = 0.75`.

Le graphe réduit à D n'a aucun sommet en commun avec les deux graphes de la première preuve ; les deux conflits valent donc `0.25`. Essayez de remplacer D par A et relancez l'exemple. Les conflits des deux lignes deviennent alors nuls, et `reachable.get(Element(Graph({"A"})), 0.0)` affiche `0.25` pour le graphe réduit au seul sommet A.

Pour conserver l'accessibilité soutenue par l'une ou l'autre source, remettez d'abord A à la place de D dans la deuxième preuve de l'exemple initial, puis remplacez `intersection` par `union` dans `common_reachability`.

## Dessiner les relations de connexion

`plot_focals` accepte une preuve de permutations ou une preuve de graphes. Chaque élément focal occupe un sous-graphe, trié par masse. Dans le premier graphe ci-dessous, A et B sont reliés par des arêtes dans les deux sens et D est isolé. Le dernier élément focal n'a aucun sommet et conserve un conflit de 0,1.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![Trois éléments focaux de type graphe, de masses 0,55, 0,35 et 0,1, représentant respectivement un graphe à quatre sommets, une chaîne et le graphe vide.](structured.png)

Enregistrez avec `drawing.savefig("graphs.svg")`. Ici, des étiquettes courtes servent aux petits graphes ; les réseaux complexes gagnent à être présentés par groupes.

## Quand vaut-il la peine d'utiliser des tableaux

Si chaque preuve ne comporte que quelques éléments focaux, préférez `Evidence` creux. Si un lot complet de vecteurs est déjà disponible, avec la dernière dimension ordonnée par sous-ensembles binaires, on peut utiliser la transformation de Möbius rapide. Dans le cadre `["A", "B"]`, les indices 0, 1, 2 et 3 représentent respectivement l'ensemble vide, A, B et l'ensemble complet. Les deux vecteurs doivent utiliser le même ordre d'atomes.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

Remplacez le nom dans `use_backend("numpy")` par `torch` ou `jax` pour changer de backend. Les appels peuvent être imbriqués et le réglage d'origine est restauré à la sortie du bloc. Les dimensions de tête de `combine_vectors` sont diffusables, mais la longueur du dernier axe doit correspondre. L'interface de tableaux conserve le graphe de calcul ; après retour à `Evidence` creux, des flottants Python sont utilisés.

Le mode `commonality` de `powerset_transform` calcule des sommes sur les sur-ensembles, tandis qu'`implicability` calcule des sommes sur les sous-ensembles. Les deux conservent l'entrée de l'ensemble vide : l'entrée d'indice zéro vaut donc la masse totale pour `commonality` et le conflit pour `implicability`. L'ancienne requête scalaire `dstz.q` exclut la masse de l'ensemble vide, et `q(∅)` est la somme des masses non vides. Mélanger ces deux définitions fait perdre le conflit à la transformation inverse.

`belief_transform` calcule Bel ou Pl par lots. Aucun des deux n'enregistre directement la masse de l'ensemble vide ; à l'inversion, le conflit est récupéré en soustrayant la valeur de l'ensemble complet de la masse totale connue. La masse totale vaut 1 par défaut ; transmettez `total_mass` pour des données non normalisées.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

Les transformations rapides traitent chaque bit une fois, avec `O(n 2ⁿ)` opérations et `O(2ⁿ)` de stockage par vecteur. Un vecteur en double précision pour 20 atomes occupe 8 MiB, alors qu'une matrice carrée explicite en demanderait 8 TiB. Le calcul réel produit en outre des tableaux intermédiaires et des gradients. Avec de nombreux atomes, `monte_carlo_conjunctive` peut estimer les fréquences d'intersection ; en cas de conflit très élevé, un échantillonnage fini peut manquer toute paire compatible.

## Une même masse, des nombres d'états internes différents

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

Lorsque la masse est concentrée sur un seul élément focal, l'entropie de Shannon calculée sur les classes de masse vaut 0. Cet élément focal contient deux atomes et la non-spécificité vaut 1 bit. L'entropie de Deng compte trois sous-ensembles non vides, l'entropie RPS compte quatre permutations non vides. Les deux donnent respectivement `log₂ 3` et `log₂ 4`.

`ternary_codes` produit l'espace ternaire complet de l'équation (18), y compris tout-faux et tout-vrai. Pour calculer l'entropie de Deng maximale, les tableaux 3 et 4 de l'article n'énumèrent que les codes contenant au moins une position à moitié vraie. Pour $n$ propositions, il existe $3^n-2^n$ codes de ce type, tous de masse égale.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

Rassemblez dans un ensemble les atomes dont la valeur est `0` ou `1` dans chaque ligne. Avec deux atomes, les trois dernières lignes correspondent toutes à `{A, B}` ; cet ensemble reçoit donc `3/5`, et chacun des deux singletons reçoit `1/5`. Pour vérifier l'équation (15) de l'article à partir des codes, projetez sur les ensembles la masse également répartie de chaque ligne, puis calculez l'entropie de Deng.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### Calculer la borne supérieure de l'entropie à partir du seul nombre d'atomes

Si seule une borne supérieure est nécessaire, transmettez directement le nombre d'atomes du cadre de discernement. `max_deng_entropy` calcule le nombre d'états avec $3^n-2^n$ de l'équation (15). `max_rps_entropy` compte par longueur de permutation ; les deux fonctions évitent le coût d'énumération des éléments focaux.

Avant de comparer l'entropie mesurée à une borne supérieure, unifiez la représentation des éléments focaux et fusionnez les masses d'un même élément focal. Par exemple, si `Element("A")` et `Element({"A"})` représentent tous deux le singleton A et portent chacun la masse `0,5`, passer directement les deux clés à `deng_entropy` donne 1 bit. Après fusion, A porte la masse `1,0` et l'entropie vaut 0 bit. Les singletons des permutations doivent aussi être écrits uniformément `Element(("A",))`.

Par exemple, lorsque A, B et C peuvent apparaître dans n'importe quel ordre, les trois permutations à un élément ont chacune 1 état interne, les six permutations à deux éléments en ont 4 chacune et les six permutations à trois éléments en ont 15 chacune. Le total vaut $3\times1+6\times4+6\times15=117$, et l'entropie RPS maximale correspondante est $\log_2 117$ bit. [Maximum Entropy of Random Permutation Set, équation (19) et tableau 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

Pour voir combien de masse revient à chaque élément focal, appelez `max_deng_entropy_distribution` ou `max_rps_entropy_distribution` de `dstz.math.stat.distribution` sur un petit cadre.

Le chapitre suivant explique [comment entraîner un modèle évidentiel](learning.md).
