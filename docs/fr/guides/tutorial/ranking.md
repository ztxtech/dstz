# 21　Encodage des permutations et décisions de classement

!!! abstract "Points clés du chapitre"
    - **Problème** : L'ordre de visite de trois postes est B → C → A, le cadre est fixé à A, B, C. Comment encoder ensemble l'ordre et les membres, avec prise en charge de la suppression d'un poste et de la restauration, et sur quelles entrées mener la fusion des conflits d'ordre puis le classement ?
    - **Piste** : Sous un cadre fixe, la présence de chaque poste et le passage direct d'un poste à un autre peuvent-ils occuper chacun une case ? Après suppression d'un poste, d'où lire la nouvelle adjacence ? Comment comparer deux fiches d'ordres différents ?
    - **Méthode** : Écrire le chemin en matrice d'adjacence selon l'ordre du cadre ; les 1 diagonaux notent les postes apparus, les autres 1 les arêtes directes ; le décodage lit la permutation le long des successeurs uniques.
    - **Frontière** : La matrice occupe toujours $n^2$ cases, 9 pour trois postes ; changer le cadre change la base ; seuls les chemins orientés sans répétition sont acceptés.

**Structure du chapitre**

```mermaid
mindmap
  root((Encodage des permutations et décisions de classement))
    21.1 Fixer d'abord les coordonnées
      Le cadre fixe lignes et colonnes
      Diagonale et hors-diagonale séparées
    21.2 Supprimer un poste
      Décoder puis réencoder
      La relation d'adjacence est réévaluée
    21.3 Fiches d'ordres différents
      Intersection gauche et droite
    21.4 Des notes aux classements
      Moyenne d'échantillon et erreur-type
      Fiabilité et intersection gauche
    Frontière
      Le stockage croît avec le carré des postes
      La matrice ne note pas l'état des sommets
```

### Revoir ce qui précède

L'unité 13 remplace les éléments focaux ensemblistes par des permutations et des graphes orientés : les permutations de longueur $k$ sans répétition interne sont au nombre de $n!/(n-k)!$ ; lorsque deux permutations fusionnent, l'intersection gauche conserve l'ordre de la première fiche et l'intersection droite celui de la seconde ; par exemple, l'intersection gauche de (A,B,C) et (C,A) donne (A,C), l'intersection droite donne (C,A). L'unité 20 attribue à chaque élément focal ensembliste un indice binaire fixe, A occupant le bit de poids le plus faible, et stocke dans l'ordre l'ensemble vide, A, B, AB ; pour chaque ensemble requis $S$, elle ajoute avec un signe négatif la masse des éléments focaux partageant avec $S$ un nombre impair d'atomes et avec un signe positif ceux qui en partagent un nombre pair, ce qui donne $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$ ; par exemple, le vecteur de masses [0.0, 0.3, 0.2, 0.5] a pour spectre [1.0, −0.6, −0.4, 0.0].

Les éléments focaux permutation et les indices ensemblistes de l'unité 20 manquent chacun d'un bloc de coordonnées à largeur fixe : la longueur d'un élément focal permutation peut varier, si bien que AB à deux postes et BCA à trois postes ne tiennent pas dans une même table à largeur fixe ; l'indice ensembliste est fixe mais ne reconnaît que les membres, si bien que B → C → A et C → B → A retombent tous deux sur {A,B,C}, sans place pour l'ordre. Écrire à la fois les postes apparus et les relations directes entre postes dans une table dont les lignes et colonnes sont fixées par le cadre permet de restaurer l'ordre et de supprimer un poste ; la fusion des conflits d'ordre et le classement par notes sont organisés en procédures calculables, ce qui n'était pas défini auparavant.

### Limites précédentes

- **Les ensembles de permutations manquent d'indices à largeur fixe** : L'unité 13 remplace les éléments focaux par des permutations, ce qui sépare AB et BA, mais leur longueur peut varier (par exemple AB et BCA) ; il manque un indice commun à largeur fixe attribuant les positions selon le cadre.
- **Le spectre ne reconnaît que les ensembles** : L'unité 20 attribue à chaque élément focal un indice binaire ; {A,B,C} occupe une seule case et l'ordre n'a pas de place.
- **Perte de l'ordre** : B → C → A et C → B → A retombent tous deux sur {A,B,C}, le conflit est 0 et les deux concordent.
- **Ce n'est pas un défaut de précision** : La représentation n'a aucun endroit pour stocker « B avant C », cette information connue reste inutilisable.
- **Limites des encodages existants** : Cheng et al. signalent que les encodages qui enregistrent les éléments position par position (par exemple une permutation donnée comme liste des éléments à chaque position) ne contiennent pas la relation structurelle locale entre éléments consécutifs.

