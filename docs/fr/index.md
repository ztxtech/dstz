---
title: Documentation et tutoriels de la bibliothèque Python
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ Théorie de l'évidence {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Paquet sur PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![Licence MIT](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Sources sur GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

Un poste météorologique dispose de 0.42 d'évidence en faveur de la pluie, de 0.18 en faveur de l'absence de pluie, et les 0.40 restants ne permettent pas encore de trancher. Comment conserver cette information ? Lorsqu'un autre appareil rend un jugement opposé, comment calculer le conflit ?

[![Poste météorologique avec 0.42 pour la pluie, 0.40 pour l'une ou l'autre issue et 0.18 pour l'absence de pluie](assets/weather.png){ .lesson-figure }](assets/weather.png)

Commencez par [un bulletin météorologique](guides/evidence.md), calculez l'intervalle de croyance avec DSTZ en Python, comparez [la règle de fusion des évidences de Dempster–Shafer](guides/tutorial/combination.md), puis tracez le résultat. Vous pouvez aussi utiliser [les ensembles de permutations aléatoires et les ensembles de graphes aléatoires](guides/tutorial/graphset.md) pour conserver l'ordre et les connexions, ou [l'apprentissage profond évidentiel](guides/tutorial/deep.md) pour estimer l'incertitude de prédiction.

Pour une étude systématique, commencez par [Apprendre la théorie de l'évidence par la pratique](guides/tutorial/index.md). Expliquez d'abord en quoi deux relevés annonçant tous deux une probabilité de pluie de 50 % diffèrent, puis suivez les exemples jusqu'aux implémentations des fonctions. Enfin, trouvez dans [l'expérience de livraison](guides/tutorial/lab.md) un message dupliqué qui change la décision.

Dans la [bibliothèque de méthodes de théorie de l'évidence](https://ztxtech.github.io/dstz/fr/), recherchez un algorithme par article ou par nom de fonction, consultez les figures et tableaux originaux, les dérivations mathématiques et les implémentations des fonctions, et copiez les exemples Python et les tests. Essayez de commencer par [la classification par apprentissage profond évidentiel](https://ztxtech.github.io/dstz/fr/#method/edl), sélectionnez dans le [graphe de filiation des articles](https://ztxtech.github.io/dstz/fr/#map/edl) les étiquettes de prédécesseurs, de successeurs et de similarité, et comparez les articles classiques et récents de chaque direction. Vous pouvez aussi parcourir la [chronologie par étiquette](https://ztxtech.github.io/dstz/fr/#map/all) ou interroger la [bibliothèque d'articles mise à jour quotidiennement](https://ztxtech.github.io/dstz/fr/#papers).

| Entrée | Ce que vous y trouverez |
| --- | --- |
| [Tutoriel](guides/tutorial/index.md) | Faites les exercices de *Apprendre la théorie de l'évidence par la pratique*, retracez la [filiation de recherche](guides/tutorial/traditions.md), consultez [les 30 chapitres de l'anthologie classique](guides/tutorial/classics.md) et [les articles thématiques](guides/tutorial/papers.md) |
| [Documentation d'utilisation](guides/index.md) | Installation et prise en main rapide, ou [rechercher des fonctions par tâche](guides/functions/index.md) pour voir comment préparer les entrées, choisir les options et lire les sorties |
| [API](api/index.md) | Consulter par module les signatures de fonctions, les paramètres, les valeurs de retour, les exceptions et les exemples d'appel |
| [Documentation de développement](development/index.md) | Organisation des couches de code, extension des backends, provenance des algorithmes, expériences de reproduction, tests et maintenance de la documentation |
