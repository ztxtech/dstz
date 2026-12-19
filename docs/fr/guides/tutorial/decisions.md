# 6　De la croyance à l'action

!!! abstract "Points clés du chapitre"
    - **Question** : connaissant une table de masses et des actions candidates, comment comprimer l'intervalle en un choix, et où placer la masse de l'ensemble vide ?
    - **Piste** : comment répartir la masse d'un élément focal entre les atomes, et la masse de l'ensemble vide compte-t-elle au dénominateur ? L'intervalle ne peut qu'éliminer ; que faire quand les deux candidats restent ? Lorsqu'on découpe la pluie en deux candidats, comment les parts évoluent-elles ?
    - **Méthode** : BetP répartit également la masse de chaque élément focal non vide entre les atomes qu'il contient, puis divise par le total non vide ; la pluie obtient 0.6829, au-dessus du seuil 0.6 ; ou bien on conserve l'intervalle pour un filtrage par dominance.
    - **Limites** : la répartition égale est une convention, la partition des atomes doit être fixée d'abord ; la présence ou l'absence de l'ensemble vide renverse la conclusion, le critère doit être énoncé avec la probabilité.

**Structure du chapitre**

```mermaid
mindmap
  root((De la croyance à l'action))
    6.1 Deux niveaux
      Le niveau de croyance conserve l'ensemble vide
      Le niveau de décision répartit la masse également
    6.2 Critères de décision
      Perte espérée minimale sous BetP
      Pire cas et filtrage par dominance
    6.3 Découper la pluie en deux
      La répartition égale porte sur les atomes
      Raffiner d'abord, répartir ensuite
    Limites et coûts
      Partition des atomes fixée d'abord
      Critères non déterminés par les données
```

### Rappel des unités précédentes

L'unité 1 additionne les masses des éléments focaux entièrement contenus dans l'événement pour obtenir la borne inférieure, et les masses des éléments focaux qui intersectent l'événement pour obtenir la borne supérieure ; l'enregistrement de pluie d'une station unique donne $\operatorname{Bel}(雨)=0.42$ et $\operatorname{Pl}(雨)=0.82$, la probabilité de jour de pluie compatible prenant toutes les valeurs de 0.42 à 0.82. L'unité 4 multiplie paire par paire les ensembles candidats du radar et de la station au sol, regroupe par intersection ; la paire d'intersection vide conserve une masse de 0.18, pluie, beau temps et ensemble complet obtiennent 0.42, 0.12, 0.28, et la partie non vide totalise 0.82. L'unité 5 a comparé quatre destinations possibles de la masse de l'ensemble vide : la conjonction non normalisée la laisse dans l'ensemble vide, Yager la donne à l'ensemble complet, Dubois–Prade à l'union, PCR5 la répartit proportionnellement entre les deux côtés.

Ces résultats donnent des bornes et une table de masses complète, mais ne fournissent pas de comparaison entre actions : avec une perte sans parapluie de $10p$ ($p$ étant la probabilité de pluie) et un coût du parapluie de 6, la probabilité critique vaut $p=0.6$, or l'intervalle $[0.42,0.82]$ traverse 0.6 et ses deux extrémités ne permettent pas de décider s'il faut prendre un parapluie ; en laissant la masse de l'ensemble vide dans la table issue de la conjonction avec un dénominateur égal à la masse totale 1, la pluie obtient 0.56, et en divisant par le total non vide 0.82 elle obtient 0.6829, valeurs qui tombent justement de part et d'autre de 0.6. Comprimer une table de masses en un nombre comparable, et décider si la masse de l'ensemble vide entre au dénominateur lors d'une décision, n'avait pas encore été spécifié.

### Limites précédentes

- **Les bornes ne peuvent qu'éliminer** : à l'unité 1, Bel et Pl valent 0.42 et 0.82, le seuil $10p=6$, avec une perte nulle sans pluie, donne 0.6 ; sans parapluie, $p=0.42$ coûte 4.2 et $p=0.82$ coûte 8.2.
- **L'ensemble vide change l'action** : après conjonction l'ensemble vide occupe 0.18 ; en le laissant dans la table avec un dénominateur total 1, la part de la pluie vaut 0.56, sous le seuil ; en divisant par le total non vide 0.82 on obtient 0.6829, au-dessus.
- **Règle non fixée** : les unités 4 et 5 ont comparé les destinations et les mesures de la masse de l'ensemble vide laissée dans la table, sans décider laquelle adopter en pratique ; le fait de diviser ou non à nouveau par le total non vide lors de la répartition égale du niveau de décision n'était pas fixé non plus.
- **Objets de la répartition égale non fixés** : après avoir découpé la pluie en pluie faible et pluie forte, la part de probabilité de la pluie (BetP) passe de 0.62 à 0.6867, la raison de la même action change avec la partition (6.3).

