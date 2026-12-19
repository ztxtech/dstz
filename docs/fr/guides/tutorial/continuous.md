---
title: Théorie des preuves continues · Intégration, conflit et fusion d'intervalles aléatoires
description: Construire un intervalle fermé à partir de deux extrémités aléatoires, calculer dans le plan des extrémités les probabilités de contenance, d'intersection et de couverture, puis vérifier en Python pourquoi la masse de conflit de deux instruments indépendants vaut un tiers.
image: assets/intervals.png
---

# 19　Preuves continues et chevauchement d'intervalles

!!! abstract "Points clés du chapitre"
    - **Question** : Un instrument annonce un intervalle fermé $[l,r]$ dont les extrémités varient continûment ; comment le représenter et le combiner ?
    - **Pistes** : Quand les extrémités varient continûment, peut-on encore énumérer les éléments focaux un par un ? À quelles régions du plan des extrémités correspondent respectivement le fait qu'un intervalle soit contenu dans $[a,b]$, qu'il intersecte $[a,b]$ ou qu'il couvre $[a,b]$ ? Comment comparer les conflits entre les extrémités de deux instruments ?
    - **Méthode** : Construire la densité par tri $f(l,r)=2$, intégrer les trois régions pour obtenir Bel, Pl et Q, trier les quatre extrémités pour calculer le conflit.
    - **Limites** : La densité des extrémités doit être donnée au préalable, et un conflit de $1/3$ exige que les quatre extrémités brutes soient des variables aléatoires continues indépendantes et identiquement distribuées (probabilité nulle de coïncidence) ; si l'on discrétise les extrémités sur une grille finie, le résultat varie avec la densité de la grille et ne converge vers $1/3$ qu'avec un raffinement infini.

**Structure du chapitre**

```mermaid
mindmap
  root((Preuves continues et chevauchement d'intervalles))
    19.1 Intervalles et trois régions
      Densité dans le plan des extrémités
      Contenance, intersection et couverture
    19.2 Conflit de deux instruments
      Tri des quatre extrémités
      Raffinement de la grille et limite
    Limites
      La densité est une hypothèse supplémentaire
      Éléments focaux continus sans indice fini
```

### Retour sur les chapitres précédents

L'unité 1 additionne les masses des éléments focaux entièrement contenus dans l'événement pour obtenir la borne inférieure $\operatorname{Bel}$, et celles des éléments focaux qui intersectent l'événement pour obtenir la borne supérieure $\operatorname{Pl}$ ; la fonction commune de l'unité 2, $Q(S)=\sum_{T\supseteq S}m(T)$, additionne les masses des éléments focaux qui contiennent $S$. L'unité 4 multiplie deux à deux les éléments focaux de deux rapports et regroupe par intersection : le radar attribue 0.6 à la pluie et 0.4 à l'univers, la station au sol attribue 0.3 au beau temps et 0.7 à l'univers ; les quatre produits se regroupent en ensemble vide 0.18, pluie 0.42, beau temps 0.12 et univers 0.28, puis se divisent par $1-K=0.82$ sous condition de compatibilité. L'unité 18 utilise le tableau à quatre cases de l'unité 14 (gauche A 0.6, AB 0.4 ; droite B 0.5, AB 0.5 ; exactement $K=0.3$) pour montrer le remplacement de l'énumération par l'échantillonnage : on tire un élément focal de chaque côté selon sa masse et on compte les intersections vides ; sur dix mille tirages, 2946 sont conflictuels, ce qui donne $\hat K=0.2946$.

Ces calculs exigent tous que les éléments focaux puissent être listés et numérotés : Bel, Pl et Q sont des sommes finies de masses d'éléments focaux, la conjonction apparie les éléments focaux des deux côtés, et l'échantillonnage tire lui aussi un à un selon la distribution de masse. Lorsqu'un instrument annonce un intervalle fermé dont les extrémités varient continûment, les éléments focaux sont en nombre infini, n'ont pas de numéro de ligne et ne peuvent pas être appariés par énumération ; la borne inférieure, la borne supérieure et la masse de conflit ne peuvent pas être lues par un nombre fini d'additions. Comment définir dans le plan des extrémités les probabilités de contenance, d'intersection et de couverture, et quelle devrait être la masse de conflit de deux instruments indépendants, rien de cela n'avait été traité.

### Limites antérieures

