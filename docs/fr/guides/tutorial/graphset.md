---
title: Ensembles de permutations (RPS) et ensembles de graphes (RGS) en Python
description: Comparer ensembles, permutations et graphes orientés à partir de fiches de livraison de colis. À travers les exemples d'intersection gauche-droite et de fusion de graphes de DSTZ, observer comment l'ordre des postes et les relations directes influencent les résultats.
image: assets/routes.png
---

# 13　Des ensembles aux permutations et aux ensembles de graphes

!!! abstract "Points clés du chapitre"
    - **Problème** : Quand les fiches portent un ordre de passage et des relations directes, les éléments focaux ensemblistes ne suffisent plus.
    - **Piste** : Deux fiches ont les mêmes membres mais un ordre différent ; l'intersection d'ensembles peut-elle encore les distinguer ? Une fois les éléments focaux remplacés par des permutations ou des graphes orientés, comment les membres communs et les arêtes communes forment-ils la sortie ? Après suppression du graphe vide, comment normaliser la masse des autres éléments focaux ?
    - **Méthode** : La masse est affectée aux permutations et aux graphes orientés, on intersecte par paires puis on agrège par la même formule.
    - **Frontière** : La somme des masses vaut 1 ; le coût réside dans la taille et dans la non-unicité de la fusion.

**Structure du chapitre**

```mermaid
mindmap
  root((Des ensembles aux permutations et aux graphes))
    13.1 Intersection de permutations
      Conserver l'ordre de qui
      Intersection gauche et droite
    13.2-13.3 Graphes d'ensemble, graphe vide et exercices
      Le graphe entier comme élément focal
      Intersecter selon les arêtes directes communes
      Graphe vide seulement sans sommet
    13.4 Sémantique d'une arête manquante
      Une arête non vérifiée ne peut être déclarée absente
      La lecture des arêtes manquantes entre dans le cadre
    Frontière et coûts
      La taille croît avec le nombre d'arêtes
      Le retrait est laissé à l'unité 14
```

### Revoir ce qui précède

L'unité 1 additionne les masses des éléments focaux entièrement contenus dans un événement pour obtenir la borne inférieure $\operatorname{Bel}(A)$, et celles des éléments focaux qui coupent l'événement pour obtenir la borne supérieure $\operatorname{Pl}(A)$. Dans les 11 premières unités, les éléments focaux sont des ensembles et leurs membres n'ont pas d'ordre ; l'unité 4 multiplie par paires les éléments focaux de deux preuves, agrège par intersection, note $K$ la masse d'intersection vide et divise chaque terme non vide par $1-K$ pour normaliser. L'unité 12 compte $2^k-1$ sous-ensembles non vides pour un ensemble de taille $k$ ; en attribuant toute la masse à $\{甲,乙\}$, l'entropie de Deng vaut $\log_2 3\approx1.585$ bit. Pour un événement ordonné, on compte plutôt les états internes par le nombre total de permutations partielles non vides d'un événement ordonné de longueur $k$, $\sum_{j=1}^k k!/(k-j)!$ ; 甲, 乙, 甲乙, 乙甲 en donnent quatre, et la même paire d'atomes donne 2 bit. La section 12.6 projette la distribution d'entropie maximale ordonnée vers les ensembles : les deux ordres fusionnent dans un même ensemble de masses 0.1, 0.1, 0.8, d'entropie de Deng 2.1899 bit, soit un écart de 0.1320 bit avec les 2.3219 bit de la distribution d'entropie maximale ensembliste.

Les permutations ne servaient qu'au comptage des états internes et au calcul d'entropie correspondant, mais la fusion de deux permutations n'était pas définie ; l'intersection d'ensembles ne garde que les membres communs et ne dit rien de l'ordre ni des segments directs tels que A→C. L'opération consistant à prendre tout un graphe comme élément focal et à intersecter par paires selon les arêtes directes communes n'était pas définie non plus.

### Limites précédentes

