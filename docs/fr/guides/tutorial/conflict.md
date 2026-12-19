# 5　Conflit, fiabilité et sources redondantes

!!! abstract "Points clés du chapitre"
    - **Question** : Que signifie une masse de 0.18 sur l'ensemble vide dans le résultat apparié, et peut-on parler de conflit ? Comment lire le même tableau lorsque les sources sont dupliquées ou que le cadre est incomplet ?
    - **Pistes** : Où peut aller la masse de l'ensemble vide, et où chacune de ces destinations entraîne-t-elle le conflit ? Que mesurent respectivement la masse de l'ensemble vide, la distance entre deux distributions de probabilité pignistiques (vecteurs BetP) et la distance de Jousselme ? Peut-on conclure à l'existence d'un conflit à partir d'un seul de ces nombres ? Lorsqu'un même enregistrement est transmis deux fois, pourquoi ne peut-on pas le compter comme deux sources indépendantes ?
    - **Méthode** : Comparer quatre destinations de la masse de l'ensemble vide, mesurer avec la distance de Liu $\operatorname{difBetP}$ et la distance de Jousselme, et dédupliquer les sources répétées par conjonction prudente lorsque $m(\Omega)>0$.
    - **Limites** : La mesure du conflit et son traitement sont séparés ; la répartition dépend du regroupement des sources, et le coefficient de remise en cause est fourni de l'extérieur. La règle de normalisation de Dempster n'est pas définie quand $K=1$, mais conserver l'ensemble vide ou utiliser une autre règle de traitement reste calculable.

**Structure du chapitre**

```mermaid
mindmap
  root((Conflit, fiabilité et sources redondantes))
    5.1 Quatre destinations
      Laisser l'ensemble vide et transférer à l'univers
      Donner à l'union et répartir au prorata
    5.2 Ordre de fusion
      La fusion par paires modifie la répartition
      Transmettre plusieurs sources en une fois
    5.3-5.5 Coexistence, cadre ouvert et phase
      Si elles peuvent coexister, le conflit n'est pas un désaccord
      L'ensemble vide indique un cadre incomplet
      Somme et module des masses complexes à distinguer
    5.6-5.7 Déduplication et remise en cause
      La conjonction prudente prend le poids minimal
      Une entrée répétée n'amplifie pas
      La remise en cause ne remplace pas la déduplication
```

### Retour sur les chapitres précédents

L'unité 4 multiplie deux à deux les ensembles candidats de deux rapports, puis regroupe les produits selon l'intersection : le radar attribue 0.6 à la pluie et 0.4 à l'univers, la station au sol attribue 0.3 au beau temps et 0.7 à l'univers ; parmi les quatre produits appariés, la paire dont l'intersection est vide donne $K=0.6\times0.3=0.18$, et les trois autres se répartissent selon l'intersection en pluie 0.42, beau temps 0.12 et univers 0.28. Sous l'hypothèse de compatibilité, on divise les termes non vides par $1-K=0.82$ ; la masse de la pluie devient $0.42/0.82\approx0.5122$. L'unité 4 utilisait aussi la règle disjonctive pour remplacer l'intersection par l'union ; dans cet exemple, on n'obtient que l'univers 1.

L'unité 4 n'a illustré que deux façons de traiter la masse de l'ensemble vide : la conjonction non normalisée la conserve sur l'ensemble vide, la règle de Dempster exclut le terme vide du numérateur et prend pour dénominateur la masse totale non vide $1-K$. Ce que représente $0.18$ en lui-même, si l'on peut parler de conflit, et quelles autres places lui donner, rien de tout cela n'avait été traité ; le produit apparié exige un tirage indépendant, et l'effet des sources redondantes et de la fiabilité n'avait pas de place non plus. Ce chapitre compare d'abord quatre destinations de la masse de l'ensemble vide, puis traite ces questions de sources.

### Limites antérieures