- **Liste finie d'éléments focaux** : les éléments focaux des dix-huit unités précédentes étaient tous en nombre fini ; avec dix mille de chaque côté, l'appariement compte environ cent millions de paires, et l'échantillonnage de l'[unité 18](sampling.md) se limite lui aussi à des éléments focaux finis.
- **Intervalles indénombrables** : un intervalle n'a pas de numéro de ligne permettant de l'énumérer, l'appariement compte une infinité de paires, et Bel ne peut pas être lu par un nombre fini d'additions ; il n'existait pas non plus de règle pour écrire une lecture continue sous forme de densité d'extrémités.
- **Régions continues non définies** : le fait qu'un intervalle soit contenu dans $[a,b]$, intersecte $[a,b]$ ou couvre $[a,b]$ n'était rattaché à aucune région du plan des extrémités, et l'intégration sur ces régions n'avait pas été définie.

### Idées clés de cette unité

- **Intervalle aléatoire** : on tire indépendamment deux nombres uniformes dans $[0,1]$ ; le plus petit est $L$, le plus grand $R$, et l'intervalle fermé $[L,R]$ est l'élément focal.
- **Densité des extrémités** : pour $l<r$, les couples bruts $(l,r)$ et $(r,l)$ donnent après tri la même paire d'extrémités, donc $f(l,r)=2$, avec domaine de support $0\le l\le r\le1$ et aire $1/2$.
- **Trois régions** ($0\le a\le b\le1$) : l'intégrale sur $a\le l\le r\le b$ vaut $(b-a)^2$ ; sur $l\le b,\ r\ge a$ elle vaut $1-a^2-(1-b)^2$ ; sur $l\le a,\ r\ge b$ elle vaut $2a(1-b)$.
- **Masse de conflit** : après tri des quatre valeurs tirées, la première position admet $\binom{4}{2}=6$ combinaisons équiprobables ; seules les deux premières ou les deux dernières positions sont séparées, d'où un conflit de $2/6=1/3$.
- **La grille modifie le résultat** : lorsque les extrémités sont ramenées à une grille finie, des extrémités coïncident et le contact compte comme une intersection ; la masse de conflit varie avec la densité de la grille (19.2).
- **Conditions de validité** : chaque instrument obtient son intervalle en triant deux lectures brutes continues indépendantes et identiquement distribuées ; les deux sources sont indépendantes et suivent la même loi continue (de sorte que les quatre lectures brutes sont indépendantes et identiquement distribuées). Le conflit ne dépend alors que de la structure d'ordre et vaut $1/3$. Si l'on se donne seulement une densité continue quelconque d'intervalles (par exemple $f(l,r)=6(1-r)$), même avec deux sources indépendantes et identiquement distribuées, le conflit peut ne pas valoir $1/3$.

!!! important "Formules essentielles"
    $$f(l,r)=2,\quad 0\le l\le r\le1;\qquad \operatorname{Bel}=(b-a)^2,\ \operatorname{Pl}=1-a^2-(1-b)^2,\ Q=2a(1-b),\quad 0\le a\le b\le1$$

### Limites et coût

- **La densité est un choix** : l'uniformité n'est que le choix de cette page ; si la loi des extrémités de l'instrument vient d'ailleurs, il faut d'abord obtenir la densité à partir du modèle de lecture. En changeant de densité sur le même domaine de support, les conditions de délimitation des régions de 19.1 ne changent pas, seule la fonction intégrée change ; si la nouvelle densité ne se factorise pas en $2g(l)g(r)$ (c'est-à-dire ne provient pas du tri de deux lectures indépendantes d'une même loi continue), la probabilité de conflit de 19.2 change en général.
- **Masse ponctuelle exacte** : lorsque l'instrument annonce un point exact avec une probabilité positive, la masse portée par la diagonale doit être comptée séparément.
- **Lecture ponctuelle** : dans le modèle sans masse ponctuelle exacte, pour $a=b=0.5$ on a $\operatorname{Pl}=Q=0.5$, et la probabilité de contenance complète est nulle.
- **Ce n'est pas une distribution de taille** : la densité décrit les intervalles que l'instrument rapporte, non la distribution d'une taille à l'intérieur de l'intervalle ; les confondre conduirait à mal lire Bel et Pl.
- **Appariement sans indice fini** : la section 19.2 de cette page ne dérive que le conflit de deux observations indépendantes du même modèle et la Pl d'un point ; la densité de fusion d'une conjonction continue générale est donnée par le produit des fonctions communes et une dérivée partielle mixte, voir l'implémentation et la documentation de l'API ; cette page n'en donne pas la dérivation. Pour appliquer les méthodes matricielles ou spectrales du cadre fini, il faut d'abord discrétiser les extrémités.

