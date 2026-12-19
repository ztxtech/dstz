# 2　Masses, communalité et inversion

!!! abstract "Points clés du chapitre"
    - **Question** : étant donné les bornes ou les sommes sur les sur-ensembles obtenues en cumulant les masses, comment retrouver la masse attribuée à chaque ensemble indépendamment, et transformer la conjonction de deux preuves en opération terme à terme ?
    - **Piste** : la somme sur les sous-ensembles ne se factorise pas terme à terme avec l'intersection ; quel autre jeu de quantités permet de transformer la conjonction en produit terme à terme ? Et comment passer réciproquement de ces nouvelles coordonnées aux masses d'origine ?
    - **Méthode** : l'inversion de Möbius ramène des bornes aux masses, la communalité ramène des masses à la somme sur les sur-ensembles ; la conjonction s'effectue par produit terme à terme sur $Q$ puis inversion.
    - **Limites** : le développement standard suppose $m(\varnothing)=0$ ; une masse sur l'ensemble vide est traitée à la section 2.5 ; le changement de représentation parcourt encore $2^n$ termes.

**Structure du chapitre**

```mermaid
mindmap
  root((Masses, communalité et inversion))
    2.1 Des sous-ensembles aux sur-ensembles
      Communalité multipliée terme à terme
      Conjonction réduite à un produit
    2.2 Écart entre Pl et Q
      Intersection et inclusion
      Écart maximal égal à 1
    2.3 Matrices de combinaison
      Comparaison colonne par colonne de deux matrices
    2.4 Contrôle par inversion
      Détection de masses négatives
      La monotonie ne suffit pas
    2.5 Convention avec l'ensemble vide
      Deux conventions, masse totale et masse non vide
    Limites et coûts
      Convention de l'ensemble vide
      Taille du parcours
```

### Rappel des unités précédentes

L'unité 1 associe à chaque enregistrement un ensemble d'états du temps compatibles, et additionne les probabilités des enregistrements qui se projettent sur le même ensemble pour obtenir la masse : 0.42 pour $\{雨\}$, 0.18 pour $\{晴\}$, 0.40 pour $\{雨,晴\}$. Pour interroger un événement, on additionne les masses des éléments focaux entièrement contenus dans l'événement pour obtenir la crédibilité, et les masses des éléments focaux qui intersectent l'événement pour obtenir la plausibilité ; la borne inférieure et la borne supérieure de la pluie se lisent ainsi $\operatorname{Bel}(雨)=0.42$, $\operatorname{Pl}(雨)=0.82$.

Ces deux bornes résultent toutes deux d'une accumulation terme à terme sur toute la table de masses : lire une borne impose de parcourir les éléments focaux. Dans les bornes cumulées, on ne voit pas combien un ensemble a reçu pour lui-même, et revenir des bornes aux masses demande une nouvelle inversion ; lorsqu'on réunit deux preuves, il faut encore intersecter chaque paire, et le nombre de paires croît comme le carré du nombre d'éléments focaux. Ce chapitre veut répondre à la question de savoir si l'on peut retrouver à partir de ces bornes la masse attribuée indépendamment à chaque ensemble, et si l'on peut changer de jeu de quantités pour transformer la conjonction de deux preuves en opération terme à terme.

### Limites précédentes

Prenons le cadre binaire $\Omega=\{a,b\}$ : les masses des quatre ensembles, les deux bornes et la communalité forment le tableau suivant.

| Événement | Masse $m$ | Crédibilité Bel | Plausibilité Pl | Communalité $Q$ |
| --- | ---: | ---: | ---: | ---: |
| Ensemble vide | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **Les masses non ponctuelles demandent une inversion** : la colonne Bel du tableau ne contient que 0, 0.4, 0.1, 1 ; dans cet exemple, les masses ponctuelles se lisent directement dans Bel ; ce que $\{a,b\}$ reçoit pour lui-même demande encore de retrancher les deux masses ponctuelles à $\operatorname{Bel}(\{a,b\})=1$ pour obtenir 0.5.
- **Taille de l'accumulation terme à terme** : avec trois atomes et 7 sous-ensembles non vides, il faut $3^3-2^3=19$ groupes d'additions et de soustractions.
- **Croissance du nombre d'atomes** : quatre atomes donnent 65 groupes, huit atomes 6305 groupes, vingt atomes environ $3.5\times10^{9}$ groupes.
- **La monotonie ne garantit pas des masses positives** : à la section 2.4, avec trois bornes ponctuelles nulles, une borne binaire à 0.6 et l'ensemble complet à 1, on retrouve une masse de l'ensemble complet $1-3\times0.6=-0.8$.
- **L'appariement subsiste** : fusionner deux preuves demande d'intersecter chaque paire ; avec $p$ et $q$ éléments focaux, le nombre de paires vaut $pq$, soit un carré à taille égale (unité 4).

