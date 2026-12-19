# 7　Possibilité, vraisemblance et comptage

!!! abstract "Points clés du chapitre"
    - **Question** : Étant donné une colonne de vraisemblances ponctuelles 1, 0.6, 0.2, peut-on retrouver la table de masses qui l'a produite ?
    - **Pistes** : Pourquoi l'addition des vraisemblances ponctuelles compte-t-elle deux fois ? Pour éliminer ce double comptage, quelle relation les éléments focaux doivent-ils vérifier ? Une fois imbriqués, lequel de ces nombres détermine la vraisemblance d'un événement non vide ? Et quelle convention retenir pour l'ensemble vide ?
    - **Méthode** : Prendre le maximum sur des éléments focaux imbriqués ; pour une description floue, prendre d'abord le maximum dans chaque interprétation, puis pondérer par la probabilité de l'interprétation ; il existe aussi des constructions par produit et par comptage (7.1 à 7.4).
    - **Limites** : Quand le soutien est dispersé sur des éléments focaux qui se croisent, le contour ne fournit qu'un intervalle.

**Structure du chapitre**

```mermaid
mindmap
  root((Possibilité, vraisemblance et comptage))
    7.1 Éléments focaux imbriqués
      Fonction de croyance consonante
      Prise du maximum
      Restauration par différences décroissantes
    7.2 Ensemble flou aléatoire
      Maximum par interprétation puis pondération
      Conservation des degrés d'appartenance
    7.3 Bayes généralisé
      Construction par produit
      Masse de l'ensemble vide
    7.4 Comptage d'échantillons
      Force du prior s
      Intervalle de prédiction
```

### Retour sur les chapitres précédents

Les unités 1 à 6 portent principalement sur une table de masses déjà fixée (et ses variantes : monde ouvert, nombres D et masses complexes), ou sur les éléments focaux et les masses obtenus à partir d'un enregistrement par une application multivoque. Pour interroger un événement, on additionne les masses des éléments focaux entièrement contenus dans l'événement pour obtenir la borne inférieure $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$, et on additionne les masses des éléments focaux qui intersectent l'événement pour obtenir la borne supérieure $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$. L'enregistrement de pluie de l'unité 1 attribue les masses 0.42, 0.18 et 0.40 à $\{雨\}$, $\{晴\}$ et $\{雨,晴\}$, d'où $\operatorname{Bel}(雨)=0.42$ et $\operatorname{Pl}(雨)=0.82$. L'unité 2 inverse les bornes pour retrouver toute la table de masses, l'unité 4 fusionne deux tables par intersection, et la BetP de l'unité 6 répartit également la masse de chaque élément focal non vide sur les atomes qu'il contient, puis divise par la masse totale non vide.

Les calculs précédents prennent tous en entrée une table de masses complète. En pratique, on ne dispose souvent que de la vraisemblance de chaque point $\pi(x)=\operatorname{Pl}(\{x\})$, qui additionne les masses de tous les éléments focaux contenant $x$ sans indiquer sur quel élément focal chacune tombe ; la même colonne de valeurs ponctuelles 1, 0.6, 0.2 peut correspondre à une infinité de tables de masses. Les trois tables imbriquée, croisée et produit présentées plus loin donnent à $\{b,c\}$ les vraisemblances 0.6, 0.8 et 0.68 : restaurer la table de masses à partir du contour manque de conditions. De même, la façon d'obtenir les valeurs ponctuelles à partir d'une vraisemblance statistique, d'une description floue ou d'un comptage d'échantillons n'avait pas été définie.

### Limites antérieures

- **Opérations sur table seulement** : Bel et Pl des unités 1 à 6 somment une table ; avec seulement le contour, il n'y a pas d'entrée, et le contour ne suffit pas à déterminer cette table.
- **Double comptage** : le contour ne retient pas sur quel élément focal tombe la masse ; additionner 0.6 et 0.2 donne 0.8, alors que la table imbriquée ne donne que 0.6 ; l'addition ne peut pas se corriger structurellement.
- **Origine non fixée** : une vraisemblance statistique peut être multipliée par n'importe quel nombre strictement positif (7.3) ; un comptage ne détermine qu'un intervalle (7.4) ; une description floue donne une ligne de degrés d'appartenance pour chaque interprétation (7.2).

