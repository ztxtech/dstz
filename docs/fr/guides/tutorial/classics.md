# Guide chapitre par chapitre de l'anthologie classique

*Classic Works of the Dempster-Shafer Theory of Belief Functions*, publié par Springer en 2008, réunit une introduction et 29 articles choisis. Le catalogue de l'éditeur indique Roland R. Yager et Liping Liu comme éditeurs, tandis que les mentions d'auteur des chapitres 1, 11 et 24 utilisent Ronald R. Yager. Utilisez les signatures des chapitres lorsque vous recherchez les articles d'une personne. [Catalogue de l'éditeur](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Signature de l'introduction](https://doi.org/10.1007/978-3-540-44792-4_1)

Pour une première lecture, suivez l'ordre des chapitres 3, 5, 14, 25, 28 et 29. En prenant comme exemple [les relevés d'une station météorologique](bounds.md), notez pour chaque chapitre les objets traités, les hypothèses introduites et les résultats calculés. Par exemple, 40 % du relevé ne permet pas de distinguer la pluie du ciel dégagé. Pour étudier la représentation, il faut préciser à quel ensemble appartient cette masse. Pour étudier la décision, il faut alors préciser comment elle sert à calculer la perte espérée d'une action. Lisez le chapitre 1 en dernier pour retracer les liens historiques entre ces questions.

