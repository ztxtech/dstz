# 9　Propagation multivariée et prédiction d'état

!!! abstract "Points clés du chapitre"
    - **Problème** : Chaque relation déclare seulement de quelles variables elle relève, le cadre n'est pas fixé d'avance : si la météo, le revêtement et la vitesse prennent chacun trois valeurs, on a 27 atomes et $2^{27}$, soit environ $1.34\times10^{8}$, positions.
    - **Piste** : Peut-on écrire directement la table conjointe des 27 atomes ? Chaque relation n'en met en jeu que deux ou trois ; suffit-il de ne garder que les lignes qu'elle autorise ? Pour connecter les relations, quelle variable éliminer d'abord pour ne pas perdre d'information ?
    - **Méthode** : Ne pas construire de table conjointe ; écrire chaque relation comme lignes autorisées et n'utiliser que les deux opérations jointure et élimination pour propager les lectures le long de la variable cible (9.1).
    - **Frontière** : Le coût réside dans les préconditions de l'ordre d'élimination, la taille des tables intermédiaires et la convention de force de soutien entre lignes.

**Structure du chapitre**

```mermaid
mindmap
  root((Propagation multivariée et prédiction d'état))
    9.1 Jointure et élimination
      Lignes autorisées
      Même valeur sur les variables partagées
      Somme des masses après projection
    9.2 Remonter depuis le résultat
      Le conflit passe à l'ensemble vide
      Normaliser le résultat conditionnel
    9.3 L'instant suivant
      La règle disjonctive prend l'union
      Les masses de transition se multiplient
    Frontière
      L'ordre d'élimination a des préconditions
      Changer l'ordre change la taille des tables intermédiaires
```

### Revoir ce qui précède

Les calculs des huit premières unités se déroulent sur une table de masses établie sur un cadre fixe, la masse étant répartie entre plusieurs ensembles candidats (éléments focaux). L'unité 4 intersecte par paires deux tables, note $K$ la masse d'intersection vide et divise chaque terme non vide par $1-K$ ; la règle disjonctive remplace l'intersection par l'union. L'unité 8 ajoute ensuite à chaque attribut un poids $w_i$ et une fiabilité $r_i$ : l'affaiblissement par la fiabilité multiplie la masse des sous-ensembles propres par $r_i$ et transfère la partie réduite à l'ensemble complet ; la règle ER (raisonnement évidentiel) calcule d'abord le soutien pondéré de chaque niveau $v_{ji}=w_i p_{ji}$ ($p_{ji}$ est le soutien donné au niveau $j$ par la fiche $i$), puis agrège par $t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}$. Avec la ponctualité (bon 0.8, moyen 0.2, $w=0.6$, $r=0.8$) et le service (bon 0.3, moyen 0.7, $w=0.4$, $r=0.5$) de l'unité 8, « bon » obtient 0.3216 ; additionné à 0.1496 pour « moyen » puis normalisé, on obtient 0.6825.

Ces formules supposent toutes que les variables ont déjà été listées comme éléments focaux dans un même cadre. Quand des attributs sont juxtaposés, on peut encore énumérer un par un ; dès que la sortie d'un attribut devient l'entrée du suivant, les variables en jeu ne sont plus les mêmes : si la météo, le revêtement et la vitesse prennent chacun trois valeurs, il y a 27 résultats mutuellement exclusifs (atomes) et $2^{27}$, soit environ $1.34\times10^{8}$, positions d'éléments focaux possibles ; apparier deux telles tables sur toutes les positions atteint au pire le carré de $2^{27}$. La fin de l'unité 8 s'arrêtait là ; le texte précédent ne notait pas quelles variables étaient partagées et ne définissait ni la jointure ni l'élimination.

### Limites précédentes