### Idées clés de cette unité

- **L'imbrication supprime le double comptage** : lorsque les éléments focaux contiennent successivement le précédent, $\operatorname{Pl}(A)$ est égal à la plus grande valeur ponctuelle de $A$ (section 7.1).
- **Algorithme de restauration** : on trie les valeurs ponctuelles par ordre décroissant et on soustrait terme à terme ; la différence obtenue est la masse de l'ensemble formé des $i$ premiers atomes, avec un zéro ajouté après le dernier terme.
- **Raison du maximum** : en cas d'imbrication, on choisit un atome $x$ de l'élément focal intersecté le plus petit ; tout élément focal qui intersecte $A$ par la suite contient $x$, donc $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$.
- **Description floue** : on prend d'abord le degré d'appartenance maximal dans chaque interprétation, puis on somme selon la probabilité des interprétations ; on additionne donc les maxima de chaque interprétation (section 7.2).
- **Mesure de nécessité** : $N(A)=1-\Pi(A^c)$, calculée à partir du complémentaire.

!!! important "Formules essentielles"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    Vaut pour les fonctions de croyance imbriquées (consonantes) (7.1) ; pour un ensemble flou aléatoire, Pl est la moyenne pondérée des degrés d'appartenance maximaux de chaque interprétation par la probabilité de l'interprétation (7.2).

### Limites et coût

- **La consonance est un prérequis** : la même colonne 1, 0.6, 0.2 peut correspondre à une infinité de tables ; par exemple, les trois tables imbriquée, croisée et produit données plus loin attribuent à $\{b,c\}$ les vraisemblances 0.6, 0.8 et 0.68, qui ne sont encadrées qu'entre 0.6 et 0.8 : la borne inférieure est donnée par $\max(0.6,0.2)=0.6$, la borne supérieure par la sous-additivité $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ (7.1, 7.3).
- **Éléments focaux flous** : dans chaque interprétation, on prend d'abord le degré d'appartenance maximal, puis on pondère par la probabilité de l'interprétation ; pour l'intersection par produit, il faut conserver les degrés d'appartenance d'origine (section 7.2).
- **Bayes généralisé** : l'inclusion de chaque hypothèse est indépendante des autres, et l'entrée doit être une probabilité ; une densité continue peut dépasser 1, il faut donc d'abord fixer l'événement observé et la probabilité conditionnelle (7.3).
- **Construction par comptage** : il faut donner la force du prior $s$, et l'intervalle varie avec $s$ (7.4).
- **Suite** : ce chapitre ne traite que des preuves sur une seule variable (cadre de discernement) ; lorsque plusieurs attributs portent chacun un poids et une fiabilité de source, la façon d'organiser la table de masses est laissée à l'unité 8.

!!! warning "Erreur fréquente"
    Additionner les valeurs ponctuelles 0.6 et 0.2 de b et c donne 0.8, alors que la table imbriquée ne donne que 0.6 : l'écart de 0.2 vient de ce que l'univers est compté deux fois.

## 7.1　Éléments focaux imbriqués et possibilité {#_1}

L'addition des valeurs ponctuelles compte deux fois les éléments focaux qui contiennent plusieurs atomes à la fois ; pour supprimer ce double comptage, il faut d'abord restreindre la relation d'inclusion entre éléments focaux. Supposons que trois éléments focaux non vides soient, dans l'ordre, {a}, {a,b} et {a,b,c}. Chaque ensemble contient le précédent ; une telle fonction de croyance est dite fonction de croyance consonante (consonant belief function). Notons $\pi(x)=\operatorname{Pl}(\{x\})$. Dans ce cadre fini normalisé, la vraisemblance de tout événement non vide $A$ est égale à la plus grande valeur ponctuelle qu'il contient, et la croyance est donnée par le complémentaire. On convient que $\Pi(\varnothing)=0$, d'où $N(\Omega)=1$.

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