!!! warning "Erreur fréquente"
    Avec une grille de 101 points, le conflit reste d'environ 0.327 et non $1/3$ ; compter le contact comme une intersection abaisse le conflit, et seule une subdivision infinie converge.

## 19.1　Contenance, intersection et couverture d'intervalles {#_1}

Cette page prend comme éléments focaux les intervalles fermés rapportés par deux instruments sur une même grandeur. Un instrument tire chaque fois indépendamment et uniformément deux nombres dans $[0,1]$ ; le plus petit est $L$, le plus grand $R$, et l'intervalle $[L,R]$ constitue un rapport. La densité jointe des extrémités vaut $f(l,r)=2$ ($0\le l\le r\le1$), le triangle du domaine de support a pour aire $1/2$, et l'intégrale donne une masse totale de 1.

On ne peut pas énumérer les intervalles un par un, mais on peut énumérer les régions du plan des extrémités : pour déterminer si l'intervalle rapporté est entièrement contenu dans $[a,b]$, s'il intersecte $[a,b]$ ou s'il couvre $[a,b]$, on délimite d'abord trois régions. On prend $0\le a\le b\le1$, avec pour variables d'intégration l'extrémité gauche $l$ et l'extrémité droite $r$.

| Question | Condition | Résultat |
| --- | --- | --- |
| Toute la longueur est à l'intérieur, Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| Au moins un point commun, Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| Couvre toute la cible, Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

Bel exige que les deux tirages tombent dans $[a,b]$, de probabilité $(b-a)^2$. Pour Pl, il faut que les deux nombres soient tous deux inférieurs à $a$ ou tous deux supérieurs à $b$ pour qu'il n'y ait pas d'intersection ; on retranche donc $a^2$ et $(1-b)^2$ de 1. La fonction commune $Q$ exige que l'extrémité gauche ne dépasse pas $a$ et que l'extrémité droite soit au moins $b$ ; l'intégration sur le rectangle donne $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$. Avec une autre densité d'extrémités, on intègre toujours sur les régions correspondantes du tableau. [Smets 2005, équations (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![Pour l'intervalle de 0.25 à 0.75, les trois régions ombrées donnent Bel 0.25, Pl 0.875 et Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

La figure prend $a=0.25$ et $b=0.75$. L'axe horizontal représente l'extrémité gauche, l'axe vertical l'extrémité droite. La densité vaut 2 dans tout le triangle de support ; il suffit donc de multiplier l'aire des parties foncées par 2 pour obtenir les valeurs de la figure.

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

Lorsque $a=b=0.5$, l'intersection et la couverture exigent que l'intervalle contienne le point milieu, donc $\operatorname{Pl}=Q=0.5$. La contenance complète dans un point exige $L=R=0.5$, de probabilité nulle. Lorsque la cible s'élargit à $[0,1]$, chaque intervalle y est contenu ; dans le domaine de support $[0,1]$, seuls $L=0,R=1$ permettent de la couvrir, événement de probabilité nulle, donc $Q=0$. Si l'instrument rapporte un point exact avec une probabilité positive, la diagonale du plan des extrémités porte une masse de probabilité, à compter séparément en dehors de l'intégrale de la densité bidimensionnelle.

## 19.2　Quand deux instruments indépendants entrent en conflit {#_2}

Les trois régions ci-dessus ne répondent qu'à la question de savoir où tombe la lecture d'un seul instrument ; lorsque l'on combine deux lectures, le conflit provient du fait que les deux intervalles ne s'intersectent pas, et il faut tirer simultanément deux paires d'extrémités. Supposons que les deux instruments produisent chacun indépendamment leurs lectures selon le modèle de 19.1 (deux sources de même loi et indépendantes). Posons $L_{\ast}=\max(L_1,L_2)$ et $R_{\ast}=\min(R_1,R_2)$. Si $L_{\ast}\le R_{\ast}$, l'intersection est l'intervalle fermé $[L_{\ast},R_{\ast}]$ ; sinon, il y a conflit. Un contact ponctuel compte aussi comme intersection, mais il est de probabilité nulle dans ce modèle.

