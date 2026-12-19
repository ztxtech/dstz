# Environnement de développement et flux de travail

Exécutez les commandes suivantes à la racine du dépôt. Les tests de base ne demandent que NumPy et pytest. Pour les tests combinés des trois backends, du tracé, de la documentation et des bibliothèques de référence indépendantes, Python 3.12 est recommandé.

```bash
python -m pip install -e . pytest
python -m pytest
```

## Validation complète

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` liste les tests ignorés et leur raison. Avec seuls les paquets de base installés, les tests des backends optionnels et des bibliothèques de référence sont ignorés. Avant de soumettre une modification touchant ces modules, relancez les tests dans un environnement où les dépendances correspondantes sont installées.

## Étendre une branche de recherche à partir d'un article {#research-branches}

Lors de la lecture des travaux recensés dans la bibliothèque d'articles, du traitement d'une demande de reproduction ou de la consultation d'un autre article, écrivez d'abord en une phrase la question à laquelle l'article répond, puis comparez avec [les branches de recherche de la théorie de l'évidence par la pratique](../guides/tutorial/index.md#branches). Un seul article original peut faire naître une nouvelle branche. Les recueils classiques, les bibliothèques de méthodes et les API existantes ne sont que des points d'entrée pour trouver le contenu associé.

Chaque fois qu'on rencontre une formule, un algorithme ou une proposition localisables, les consigner selon la [méthode d'annotation des sources](documentation.md#paper-methods), et vérifier jusqu'où l'implémentation actuelle et le tutoriel les couvrent.

Par exemple, le cours existant discute des éléments que contient un ensemble. Si un article demande en outre « comment l'ordre des mêmes membres influence-t-il le degré de support ? », la représentation ensembliste d'origine perd l'information nécessaire pour répondre. Il faut alors introduire [l'ensemble de permutations aléatoires](../guides/tutorial/ranking.md). Sous la même représentation, changer la règle de fusion des classements permet d'ajouter directement une expérience comparative dans cette section.

Après avoir confirmé une nouvelle branche, accomplir dans la même mise à jour les travaux suivants.

1. Ajouter une sous-section à l'unité adéquate, ou créer une nouvelle unité pour une direction demandant une explication autonome. Énoncer la nouvelle question, les hypothèses clés et la source d'origine, et donner un [exercice comparatif](../guides/tutorial/papers.md#extend) reproductible. Un travail purement théorique peut s'expliquer par des définitions, des propositions ou des contre-exemples ; si les interfaces existantes ne suffisent pas, démontrer d'abord à la main ou avec du Python élémentaire.
2. Ajouter la direction au tableau des branches de recherche de `docs/guides/tutorial/index.md`, en pointant directement vers l'exercice. Dans `papers.md`, lister les articles représentatifs et les exercices correspondants. En cas de nouvelle unité, mettre à jour en même temps l'ordre d'auto-apprentissage et `tutorial_navigation` dans `mkgenerate/mkinfo.json`.
3. Synchroniser la navigation selon le [flux de maintenance de la documentation](documentation.md), exécuter les exemples du tutoriel et une construction stricte, et confirmer que le lecteur retrouve l'exercice depuis le tableau des branches comme depuis les entrées d'articles.

## Ajouter un algorithme

Quand un Issue fournit un DOI, vérifier d'abord l'article, le correctif candidat et les résultats de tests isolés selon le [flux de reproduction d'articles](paper.md).

1. Écrire d'abord l'exemple minimal calculable à la main, en précisant le cadre de discernement, la signification de l'ensemble vide et si la masse est normalisée. Ajouter des tests pour le conflit, les cas limites et les entrées invalides.
2. Choisir le module selon [Architecture et extension](architecture.md). Réutiliser les opérations sur les éléments focaux et le backend numérique, conserver les modes d'appel existants.
3. Dans la documentation des fonctions, indiquer les entrées, les valeurs renvoyées, les exceptions, les exemples et la source des formules. Lors de la comparaison avec d'autres bibliothèques, consigner la version, les conventions différentes et la [portée réellement vérifiée](validation.md).
4. Illustrer une tâche complète dans la documentation d'usage. Pour tout nouveau module ou changement de navigation, synchroniser selon le [flux de maintenance de la documentation](documentation.md), vérifier les différences générées, puis lancer la validation complète.

La configuration d'intégration continue se trouve dans `.github/workflows/ci.yml`. Les tests de base couvrent Python 3.9, 3.11, 3.13. Python 3.9 utilise Ubuntu 24.04, car `actions/setup-python` n'a pas de paquet d'installation x64 correspondant sur Ubuntu 26.04. Les tâches numériques utilisent Python 3.12, les tâches de documentation 3.13. La construction du paquet de distribution et la publication vers PyPI utilisent des flux de travail différents.