### Apports de cette unité

- **Inversion de Möbius** : $\operatorname{Bel}(A)$ moins les masses de tous les sous-ensembles propres non vides laisse $m(A)$, calculé par taille d'ensemble croissante.
- **Clôture de la récurrence** : les sous-ensembles propres de $A$ sont tous plus petits que $A$, chaque étape n'utilise que des termes déjà calculés, le résultat de l'inversion est unique.
- **Communalité** : $Q(A)=\sum_{B\supseteq A}m(B)$ remplace la somme par celle sur les sur-ensembles ; la conjonction devient un produit terme à terme suivi d'une inversion.
- **Raison de prendre les sur-ensembles** : que l'intersection contienne $A$ équivaut à ce que les deux côtés contiennent chacun $A$, la somme sur les sous-ensembles ne conduit pas à la même conclusion.

!!! important "Formule centrale"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### Limites et coûts

- **Préalable à l'inversion** : le développement standard suppose le terme de l'ensemble vide nul ; pour retrouver $m(\varnothing)$, fournir la masse totale selon 2.5 ; lorsque la masse de conflit reste dans l'ensemble vide, $Q(\varnothing)$ est traité selon les deux conventions.
- **Coût du parcours des sous-ensembles** : l'échange entre les trois représentations parcourt encore $2^n$ termes, $n$ atomes demandent $O(n2^n)$ opérations ; la transformée rapide de 2.5 ne réduit pas le nombre de termes.
- **Entrée déjà donnée** : l'inversion suppose que la table de masses ne change pas avec les messages ultérieurs ; sur un cadre fini, borne supérieure et masse se convertissent l'une en l'autre par inversion, mais pour obtenir une fonction de masse valide, il faut encore des valeurs aux extrémités correctes et des coefficients de Möbius non négatifs (section 2.4).
- **Le contrôle se fait d'abord** : l'exemple de valeur négative de 2.4 montre que la monotonie ne suffit pas ; il faut d'abord vérifier que les coefficients de Möbius sont non négatifs.

!!! warning "Piège fréquent"
    La borne inférieure de la section 2.4 est monotone mais donne par inversion $-0.8$ ; remplacer $m(\varnothing)=0$ dans une table de masses contenant un conflit fausse le calcul de $Q(\varnothing)$.

## 2.1　Remplacer les sous-ensembles par les sur-ensembles {#_1}

L'inversion fournit les masses, mais la fusion demande encore d'intersecter chaque paire, et la somme sur les sous-ensembles ne se factorise pas terme à terme avec l'intersection : que l'intersection tombe dans $A$ n'exige d'aucun des deux côtés qu'il tombe seul dans $A$. La fonction de communalité (commonality) demande « quelle masse est donnée à des ensembles candidats contenant entièrement $A$ ». Notons $B$ l'élément focal qui participe à la somme.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

Pour un point, « intersecter » et « contenir » coïncident. Pour deux atomes, Pl exige qu'au moins l'un apparaisse, $Q$ exige que tous apparaissent. Pour la conjonction non normalisée de sources indépendantes, que l'intersection des deux ensembles candidats contienne $A$ équivaut exactement à ce que chaque côté contienne $A$. Les deux communalités se multiplient donc terme à terme, puis on applique une inversion.