Le tableau ci-dessous suit les numéros de chapitres et les pages de l'anthologie. Les liens mènent à chaque chapitre, et les titres courts indiquent un angle de lecture. Pour retrouver les publications originales et les recherches ultérieures, voir la [bibliographie thématique](papers.md). Les exemples des exercices ont été conçus séparément pour ce tutoriel. Pour étudier la décomposition des fonctions de croyance, on peut d'abord utiliser [l'exercice sur le conflit interne](decomposition.md#internal) du chapitre 15 pour distinguer la masse de conflit du poids de conflit, puis revenir à la [décomposition canonique](decomposition.md) pour vérifier les facteurs avant et après normalisation.

## Probabilité, ensembles aléatoires et fonctions de croyance

| Chapitre et pages | Auteurs et titre court | Que se demander pendant la lecture | Exercice associé |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager — Introduction | Pourquoi les éditeurs ont-ils réuni l'inférence statistique, l'intelligence artificielle et la décision dans un même ouvrage ? | [Deux probabilités ponctuelles identiques](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster — Inférence a posteriori à partir d'échantillons | Quelles contraintes fournissent les échantillons, et quels choix restent à l'inférenciateur ? | [Inférer les paramètres à partir d'observations](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster — Applications multivoques | Quels deux événements de l'espace probabiliste d'origine induisent respectivement la borne inférieure et la borne supérieure ? | [Trois types de relevés](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster — Généralisation de l'inférence bayésienne | Lorsque toute la masse est concentrée sur des singletons, pourquoi peut-on retrouver une probabilité additive ? | [A priori et deux observations](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen — Ensembles aléatoires | Le caractère aléatoire porte-t-il sur l'ensemble ou sur un point de l'ensemble ? | [Probabilités compatibles](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer — Bernoulli et Lambert | Pourquoi les premières questions de soutien touchaient-elles à l'additivité ? | [Savoir une disjonction et savoir séparément](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer — Allocation de probabilité | Comment le soutien d'un événement se rattache-t-il à son évidence ? | [Masse et degré de croyance](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett — Méthodes de calcul | Quelle structure de l'évidence permet d'énumérer moins d'ensembles ? | [Accumulation le long des chaînes d'ancêtres](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer — Construction de probabilité | Pour une même information, quels jugements sont nécessaires à chaque construction d'un modèle probabiliste différent ? | [Trois constructions sous une même vraisemblance](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer — Modèles paramétriques | Étant donné un modèle d'observation, comment représenter le soutien accordé aux paramètres ? | [Modèle paramétrique d'une machine](inference.md) |

**Discussion en groupe.** Rassemblez des relevés d'observation portant un numéro d'instrument dans une table de masses. Calculez Bel et Pl séparément à partir des relevés bruts et de la table de masses, puis vérifiez la concordance des deux ensembles de résultats. Si deux observations proviennent du même instrument, quels champs permettent encore d'identifier leur origine après le regroupement ? Expliquez quelles informations doivent être conservées avant la fusion.

## Calcul, conflit et représentation des connaissances

| Chapitre et pages | Auteurs et titre court | Que se demander pendant la lecture | Exercice associé |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager — Entropie et spécificité | Lorsque le soutien se concentre sur un grand ensemble, quel type d'incertitude subsiste ? | [Deux ordres d'entropie](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe — Espace d'hypothèses hiérarchique | Si l'on n'admet que les nœuds de l'arbre, l'intersection reste-t-elle dans l'arbre ? | [Arbre d'hypothèses fermé par intersection](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky — Langage et conception du jugement | En posant la question autrement à l'expert, peut-on obtenir une réponse de même granularité ? | [Questionnaire où l'on ne peut cocher qu'un site](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade — Point de vue ensembliste | Quelles relations entre ensembles permettent à un profil ponctuel de décrire un événement conjoint ? | [Trois profils identiques](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang — Poids d'évidence et conflit interne | Comment distinguer le conflit interne à une fonction de soutien de la divergence entre deux sources ? | [Calculer le poids de conflit interne à partir de deux soutiens simples](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat — Systèmes de raisonnement | Après avoir consigné séparément sources, hypothèses et relations, quelles erreurs sont plus faciles à localiser ? | [Tracer un bon de réception](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini — Logiques épistémiques | Quelle différence y a-t-il entre « savoir que A ou B » et « savoir A, ou savoir B » ? | [Portée d'un opérateur de connaissance](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan — Fusion d'évidences hiérarchiques | Comment des contraintes en arbre réduisent-elles les résultats intermédiaires à conserver ? | [Conjonction exacte sur un arbre et contre-exemple inter-zones](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray — Inversion de Möbius | À quelles conditions une table de bornes inférieures monotone peut-elle s'inverser en masses non négatives ? | [Contre-exemple de masse négative](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer — Axiomes de propagation | Quelles conditions algébriques rendent équivalents l'élimination locale préalable et la projection finale ? | [Inférence à trois variables](networks.md) |

**Discussion en groupe.** Dessinez un petit exemple des « hypothèses hiérarchisées » des chapitres 12 et 18 et des « variables partagées par des facteurs locaux » du chapitre 20. Comparez ensuite avec [les ensembles de graphes aléatoires](graphset.md). Les nœuds du graphe représentent-ils des hypothèses, des variables, ou des entités observées ?

## Extensions, décision et apprentissage par les données

| Chapitre et pages | Auteurs et titre court | Que se demander pendant la lecture | Exercice associé |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen — Éléments focaux flous | Le degré d'appartenance de « température plutôt élevée » et la masse de la source d'observation décrivent-ils chacun quoi ? | [Flou et aléatoire](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray — Mise à jour bayésienne | Quelle plage obtient-on en mettant à jour les probabilités compatibles une à une ? | [Filtrer les échantillons livrés](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer — Risque d'audit | Si deux rapports partagent un enregistrement en amont, où faut-il le signaler ? | [Calcul de risque de deux pièces justificatives](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager — Décision dans l'incertitude | Comment l'attitude du décideur face au pire cas change-t-elle le choix ? | [Coût du parapluie](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets — Disjonction et bayésien généralisé | Les probabilités d'observation sous chaque hypothèse étant données, de quel type d'événement provient le terme de l'ensemble vide ? | [Disjonction et conjonction](combination.md#_1) · [Élus et recalés](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney — Modèles d'indices | Un monde d'hypothèses probabilisé restreint-il les réponses possibles de quelle façon ? | [État d'un appareil et réponses compatibles](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova — Plusieurs classificateurs par réseaux | Quelle étape interprète la sortie du réseau comme une évidence combinable ? | [Combinaison de classificateurs de caractères et comparaison avec les vues multiples modernes](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes — Modèle de croyance transférable | À quel niveau conserver l'ensemble vide, et à quel niveau commencer à évaluer les actions ? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux — Classification par plus proches voisins | La distance entre les voisins et l'échantillon à classer change-t-elle quelle partie de la masse ? | [Choisir les voisins selon le point de requête](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster — Inférence statistique logiciste | En revenant au chapitre 2, quels rôles jouent respectivement les échantillons, les inconnues et les contraintes logiques ? | [Échantillons, nombres aléatoires auxiliaires et contraintes logiques](inference.md) |

**Lecture croisée entre époques.** Après avoir lu les chapitres 27 et 29, comparez [le réseau de prototypes](learning.md) et [la classification par Dirichlet](deep.md) sur le signal d'entraînement, la forme de sortie, l'objet de l'attribution de masse et les hypothèses de fusion. Pour comparer les performances de classification, utilisez le même découpage des données, la même définition des classes et les mêmes métriques d'évaluation. Conservez la représentation de sortie propre à chaque méthode et expliquez comment en tirer une prédiction de classe.

## Ressources associées {#resources}

[Les cours publics de la société](papers.md#resources) donnent les thèmes de chaque exposé et les exercices correspondants. Au moment d'aborder les axiomes de propagation du chapitre 20, vous pouvez d'abord dessiner la chaîne à trois variables avec le modèle graphique de l'exposé 4, puis revenir au livre pour identifier les conditions dont dépend l'élimination.

## Références {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Bibliographie thématique](papers.md) · [Filiation de la recherche](traditions.md) · [Parcours d'apprentissage](index.md)
