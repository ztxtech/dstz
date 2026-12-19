# 17　Hypothèses hiérarchiques et combinaison éparse

!!! abstract "Points clés du chapitre"
    - **Question** : Lorsque seuls 7 éléments focaux sont autorisés, la conjonction peut-elle éviter d'accumuler paire par paire ?
    - **Piste** : Quelle structure doivent avoir les éléments focaux autorisés pour que l'intersection ne sorte pas de la famille ? Combien de nœuds (plus l'ensemble vide) suffisent à couvrir toutes les intersections ? Peut-on accumuler la masse d'intersection en un seul parcours le long de l'arbre ?
    - **Démarche** : Représentez la famille autorisée par les nœuds d'un arbre, où deux nœuds sont emboîtés ou disjoints, fermez la famille par intersection, et accumulez le long des chaînes d'ancêtres pour obtenir $m_{\cap}(X)$.
    - **Limites** : Le rapport doit lui-même être un nœud ; un rapport interzones invalide la formule des nœuds ; en revenant à l'intersection paire par paire, le nombre de paires est le carré du nombre de nœuds, alors que la formule sur l'arbre est linéaire.

**Structure du chapitre**

```mermaid
mindmap
  root((Hypothèses hiérarchiques et combinaison éparse))
    17.1 Vérification des intersections
      Fermeture par intersection
      16 sous-ensembles ramenés à 7 nœuds plus l'ensemble vide
    17.2 Accumulation le long des chaînes d'ancêtres
      Trois multiplications et deux additions ou soustractions
      Transmettre les valeurs cumulées le long de l'arbre
    17.3 Rapports interzones
      Relation d'emboîtement manquante
      Contribution de la formule égale à 0
    Limites et coûts
      Le rapport doit être un nœud
      Recalculer quand l'arbre change
```

### Rappel des chapitres précédents

L'unité 16 enregistre les lectures et les états de l'appareil dans un modèle d'indices : normal 0,8 correspond à l'ensemble de réponses $\{A,B\}$, bloqué 0,2 à $\{A,B,C\}$ ; en additionnant les probabilités d'état associées au même ensemble de réponses, on obtient la masse, d'où $\operatorname{Bel}(\text{région nord})=0.8$ et $\operatorname{Bel}(A)=0$. L'unité 4 multiplie paire par paire les éléments focaux de deux rapports et regroupe par intersection : le radar donne 0,6 à la pluie et 0,4 à l'ensemble complet, la station au sol 0,3 au beau temps et 0,7 à l'ensemble complet ; les quatre produits se répartissent en 0,18 pour l'ensemble vide, 0,42 pour la pluie, 0,12 pour le beau temps et 0,28 pour l'ensemble complet, puis on divise par $1-K=0.82$ sous condition de compatibilité. La fonction de commonalité $Q(S)=\sum_{T\supseteq S}m(T)$ de l'unité 2 additionne les masses des éléments focaux contenant $S$, ce qui transforme la conjonction non normalisée en produit terme par terme sur $Q$.

Ces opérations intersectent par définition les éléments focaux des deux côtés paire par paire ; la représentation par $Q$ de l'unité 2 transforme bien la conjonction en produit terme par terme, mais il faut encore énumérer $2^n$ sous-ensembles. L'ensemble des parties de quatre sites compte $2^4=16$ sous-ensembles ; même si seuls sont autorisés l'ensemble complet, la région nord, la région sud et quatre singletons, soit 7 ensembles, l'appariement direct produit encore 49 paires parmi 7 éléments focaux, sans vérifier que chaque intersection reste dans la famille autorisée ; le problème d'échelle légué par l'unité 16 ne fait que croître avec le nombre d'appareils. Quelle structure la famille autorisée doit-elle avoir pour que l'intersection ne sorte pas de la famille, et sous cette structure la masse de chaque intersection peut-elle éviter l'accumulation paire par paire : ces questions restaient sans réponse.

### Limites antérieures

- **Appariement paire par paire obligatoire** : La conjonction est définie sur l'ensemble des parties, sans contrôle de la famille autorisée ; l'ensemble des parties de quatre sites compte $2^4=16$ éléments, alors que seuls 7 sont autorisés : l'ensemble complet, la région nord, la région sud et quatre singletons. En appliquant directement la définition, il faut apparier 7 éléments focaux, soit 49 paires.
- **Même la recherche dans une table exige des paires** : Le test de fermeture par intersection n'est qu'une consultation de table, mais le coût reste dans l'appariement et croît comme le carré du nombre d'éléments focaux ; avec quatre sites, les 49 paires restent vérifiables ligne par ligne, mais doubler le nombre d'éléments focaux quadruple le nombre de paires.
- **Conditions indéterminées** : Aucun critère n'était donné pour la structure que la famille autorisée doit avoir afin que l'intersection y reste ; avec quatre sites, les 7 nœuds ne pouvaient être vérifiés que sur 49 intersections paire par paire, et l'on ne savait pas si, sous une telle structure, la masse de chaque intersection pouvait éviter l'accumulation paire par paire.