[![À une probabilité de pluie de 0.6, la perte espérée vaut 6 pour les deux choix.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### Apports de cette unité

- **Une transformation en probabilité** : BetP répartit également la masse des éléments focaux non vides entre les atomes qu'ils contiennent, puis divise par le total non vide ; une table donne une valeur unique comparable (6.1).
- **Radar et station au sol** : ensemble vide, pluie, beau temps, ensemble complet valent dans l'ordre 0.18, 0.42, 0.12, 0.28 ; la pluie obtient 0.6829, au-dessus du seuil (6.1).
- **Convention et critère** : l'enregistrement d'une station unique donne 0.62 à BetP, tandis que traiter directement 0.42 de Bel comme une probabilité tombe de l'autre côté du seuil ; les trois critères du tableau de 6.2 utilisent la même preuve, la perte espérée minimale et la perte minimale dans le pire cas choisissent toutes deux le parapluie, le filtrage par dominance laisse les deux candidats ; le dernier paragraphe de 6.2 compare en outre la transformation Pl ponctuelle normalisée, qui donne une autre conclusion.

!!! important "Formule centrale"
    $$\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}\sum_{B\ni x}\frac{m(B)}{|B|}.$$

### Limites et coûts

- **Trois préalables** : BetP exige un cadre de décision fixe, une masse totale égale à 1 et $0\le m(\varnothing)<1$ ; quand la masse non vide est nulle le dénominateur est nul et BetP n'est pas défini (6.1).
- **Destination de l'ensemble vide** : `normalize_conflict=True` indique seulement qu'on adopte le total non vide, la table d'origine permet encore d'interroger le conflit.
- **Atomes et critère** : répartir puis raffiner et raffiner puis répartir donnent des valeurs différentes, d'où l'écart entre 0.62 et 0.6867 (6.3) ; si le coût du parapluie passe à 7, le choix BetP bascule, le pire cas reste inchangé, et les estimations des deux critères pour l'absence de parapluie, 6.2 et 8.2, diffèrent de 2 (6.2).
- **Refus de juger et ex æquo** : la conclusion peut ne pas être une action unique, le refus de juger renvoie l'ensemble vide, un ex æquo conserve plusieurs candidats (6.3).
- **Entrée en monde clos** : `decide` n'accepte que des preuves en monde clos ; en présence de masse sur l'ensemble vide, il faut d'abord la traiter en une table en monde clos selon la convention choisie (par exemple supprimer le terme de l'ensemble vide et renormaliser, ou utiliser BetP avec `normalize_conflict=True`) ; la table brute ne peut être passée directement.

!!! warning "Piège fréquent"
    Avec un coût du parapluie porté à 7, le choix de BetP bascule vers l'absence de parapluie alors que le critère du pire cas garde le parapluie ; traiter l'intervalle ou une probabilité ponctuelle comme une valeur exacte mène directement au mauvais choix.

## 6.1　Les deux niveaux de Smets et Kennes {#smets-kennes}

Les deux difficultés précédentes — lire un ordre à partir des extrémités, et le renversement de la conclusion selon la présence de l'ensemble vide — demandent une couche de traduction dédiée. Le modèle de croyance transférable (Transferable Belief Model, TBM) divise le jugement en deux niveaux. Au **niveau de croyance**, on conserve les supports et leurs transferts, ce qui permet à l'ensemble vide de porter une masse. Au **niveau de décision**, on doit chiffrer les options concrètes, et c'est alors qu'on répartit également la masse de chaque élément focal non vide entre les atomes qu'il contient. On obtient la probabilité du parieur BetP. Fixons le cadre de décision, supposons la masse totale égale à 1 et la masse de l'ensemble vide inférieure à 1. Pour un atome $x$, on a

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

Reprenons les données de radar et de station au sol de l'unité 4. Après conjonction, les masses de l'ensemble vide, de la pluie, du beau temps et de l'ensemble complet valent dans l'ordre 0.18, 0.42, 0.12, 0.28. La pluie obtient $0.42+0.28/2=0.56$. La partie non vide totalise 0.82, la probabilité de décision vaut donc environ 0.6829.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> raw = Evidence({Element(set()): 0.18, rain: 0.42, dry: 0.12, sky: 0.28})
>>> round(bel(rain, raw) + pl(dry, raw), 2)
0.82
>>> p = betp(raw, normalize_conflict=True)[Element("雨")]
>>> round(p, 4), round(10 * p, 2), 6 < 10 * p
(0.6829, 6.83, True)

