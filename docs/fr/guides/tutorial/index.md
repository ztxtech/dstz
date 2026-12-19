---
title: Apprendre la théorie de l'évidence par la pratique · Théorie de Dempster–Shafer et pratique en Python
description: En partant de deux prévisions donnant la même probabilité de pluie, apprenez à calculer à la main les fonctions de croyance, à fusionner des preuves conflictuelles, puis à implémenter la fusion multivue en Python. Le cours propose des exemples chiffrés, des exercices et des guides de lecture d'articles.
image: assets/two-stations.png
---

# Apprendre la théorie de l'évidence par la pratique

Deux stations météorologiques prévoient toutes deux une probabilité de pluie de 50 % pour demain. Distinguent-elles aussi bien la pluie de l'absence de pluie ? Comparons d'abord les deux enregistrements qui ont servi à produire ces prévisions. Dans le tableau, la somme des valeurs de chaque ligne vaut 1, et chaque colonne indique la quantité de soutien attribuée au jugement correspondant, appelée **masse**.

| Station météorologique | Soutien explicite à la pluie | Soutien explicite à l'absence de pluie | Permet seulement de dire que les deux sont possibles |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

Les deux stations partagent également la masse de la dernière colonne entre la pluie et l'absence de pluie. La station A obtient $0.5+0/2=0.5$, la station B $0+1/2=0.5$. Si l'on ne peut ajouter qu'une seule observation, quelle station conserve encore une masse non affectée à un temps précis ?