Ici, $\Pi$ s'appelle mesure de possibilité et $N$ mesure de nécessité. Si $A\ne\varnothing$ mais que toutes les valeurs ponctuelles de $A$ sont nulles, alors $\Pi(A)=0$ ; pour $A=\varnothing$, la convention donne $\Pi(\varnothing)=0$. Pourquoi peut-on prendre le maximum ? On ordonne les éléments focaux imbriqués du plus petit au plus grand selon l'inclusion, on repère le premier élément focal qui intersecte $A$, et on choisit un atome $x$ quelconque de l'intersection. À partir de cet élément focal (inclus), chaque élément focal contient $x$, donc les éléments focaux qui intersectent $A$ sont exactement ceux qui contiennent $x$ ; d'une part, la somme de leurs masses vaut $\operatorname{Pl}(A)$, d'autre part la somme des masses des éléments focaux contenant $x$ est $\pi(x)$, donc $\Pi(A)=\pi(x)$. Comme $x\in A$ et que pour tout $y\in A$ on a $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$, il vient $\pi(x)=\max_{y\in A}\pi(y)$.

Dans cet exemple, on reprend la colonne de valeurs ponctuelles du début du chapitre : $\pi(a)=1$, $\pi(b)=0.6$, $\pi(c)=0.2$. Seul l'univers contient c, donc sa masse est 0.2. L'élément focal contenant b est aussi $\{a,b\}$, de masse $0.6-0.2=0.4$. Les éléments focaux contenant a sont également $\{a,b\}$ et l'univers, donc la masse de $\{a\}$ vaut $1-0.6=0.4$. De manière générale, on classe les valeurs ponctuelles par ordre décroissant et on soustrait la valeur suivante de la $i$-ième valeur ; la différence obtenue est la masse de l'ensemble formé des $i$ premiers atomes. On ajoute un zéro après le dernier terme, et lorsque deux valeurs voisines sont égales, la différence est nulle. [Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois et Prade, chapitre 14 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_14)