### L'intuition de cette unité

- **Deux types d'information séparés** : Les lignes et colonnes sont fixées par l'ordre du cadre ; les 1 diagonaux notent seulement que le poste à cette position est apparu, les autres 1 notent seulement les relations directes.
- **La taille vient des coordonnées** : Les coordonnées $n \times n$ portent leur propre taille ; les chemins de longueur 2 et 3 partagent la même table, sans allouer d'espace par longueur.
- **Restauration par successeur unique** : La diagonale donne les nœuds actifs ; un chemin non vide possède exactement un point de départ d'indegré nul, et suivre les successeurs uniques lit la permutation.
- **Décompte diagonal et hors-diagonal** : Un chemin de longueur $k$ occupe $k$ 1 diagonaux et $k-1$ 1 directs ; pour trois postes, 3 et 2.
- **Réencodage possible après suppression** : `restrict_adjacency` en 21.2 décode, supprime le poste puis réencode ; les calculs de fusion et de marge de 21.3 et 21.4 s'effectuent de même sur les tuples de permutation et les notes.

!!! important "Conclusion clé"
    La diagonale et le hors-diagonal stockent deux types d'information ; le décodage suit les successeurs uniques pour lire la permutation ; la taille est donnée par les coordonnées $n \times n$ elles-mêmes.

### Frontière et coûts

- **Le cadre doit être conservé** : L'ordre du cadre fait partie des coordonnées ; la même matrice lue sous BAC donne A → C → B, alignez les cadres avant de changer.
- **Stockage quadratique** : La matrice occupe toujours $n^2$ cases ; pour trois postes, 4 des 9 cases notent « aucune arête directe », la parcimonie n'est pas exploitée.
- **Restrictions sur les chemins** : Seuls les chemins orientés sans répétition sont acceptés ; les fiches où un poste apparaît deux fois ou où le trajet bifurque ne peuvent participer aux opérations comme permutations non vides.
- **La suppression d'un poste ne conserve pas les arêtes directes** : Dans l'exemple de 21.2, BA est adjacent dans la matrice réduite mais n'est pas une arête directe de l'ensemble d'arêtes du graphe d'origine.
- **Jugements et cycles hors de l'encodage** : La matrice ne note pas l'état d'un poste ; une matrice d'adjacence contenant des cycles, des bifurcations ou des nœuds répétés ne peut pas se décoder en permutation non vide. L'unité 22 utilise `ranking_pattern` pour traiter les arêtes inverses et les cycles lors du classement de motifs graphes ; les états de sommets ainsi que les ex æquo ou ordres partiels qu'une seule permutation linéaire ne peut exprimer sont laissés à l'unité 22 ; les coordonnées de permutation ne représentent que des chemins linéaires sans répétition.

!!! warning "Pièges fréquents"
    La même matrice lue sous le cadre BAC donne A → C → B ; la matrice doit être conservée avec le cadre, et les cadres doivent être alignés avant toute comparaison entre cadres.

## 21.1　Fixer d'abord les coordonnées, puis remplir l'adjacence {#adjacency}

Un ensemble n'a ni lignes ni colonnes ; pour faire tenir B → C → A dans un tableau de taille fixe, il faut d'abord attribuer à chaque poste une position de ligne et de colonne. Lignes et colonnes sont ordonnées selon le cadre `ABC`. Un 1 sur la diagonale signifie que le poste est apparu. Un 1 ailleurs signifie qu'on passe directement du poste correspondant à la ligne au poste correspondant à la colonne. C suit B, on écrit donc 1 en ligne 2, colonne 3. A suit C, on écrit donc 1 en ligne 3, colonne 1.