```

Remarquer que `betp` renvoie des clés sur des atomes scalaires, et qu'on interroge avec `Element("雨")`, alors que les clés de la table de preuve sont des `Element({"雨"})` ensemblistes ; par défaut une masse sur l'ensemble vide provoque une erreur, on passe donc ici explicitement `normalize_conflict=True`. Pour une fonction de masse de masse totale 1, l'événement complémentaire vérifie $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$ ; la table d'origine permet encore d'interroger le conflit. Si la masse non vide est nulle, BetP n'est pas défini. [Smets et Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　Comment différents critères de décision utilisent la même preuve {#_1}

Le 0.6829 de la section précédente n'est pas qu'un nombre, il contient déjà une convention de transformation ; le prendre directement pour une probabilité de pluie revient à cacher cette convention. Revenons à l'enregistrement d'une station unique de l'unité 1. La probabilité de pluie peut maintenant prendre toute valeur entre 0.42 et 0.82. La perte espérée sans parapluie se situe donc entre 4.2 et 8.2. Le décideur peut choisir différents critères.

| Critère | Calcul | Action |
| --- | --- | --- |
| Perte espérée minimale sous BetP | comparer $10\times0.62=6.2$ à 6 | Prendre le parapluie |
| Perte espérée minimale dans le pire cas | comparer 8.2 à 6 | Prendre le parapluie |
| Ne retenir que les actions jamais pires pour toute probabilité compatible | l'intervalle traverse 6 | Conserver les deux actions |

Si le coût du parapluie passe à 7, la première ligne choisit de ne pas le prendre, la deuxième le prend toujours. La première répartit également les 0.40 de l'ensemble complet et calcule la perte avec $p=0.62$. La seconde considère le cas le plus défavorable sans parapluie et calcule la perte avec $p=0.82$. Les estimations des deux critères pour une même action diffèrent de 2 unités de perte. [Revue sur la décision de Denœux](https://arxiv.org/abs/1808.05322) · [Yager, chapitre 24 du recueil](https://doi.org/10.1007/978-3-540-44792-4_24)

```pycon
>>> from dstz.evpiece import decide, plausibility_transformation
>>> station = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(betp(station)[Element("雨")], 3)
0.62
>>> round(plausibility_transformation(station)[Element("雨")], 3)
0.586
>>> decide(station) == {rain}
True
>>> uniform = Evidence({sky: 1.0})
>>> decide(uniform) == {rain, dry}
True

```

La transformation Pl ponctuelle normalisée additionne d'abord pour chaque atome la masse de tous les éléments focaux qui le contiennent (Pl ponctuelle), puis divise par la somme des Pl ponctuelles. Pour la pluie, on obtient $0.82/(0.82+0.58)\approx0.586$. Avec un coût du parapluie de 6, la perte espérée sans parapluie calculée avec cette probabilité vaut environ 5.86, il faudrait choisir de ne pas prendre le parapluie. Le 6.2 donné par BetP rend au contraire le parapluie plus avantageux. `decide` choisit par défaut selon `criterion='betp'` la classe candidate de plus grand BetP, et conserve plusieurs candidates en cas d'ex æquo ; le coût de porter un parapluie doit être calculé à part par l'appelant, le filtrage par dominance du tableau est une comparaison conceptuelle, pas le comportement par défaut de cette fonction. `decide` renvoie un `set` de candidats ensemblistes ; une `raw` contenant une masse sur l'ensemble vide doit d'abord être traitée en table en monde clos avant d'être passée. [Cobb et Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　Variante　découper la pluie en deux {#_2}

La répartition égale s'effectue entre atomes : la façon de découper les atomes détermine la répartition des parts, ce qui introduit un choix non précisé auparavant. Raffinons la pluie en pluie faible et pluie forte, avec une perte de 10 pour l'absence de parapluie dans les deux cas. Répartir d'abord également dans le cadre binaire puis considérer la probabilité totale de pluie donne-t-il le même résultat que raffiner d'abord puis répartir ?

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**Solution.** Autrefois la moitié de la masse de l'ensemble complet allait à la pluie ; maintenant deux tiers vont aux deux pluies, soit au total $0.42+0.40\times2/3=0.6867$ ; si l'on répartit d'abord également dans le cadre binaire puis raffine, la probabilité de pluie vaut $0.42+0.40/2=0.62$, différente de la précédente. Calculer BetP puis raffiner conserve 0.62, raffiner puis calculer BetP donne 0.6867 ; il faut donc d'abord fixer les atomes de décision, avant de parler de répartition égale.

Voir l'[utilisation de BetP](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation), le [code source de la répartition](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) et le [code source de la décision candidate](../../api/evpiece/decision.md#dstz.evpiece.decision.decide). Noter que `decide(ev, criterion='bel_reject')` renvoie un ensemble vide en cas de refus de juger, et conserve plusieurs candidats en cas d'ex æquo.

La conclusion doit être donnée avec le critère et la convention, sinon une même preuve peut se lire comme des actions opposées. L'unité suivante reprend une étape plus en amont : lorsqu'il n'y a pas de table de masses complète mais seulement un contour de vraisemblance ponctuelle, le jugement peut-il encore être reconstruit ?

## 6.4　Ressources associées {#resources}

[BFTA 2025, leçon 8 · Décision sous incertitude](https://www.bfasociety.org/BFTA2025/index.html#programme) fournit un cours public. Appliquez les critères de décision du cours au problème du parapluie, augmentez progressivement le coût du parapluie et observez quand l'action change.

## 6.5　Références {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[Unité suivante　Possibilité, vraisemblance et comptage](possibility.md) · [Parcours d'apprentissage](index.md)