- **Sens et destination du conflit non fixés** : l'unité 4 n'a montré que la normalisation qui élimine le conflit et la non-normalisation qui le laisse sur l'ensemble vide ; ce que représente 0.18 sur l'ensemble vide après appariement, si c'est un conflit, et quand utiliser le transfert à l'univers, l'union ou la répartition au prorata, n'avait aucune justification.
- **Indépendance et sources redondantes** : le produit apparié n'est valable que si les sources sont indépendantes ; deux appareils qui lisent le même enregistrement comptent deux fois le même soutien ; lorsque a et b valent chacun 0.5, la distance de Jousselme (ainsi que $\operatorname{difBetP}$ plus loin) est nulle alors que le conflit apparié vaut $2\times0.5\times0.5=0.5$.
- **La normalisation amplifie l'affirmation** : A donne 0.99 à a et 0.01 à c, B donne 0.99 à b et 0.01 à c ; la masse compatible vaut $1-K=0.0001$, et après normalisation $m(\{c\})=1$ ; quand $K=1$ le dénominateur est nul et la règle n'est pas définie (4.2, 4.3).

[![Les deux résultats hors diagonale contribuent chacun 0.25 au conflit.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` mesure la masse dont l'intersection est vide dans la conjonction non normalisée (somme des produits appariés des deux tableaux) ; il faut déterminer séparément si l'indépendance est satisfaite. La distance de Jousselme compare d'abord les deux vecteurs de masse, puis attribue une similarité aux éléments focaux qui se recouvrent à l'aide du rapport intersection/union. Weiru Liu examine simultanément deux quantités : la masse de l'ensemble vide et la distance entre les distributions de probabilité pignistiques (BetP, définie dans l'unité 6) des deux pièces de preuve

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

où $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$ ; on ne conclut à un conflit que si les deux dépassent un seuil donné. Dans cet exemple, les deux distributions BetP sont identiques, $\operatorname{difBetP}=0$, et la distance de Jousselme calculée ici est nulle aussi. À titre de comparaison, dans 4.1 les BetP du radar et de la station au sol sont pluie 0.8/beau temps 0.2 et pluie 0.35/beau temps 0.65, $\operatorname{difBetP}=0.45$, tandis que $K=0.18$ ; les deux nombres regardent des aspects différents. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier et Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### Points clés de cette unité

- **La masse de l'ensemble vide peut être placée** : 5.1 compare, sur deux pièces de preuve qui soutiennent des singletons mutuellement exclusifs et dont l'intersection est vide, quatre destinations : la conjonction non normalisée conserve l'ensemble vide, Yager donne l'univers, Dubois–Prade donne l'union, PCR5 répartit au prorata.
- **Le Pl de c ne vaut 1 que pour Yager** : il vaut 0 pour les trois autres ; la mesure du conflit et son traitement sont séparés, et le traitement modifie à lui seul la conclusion.
- **L'indépendance est traitée à part** : le transfert et la copie détruisent l'indépendance ; la conjonction prudente de Denœux décompose d'abord en un même groupe de facteurs de soutien simples, prend le poids minimal pour un même facteur, et une entrée répétée n'amplifie pas (5.6).
- **Répartition en trois niveaux** : mesure, déduplication et remise en cause ont chacune leur place et ne peuvent être portées par un seul coefficient.

!!! important "Conclusion clé"
    Les trois définitions diffèrent : pour une même paire de rapports $K=0.5$, alors que la distance entre les deux distributions BetP et la distance de Jousselme valent toutes deux 0.

### Limites et coûts

- **Un même cadre** : la masse de l'ensemble vide et $\operatorname{difBetP}$ doivent être calculés sur le même cadre ; avec des sources redondantes, la masse de l'ensemble vide est amplifiée ; lorsque les deux distributions pignistiques sont identiques et $\operatorname{difBetP}=0$, $K=0.5$ n'est qu'une sortie d'appariement et ne constitue pas un conflit selon Liu 2006.
- **Toutes les sources données en une fois** : PCR6 et l'application répétée de PCR5 par paires ne donnent pas le même résultat ; le regroupement de trois sources réécrit vers quelle partie le conflit revient (5.2).
- **Condition de la conjonction prudente** : la décomposition exige le même cadre et une masse de l'univers strictement positive ; les poids canoniques peuvent dépasser 1 et l'interprétation directe comme probabilité ne vaut que pour les facteurs de soutien simples ordinaires (5.6).
- **Remise en cause et ensemble vide** : le coefficient de remise en cause n'est pas déduit des données ; l'ensemble vide peut aussi signifier que le cadre n'énumère pas tout (section 5.4) ; quel total diviser par normalisation, la section 6.1 donne le BetP selon le total non vide et conserve le tableau initial pour lire le conflit.
- **Frontière livrée** : cette unité livre bornes, destinations et critères ; l'ordonnancement des actions est laissé à l'unité 6.

!!! warning "Pièges à éviter"
    Lorsqu'un même enregistrement est transmis deux fois, le conflit apparié $K=0.5$ avec a et b à 0.5 chacun ne reflète que l'exclusivité de a et b et le double comptage ; il ne faut pas le prendre pour un conflit entre deux sources indépendantes ; dans cet exemple $m(\Omega)=0$, cette implémentation ne peut pas effectuer directement la décomposition canonique, une telle preuve ne peut être conservée qu'une fois ou traitée par une règle spéciale. Si l'on utilise une remise en cause pour obtenir $m(\Omega)>0$, il faut déclarer qu'elle modifie la preuve et rapporter les paramètres ; on ne peut pas l'appeler une comparaison neutre.

## 5.1　Un conflit, quatre destinations {#_1}

Pour placer la masse de conflit sur un ensemble, prenons d'abord un exemple extrême. Soit un cadre de trois atomes mutuellement exclusifs a, b, c. Deux pièces de preuve affirment respectivement a et b. L'intersection des deux éléments focaux est vide, la masse de conflit vaut 1. Comparons les quatre règles suivantes et déterminons laquelle laisse c encore possible.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| Règle | Interprétation de cette paire contradictoire | Avec un conflit partiel |
| --- | --- | --- |
| Conjonction non normalisée | Note explicitement que les deux ne peuvent pas valoir ensemble | L'ensemble vide cumule tous les produits en conflit |
| Yager | Retire le jugement, tout reste indéterminé dans l'univers | Remet le conflit total à l'univers explicite |
| Règle mixte de Dubois–Prade | Conserve au moins les candidats mentionnés par les deux parties du conflit | Chaque paire en conflit entre dans son propre ensemble union, les paires compatibles gardent l'intersection |
| PCR5 | La masse disputée par les deux parties revient aux deux parties | Si les deux masses sont $x,y>0$, sur le produit $xy$, $x^2y/(x+y)$ revient au premier terme |

Dans ces quatre résultats, seule la règle de Yager attribue le conflit à l'univers qui contient c ; le Pl de c vaut donc 1. La règle de Dubois–Prade attribue cette paire contradictoire à {a,b} ; le Pl de c vaut donc 0.

La disjonction prend l'union pour **toutes** les paires. En remplaçant une partie par {a,b} et en laissant l'autre à {a}, on voit la différence entre la disjonction et la règle mixte de Dubois–Prade. PCR6 multi-sources exige de transmettre toutes les sources en une fois ; séparer un conflit en cours de route peut modifier le résultat. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois et Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　Pourquoi une fusion en une fois et une fusion par paires donnent des résultats différents {#redistribution}

Lorsque le conflit est renvoyé aux deux parties, la part renvoyée à chacune dépend du nombre de sources participant au conflit, et l'ordre de fusion réécrit ce nombre. Trois sources indépendantes attribuent respectivement toute la masse à a, a, b. PCR6 répartit le produit de conflit proportionnellement à la masse que chaque source engage dans le conflit. Les trois masses valent 1, chaque source reçoit $1/3$, dont deux correspondent à a, soit un total de $2/3$. Si l'on fusionne d'abord les deux rapports soutenant a, le résultat intermédiaire ne conserve que la masse 1 sur a et ne peut plus représenter le nombre initial de sources. Quand on le fusionne ensuite avec b, chaque partie reçoit $1/2$. PCR6 à deux sources est équivalent à PCR5 ; on illustre donc ci-dessous la fusion par paires avec deux applications de PCR5.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

Les quatre dernières lignes remplacent la seconde source par les ensembles compatibles a et ab. L'intersection garde a, l'union conserve ab, la moyenne équivaut à choisir un rapport à probabilité égale. Les poids symétriques de Florea donnent l'intersection à conflit nul et augmentent le poids de l'union quand le conflit croît ; la règle pondère intersection et union selon $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$. En remplaçant la seconde source par moitié b et moitié ab, le conflit vaut 0.5, et la masse de a vaut alors $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$. [Florea et al.](https://doi.org/10.1016/j.inffus.2008.08.007) · [Convention des poids](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

La dernière ligne compare deux rapports dont chacun n'a qu'un seul élément focal. Alors le carré de la distance vaut 1 moins le rapport intersection/union. Le rapport intersection/union de a et ab vaut la moitié, celui de a et b vaut zéro. Deux ensembles différents qui ont un membre commun peuvent se manifester dans la distance.

## 5.3　Si les deux descriptions peuvent valoir simultanément {#overlap}

Les quatre destinations ci-dessus supposent toutes que a et b sont mutuellement exclusifs. Si les deux descriptions peuvent coexister, la prémisse d'intersection vide ne tient plus, et la masse de conflit ne désigne pas un vrai désaccord. Remplaçons a et b par « fragile » et « à conserver au froid ». Deux capteurs confirment chacun l'un des deux. Dans ce cas, le jugement d'intersection vide tient-il encore ?

Le DSmT de Dezert et Smarandache part des propositions et permet de conserver des expressions construites par intersection et union. Le modèle libre conserve l'intersection des deux termes ; le modèle mixte peut exclure certaines situations selon les contraintes du domaine. En lisant l'article original, repérez d'abord quelles intersections le modèle déclare vides, puis lisez la règle de combinaison. [Introduction au DSmT](https://arxiv.org/abs/0903.0279) Dans l'exemple ci-dessous, on raffine d'abord les propositions en états d'emballage mutuellement exclusifs, puis on calcule sur le cadre raffiné avec l'intersection ensembliste ordinaire et la règle de Dempster ; les formules de combinaison des modèles libre/mixte du DSmT ne sont pas développées sur cette page.

Dans ce petit exemple, on peut raisonner avec quatre états d'emballage mutuellement exclusifs : trois ont un soutien, le quatrième « ni l'un ni l'autre » est exclu simultanément par les deux capteurs et a une masse nulle. Chaque atome est une description complète, et chacun des deux capteurs en retient deux. On peut ainsi comparer avec les opérations ensemblistes ordinaires.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

Le quatrième état « ni l'un ni l'autre » n'apparaît pas dans le cadre du code, ce qui équivaut à une masse nulle. Si une règle métier interdit réellement « les deux à la fois », on supprime cet état et le conflit revient à 1. Dans l'exemple, c'est l'état autorisé qui change le résultat. PCR5, plus haut, répartit un conflit déjà produit dans le cadre donné.

## 5.4　Quand des candidats peuvent être omis, que signifie l'ensemble vide {#open-world}

La masse dans l'ensemble vide a une autre origine : elle ne traduit pas une impossibilité, mais un cadre qui n'énumère pas tout. Deux trieurs choisissent un site parmi a et b, alors qu'il existe encore un site non enregistré. Considérons deux tableaux de total 1. Le premier n'a qu'une source, qui laisse 0.2 à une possibilité hors du cadre. Le second vient de deux sources en monde fermé : l'une ne soutient que a, l'autre attribue 0.2 à b et garde le reste. Peut-on distinguer ces deux origines après la conjonction ?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

Dans l'interprétation en monde ouvert de la [théorie généralisée de l'evidence](https://doi.org/10.1007/s10489-015-0661-2), le terme d'ensemble vide du premier tableau exprime l'incomplétude du cadre. Le 0.2 du second tableau remonte à des rapports mutuellement exclusifs. Les termes de masse positive des deux tableaux sont identiques, mais leur traitement dépend du processus de collecte. Si l'on a confirmé un site supplémentaire c, on peut étendre explicitement le cadre, lui attribuer ce terme, puis interroger la borne supérieure de « dans a ou b ». Cet exemple ne compare que la représentation et la sémantique. `conflict_mass` et la distance de Jousselme exigent une entrée en monde fermé ; pour calculer ces deux quantités sur un tableau en monde ouvert, il faut d'abord étendre le cadre ou traiter à part le terme vide. L'[unité 6](decisions.md) calcule le BetP sur un tableau conservant le terme vide en normalisant par le total non vide, et présente en comparaison 0.56 avec un dénominateur de 1.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　Comment le nombre D conserve la part non encore attribuée {#d-numbers}

Deux groupes d'évaluateurs donnent 60 et 90 sur une même échelle de notation sur 100. Le groupe A attribue 0.4 et 0.4 aux deux niveaux, et laisse 0.2 non attribué. Le groupe B attribue 0.5 à chacun. Si l'on calcule la moyenne pondérée uniquement sur les soutiens déjà donnés, les deux groupes obtiennent 75. Peut-on encore voir à partir de cette moyenne lequel a gardé une opinion en suspens ?

La définition 9 de l'[article original sur le nombre D](https://arxiv.org/abs/1405.3175v1) permet un total inférieur à 1, et les descriptions candidates peuvent se recouper. On prend ici le cas numérique ponctuel de l'équation (16), avec un terme vide nul. La représentation intégrale de l'équation (17) est $I(D)=\sum_i b_i v_i$, où $b_i$ est la note et $v_i$ la masse de soutien de cette note.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

Les trois colonnes sont respectivement la part non attribuée, la valeur intégrale et la moyenne calculée sur la part attribuée. La valeur intégrale du groupe A est inférieure de 15 à la moyenne 75 du groupe B ; ce n'est qu'une relation arithmétique pour la comparaison avec B, et elle vaut aussi $0.2\times75$ ; la part non attribuée ne donne pas de note en elle-même. Conserver les deux premières colonnes permet de distinguer « tout le monde donne 60 » de « seuls 80 % du soutien sont attribués, dont la moyenne vaut 75 ».

## 5.5　Quand la masse elle-même porte une phase {#complex}

Les sections précédentes supposent toutes des masses réelles, que l'on peut additionner terme à terme. Les [affectations de croyance complexes](https://doi.org/10.1007/s10489-019-01617-y) écrivent la masse sous forme de nombres complexes avec module et phase. Construisons un exemple à deux éléments avec les nombres complexes de Python, avec une masse vide nulle et des parties imaginaires de deux singletons qui s'annulent. Vérifions « sommer puis prendre le module » et « prendre le module puis sommer ».

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

Les modules des deux masses complexes sont tous deux inférieurs à 1, mais la somme de leurs modules vaut $1.4142>1$ ; on ne peut pas additionner directement les modules comme des probabilités. En remplaçant par deux nombres réels 0.5, la différence de phase disparaît et les deux ordres coïncident. On utilise ici Python pour illustrer les contraintes des masses complexes. Le `Evidence` de DSTZ conserve des masses réelles. Les nombres complexes qui apparaissent dans la [transformée de Fourier](spectral.md#fourier) proviennent de la multiplication des masses réelles par un facteur de fréquence.

## 5.6　Combien de confiance ajoute un transfert {#_2}

Les sources redondantes montrent ici leur conséquence : la conjonction exige que les deux rapports soient indépendants, or le transfert et la copie détruisent précisément cette condition. Un nouveau rapport attribue 0.6 à a et laisse le reste à l'univers. Si deux sources indépendantes rapportent ainsi, seule la coexistence des deux dans l'univers empêche de confirmer a ; la masse soutenant explicitement a vaut donc $1-0.4^2=0.84$. S'il s'agit seulement d'un même message transféré deux fois, la trace des sources suffit à dédupliquer.

Lorsque les sources peuvent se recouper partiellement, la conjonction prudente de Denœux décompose d'abord les deux parties en un même groupe de facteurs de soutien simples. Pour cet exemple, un seul facteur suffit. Ce facteur donne la masse $w=0.4$ à l'univers et $1-w=0.6$ à $\{a\}$. La conjonction indépendante multiplie les deux poids ; la conjonction prudente prend le poids minimal pour un même facteur. Lorsqu'une même entrée répète un poids, le minimum reste ce poids lui-même.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

La dernière ligne illustre la remise en cause pour la fiabilité. On suppose que la source est fiable avec probabilité 0.8 et que, lorsqu'elle n'est pas fiable, elle ne soutient que l'univers. Après remise en cause, la masse de a vaut $0.8\times0.6=0.48$ et la masse de l'univers $0.8\times0.4+0.2=0.52$. La remise en cause décrit la fiabilité d'une source unique. La conjonction prudente traite le recoupement d'information entre plusieurs sources. Les poids canoniques généraux peuvent dépasser 1 ; leur interprétation directe comme probabilité ne vaut que pour les facteurs de soutien simples ordinaires. La décomposition actuelle de DSTZ exige le même cadre et une masse de l'univers strictement positive. [Combinaison de sources non indépendantes de Denœux](https://doi.org/10.1016/j.artint.2007.05.008)

Pour remonter d'un résultat de conjonction à plusieurs soutiens simples, poursuivre avec la [décomposition canonique, le conflit interne et le retrait d'evidence](decomposition.md).

## 5.7　Variante　La remise en cause de fiabilité sur une copie remplace-t-elle la déduplication {#_3}

Fusionner par conjonction l'original et une copie de fiabilité 0.8 comme deux sources indépendantes peut-il remplacer la déduplication ?

**Réponse.** La remise en cause traite la fiabilité, la déduplication traite la répétition ; les deux ne sont pas interchangeables. Si l'on fusionne par conjonction l'original et une copie de fiabilité 0.8 comme deux sources indépendantes, la masse de a vaut $1-0.4\times0.52=0.792$, encore supérieure à 0.6 de l'original. Consulter [comment appliquer la remise en cause](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting) et [le code source de la conjonction prudente](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) pour repérer respectivement la multiplication de fiabilité et la prise du minimum des poids. Revenons au radar 0.6 et à la station au sol 0.3 de 4.1 : le conflit 0.18 est renvoyé proportionnellement aux masses des deux parties, la pluie reçoit $0.18\times0.6/0.9=0.12$, le beau temps 0.06 ; après ajout des termes compatibles, ils valent respectivement 0.54 et 0.18, l'univers reste 0.28. [Code source de PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Ces résultats ne permettent pas encore d'ordonner les actions : sous la règle de Yager le Pl de c vaut 1, PCR5 renvoie de la masse et non un choix, et le coefficient de remise en cause doit encore être fourni de l'extérieur. L'unité 6 part de ces bornes pour les transformer en nombres comparables.

## 5.8　Ressources associées {#resources}

La [2e conférence BFTA 2025 · Mesurer l'incohérence](https://www.bfasociety.org/BFTA2025/index.html#programme) propose des notes publiques. Avec les deux rapports entièrement identiques de ce chapitre, vérifiez terme par terme quels indicateurs sont nuls et lesquels ne le sont pas, et expliquez la différence.

## 5.9　Références {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Unité suivante　Des croyances aux actions](decisions.md) · [Parcours d'apprentissage](index.md)