Les quatre valeurs brutes tirées sont indépendantes et identiquement distribuées ; après tri, les positions occupées par les deux nombres du premier instrument forment $\binom{4}{2}=6$ combinaisons équiprobables. Les deux intervalles ne sont séparés que lorsque le premier instrument occupe les deux premières ou les deux dernières positions ; la masse de conflit vaut donc $2/6=1/3$. Si l'on ramène les extrémités à $n$ points de grille équidistants (numérotés $0,\ldots,n-1$), chaque instrument tire indépendamment deux extrémités parmi ces $n$ points avec remise (les deux extrémités d'un même instrument peuvent coïncider), puis les trie, le contact comptant toujours comme intersection. Parmi deux tirages ordonnés, ceux dont le plus grand numéro vaut $k$ sont au nombre de $(k+1)^2-k^2=2k+1$, et les tirages ordonnés de l'autre intervalle dont les deux extrémités sont strictement supérieures à $k$ sont au nombre de $(n-1-k)^2$ ; le facteur 2 échange le rôle des deux sources en haut et en bas. La probabilité de conflit après tri des quatre extrémités vaut donc $\frac{2}{n^4}\sum_{k=0}^{n-1}(2k+1)(n-1-k)^2$. Pour $n=11$, elle vaut $370/1331\approx0.278$ ; pour $n=101$, environ 0.327 ; pour $n=1001$, environ 0.333 ; seule une subdivision infinie atteint $1/3$. `raw.bel(0, 1)` additionne la masse de toutes les intersections non vides et donne $1-1/3=2/3$. Ici, transmettre deux fois le même objet `sensor` signifie seulement que deux instruments indépendants partagent la même densité, et non que la même lecture est transférée deux fois ; l'implémentation calcule le produit de deux sources indépendantes.

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

L'intersection contient le point milieu si et seulement si les deux intervalles contiennent le point milieu. Par indépendance, la Pl ponctuelle avant normalisation vaut $0.5^2=0.25$. Le fait de contenir le point milieu garantit déjà que l'intersection est non vide ; en conditionnant à cette intersection non vide, il suffit donc de diviser par la probabilité de compatibilité $2/3$, ce qui donne 0.375.

**Variante.** En remplaçant le point milieu par $x\in[0,1]$, la probabilité qu'un seul instrument le couvre vaut $2x(1-x)$. La Pl ponctuelle normalisée vaut $[2x(1-x)]^2/(2/3)$ ; aux extrémités $x=0,1$ elle est nulle, et au point milieu $x=0.5$ elle vaut $0.375$. Prenez $x=0.25$ pour vérifier ce résultat.

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

Si l'une des deux lectures n'est que la transmission de la première, les deux enregistrements sont totalement corrélés et ne constituent pas une seconde source indépendante ; l'intersection est alors l'intervalle d'origine, et pour un seul instrument $\operatorname{Pl}(0.5)=0.5$, on ne peut pas appliquer la formule de `combine` valable pour deux sources indépendantes (sinon on obtiendrait 0.375) ; voir les sources redondantes de l'unité 5. Poursuivez avec le [conflit conditionnel d'un troisième instrument](../evidence.md#interval-evidence) et le [code source de la fusion d'intervalles](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine).

Ce qui reste non résolu est la structure de la combinaison : l'intersection d'éléments focaux continus reste un intervalle, et la section 19.2 de cette page ne dérive que le conflit de deux observations indépendantes du même modèle et la Pl d'un point ; la densité de fusion d'une conjonction continue générale est donnée par le produit des fonctions communes et une dérivée partielle mixte, sans indice fini permettant de les ranger, et cette page n'en donne pas la dérivation ; pour appliquer les méthodes matricielles ou spectrales du cadre fini, il faut d'abord discrétiser les extrémités.

## 19.3　Ressources associées {#resources}

Utilisez l'[intégrale double de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html) pour vérifier la fonction commune. L'intégrale extérieure porte sur l'extrémité gauche, l'intérieure sur l'extrémité droite. `dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` donne 0.125. Notez que la fonction intégrée reçoit d'abord la variable intérieure `r`.

## 19.4　Références {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[Unité suivante　Les deux spectres du vecteur de masse](spectral.md) · [Parcours d'étude](index.md)