### Idée directrice de cette unité

- **Nœuds d'arbre** : Représentez chaque ensemble de la famille autorisée par un nœud de l'arbre avec toutes ses feuilles ; deux nœuds quelconques sont soit emboîtés, soit disjoints, leur intersection étant dans le premier cas le plus petit nœud et dans le second l'ensemble vide (17.1).
- **Fermeture** : La famille est fermée par intersection à l'intérieur de ces 7 nœuds et de l'ensemble vide, ce qui ramène 16 sous-ensembles à 7 nœuds plus un ensemble vide ; un arbre binaire plein à $n$ feuilles compte $2n-1$ nœuds (un arbre général dont chaque nœud interne a au moins deux enfants en compte au plus $2n-1$), ce qui est linéaire en nombre de sites.
- **Agrégation le long des chaînes** : Notons $Q_i(X)$ la masse du $i$-ième rapport accumulée jusqu'à la racine le long de la chaîne d'ancêtres, $X$ inclus. Pour que l'intersection vaille exactement $X$, au moins un côté doit sélectionner $X$ ; il faut retrancher le recouvrement où les deux côtés le sélectionnent.
- **Coût par nœud** : Un calcul se réduit à trois multiplications et deux additions ou soustractions ; les valeurs cumulées des parents se transmettent vers le bas de l'arbre, chaque arête n'est parcourue qu'une fois et les 49 paires disparaissent.

!!! important "Formule centrale"
    $$m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$$

### Limites et coûts