[![Le trajet B vers C vers A comporte deux entrées hors diagonale, en ligne B colonne C et en ligne C colonne A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

```pycon
>>> import dstz
>>> frame = ('A', 'B', 'C')
>>> matrix = dstz.encode_adjacency('BCA', frame)
>>> matrix.tolist()
[[1.0, 0.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 1.0]]
>>> event = dstz.decode_adjacency(matrix, frame)
>>> isinstance(event, dstz.Element), event.value
(True, ('B', 'C', 'A'))
>>> ''.join(event.value)
'BCA'
>>> dstz.decode_adjacency(matrix, 'BAC').value
('A', 'C', 'B')

```

Au décodage, on repère d'abord sur la diagonale les postes apparus, puis on ignore la diagonale et l'on cherche un poste sans arête entrante. Ici seul B n'a pas d'arête entrante ; en suivant l'unique successeur, on obtient C puis A. Une permutation non vide exige que tous les postes apparus forment un chemin orienté sans répétition. Après avoir changé le cadre en `BAC`, les positions 2, 3 et 1 représentent respectivement A, C et B, si bien que la même matrice se décode en A → C → B. Il faut donc stocker l'ordre du cadre en même temps que la matrice.

`event` peut servir directement de clé à `Evidence`, et `.value` en extrait le tuple de permutation. Si les noms de postes comportent plusieurs caractères, passez une séquence comme `('North', 'West', 'East')` en entrée. [Code source de l'encodage et du décodage](../../api/element/adjacency.md) · [Cheng et al., représentation par matrice d'adjacence](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　Supprimer C : B et A sont-ils encore adjacents {#cb-a}

Supprimer un poste du cadre ne change pas les autres étiquettes, mais le chemin d'origine le traversait : il faut réévaluer si les deux postes restants sont encore adjacents. Choisissez la matrice `diag([1, 1, 0])` pour conserver A et B dans l'ordre du cadre. `restrict_adjacency` décode d'abord, supprime ensuite C de la permutation BCA, puis réencode enfin la sous-séquence BA en une matrice de même ordre que l'entrée, la ligne et la colonne de C non sélectionné étant entièrement nulles. Le B → A de la nouvelle matrice exprime la relation d'ordre entre les postes conservés. Pour savoir si le trajet d'origine comportait une arête directe B → A, interrogez l'ensemble d'arêtes du graphe d'origine.

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> reduced.tolist()
[[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.0]]
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3　D'accord sur les membres, pas sur l'ordre {#_1}

On fusionne ci-dessous sur les tuples de permutation décodés. `adjacency_rule` reçoit lui aussi un `Evidence` de distribution de permutations : il encode d'abord en matrice d'adjacence, effectue l'intersection gauche ou droite, puis redécode en permutations et fusionne les masses ; si la preuve est déjà stockée sous forme de matrices d'adjacence, il faut d'abord la décoder en tuples de permutation. Pour deux fiches ayant les mêmes membres dans un ordre opposé, il faut décider avant la fusion selon l'ordre de laquelle on range. Les deux fiches donnent respectivement toute la masse à AB et BA. L'intersection gauche range les membres communs selon l'ordre de gauche, l'intersection droite selon l'ordre de droite. La somme orthogonale de Wang calcule d'abord un code de position pour les membres communs. Les indices commencent à 0 ; le code de position fusionné de A vaut $\max(0,1)=1$, celui de B vaut $\max(1,0)=1$. La règle demande de choisir un membre par groupe de codes de position. Ici il n'y a qu'un seul groupe ; choisir A ou choisir B produit deux permutations singulières, qui se partagent la masse $1\times1$ de cette paire de fiches. [Wang, Li et Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

```pycon
>>> from dstz import Element, Evidence, rps_left_rule, rps_right_rule
>>> from dstz.evpiece import wang_orthogonal_rule, rps_marginal
>>> ab, ba = Element(('A', 'B')), Element(('B', 'A'))
>>> left, right = Evidence({ab: 1.0}), Evidence({ba: 1.0})
>>> for rule in (rps_left_rule, rps_right_rule, wang_orthogonal_rule):
...     print(sorted((''.join(k.value), p) for k, p in rule(left, right).items()))
[('AB', 1.0)]
[('BA', 1.0)]
[('A', 0.5), ('B', 0.5)]

```

Représentons maintenant un lot de fiches par une distribution de masse : 70 % donnent AB et 30 % BA. Pour la requête AB, `pl_sup` additionne la masse des permutations ayant au moins un membre commun avec la requête, donc $0.7+0.3=1$. `pl_oc` exige en plus que l'ordre relatif des membres communs coïncide ; seul AB le satisfait, donc 0.7.

Comment répartir la masse d'une permutation entre les candidats singuliers ? Pour une permutation de longueur 2, `orness` est le poids de la première place. Avec 0.5, les deux places se partagent la masse. Avec 0.7, A est premier dans AB et second dans BA, ce qui donne le score $0.7\times0.7+0.3\times0.3=0.58$. Ici la proportion des fiches et le poids de position coïncident par hasard : la première vient des données, le second est fixé par le décideur.

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　De notes répétées au classement {#scores}

Les entrées des sections précédentes sont déjà des permutations rangées ; celle de cette section est une suite de notes, l'ordre doit donc d'abord être engendré à partir des données, et les candidats ne sont pas notés le même nombre de fois. `sample_rankings` calcule, pour chaque candidat ayant au moins deux notes, la moyenne d'échantillon et l'erreur-type $s/\sqrt n$, où $s$ est l'écart-type d'échantillon et $n$ le nombre de notes. Autour de la moyenne, avec l'erreur-type pour écart-type, elle tire indépendamment une note normale pour chaque candidat, les classe par note décroissante et estime la masse par la fréquence d'apparition de chaque permutation ; en cas d'égalité, l'ordre d'itération du dictionnaire de notes est conservé. Par défaut `samples=1000` ; des `seed` différents donnent des suites de tirages différentes et peuvent modifier l'estimation des fréquences lorsque l'erreur-type est non nulle ; un `seed` fixé rend le tirage reproductible. Elle renvoie le couple `(preuve de permutations, dictionnaire d'erreurs-types)`. Ici les notes répétées sont identiques, l'erreur-type est nulle et le premier évaluateur donne AB à chaque fois. Le second évaluateur n'a noté B qu'une fois ; son erreur-type ne peut être estimé, ce qui ne produit que la permutation singulière A.

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` donne par défaut un poids égal à la couverture et à la précision : la couverture est le nombre de candidats valides divisé par le nombre de candidats du cadre, un candidat valide étant noté au moins deux fois. On calcule d'abord, pour chaque source, la moyenne arithmétique des erreurs-types de ses candidats valides, notée $\bar e_i$ ; puis, entre sources, $e_{\max}=\max_i\bar e_i$ et $e_{\min}=\min_i\bar e_i$. Lorsque $e_{\max}=e_{\min}$, la précision de toutes les sources vaut 1 ; sinon $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$ (les erreurs-types moyennes les plus faibles, même ex æquo, obtiennent une précision de 1 ; les plus élevées, 0). Les deux évaluateurs ont la même erreur-type moyenne, leur précision vaut donc 1. Le premier couvre deux candidats, sa fiabilité vaut 1. Le second n'en couvre qu'un, sa fiabilité vaut $(1/2+1)/2=0.75$. On effectue l'intersection gauche par fiabilité décroissante ; AB et A n'ont que le membre commun A, d'où le résultat A.

**Exercice.** Ajoutez une note 10 pour B au second évaluateur. Les deux classements sont maintenant AB et BA, de fiabilité égale à 1. Échangez l'ordre des entrées puis relancez : vérifiez comment, à fiabilité égale, l'intersection gauche conserve l'ordre donné par l'évaluateur placé en tête des entrées. [Code source de la fusion de notes](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Ce qui reste non résolu, c'est le jugement lui-même : la matrice note quels deux postes sont reliés, mais ne peut pas noter dans quel état se trouve un poste ; sur un même graphe, deux fiches peuvent avoir des sommets et des arêtes identiques tout en portant des jugements différents, ce que l'unité 22 prend en charge.

## 21.5　Ressources connexes {#resources}

Utilisez [`itertools.permutations` de Python](https://docs.python.org/3/library/itertools.html#itertools.permutations) pour énumérer `permutations("ABC", 2)`. Encodez puis décodez chacun des six résultats, et observez la différence entre AB et BA dans la matrice.

## 21.6　Références {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[Unité suivante　Caractéristiques de graphe et raisonnement par motifs](patterns.md) · [Parcours d'apprentissage](index.md)