[![Bel additionne sur les sous-ensembles de {a}. Q additionne sur les sur-ensembles de {a}. Les deux sommes valent 0.4 et 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

Les indices du vecteur suivent l'ordre binaire. Le bit le plus bas représente a, le deuxième b, donc l'indice 3 représente l'ensemble complet. La dernière ligne calcule exactement la conjonction non normalisée de deux preuves de même table de masses et indépendantes. Pour le point a, la masse dont l'intersection contient a vaut $0.9^2=0.81$ ; en retirant $0.5^2=0.25$ pour l'intersection égale à l'ensemble complet, on obtient $0.56$. Deux appariements de points mutuellement exclusifs contribuent chacun $0.4\times0.1$, d'où une masse de l'ensemble vide de 0.08. Si les deux messages viennent de la même source, voir [preuves redondantes](conflict.md).

## 2.2　Échauffement　de combien peuvent différer le Pl et la communalité d'un événement {#pl}

Bel, Pl et $Q$ s'accumulent tous à partir des masses, leurs conditions de somme ne diffèrent que légèrement : Bel exige que l'élément focal tombe entièrement dans $A$, Pl qu'il intersecte $A$, et l'écart entre ces deux bornes vient des éléments focaux contenant des atomes hors de $A$ ; $Q$ exige que l'élément focal contienne $A$, et son écart avec Pl vient des éléments focaux qui ne couvrent qu'une partie de $A$. Pour un événement non vide $A$, quel est l'écart maximal entre Pl et $Q$ ? Prenons trois atomes dans l'ordre a, b, c, et deux éléments focaux {a,b} et {a,c} de masses respectives 0.3 et 0.7. Posons $A=\{b,c\}$. Pour chaque élément focal $B$, vérifions successivement $B\subseteq A$, $B\cap A\ne\varnothing$ et $B\supseteq A$, et calculons Bel, Pl et $Q$.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**Solution.** Les deux éléments focaux contiennent a, hors de l'événement $A$, donc $\operatorname{Bel}(A)=0$. Ils intersectent $A$ respectivement par b et c, donc $\operatorname{Pl}(A)=0.3+0.7=1$. Les deux éléments focaux manquent chacun un membre de $A$, donc $Q(A)=0$. Ici $A=\{b,c\}$ est non vide, l'écart entre Pl et $Q$ atteint le maximum 1 ; pour $A=\varnothing$, on calcule à part selon la convention de 2.5.

Ajoutons un message qui attribue toute la masse à {b,c}. Essayons la conjonction et la disjonction. La première conserve l'intersection, la seconde l'union. Que l'union des deux ensembles tombe dans un ensemble donné exige exactement que les deux côtés y tombent, donc pour la disjonction on multiplie les sommes sur les sous-ensembles (`implicability`), soit $I(A)=\sum_{B\subseteq A}m(B)$. Elle inclut le terme de l'ensemble vide et ne coïncide avec Bel que lorsque $m(\varnothing)=0$.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

Les deux termes de la première ligne reviennent respectivement à b et c. À la deuxième ligne, quel que soit l'élément focal de départ, l'union donne l'ensemble complet. Si l'on déplaçait la masse de `extra` vers le point b, combien tomberait dans l'ensemble vide après conjonction ? Seul {a,c} lui est disjoint, donc le conflit vaut 0.7.

## 2.3　Recalculer les deux matrices de combinaison de Smets {#smets-table}

Écrire la conjonction comme produit terme à terme sur $Q$ demande une vérification externe : recalculons ci-dessous colonne par colonne avec les deux matrices de combinaison ; la diagonale de la matrice conjonctive doit être terme à terme égale à $Q$, celle de la matrice disjonctive terme à terme égale à la somme sur les sous-ensembles. Les données brutes proviennent de l'[article de Smets sur les matrices](https://doi.org/10.1016/S0888-613X%2802%2900066-X), en comparaison avec les deux matrices du [tableau 10, section 10 du manuscrit de l'auteur](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18). La dernière colonne de la matrice conjonctive $S$ est identique à la première colonne de la matrice disjonctive $G$. Stockons cette colonne dans `published` par indice de ligne croissant, comme vecteur de masses de la première preuve. Les huit positions sont, dans l'ordre, l'ensemble vide, a, b, ab, c, ac, bc, abc, où bc abrège l'ensemble {b,c}.

Pourquoi lire ces deux colonnes ? La $j$-ième colonne de la matrice donne le résultat de la combinaison lorsque la seconde preuve place toute sa masse sur le $j$-ième ensemble. Tout ensemble intersecté avec l'ensemble complet, ou uni avec l'ensemble vide, donne lui-même. En prenant les huit lignes de la matrice identité comme seconde preuve, on calcule les huit résultats en une fois. L'interface par tableau donne une ligne par résultat ; après transposition, on peut les comparer colonne par colonne à l'article.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**Calcul manuel de la septième colonne.** L'indice 6 correspond à bc. Après conjonction, la masse restée sur bc vient de bc et de abc, soit $0.13+0.02=0.15$, égale à $Q(bc)$. Après disjonction, la masse restée sur bc vient de l'ensemble vide, de b, de c et de bc, soit $0.10+0.20+0.27+0.13=0.70$. En retirant 0.10 pour l'ensemble vide, on obtient $\operatorname{Bel}(bc)=0.60$. La masse qui intersecte bc doit aussi compter ab, ac et abc, donc $\operatorname{Pl}(bc)=0.85$.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

Les deux derniers contrôles étendent à tous les ensembles le raisonnement fait sur bc. Continuez avec les tableaux 11 et 12 de l'article, ou comparez avec [la méthode matricielle et la combinaison rapide](../matrix.md) et le [code source de combine_vectors](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) pour repérer la ligne où conjonction et disjonction choisissent des sens de transformée différents.

## 2.4　Contrôler une table à l'envers {#_2}

L'inversion a un autre usage : étant donné un jeu de bornes inférieures, dès que la masse obtenue est négative, ce jeu de valeurs ne peut provenir d'aucune attribution non négative. Prenons trois points a, b, c dont les bornes inférieures valent toutes zéro, avec une borne inférieure de 0.6 pour toute paire réunie et de 1 pour l'ensemble complet. Ces bornes sont monotones lorsque l'ensemble croît ; peuvent-elles être engendrées par des masses non négatives ?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**Solution.** Les trois ensembles binaires demandent chacun 0.6, l'ensemble complet ne laisse que $1-3\times0.6=-0.8$. La monotonie ne suffit pas à garantir qu'une table puisse être représentée par une fonction de masse. Sur un cadre fini, il faut des valeurs aux extrémités correctes et des coefficients de Möbius tous non négatifs pour obtenir une fonction de croyance normalisée. On peut aussi porter la borne inférieure des points à 0.2 : chaque ensemble binaire doit alors encore recevoir 0.2 en propre, et il manque toujours 0.2 à l'ensemble complet.

## 2.5　Deux conventions lorsqu'on inclut l'ensemble vide {#_3}

Le développement de l'inversion suppose par défaut $m(\varnothing)=0$, mais dans les données réelles l'ensemble vide porte souvent une masse de conflit ; il faut donc d'abord préciser selon quelle convention le terme de l'ensemble vide est calculé. L'interface vectorielle `powerset_transform` conserve tous les termes, donc $Q(\varnothing)$ égale la masse totale. La version creuse [q](../../api/math/func.md#dstz.math.func.q) de DSTZ n'additionne que les éléments focaux non vides. Dans l'exemple ci-dessous, l'écart entre les deux est exactement le conflit. `belief_transform` utilise la masse totale fournie pour restaurer le terme de l'ensemble vide, la masse totale par défaut valant 1 ; si elle diffère de 1, il faut la passer par `total_mass=`.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

Remonter de [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) à [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform). Chaque tour ne traite qu'un bit binaire, en additionnant vers l'avant et en soustrayant vers l'arrière. $n$ atomes demandent $O(n2^n)$ opérations et il faut encore stocker $2^n$ nombres. Quand les éléments focaux sont peu nombreux, on peut parcourir directement la table creuse. [Chateauneuf et Jaffray, chapitre 19 du recueil](https://doi.org/10.1007/978-3-540-44792-4_19) · [article sur la transformée rapide](https://arxiv.org/abs/1304.1122)

Ce qui reste non résolu, ce sont la taille et les préalables : l'échange entre les trois représentations se fait encore terme à terme sur $2^n$ termes, et le terme de l'ensemble vide doit encore être traité séparément selon la convention adoptée. Ces conclusions supposent toutes la preuve déjà donnée ; la façon de mettre à jour les masses à l'arrivée d'un nouveau message est le problème que reprend le chapitre suivant.

## 2.6　Ressources associées {#resources}

[Le catalogue logiciel de la BFAS](https://www.bfasociety.org/#software) recense plusieurs implémentations de fonctions de croyance. Avant de recalculer le tableau 10 avec la boîte à outils TBM qu'il contient, alignez la position de l'ensemble vide, l'ordre des sous-ensembles et l'orientation des lignes et des colonnes.

## 2.7　Références {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[Unité suivante　Après avoir appris un événement](conditioning.md) · [Parcours d'apprentissage](index.md)