- **Cadre fixé d'avance** : Les huit premières unités prennent un cadre fixé comme entrée et y listent la masse en éléments focaux ; la taille dépend du nombre de variables.
- **Appariement quadratique** : Fusionner deux telles tables apparie toutes les positions d'éléments focaux possibles ($2^{27}$), soit au pire de l'ordre de $1.8\times10^{16}$.
- **Les sources ne couvrent que du local** : La station météo ne donne que pluie 0.8 et indécis 0.2 ; la relation entre revêtement et vitesse ne liste que les trois lignes route mouillée–lent, route sèche–lent, route sèche–rapide. Ce sont des relations locales ; aucune table conjointe à trois variables n'est fournie.
- **Étendre, c'est faire une table conjointe** : Étendre une par une les contraintes locales à toutes les variables puis intersecter oblige à calculer terme par terme sur une table conjointe listant tous les atomes.
- **Aucune notation pour l'enchaînement** : La fin de l'unité 8 veut connecter la sortie d'un attribut à l'entrée du suivant, mais quelles variables sont partagées n'a pas de notation ; 9.1 l'écrit dans les noms de variables.

### L'intuition de cette unité

- **Deux opérations suffisent** : La jointure ne garde que les lignes où les variables partagées ont même valeur ; éliminer une variable supprime sa colonne et fusionne les lignes répétées dans un même élément focal.
- **Somme à la projection** : Quand des éléments focaux différents se projettent sur le même ensemble, leurs masses s'additionnent ; la jointure partage l'origine avec la conjonction de l'unité 4, l'élimination correspond à la marginalisation.
- **Pas de table conjointe** : En 9.1 la prévision a 2 éléments focaux, la table du revêtement 1 élément focal contenant 2 lignes, la table de la vitesse 1 élément focal contenant 3 lignes ; la lecture reste $m(\{慢\})=0.8$, $m(\{快,慢\})=0.2$.
- **Une table de relation prend la masse 1** : Donner la masse 1 à toute la table signifie que la contrainte tient ; attribuer une masse à chaque ligne spécifierait le soutien relatif entre lignes, ce que la fin de 9.3 laisse non traité.
- **Conditions de compatibilité** : Shenoy et Shafer ramènent le calcul local à la combinaison, à la marginalisation et à leurs conditions de compatibilité, ce qui garantit que l'ordre d'élimination ne change pas la lecture finale.

!!! important "Conclusion clé"
    Écrire chaque relation comme lignes autorisées et n'utiliser que les deux opérations jointure et élimination permet d'obtenir la lecture sans construire de table conjointe.

### Frontière et coûts

- **L'élimination a des préconditions** : Avant d'éliminer une variable, il faut joindre tous les facteurs qui la mentionnent ; si des relations ultérieures ne la mentionnent pas, on peut projeter plus tôt sans changer le résultat. En 9.1 on élimine la météo tôt seulement parce que la relation de vitesse n'a besoin que du revêtement ; une autre contrainte mentionnant à la fois météo et vitesse obligerait à attendre que tout soit réuni.
- **Changer l'ordre change les tables intermédiaires** : L'ordre d'élimination ne change pas la lecture finale mais change la taille des tables intermédiaires ; l'écart dû au changement d'ordre se calcule dans l'exercice de 9.4, et au pire une très grande table conjointe peut encore subsister.
- **Contraintes strictes** : Quand 9.2 observe une vitesse élevée, les 0.8 qui soutenaient la pluie passent entièrement à l'ensemble vide ; des 0.2 initialement indécis il ne reste que la part compatible avec le temps clair, et après normalisation $0.2/(1-0.8)=1$ ; la conclusion dépend de la ligne selon laquelle une route mouillée n'autorise que la marche lente.
- **Dépendance des sources non traitée** : Quand deux relations proviennent du même lot d'enregistrements, les fusionner comme sources indépendantes compte deux fois.
- **Masse de transition** : Le passage à l'instant suivant demande une spécification supplémentaire ; les trois masses 0.4, 0.5, 0.1 pour demain en 9.3 en découlent ; l'origine de la masse est laissée à l'unité 10.

!!! warning "Pièges fréquents"
    Si une autre contrainte mentionne à la fois la météo et la vitesse, joindre seulement localement météo et revêtement avant de projeter la manquerait ; il faut d'abord joindre tous les facteurs concernant la météo avant de l'éliminer.