- **Angle mort de l'ordre** : (A,B,C) et (A,C,B) sont tous deux $\{A,B,C\}$ dans la représentation ensembliste ; l'intersection par paires redonne seulement $\{A,B,C\}$ et ne voit pas que les deux trajets diffèrent par l'ordre.
- **La projection perd la structure** : [Oublier l'ordre](information.md#forget-order) fait fusionner les deux ordres en un ensemble ; l'entropie de Deng de la projection vaut 2.1899 bit contre 2.3219 bit pour la distribution d'entropie maximale ensembliste ; l'écart de 0.1320 bit est précisément la divergence KL de la distribution projetée par rapport à la distribution optimale ensembliste.
- **Les arêtes aussi manquent** : La deuxième fiche possède une arête directe A→C, la première suit A→B→C ; l'intersection d'ensembles $\{A,C\}$ ne garde que les sommets communs et ne dit rien de cette arête.
- **Fusion absente** : L'unité 12 compte les permutations pour calculer l'entropie sans définir la fusion entre permutations ; l'intersection gauche et droite provient de l'ensemble de permutations aléatoires de Deng 2022, adopté en 13.1 ; la somme orthogonale de Wang, Li et Deng 2024 est mentionnée en 13.1 et illustrée à l'unité 21.

| Information à conserver | Première fiche | Deuxième fiche | Contenu commun aux deux |
| --- | --- | --- | --- |
| Postes visités | {A,B,C} | {A,C} | A, C |
| Ordre d'apparition des postes | (A,B,C) | (A,C) | A avant C |
| Segments directs observés | A → B → C | A → C | deux sommets, aucune arête directe commune |

[![Les deux trajets visitent A et C, mais seul le second comporte une arête directe de A à C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

Les trois lignes du tableau comparent respectivement les membres, l'ordre et les segments directs ; la représentation ensembliste ne couvre que la première ligne, les deux autres échappent à sa portée.

### L'intuition de cette unité

- **Attribution de l'ordre** : Conserver tous les ordres candidats répartit la masse sur plusieurs sorties au lieu d'une seule permutation (exemple de la somme orthogonale de Wang à l'unité 21) ; ne garder qu'un côté laisse le résultat en une seule permutation, au prix d'une fusion dépendant de l'ordre des entrées.
- **Intersection gauche et droite** : Avec (A,B,C) puis (C,A), les deux donnent respectivement (A,C) et (C,A).
- **Éléments focaux graphes** : La chaîne A→B→C et la fourche A→B, A→C ont les mêmes sommets et des arêtes différentes ; ce sont deux candidats graphes distincts.
- **Exemple d'intersection de graphes** : A→C n'apparaît que dans le graphe fourche et contribue $0.4\times0.75=0.30$ ; la chaîne et le graphe direct n'ont que des sommets communs et contribuent $0.6\times0.75=0.45$ ; sans sommet commun on tombe sur le graphe vide, $0.6\times0.25+0.4\times0.25=0.25$.
- **Normalisation** : Le dénominateur vaut 0.75 ; après suppression du graphe vide, le graphe à arête directe représente 0.40 et le graphe à deux sommets isolés 0.60 ; les exemples de 13.1 et 13.2 n'utilisent que l'intersection par paires.

!!! important "Conclusion clé"
    La définition de l'intersection devient la mise en commun des membres dans l'ordre d'un côté, ou des arêtes directes communes ; la somme non normalisée et la formule de normalisation par les résultats non vides restent inchangées.

### Frontière et coûts

- **Taille** : Les permutations de longueur $k$ sans répétition interne sont au nombre de $n!/(n-k)!$ ; pour trois atomes, les états internes passent de 19 à 117 (référence à la section 12.4) ; sur un ensemble de sommets fixé, si toutes les combinaisons de présence ou d'absence de $d$ arêtes sont permises, il y a au plus $2^d$ réseaux candidats.
- **Fusion non unique** : L'intersection gauche et droite donnent deux réponses (A,C) et (C,A) ; il faut convenir de la sémantique avant de s'en servir. Le graphe n'est vide que sans sommet ; un graphe dont les sommets existent mais dont toutes les arêtes manquent peut encore porter de la masse. La lecture d'une arête manquante est prescrite par le cadre, et la section 13.4 en fait une contrainte.
- **Retrait** : Pour retirer un élément après fusion, il faut reconstruire l'élément d'origine à partir du résultat, ce que la décomposition canonique de l'unité 14 traite.

!!! warning "Pièges fréquents"
    Un graphe dont les sommets existent mais dont toutes les arêtes manquent n'est pas le graphe vide ; il faut stipuler dans le cadre si une arête manquante signifie « absente » ou « non vérifiée » (13.4), et convenir avant de fusionner deux fiches ordonnées du côté dont l'ordre est conservé.
## 13.1　Intersection de permutations : quel ordre est conservé {#_1}

L'ordre entre dans l'élément focal ; la fusion doit donc répondre selon l'ordre de qui les membres communs sont rangés. Un ensemble de permutations aléatoires (Random Permutation Set, RPS) affecte une masse aux événements ordonnés. Sur un cadre à $n$ atomes, les permutations de longueur $k$ sans répétition interne sont au nombre de $n!/(n-k)!$. L'intersection gauche et l'intersection droite ne gardent que les membres communs ; l'intersection gauche reprend l'ordre de la première fiche, l'intersection droite celui de la seconde. En remplaçant la deuxième fiche par (C,A), qu'obtiennent les deux opérations ?

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

Si la première fiche fixe l'ordre de départ et que la seconde précise seulement les postes à conserver, l'intersection gauche donne (A,C). Si les deux ordres importent autant l'un que l'autre, permuter les entrées ne doit pas changer le résultat arbitrairement, et il faut examiner d'autres opérations. Wang, Li et Deng étudient une autre somme orthogonale ; l'implémentation dans DSTZ répartit la masse de la paire d'entrées entre plusieurs ordres candidats. Vérifiez d'abord si le problème admet plusieurs sorties, puis choisissez l'opérateur. [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang, Li et Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2　Point de départ de GraphSet　le graphe entier comme élément focal {#graphset}

Une permutation ne donne qu'un ordre linéaire ; face à une bifurcation, il faut changer d'élément focal : une trieuse envoie le colis de A vers B ou C, et le schéma se ramifie. Écrivons le motif $G=(V,E)$, où $V$ est l'ensemble des postes et $E$ l'ensemble des arêtes directes orientées. Un ensemble de graphes aléatoires (Random Graph Set, RGS) affecte une masse à chaque graphe candidat. Deux graphes de même ensemble de sommets peuvent porter des informations différentes par leurs arêtes.

```pycon
>>> chain = Graph.from_order(("A", "B", "C"))
>>> fork = Graph("ABC", [("A", "B"), ("A", "C")])
>>> chain.vertices == fork.vertices, chain.edges == fork.edges
(True, False)
>>> scan = Evidence({Element(chain): 0.6, Element(fork): 0.4})
>>> direct = Graph.from_order(("A", "C"))
>>> check = Evidence({Element(direct): 0.75, Element(Graph({"D"})): 0.25})
>>> raw = graph_rule(scan, check, normalize=False)
>>> isolated, empty = Graph("AC"), Graph(())
>>> [round(raw[Element(g)], 3) for g in (direct, isolated, empty)]
[0.3, 0.45, 0.25]

```

Si les graphes candidats des deux fiches prennent des valeurs indépendantes, la masse jointe de chaque paire de graphes vaut le produit des deux masses. Par défaut, l'intersection de graphes ne garde que les sommets et les arêtes directes communs. A→C n'apparaît que dans le graphe fourche et contribue $0.4\times0.75=0.30$. La chaîne et le graphe direct n'ont que des sommets communs et contribuent $0.6\times0.75=0.45$. Le graphe réduit à D n'a de sommet commun avec aucun des deux candidats ; la masse du graphe vide vaut $0.6\times0.25+0.4\times0.25=0.25$. Le graphe aux deux seuls sommets isolés A et C reste un graphe non vide. Après suppression du graphe vide, le graphe à arête directe A→C représente $0.30/0.75=0.40$.

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

Les deux dernières lignes illustrent l'effet de l'ordre des opérations. Si l'on convertit d'abord la permutation en chaîne puis que l'on prend les arêtes directes communes, A et C ne sont pas reliés ; si l'on fait d'abord l'intersection gauche des permutations (A,B,C) et (C,A) avant de convertir en chaîne, on obtient une chaîne à arête directe A→C, différente du graphe à sommets isolés. Le sens de cette arête est devenu « adjacents après filtrage ». [L'exemple NetworkX en termes de relation d'atteinte](../structure.md) donnera une troisième interprétation.

## 13.3　Articles, implémentation et questions encore ouvertes {#_2}

Les intersections gauche et droite de 13.1 et l'intersection de graphes de 13.2 n'utilisent que l'opérateur de fusion lui-même ; la définition de l'opérateur et la convention de ce paquet doivent être complétées ici. La prépublication de Zhan, Li et Deng discute différents types de preuves par des opérations sur les motifs. En lisant les équations (21)–(22) et l'algorithme 1 de la section 3.5, notez d'abord comment une paire de motifs produit une sortie. Lisez ensuite les sections 4.2 et 4.3 pour vérifier comment le graphe et les opérations sur graphes entrent dans ce cadre. On fixe ici la version v2. [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

Le [Graph](../../api/element/graph.md#dstz.element.graph.Graph) de DSTZ utilise des graphes orientés simples sans boucle. Les exemples ci-dessus n'utilisent que les sommets et les arêtes. Si les sommets et les arêtes sont identiques mais que les fiches diffèrent sur l'état des commutateurs, on peut attacher à chaque élément focal graphe sa [propre table de vérité](../structure.md). On garde ci-dessous des graphes sans caractéristiques, avec l'opération par défaut qui prend les sommets et arêtes communs et ne compte le graphe vide que sans sommet ; si l'on remplace $f$ par une fonction personnalisée, la commutativité et l'associativité sont à la charge de l'appelant. Soit $f$ une opération qui renvoie un graphe pour chaque paire d'entrées ; la masse brute est

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

Le dénominateur de normalisation est la somme des masses brutes de tous les graphes ayant au moins un sommet. Dans l'exemple ci-dessus, le dénominateur vaut donc exactement 0.75. On peut entrer par [l'usage de la combinaison de graphes](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule) vers [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule), puis regarder [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) et [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals). La correspondance entre la notation du dénominateur dans l'article et la convention de ce paquet figure dans [la note de reproduction](../../development/validation.md).

**Exercice de recherche un.** Sans caractéristiques de sommet, oublier toutes les arêtes après l'intersection par défaut revient-il à oublier les arêtes puis à faire l'intersection d'ensembles ? En écrivant la projection $\rho(G)=V(G)$, on a

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

Les masses des graphes ayant le même ensemble de sommets s'additionnent, et le graphe vide correspond à l'ensemble vide. Ainsi, lorsque la masse totale des résultats à sommets non vides est positive, les deux ordres de calcul donnent la même preuve ensembliste normalisée. Le prix à payer est qu'on ne peut plus répondre aux questions sur les arêtes directes.

**Exercice de recherche deux.** Peut-on se contenter de conserver la probabilité d'apparition de chaque arête ? Sur un ensemble fixe de sommets, prenons deux arêtes $e_1,e_2$. A attribue la moitié de sa masse au graphe contenant les deux arêtes et la moitié au graphe ne contenant aucune des deux. B attribue la moitié au graphe contenant seulement la première arête et la moitié au graphe contenant seulement la seconde. Dans les deux distributions, chaque arête apparaît avec la probabilité 0.5. La probabilité que les deux arêtes apparaissent ensemble vaut 0.5 chez A et 0 chez B.

```pycon
>>> first, second = ("A", "B"), ("B", "C")
>>> together = Evidence({Element(chain): 0.5, Element(Graph("ABC")): 0.5})
>>> apart = Evidence({Element(Graph("ABC", [edge])): 0.5 for edge in (first, second)})
>>> for source in (together, apart):
...     events = [{first}, {second}, {first, second}]
...     print([sum(w for g, w in source.items() if edges <= g.value.edges) for edges in events])
[0.5, 0.5, 0.5]
[0.5, 0.5, 0]

```

Ce calcul considère chaque graphe comme un candidat complet ; l'événement est « le graphe candidat contient les arêtes indiquées ». Si la fiche provient d'un scanner n'ayant vérifié qu'une partie des tronçons, comment interpréter les arêtes manquantes ?

## 13.4　Exercice de recherche trois　Une arête non vérifiée peut-elle être déclarée absente {#partial-graphs}

La question laissée à la fin de 13.3 est de savoir si une arête manquante se lit comme absente ou comme non vérifiée ; cette section en fait une contrainte du cadre. On fixe encore A, B, C et l'on n'autorise que les deux arêtes ci-dessus. Un premier scanner confirme A→B et n'a pas vérifié B→C. Commençons par lister les réseaux complets compatibles avec sa fiche. Le graphe réduit à A→B et la `chain` à deux arêtes conviennent tous deux. Si le scanner signale en outre explicitement que B→C n'existe pas, il ne reste que le premier graphe.

```pycon
>>> from dstz import bel, pl, ds_rule
>>> from dstz.evpiece import conflict_mass
>>> only_first = Graph("ABC", [first])
>>> only_second = Graph("ABC", [second])
>>> unchecked = Evidence({Element({only_first, chain}): 1.0})
>>> absent = Evidence({Element({only_first}): 1.0})
>>> has_second = Element({only_second, chain})
>>> [(float(bel(has_second, m)), float(pl(has_second, m))) for m in (unchecked, absent)]
[(0.0, 1.0), (0.0, 0.0)]

```

Lorsque B→C n'est pas vérifié, un seul des deux réseaux candidats, `chain`, contient cette arête. L'élément focal coupe `has_second` sans être entièrement contenu dans cet événement ; la borne inférieure vaut donc 0 et la borne supérieure 1. Après exclusion explicite de B→C, l'intersection de l'élément focal avec l'événement est vide et les deux bornes valent 0.

Le second scanner ne confirme que B→C. Il est compatible avec la première fiche et entièrement en conflit avec la seconde. Prendre directement l'intersection des arêtes dessinées par les deux scanners donne trois sommets isolés.

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

On utilise ici deux couches d'ensembles. `Element(graph)` traite un graphe comme un motif ; l'intersection de graphes répond à « qu'a-t-on dessiné en commun ». Les atomes du cadre extérieur sont les réseaux complets ; `Element({graph1, graph2})` est un élément focal contenant deux réseaux compatibles, et l'intersection d'ensembles répond quels réseaux les deux contraintes autorisent ensemble. Ce dernier est un modèle fini construit dans cet exercice. Sur un ensemble fixe de sommets, si toutes les combinaisons de présence ou d'absence de $d$ arêtes sont permises, il y a $2^d$ réseaux candidats. Essayez de représenter les contraintes par deux ensembles « arêtes confirmées » et « arêtes exclues ». À la fusion, l'union s'applique aux arêtes confirmées comme aux arêtes exclues ; dès qu'une arête tombe à la fois dans l'ensemble confirmé et dans l'ensemble exclu, il n'existe aucun réseau compatible. Avec des contraintes supplémentaires de connexité ou d'acyclicité, il faut aussi vérifier l'existence d'un graphe entier les satisfaisant.

**Ramener le graphe à la décision.** Si le scanner a perdu le numéro de la source du message, les deux graphes peuvent chacun représenter une relation de transfert complète. Repérez d'abord les sources indépendantes dans chaque graphe, puis pondérez le coût des deux situations. Essayez de calculer [quand il vaut la peine de changer de train](lab.md#uncertain-source).

Pour voir comment une même chaîne est stockée en matrice, faites [l'encodage de permutation](ranking.md#adjacency). Pour affecter une valeur à chaque commutateur du graphe, faites [Caractéristiques de graphe et raisonnement par motifs](patterns.md).

Il reste deux types de questions. D'abord la taille : les réseaux candidats de 13.4 sont au plus $2^d$ ; dès que le nombre d'arêtes augmente, l'énumération devient incomplète ; l'échantillonnage peut approcher l'appariement des éléments focaux (unité 18), mais la représentation et le tirage des réseaux candidats restent à spécifier. Ensuite la réversibilité de la fusion : pour retirer un élément après fusion de deux preuves, il faut reconstruire l'élément d'origine à partir du résultat, ce dont la décomposition canonique de l'unité 14 se charge.

## 13.5　Ressources connexes {#resources}

La troisième interprétation évoquée à la fin de 13.2 lit les arêtes selon l'atteinte et non selon la liaison directe ; on la vérifie ici avec un algorithme existant. Utilisez la [fermeture transitive de NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) pour comparer liaison directe et atteinte. Prenez d'abord la fermeture de A → B → C puis supprimez B, puis échangez l'ordre des deux étapes. Laquelle laisse A → C ?

## 13.6　Références {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Unité suivante　Décomposition canonique, conflit interne et retrait de preuve](decomposition.md) · [Parcours d'apprentissage](index.md)