[![La hauteur des colonnes donne les vraisemblances 1, 0.6 et 0.2. Les trois couches ont pour masses 0.4, 0.4 et 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

En lecture horizontale, chaque couleur représente un élément focal et l'épaisseur de la bande représente sa masse. En lecture verticale, on additionne les épaisseurs des bandes qui traversent une même colonne pour obtenir la Pl de cet atome.

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

Additionner les vraisemblances ponctuelles de b et de c compte deux fois les éléments focaux qui contiennent les deux à la fois. Dans la première preuve, l'univers est compté deux fois, donc la vraisemblance de l'union vaut $0.6+0.2-0.2=0.6$. Dans la seconde preuve, aucun élément focal ne contient b et c simultanément, et la vraisemblance de l'union vaut $0.6+0.2=0.8$. Le contour ponctuel ne permet pas de dire quelle quantité de masse a été comptée deux fois.

## 7.2　Une description floue a deux lectures {#random-fuzzy}

La règle du maximum exige que les éléments focaux soient imbriqués, alors qu'une description floue fournit, pour chaque interprétation, une ligne entière de degrés d'appartenance, sans éléments focaux prêts à l'emploi. Il ne reste d'un ancien enregistrement que les mots « proche du point de départ ». L'itinéraire peut partir de a ou de c, les deux interprétations étant à probabilité égale. Dans l'ordre a, b, c, le degré de « proximité » sous les deux interprétations vaut respectivement $(1,0.6,0.2)$ et $(0.2,0.6,1)$. Ici, 0.5 décrit la probabilité de choisir l'une ou l'autre interprétation, et 0.6 décrit le degré d'appartenance de b à « proche ».

Le modèle d'ensemble flou aléatoire de Denœux attribue une masse $m_i$ à chaque élément focal flou $F_i$. Pour un événement ordinaire non vide $A$, on prend d'abord le degré d'appartenance maximal dans chaque interprétation, puis on pondère par la probabilité de l'interprétation. [Article v2, équation (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

Prenons $A=\{a,c\}$. Sous les deux interprétations, l'une des deux extrémités correspond toujours entièrement à la description. Si l'on moyenne d'abord les degrés d'appartenance des points, puis que l'on prend le maximum sur les extrémités, quel écart obtient-on ?

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

Les deux interprétations atteignent le maximum 1 respectivement en a et en c. Moyenner d'abord point par point fait descendre la valeur des deux extrémités à 0.6, soit un écart de 0.4 par rapport au maximum direct de 1.0. On trie séparément les deux lignes par degré d'appartenance décroissant (la deuxième donne c:1.0, b:0.6, a:0.2), puis on construit des masses imbriquées à partir des différences de hauteurs adjacentes, on multiplie chacune par 0.5 et on regroupe les ensembles identiques pour obtenir `mixture`. Seuls les deux points $\{a\}$ et $\{c\}$ sont contenus dans l'événement $A$, donc $\operatorname{Bel}(A)=0.2+0.2=0.4$. Les cinq éléments focaux intersectent tous $A$, donc $\operatorname{Pl}(A)=1$. Cette conversion conserve Bel et Pl des événements ordinaires : de manière générale, $\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$ ; dans cet exemple, $1-\max_{x\notin A}F_i(x)$ vaut $0.4$ sous les deux interprétations, et multiplier par 0.5 puis additionner donne $0.4$. Si l'on veut ensuite réaliser l'intersection par produit de deux éléments focaux flous, il faut encore conserver les degrés d'appartenance d'origine. Essayons de multiplier point par point les deux lignes : on obtient $(0.2,0.36,0.2)$. L'équation (48) de l'article utilise le maximum 0.36 pour ajuster le poids de cette paire d'éléments focaux. En regard de la [combinaison de Monte-Carlo](https://doi.org/10.1007/978-3-032-41960-6_3), réfléchissez à la raison pour laquelle se contenter de vérifier que l'intersection est non vide fait perdre de l'information.

## 7.3　Comment engendrer des ensembles quand on dispose de vraisemblances {#_2}

La différence permet de restaurer des masses à partir d'un contour imbriqué, mais le contour lui-même peut ne représenter que le soutien relatif de chaque hypothèse ; dans ce cas, les ensembles n'existent pas encore. La vraisemblance statistique $L(x)$ représente le soutien relatif des données observées sous chaque hypothèse ; elle peut généralement être multipliée par une constante positive commune. Lorsque la vraisemblance maximale est positive, on la divise par le maximum pour construire des éléments focaux imbriqués par les différences de hauteurs ci-dessus. Un autre modèle part des probabilités d'observation conditionnelles par hypothèse $p_x$ et utilise la construction bayésienne généralisée de Smets. Dans ce modèle, l'entrée de chaque hypothèse dans l'ensemble aléatoire est indépendante des autres. Pour que le résultat soit exactement $B$, chaque hypothèse de $B$ doit être sélectionnée, et chaque hypothèse hors de $B$ doit être écartée.

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

Par exemple, la masse correspondant exactement à la sélection de a et b vaut $1\times0.6\times(1-0.2)=0.48$. La probabilité qu'au moins un de b et c soit sélectionné est $1-(1-0.6)(1-0.2)=0.68$. Les contours ponctuels des trois constructions imbriquée, croisée et produit sont parfaitement identiques, tandis que la Pl attribuée à {b,c} vaut respectivement 0.6, 0.8 et 0.68. Pour l'interprétation en termes de vraisemblance, diviser les trois entrées par deux puis normaliser par le maximum redonne le contour $(1,0.6,0.2)$ ; mais pour le modèle produit, $p_x$ est lui-même la probabilité de sélection : avec $(0.5,0.3,0.1)$, la probabilité qu'aucune des trois hypothèses ne soit sélectionnée est $0.5\times0.7\times0.9=0.315$, ce qui constitue la masse de l'ensemble vide conservée. Si l'on transmet directement $(1,0.6,0.2)$ au modèle produit, la masse de l'ensemble vide est nulle. L'entrée doit avoir une échelle numérique explicite : intégrez d'abord la densité continue sur l'événement observé choisi pour obtenir une probabilité conditionnelle, puis transmettez-la ; on ne doit pas prendre directement la valeur de densité comme $p_x$. [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Ensembles flous aléatoires et inférence statistique de Denœux](https://arxiv.org/abs/2004.11638)

## 7.4　Quand on dispose de comptages d'échantillons {#_3}

Les constructions précédentes exigent que les valeurs ponctuelles soient déjà fixées ; avec seulement des comptages d'échantillons, ces nombres ne sont déterminés que dans un intervalle. On a tiré deux fois avec remise dans un sac contenant des boules rouges et bleues, et les deux tirages ont donné une boule rouge. On sait que le sac peut contenir des boules rouges et des boules bleues. Le modèle de Dirichlet imprécis de Walley laisse varier la proportion a priori des catégories sur le simplexe, avec une force de prior fixée $s$. Notons $n$ le nombre d'observations, dont $n_r$ boules rouges ; on répartit la force $s$ en $st$ pour les boules rouges et $s(1-t)$ pour les boules bleues, où $t\in[0,1]$ est la proportion a priori de boules rouges. La moyenne prédictive a posteriori vaut alors $(n_r+st)/(n+s)$. En faisant varier $t$ de 0 à 1, la plage de probabilité prédite pour tirer une boule rouge la prochaine fois est

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

Ici, on répartit la force $s$ entre les priorités des deux catégories rouge et bleue (boule rouge $st$, boule bleue $s(1-t)$), d'où la moyenne prédictive a posteriori $(n_r+st)/(n+s)$ ; en faisant varier $t$ de 0 à 1, on obtient les bornes ci-dessus. Dans cet exemple, on attribue $2/(2+2)=0.5$ au point rouge et on laisse 0.5 à l'univers. Lors du calcul de la BetP, la boule rouge reçoit en plus la moitié de la masse de l'univers, ce qui donne 0.75.

**Variante.** Que devient la réponse si l'on supprime la catégorie bleue de comptage nul ? Supprimer la boule bleue revient à changer le cadre : il ne reste qu'un atome, la proportion a priori ne peut valoir que 1, et l'intervalle se contracte à $[1,1]$ ; pour conserver l'incertitude $[0.5,1]$, il faut garder la catégorie de comptage nul. La BetP inverse de `inverse_pignistic` classe d'abord les probabilités par ordre décroissant, puis multiplie la différence adjacente du niveau $k$ par $k$ pour obtenir la masse $m(A_k)=k(p_k-p_{k+1})$ de l'ensemble de ce niveau, où $A_k$ est l'ensemble formé des $k$ atomes de plus grande probabilité et $p_{n+1}=0$ ; dans cet exemple, $m(\{红\})=1\times(0.75-0.25)=0.5$ et $m(\{红,蓝\})=2\times(0.25-0)=0.5$. On pourrait aussi attribuer directement 0.75 et 0.25 aux deux points, ce qui donne la même BetP, mais Bel et Pl changeraient, et l'intervalle IDM ne serait plus conservé. Dans cet exemple, on sait que le sac peut contenir une boule bleue ; bien que deux tirages n'aient pas montré de boule bleue, ce candidat doit encore être conservé. [Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois, Prade et Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

Comparez l'[exemple d'entrée par vraisemblance conditionnelle](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes) et le [code source de generalized_bayes](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) pour voir comment chaque hypothèse fait bifurquer la table des candidats en deux branches. Comparez ensuite comment [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) et [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) déterminent la masse de l'univers.

Sans imposer de restriction d'imbrication (consonance), la même colonne 1, 0.6, 0.2 peut correspondre à une infinité de tables de masses ; par exemple, les trois tables imbriquée, croisée et produit donnent à $\{b,c\}$ les vraisemblances 0.6, 0.8 et 0.68 : le contour ne conserve que l'intervalle de 0.6 à 0.8 et ne détermine pas la table de manière unique.

## 7.5　Ressources associées {#resources}

La [leçon 7 du cours public BFTA 2025 · ensembles aléatoires et ensembles flous aléatoires](https://www.bfasociety.org/BFTA2025/index.html#programme) fournit des notes publiques. En reprenant les deux lignes de degrés d'appartenance de ce chapitre, calculez séparément les résultats en prenant d'abord le maximum et en moyennant d'abord.

## 7.6　Références {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[Unité suivante　Évaluation multi-attributs et base de règles](reasoning.md) · [Parcours d'étude](index.md)