## 9.1　Joindre les tables de relation sur les variables partagées {#_1}

Pour éviter de construire une table conjointe à trois variables, il faut d'abord changer de représentation : écrire chaque relation comme un ensemble de lignes autorisées, en déclarant seulement quelles variables elle met en jeu. La première autorise (pluie, mouillé) et (clair, sec) ; la seconde autorise (mouillé, lent), (sec, lent) et (sec, rapide). Donner la masse 1 à toute la table de relation signifie que la contrainte est connue pour vraie. Attribuer une masse à chaque ligne spécifierait en plus le soutien relatif entre lignes.

[![Une route mouillée n'autorise que la circulation lente. Une route sèche autorise la circulation lente et rapide.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

Pour joindre deux tables, on ne fusionne que les lignes ayant la même valeur sur les variables partagées. Pour éliminer une variable, on supprime sa colonne et on fusionne les lignes répétées dans le même élément focal. Si des éléments focaux différents se projettent sur le même ensemble, on additionne leurs masses.

On joint d'abord la prévision à la première table de relation sur la météo, puis on élimine la météo. La masse 0.8 correspond à une route mouillée, la masse 0.2 aux deux revêtements sec et mouillé. On joint ensuite la seconde table sur le revêtement, puis on élimine le revêtement. Une route mouillée n'autorise que la marche lente, donc $m(\{慢\})=0.8$. Réunis, les revêtements sec et mouillé autorisent le rapide et le lent, donc $m(\{快,慢\})=0.2$. Éliminer la météo plus tôt est valide parce que tous les facteurs qui la mentionnent ont déjà été joints, et que la relation de vitesse suivante n'a besoin que du revêtement ; s'il existait une autre contrainte mentionnant à la fois la météo et la vitesse, il faudrait attendre que tous les termes concernant la météo soient traités ensemble.

Shenoy et Shafer ramènent ce type de calcul local à la combinaison, à la marginalisation et à leurs conditions de compatibilité. L'ordre d'élimination change la taille des tables intermédiaires. Au pire, une très grande table conjointe peut encore apparaître. [Axiomes de propagation, chapitre 20 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　Remonter de résultat à preuve {#_2}

9.1 n'a propagé les tables de relation que du côté de la vitesse. La question inverse est de savoir si l'on peut déduire la météo à rebours d'une observation. Si l'on observe aussi une vitesse élevée au même instant, seul le revêtement sec de la table autorise le rapide, donc le temps ne peut être que clair. Ce message exclut en même temps les 0.8 qui soutenaient la pluie. Regardons d'abord le conflit, puis le résultat conditionnel.

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

L'élément focal qui soutenait la pluie n'a aucune ligne compatible ; sa masse 0.8 passe entièrement à l'ensemble vide. Le 0.2 restant n'est compatible qu'avec le temps clair ; après normalisation la masse du temps clair vaut $0.2/(1-0.8)=1$. Cette conclusion dépend de la contrainte stricte « une route mouillée n'autorise que la marche lente ». Quand un véhicule réel peut aussi rouler vite sur route mouillée, il faut autoriser cette ligne à apparaître. Si les deux relations proviennent du même lot d'enregistrements d'entraînement, il faut en outre considérer séparément la dépendance des sources.

## 9.3　Ensemble candidat à l'instant suivant {#_3}

Les deux directions de 9.1 et 9.2 s'arrêtent au même instant. Pour passer à l'instant suivant, la question passe de « quelles lignes sont compatibles » à « qu'autorise pour demain chacun de ces états candidats d'aujourd'hui », et un ensemble candidat ne contient pas forcément un seul état. Supposons qu'il pleuve aujourd'hui ; demain il peut pleuvoir ou faire clair, à parts égales. Si aujourd'hui il fait clair, demain il fera clair. Si l'ensemble candidat d'aujourd'hui est $\{雨,晴\}$, les deux états initiaux peuvent tenir, et la prédiction doit conserver les successeurs autorisés par l'un ou l'autre. `markov_predict` utilise la règle disjonctive pour prendre l'union des ensembles de successeurs des états, avec pondération par les produits de masses de transition. Dans cet exemple, l'état clair de l'élément focal $\{雨,晴\}$ passe forcément à clair ; quand l'état pluvieux passe à pluie avec la probabilité 0.5, l'union avec le successeur de l'état clair donne $\{雨,晴\}$ ; quand il passe à clair avec la probabilité 0.5, l'union est $\{晴\}$.

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

Les 0.8 qui soutiennent aujourd'hui seulement la pluie contribuent 0.4 à la pluie et 0.4 au temps clair de demain. Les 0.2 indécis d'aujourd'hui contribuent 0.1 au temps clair de demain et 0.1 à l'ensemble complet. Les trois masses sont donc successivement 0.4, 0.5 et 0.1.

**Pourquoi les masses de transition peuvent-elles se multiplier ?** `markov_predict` suppose qu'étant donné l'élément focal courant, on tire indépendamment un ensemble de successeurs pour chacun des états possibles qu'il contient. Supposons que l'élément focal courant contienne deux états, chacun passant avec la même probabilité à x ou à y. Avec des tirages indépendants, deux des quatre combinaisons équiprobables produisent des successeurs différents, et la probabilité de l'union {x, y} vaut $2/4=0.5$. Si les deux états partagent un même tirage, tirer x les envoie tous deux à x et tirer y les envoie tous deux à y, et cette probabilité tombe à 0. Les probabilités de transition de chaque ligne sont les mêmes dans les deux modèles, mais le mécanisme conjoint de transition diffère.

**Variante.** Que donne le fait de prendre d'abord le BetP de la prévision d'aujourd'hui, puis d'appliquer une transition probabiliste ordinaire ? La probabilité de pluie aujourd'hui vaut 0.9, celle de pluie demain 0.45. Ici, prédire d'abord puis prendre le BetP donne aussi 0.45. Avec trois états actuels possibles dans un même élément focal, dont deux vont forcément à x et un à y : partager d'abord la masse donne les deux tiers à x ; prendre d'abord l'union des successeurs puis partager ne donne que la moitié à x. Lors de l'union, le même successeur x produit par deux états n'est compté qu'une fois.

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

Entrez par [l'exemple multivarié](../network.md) vers [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal), et cherchez quelles lignes `_join` conserve et comment `_project` fusionne un même résultat. Lisez ensuite l'appel de [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) à `disjunctive_rule`. Le graphe représente ici comment les variables sont reliées. [L'unité sur les graphes d'ensemble](graphset.md) place le graphe entier dans un élément focal ; de quoi traitent respectivement les deux ?

Trois choses restent : l'ordre d'élimination n'a que des préconditions, et l'écart de taille des tables intermédiaires selon l'ordre se calcule dans l'exercice de 9.4 ; la table de relation traite chaque contrainte comme stricte, sans traiter ici la confiance entre lignes ni si deux relations proviennent du même lot ; l'origine de la masse elle-même est supposée connue. Ce dernier point passe à l'unité 10 : il n'y a que des échantillons, aucun expert ne fournit la table.

## 9.4　Ressources connexes {#resources}

La [leçon 4 de BFTA 2025 · Modèles graphiques et calcul local](https://www.bfasociety.org/BFTA2025/index.html#programme) offre un support public. Changez l'ordre d'élimination sur la chaîne à trois variables et notez la plus grande table intermédiaire des deux calculs (en nombre total d'entrées, lignes multipliées par colonnes) : en éliminant d'abord la météo, le maximum est de 8 entrées ; en éliminant d'abord le revêtement, 9 entrées ; si l'on ne compte que les lignes ou les éléments focaux, le pic des deux ordres est de 4 lignes et 2 éléments focaux. On peut calculer à la main chaque étape de jointure et de projection sur les tables intermédiaires, ou appeler `_join` et `_project` du code source pour les examiner ; modifier l'ordre de `factors` suffit à changer l'ordre d'élimination.

## 9.5　Références {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Unité suivante　Voisins, prototypes et grappes](learning.md) · [Parcours d'apprentissage](index.md)