- **Le rapport doit être un nœud** : Un rapport annonçant que le colis est en A ou C donne $\{A,C\}$, qui coupe la région nord sans que l'un contienne l'autre ; sur $X=\{A\}$, la formule de 17.2 donne 0, alors que la valeur réelle de l'exemple 17.3 est $0.6\times1=0.6$ ; une formule écrite pour un arbre ne remplace pas l'intersection paire par paire.
- **L'arbre peut changer** : L'ajout d'une zone ou d'une association interzones modifie l'ensemble des nœuds, ce qui oblige à recalculer fermeture et valeurs cumulées.
- **Échelle** : Un arbre binaire plein à $n$ feuilles compte $2n-1$ nœuds (un arbre général en compte au plus $2n-1$, plus l'ensemble vide) ; la formule sur l'arbre accumule une fois le long de chaque arête par rapport, avec un coût linéaire en nombre de nœuds ; en revenant à l'intersection paire par paire, le nombre de paires est le carré du nombre de nœuds, et l'échantillonnage ne devient nécessaire que pour des rapports interzones ou un très grand nombre de nœuds. La section 17.3 utilise un rapport interzones pour localiser l'étape exacte où la formule échoue ; l'unité 18 passe à l'échantillonnage pour estimer intersections et conflits.

!!! warning "Pièges fréquents"
    Un rapport interzones comme $\{A,C\}$ n'est pas emboîté avec la région nord ; sur $X=\{A\}$, la formule de 17.2 donne 0, alors que la valeur réelle de l'exemple 17.3 est $0.6\times1=0.6$ ; si la structure de l'arbre change, il faut recalculer fermeture et valeurs cumulées.
## 17.1　Vérifier d'abord quelles intersections peuvent apparaître {#_1}

Avant d'utiliser un arbre, vérifions que l'intersection de deux éléments focaux autorisés quelconques reste dans la famille. Représentez chaque nœud de l'arbre par l'ensemble des feuilles du sous-arbre dont il est la racine. Deux nœuds quelconques sont soit emboîtés, soit disjoints ; dans le premier cas l'intersection est le plus petit ensemble, dans le second elle est vide. Quatre sites comptent $2^4=16$ sous-ensembles, mais la conjonction n'a besoin de conserver que sept nœuds et l'ensemble vide représentant le conflit.

[![La racine couvre tous les sites. La branche nord contient A et B, la branche sud C et D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

Cette propriété maintient la conjonction exacte dans la table d'origine. En comparant le [chapitre 12](https://doi.org/10.1007/978-3-540-44792-4_12) et le [chapitre 18](https://doi.org/10.1007/978-3-540-44792-4_18) du recueil sélectionné, on peut d'abord identifier la famille d'hypothèses autorisée par les auteurs, puis voir comment exploiter l'arbre pour accélérer le calcul. Ci-dessous, le calcul manuel sur l'arbre est vérifié par la conjonction creuse générale.

## 17.2　Accumuler la masse le long des chaînes d'ancêtres {#_2}

La fermeture garantit seulement que l'intersection reste dans la table ; elle ne dit pas combien de masse elle doit recevoir : apparier les 7 nœuds donne encore 49 paires. Supposons que deux scanners fournissent des preuves indépendantes. Le premier donne 0,6 à la région nord et 0,4 au nœud racine. Le second donne 0,5 au site A, 0,2 à la région sud et 0,3 au nœud racine. Calculez la contribution de chaque paire d'éléments focaux par le produit des masses des deux côtés.

- A appartient à la fois à la région nord et au nœud racine, donc la masse de A vaut $(0.6+0.4)\times0.5=0.5$.
- L'intersection de la région sud avec le nœud racine donne la région sud, de masse $0.4\times0.2=0.08$. La région sud est disjointe de la région nord, d'où une masse de conflit de $0.6\times0.2=0.12$.
- Les 0,3 que le second scanner donne au nœud racine s'intersectent avec la région nord et le nœud racine du premier, donnant $0.6\times0.3=0.18$ pour la région nord et $0.4\times0.3=0.12$ pour le nœud racine.

À la normalisation, la masse totale des intersections non vides vaut $1-0.12=0.88$, donc la masse de A vaut $0.5/0.88\approx0.5682$.

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

Pour tout nœud non vide $X$, notons $Q_i(X)$ la masse du $i$-ième rapport accumulée jusqu'à la racine le long de la chaîne d'ancêtres, $X$ inclus. Pour que l'intersection vaille exactement $X$, au moins un côté doit placer sa masse directement sur $X$, et l'autre sur $X$ ou l'un de ses ancêtres ($Q$ inclut déjà ces derniers). En retranchant le recouvrement où les deux côtés le sélectionnent, on obtient

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

On ne calcule ici que les nœuds non vides ; la masse de conflit sur l'ensemble vide doit être calculée séparément, et lorsque la masse totale vaut 1, $m_{\cap}(\varnothing)=1-\sum_{X \text{ nœud}}m_{\cap}(X)$.

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

Transmettez la valeur cumulée de chaque parent depuis la racine vers le bas ; chaque arête n'est parcourue qu'une fois. Les requêtes `q` ci-dessus sont pratiques pour vérifier terme par terme ; pour tirer parti de la vitesse de l'arbre, mettez en cache le résultat de chaque parent. [Le problème de calcul du chapitre 8](https://doi.org/10.1007/978-3-540-44792-4_8) se lit aussi de cette manière : identifiez d'abord la structure d'entrée, puis estimez combien de termes doivent réellement être calculés.

## 17.3　Quelle étape un rapport interzones casse-t-il ? {#_3}

La conclusion de 17.1 repose sur l'emboîtement ou la disjonction des nœuds, et la formule de 17.2 l'inscrit dans chaque terme. Un troisième scanner annonce que le colis est en A ou C, avec toute sa masse sur $\{A,C\}$. Cet ensemble coupe la région nord sans que l'un contienne l'autre. Leur intersection est exactement $\{A\}$, et aucun des deux rapports ne lui attribue directement de masse. En substituant dans la formule ci-dessus, la masse directe des deux rapports sur A est nulle et la formule renvoie 0, alors que la contribution réelle est $0.6\times1=0.6$. Vérifier seulement que l'intersection reste dans la famille autorisée (fermeture par intersection) ne suffit donc pas : tous les éléments focaux doivent être des nœuds d'un même arbre, c'est-à-dire deux à deux emboîtés ou disjoints. Ajouter $\{A,C\}$ et l'ensemble vide aux 7 nœuds d'origine donne encore une famille de 9 ensembles fermée par intersection, mais qui n'est pas hiérarchique, et la formule échoue toujours.

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

On peut alors revenir à l'[intersection paire par paire](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule). Si les nœuds représentent des variables différentes comme la météo ou l'état des routes, consultez l'[élimination locale](networks.md), qui exploite les variables partagées par les facteurs.

Ce qui reste non résolu relève de l'échelle et des conditions : la fermeture est garantie par l'arbre, mais dès qu'un rapport interzones apparaît, la formule sur les nœuds doit revenir à l'intersection paire par paire ; le nombre de nœuds peut lui-même devenir trop grand pour que la fusion paire par paire s'achève, et le chapitre suivant passe à l'échantillonnage pour estimer intersections et conflit.

## 17.4　Ressources associées {#resources}

[Cours BFTA 2025 n° 4 · Modèles graphiques et calcul local](https://www.bfasociety.org/BFTA2025/index.html#programme) met à disposition des notes de cours publiques. Comparez un arbre d'hypothèses et un graphe de variables, et écrivez pour chacun l'objet que représente un nœud.

## 17.5　Références {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[Unité suivante　Calcul approché et échantillonnage à fort conflit](sampling.md) · [Parcours d'apprentissage](index.md)