[![Les deux stations annoncent une probabilité de 0.5. Les probabilités de pluie compatibles sont 0.5 à A et de 0 à 1 à B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

Attribuer toute la dernière colonne à l'absence de pluie donne la borne inférieure de la probabilité de pluie. L'attribuer entièrement à la pluie donne la borne supérieure. Le segment situé sous la bande colorée de la figure représente la plage entre ces deux bornes. À la station A, les deux extrémités coïncident ; à la station B, l'intervalle couvre toutes les valeurs de 0 à 1.

La différence entre les deux 50 % ne réside pas dans le dernier nombre, mais dans l'enregistrement qui l'a produit. L'enregistrement de la station A écrit séparément « pluie » et « beau temps », celui de la station B n'écrit que « l'un des deux ». Une probabilité ponctuelle conserve le résultat de ce partage égal, mais perd le niveau de détail que l'enregistrement permet de distinguer, c'est-à-dire la résolution de la preuve. Une fois la résolution compressée en un seul nombre, plusieurs questions n'ont plus de réponse : à 50 % dans les deux cas, laquelle est la plus fiable (unités 5 et 8) ; si les deux enregistrements semblent identiques, se confirment-ils vraiment l'un l'autre ou ont-ils simplement abouti au même nombre par un partage égal (unités 7 et 12) ; dans la conclusion combinée, quelle part provient des observations et quelle part vient seulement de « certaines possibilités ont été écartées » (unité 4) ; enfin, ce nombre suffit-il à ordonner les actions, ou faut-il conserver les deux extrémités (unité 6) ? Toutes ces réponses sont inscrites dans la structure de l'enregistrement et ne sont plus conservées après le partage égal.

Déplacer la masse sur des ensembles candidats revient à réinscrire la résolution dans l'enregistrement : chaque ensemble candidat conserve sa propre quantité de soutien, et le nombre final devient la somme de ces quantités, répartie sur les éléments de chaque ensemble. Le coût est que l'enregistrement passe d'une ligne de nombres à une table de sous-ensembles, que les quantités de soutien de deux sources ne s'additionnent plus directement, et qu'un même élément focal entre simultanément dans les bornes de plusieurs requêtes (par exemple $\{雨,晴\}$ entre à la fois dans $\operatorname{Bel}(\Omega)$ et dans $\operatorname{Pl}(\{雨\})$). Bel n'est donc pas additive et doit se lire par paire avec Pl. Les unités suivantes traitent une par une les problèmes issus de ce coût.

Avec une table de sous-ensembles, la première opération consiste à savoir de combien de soutien bénéficie un ensemble : la somme des masses des ensembles qu'il contient donne la borne inférieure, la somme des masses des ensembles qui le rencontrent donne la borne supérieure, au prix de parcourir la table de sous-ensembles à chaque borne lue : Bel parcourt les sous-ensembles de A, Pl parcourt les éléments focaux qui intersectent A (unité 1). Une fois les accumulations lues, on ne peut plus distinguer les termes individuels ; pour retrouver les masses à partir des bornes, il faut une inversion (unité 2). Les bornes ne valent que pour l'enregistrement courant ; lorsqu'un événement est connu, le conditionnement combine à nouveau ce message avec la preuve initiale et recalcule toute la table (unité 3).

Une preuve seule ne donne que des bornes ; deux sources doivent être réunies : la combinaison regroupe les masses des deux côtés par intersection, et la partie qui ne s'accorde pas est comprimée dans le dénominateur par normalisation (unité 4). La partie comprimée dans le dénominateur ne peut pas être simplement ignorée, et des sources redondantes ne doivent pas être comptées deux fois : le devenir de la masse conflictuelle, la fiabilité des sources et la masse de l'ensemble vide en monde ouvert méritent un traitement séparé (unité 5). Les bornes ne permettent pas non plus d'ordonner les actions ; il faut les compresser en une couche de probabilités comparables, ce que font les critères de décision (unité 6).

Jusqu'ici, toutes les masses ont été fournies par des personnes ou des règles. Quand on ne dispose que de vraisemblances, de règles d'experts, d'échantillons ou de sorties de réseau, la construction des masses devient elle-même un problème : consistance et possibilité, bases de règles multi-attributs, tables de relations multivariées, voisins proches et prototypes, apprentissage profond évidentiel fournissent chacun une construction (unités 7 à 11) ; une fois la masse construite, il faut encore mesurer séparément le conflit et le caractère non spécifique (unité 12).

Le support ensembliste ne contient ni ordre ni structure ; les éléments focaux doivent être étendus aux ensembles de permutations et aux ensembles de graphes (unité 13) ; après fusion, les facteurs individuels ne sont plus récupérables, les paramètres eux-mêmes sont incertains et les lectures sont couplées aux états par des relations d'indice (unités 14 à 16). Le nombre d'éléments focaux croît exponentiellement avec le nombre d'atomes ; la fusion exacte devient incalculable, et les hypothèses hiérarchiques et l'échantillonnage prennent le relais (unités 17 et 18). Quand les éléments focaux sont des intervalles, l'appariement passe du fini à l'indénombrable (unité 19) ; dans le cas fini, l'appariement par intersections deux à deux croît déjà comme le carré du nombre d'éléments focaux, et déplacer la conjonction du côté des fonctions communes permet de la remplacer par une multiplication terme à terme (unités 2 et 20). Enfin, le cours revient à la structure elle-même : les chemins doivent pouvoir être stockés et récupérés terme à terme, et différents jugements portés sur un même graphe doivent pouvoir être conservés séparément (unités 21 et 22).

Lire les unités suivantes ne demande que deux choses : des notions élémentaires de probabilité telles que la probabilité conditionnelle, l'indépendance et l'espérance, ainsi que le découpage et la sommation de tableaux NumPy. Aucun cours préalable d'analyse fonctionnelle ou de théorie de la mesure n'est nécessaire ; partout où une intégrale intervient, la variable d'intégration et son domaine de support sont indiqués, ce qui permet de recalculer le résultat à partir de la définition.

## Vérifier les bornes de probabilité avec Python

Dans la racine du dépôt, exécutez `python -m pip install -e .`, puis ouvrez Python. Saisissez dans l'ordre le code qui suit `>>>` ; l'invite de continuation `...` peut être omise. Commencez chaque page dans une nouvelle session et exécutez le code de la page segment par segment. Les exercices de base n'utilisent que NumPy et DSTZ. Les [instructions d'installation](../index.md) listent les extensions nécessaires au tracé, à l'entraînement et aux autres backends.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

Chaque paire donne dans l'ordre la borne inférieure et la borne supérieure de la probabilité de pluie. L'intervalle de la station A a une largeur de 0, celui de la station B de 1. Si l'objectif est de mieux distinguer les deux temps, il faut d'abord ajouter des observations à la station B. La règle du partage égal fournit un nombre utilisable pour décider, mais elle fait aussi disparaître de ce nombre la différence de pouvoir de distinction entre les deux enregistrements.

Pour expliquer les deux extrémités de la station B à partir du code, lisez d'abord [comment interroger le soutien](../functions/math/func.md), puis ouvrez le code source de [bel](../../api/math/func.md#dstz.math.func.bel) et de [pl](../../api/math/func.md#dstz.math.func.pl). Dans l'exemple, « beau temps » représente tous les cas sans pluie. Le seul ensemble candidat de la station B, `{雨, 晴}`, contient les deux temps et ne permet pas de conclure à la pluie ; `bel` compte donc 0. Cet ensemble intersecte `{雨}`, la pluie reste donc possible, et `pl` compte la totalité de la masse, 1.

Lorsqu'on lit directement le Markdown du dépôt, on peut aussi saisir `import inspect` dans la session Python précédente, puis exécuter `print(inspect.getsource(bel))` pour voir la fonction réellement appelée sur la machine. Pour vérifier une par une toutes les entrées et sorties attendues d'une page, exécutez la commande ci-dessous dans la racine du dépôt en remplaçant `lab.md` par n'importe quel fichier d'unité contenant des exemples Python.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

La séquence d'unités classée par dépendance au début forme une ligne droite ; les trois tableaux ci-dessous ne modifient pas cette ligne, ils en changent seulement le point d'entrée : choisir un parcours selon l'objectif donne un point de départ pour obtenir rapidement un résultat vérifiable, chercher des expériences par branche de recherche réorganise les unités par direction, et l'étude autonome dans l'ordre restitue cette ligne sous forme de numéros d'unité en listant la question à laquelle chaque unité répond et l'implémentation correspondante. À l'exception de la ligne « Rédiger une revue ou préparer une réunion de groupe », qui renvoie à trois pages de guide hors de la séquence d'unités, toutes les flèches partent de cette ligne.

## Choisir un parcours selon l'objectif

| Point de départ | Ordre conseillé | Résultat que l'on peut vérifier soi-même après l'étude |
| --- | --- | --- |
| Première découverte de la théorie de l'évidence | [Probabilités inférieure et supérieure](bounds.md) → [Fusion de deux sources](combination.md) → [Décision](decisions.md) → [Expérience de synthèse](lab.md) | Calculer à la main le conflit et deux décisions, et expliquer pourquoi elles diffèrent |
| A déjà étudié les probabilités | [Probabilités inférieure et supérieure](bounds.md) → [Inversion](transforms.md) → [Conditionnement](conditioning.md) → [Possibilité et vraisemblance](possibility.md) | Construire des réponses différentes pour une même preuve sous deux sémantiques de mise à jour |
| Travaille en fusion d'informations et en raisonnement | [Fusion de deux sources](combination.md) → [Conflit et dépendance](conflict.md) → [Évaluation multi-attributs](reasoning.md) → [Propagation locale](networks.md) | Identifier les sources redondantes, distinguer fiabilité et importance, suivre les distributions marginales |
| Travaille en apprentissage automatique | [Décision](decisions.md) → [Voisins proches, prototypes et regroupement](learning.md) → [Apprentissage profond](deep.md) → [Entraînement pratique](../learning.md) | Recalculer les masses à partir des sorties du réseau et concevoir un test de calibration indépendant |
| Étudie de nouvelles représentations d'événements | [Contenu informationnel](information.md) → [Ensembles de permutations et de graphes](graphset.md) → [Expérience de synthèse](lab.md) | Expliquer comment la suppression de l'ordre modifie la distribution d'entropie maximale, et calculer comment les probabilités du graphe source influencent la décision |
| Rédige une revue ou prépare une réunion de groupe | [Traditions de recherche](traditions.md) → [Guide chapitre par chapitre des classiques](classics.md) → [Choisir les articles selon la question](papers.md) | Comparer deux travaux originaux et pointer l'hypothèse sur laquelle ils se séparent |

## Trouver des expériences par branche de recherche {#branches}

| Direction | Deux questions à comparer soi-même |
| --- | --- |
| Ensembles aléatoires, allocation de croyance de base et probabilités imprécises | [Obtenir des bornes inférieure et supérieure à partir des observations](bounds.md) · [Mettre à jour une à une les probabilités compatibles](conditioning.md) |
| Inférence statistique et modèles paramétriques | [Inférer la machine à partir des échantillons](inference.md) · [Prédire la prochaine observation par comptage](possibility.md) |
| Représentation des connaissances et audit | [Modèle d'indice et logique épistémique](hints.md#knowledge) · [Retracer un justificatif partagé](hints.md#audit) |
| Représentation et décomposition des fonctions de croyance | [Inverser les masses à partir de la fonction commune](transforms.md) · [Décomposition canonique et révocation](decomposition.md) |
| Distance entre preuves, conflit et fusion multi-sources | [Conflit quand la distance est nulle](conflict.md) · [Règles mixtes et PCR5](conflict.md#_1) · [Redistribution du conflit multi-sources](conflict.md#redistribution) |
| Théorie généralisée de l'évidence et croyances complexes | [Masse hors cadre](conflict.md#open-world) · [Phase et module](conflict.md#complex) |
| Nombres D et allocations incomplètes | [Comparer la valeur intégrale à la répartition égale de la partie allouée](conflict.md#d-numbers) |
| Dépendance des sources et fiabilité | [Conjonction prudente et réduction](conflict.md) · [Poids du conflit interne](decomposition.md#internal) |
| Modèle de croyance transférable et décision | [BetP et perte maximale](decisions.md) · [Taux de base de la logique subjective](deep.md#opinion) |
| Possibilité, ensembles flous et preuves continues | [Degré d'appartenance d'un ensemble flou aléatoire](possibility.md#random-fuzzy) · [Densité d'intervalle sur l'axe réel](continuous.md) |
| Raisonnement évidentiel et bases de règles de croyance (BRB) | [Synthèse des entrées vers les conséquents](reasoning.md#brb) · [Base de règles de croyance étendue](reasoning.md#extended) |
| Apprentissage des bases de règles de croyance | [Ajuster les conséquents à partir des échantillons](reasoning.md#training) · [Sorties distributionnelles et mixtes](reasoning.md#distribution-training) · [Transmission des règles hiérarchiques](reasoning.md#hierarchical) · [Ajout de règles en ligne](reasoning.md#online) |
| Hypothèses hiérarchiques, réseaux évidentiels et modèles dynamiques | [Fusion sur arbre](hierarchy.md) · [Élimination de variables et prédiction de Markov](networks.md) |
| Calcul numérique et raisonnement approché | [Matrices de combinaison](transforms.md#smets-table) · [Échantillonnage d'importance conditionnel](sampling.md) |
| Analyse spectrale | [Table de signes de Walsh–Hadamard](spectral.md) · [Échantillonnage et inversion de Fourier](spectral.md#fourier) |
| Mesures d'information et entropies | [Entropie de Shannon, non-spécificité et entropie de Deng](information.md) · [Transformation de température et variance du contenu informationnel](information.md#temperature) |
| Classification évidentielle, réseaux de neurones et regroupement | [Choix des voisins et prototypes](learning.md#knn) · [Clusters composites et points aberrants](learning.md) |
| Apprentissage profond évidentiel | [Classification de Dirichlet et régression évidentielle](deep.md) · [Fusion multivue](deep.md#view-conflict) |
| Ensembles de permutations aléatoires | [Matrice d'adjacence et décision de rang](ranking.md) · [Entropie après suppression de l'ordre](information.md#forget-order) |
| Ensembles de graphes aléatoires et raisonnement sur motifs évidentiels | [Intersection de graphes et arêtes non observées](graphset.md#partial-graphs) · [Caractéristiques ternaires et graphes de score](patterns.md) |

## Étudier seul dans l'ordre

| Unité | Question à laquelle répondre | Implémentation correspondante |
| --- | --- | --- |
| [1 Des applications multivoques aux probabilités inférieure et supérieure](bounds.md) | Pourquoi une observation peut-elle soutenir tout un ensemble ? | `bel`, `pl` |
| [2 Masse, fonction commune et inversion](transforms.md) | Peut-on retrouver les masses d'origine à partir d'un tableau de bornes ? | `q`, `belief_transform` |
| [3 Après avoir appris un événement](conditioning.md) | Faut-il d'abord écarter les mondes impossibles, ou mettre à jour les probabilités une à une ? | `conditioning`, `refinement` |
| [4 Comment combiner deux messages](combination.md) | Quelle hypothèse introduisent respectivement le produit, l'intersection et la normalisation ? | `conjunctive_rule`, `ds_rule` |
| [5 Conflit, fiabilité et sources redondantes](conflict.md) | Deux avis identiques peuvent-ils produire un conflit ? | `conflict_mass`, `cautious_rule` |
| [6 De la croyance à l'action](decisions.md) | Après avoir conservé la masse de l'ensemble vide, comment décider s'il faut prendre un parapluie ? | `pignistic_probability_transformation`, `decide` |
| [7 Possibilité, vraisemblance et comptage](possibility.md) | À combien de preuves peut correspondre le même soutien ponctuel ? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8 Évaluation multi-attributs et base de règles de croyance (BRB)](reasoning.md) | Que représentent des nombres identiques en poids et en fiabilité ? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9 Propagation multivariée et prédiction d'état](networks.md) | De la pluie à la chaussée, quand éliminer le temps ? | `infer_marginal`, `markov_predict` |
| [10 Voisins proches, prototypes et regroupement](learning.md) | Un échantillon tombe entre deux clusters : comment exprimer l'hésitation ? | `prototype_masses`, `evidential_cmeans` |
| [11 Apprentissage profond évidentiel](deep.md) | Avec la même probabilité de classification, combien d'information le modèle peut-il encore produire ? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12 Incertitude et contenu informationnel](information.md) | Combien contribuent respectivement le nombre, la taille et la structure interne des éléments focaux ? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13 Des ensembles aux permutations et aux graphes](graphset.md) | Retirer un nœud intermédiaire crée-t-il une nouvelle arête ? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14 Décomposition canonique, conflit interne et révocation de preuve](decomposition.md) | Après avoir combiné deux soutiens simples, peut-on retrouver les facteurs d'origine ? | `canonical_weights`, `from_canonical_weights` |
| [15 Inférer les paramètres à partir des échantillons](inference.md) | Les vraisemblances de deux machines étant connues, pourquoi peut-on encore construire trois tables de masse différentes ? | `generalized_bayes`, `ds_rule` |
| [16 Modèle d'indice, logique épistémique et audit](hints.md) | Savoir que le colis est dans le secteur nord permet-il de dire à quelle station il se trouve ? | `Evidence`, `bel`, `pl` |
| [17 Hypothèses hiérarchiques et fusion creuse](hierarchy.md) | Quel rapport inter-zone fait échouer une opération sur l'arbre ? | `conjunctive_rule`, `q` |
| [18 Calcul approché et échantillonnage à fort conflit](sampling.md) | Obtenir cent conflits permet-il d'affirmer que les deux rapports sont totalement contradictoires ? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19 Preuves continues et chevauchement d'intervalles](continuous.md) | Un intervalle aléatoire égale exactement un point, ou couvre ce point : quelle différence de probabilité ? | `IntervalEvidence` |
| [20 Deux spectres du vecteur de masse](spectral.md) | D'où viennent les valeurs spectrales négatives, et quels points fréquentiels suffisent à reconstruire la masse ? | `walsh_hadamard_transform`, `fourier_transform` |
| [21 Codage par permutation et décision de rang](ranking.md) | Comment combiner deux classements de même effectif mais d'ordre inverse ? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22 Caractéristiques de graphe et raisonnement sur motifs](patterns.md) | Deux graphes de même structure peuvent-ils exprimer des jugements différents ? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [Expérience de synthèse Une prévision transférée](lab.md) | Peut-on remonter du résultat de la décision jusqu'à la source initiale ? | Comparer les trois représentations creuse, vectorielle et graphique |

Lors de l'étude de chaque unité, commencez par calculer à la main une grandeur intermédiaire d'après l'énoncé, puis vérifiez-la en exécutant le code. Pour les variantes, ne modifiez qu'une seule condition et indiquez le terme de la formule qu'elle affecte. Par exemple, dans l'unité 4, retirez le seul candidat commun aux deux rapports et observez comment change le dénominateur de normalisation.

Les [références](#references) en fin de page listent les travaux d'origine ; cliquez sur le titre pour les consulter. Pour plus de ressources complémentaires, voir [cours public, actes de colloque et logiciel](papers.md#resources). Si vous rencontrez une direction de recherche que le cours n'a pas encore traitée, vous pouvez étendre le cours à partir de [un article et un exemple chiffré](papers.md#extend). Pour ajouter une méthode à DSTZ, soumettez-la selon le [processus de reproduction d'articles](../paper.md). Les comparaisons numériques avec le code existant se trouvent dans [validation et reproduction des algorithmes](../../development/validation.md).

## Ressources associées {#resources}

La leçon 1 du [cours public BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) présente les fonctions de croyance ; les leçons 2 et 3 traitent du conflit et de la combinaison. À l'unité 12, vous pouvez recalculer l'entropie et la divergence de KL en suivant les [notes d'information et exemples Python](information.md#resources).

## Références {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
