# Réviser les correctifs générés à partir d'articles

La procédure de soumission est décrite dans [Demander la reproduction de l'algorithme d'un article](../guides/paper.md). Chaque exécution traite un seul DOI et le code candidat n'est conservé que dans les artefacts Actions. Le workflow n'a pas le droit d'écrire dans le dépôt, de publier des commentaires, de fusionner ni de publier.

À la lecture du texte original, consultez l'[index des branches de recherche](../guides/tutorial/index.md#branches). Si l'article introduit une direction de recherche que le cours ne couvre pas encore, ajoutez un exercice comme décrit dans [Étendre les branches de recherche à partir des articles](index.md#research-branches). Cette étape peut s'accomplir à partir du texte original même si la génération du correctif candidat échoue ou si une implémentation équivalente existe déjà.

## Vérifier les valeurs numériques d'après le texte original

1. Dans `report.json`, vérifiez `run_id` par rapport à l'ID à la fin de l'URL de la page d'exécution Actions. `run_attempt` indique le numéro d'essai de cette exécution. Vérifiez aussi `base`, `doi`, `host`, `pdf_sha256` et les numéros de page du PDF. Les numéros de page partent de la première page du fichier. Lorsque `layout_fractions` est présent, ouvrez le PDF original et contrôlez chaque numérateur et dénominateur. Après révision d'une prépublication, comparez d'abord l'empreinte du fichier, puis vérifiez si les formules ont changé.
2. Lisez les fonctions et les deux exemples calculés de `candidate.patch`. Confirmez les conventions : ensemble vide, ensemble complet, conflit, normalisation et base des logarithmes. Lorsqu'un vecteur numérique représente l'ensemble des parties, les indices sont des masques binaires de sous-ensemble et l'indice 0 correspond à l'ensemble vide. Recalculez les valeurs attendues à partir d'exemples du texte original ou d'une dérivation indépendante. La fonction et les exemples calculés proviennent du même modèle et peuvent partager la même erreur.
3. Dans un répertoire de travail isolé, vérifiez l'étendue du correctif et confirmez qu'il n'ajoute que `dstz/paper_*.py` et `tests/test_paper_*.py`. N'exécutez pas le correctif sur votre machine avant la fin de la révision.
4. Comparez avec l'API existante. Lorsqu'une implémentation équivalente existe, ajoutez de préférence un exemple calculé indépendant. Lorsqu'une nouvelle fonction est nécessaire, choisissez son module d'après [Architecture et extension](architecture.md), acheminez les calculs par lots via `dstz.math.backend`, et ajoutez des tests de frontière, d'exception et de cohérence entre backends. Ajoutez les exemples d'appel à la documentation d'utilisation, générez les pages API comme décrit dans [Maintenir la documentation et publier](documentation.md) et vérifiez la navigation.

L'étape 3 peut se faire avec ces deux commandes pour consulter l'étendue des modifications et vérifier si le correctif s'applique. Aucune des deux n'écrit dans l'arbre de travail.

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## Étapes du workflow

| Étape | Traitement et restrictions | Dépannage |
| --- | --- | --- |
| Requête | `scripts/paper_request.py` lit le DOI et la cible dans le fichier d'événement. Le champ DOI du formulaire fait foi. Les modifications sans rapport sont ignorées directement | Comparez avec l'étiquette du formulaire et vérifiez s'il y a plusieurs DOI distincts |
| `download` | `scripts/paper_source.py` reconnaît les DOI arXiv ; pour les autres DOI, il interroge les emplacements ouverts d'[OpenAlex](https://developers.openalex.org/). Il n'accède qu'à des sites HTTPS autorisés, vérifie les adresses publiques à chaque redirection et limite les PDF à 32 MiB | Vérifiez la version ouverte, les limites de débit du service et les domaines. N'ajoutez pas d'URL arbitraire au téléchargeur |
| `extract` | `pdftotext` extrait les 100 premières pages. `scripts/paper_text.py` sélectionne au plus 9500 caractères d'après des indices comme la cible, la méthode et les exemples. Lorsqu'un numéro d'équation identifie une position unique, il n'utilise que l'extrait de la page correspondante et inscrit le numéro de page et le numéro d'équation dans les contraintes de génération | Vérifiez `pages` et `equation`. Si le numéro de page est ambigu, contrôlez un extrait couvrant plusieurs pages. Si le numéro indiqué n'est pas identifiable, on peut utiliser à la place le nom de la méthode dans le texte original |
| `model` | Utilise [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) et [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3) en inférence CPU. Le workflow vérifie les SHA-256 du programme et du fichier GGUF | Vérifiez les téléchargements, les sommes de contrôle, les codes de sortie et les délais. Re-vérifiez sources et empreintes lors d'une mise à jour des dépendances |
| `validate` | `scripts/paper_draft.py` contrôle les numéros de page, les numéros d'équation ou les expressions du texte original, restreint la syntaxe du corps de la fonction et construit deux assertions à partir de constantes numériques. Les scalaires et les listes numériques à une dimension sont acceptés ; les tests excluent les booléens. Les deux valeurs attendues doivent être distinguables dans la tolérance du test | `validation_errors` enregistre le champ précis ou la position de troncature. Lorsque le modèle ne trouve clairement aucune justification, la validation s'arrête |
| `pytest`, `failed`, `review` | `scripts/paper_workflow.py` exécute les deux tests dans une copie temporaire. L'exécution inachevée, l'échec et la révision humaine en attente correspondent respectivement à ces trois états | En cas d'échec d'un test, consultez `pytest.txt`. Ne remplacez pas les valeurs attendues calculées à la main par la sortie de la fonction |

Lors de la conversion d'un PDF en texte, les barres de fraction peuvent disparaître. `fraction_hints` exige que le numéro d'équation n'apparaisse qu'une fois dans l'extrait de la page, qu'un espace reste à droite du signe égal et que numérateur et dénominateur soient alignés dans la même colonne. Deux fractions simples peuvent apparaître côte à côte. Si une ligne contient d'autres opérations ou du texte, le workflow ne conserve que le texte original pour éviter de tronquer `K / S + 1` en `K / S`. Si l'extrait s'arrête au milieu de la ligne du dénominateur, des points de suspension finaux indiquent que la ligne est incomplète et le workflow omet l'indice de fraction. Le modèle et le réviseur voient les mêmes indices de fraction.

`attempt` indique le nombre de générations du modèle dans l'exécution courante, chaque inférence durant au plus 660 secondes. Lorsque la première sortie est tronquée, le workflow écarte le contenu incomplet et demande au modèle de raccourcir sa réponse. Lorsque le premier brouillon contient une erreur de format, le modèle la corrige d'après le champ signalé. Les deux cas partagent au plus un nouvel essai, et la sortie des tests n'est pas renvoyée au modèle.

Pour vérifier un exemple calculé, lisez d'abord `inputs` dans l'ordre des paramètres. Si la fonction n'accepte qu'un `list[float]`, `[2, 0]` et `[[2, 0]]` signifient tous deux passer un seul vecteur. Deux paramètres scalaires s'écrivent `[2, 0]`. Si un double échappement des retours à la ligne rend le corps de la fonction inanalysable, les retours à la ligne sont d'abord rétablis, puis les mêmes contrôles de syntaxe et de paramètres sont exécutés. Le diagnostic distingue les erreurs de syntaxe, les variables non définies, la réécriture des paramètres et l'absence de valeur de retour.

La conversion PDF, l'inférence et les tests utilisent chacun un conteneur sans réseau, non privilégié et en lecture seule. Seul le répertoire d'entrée de l'étape est monté, avec des limites de mémoire, de nombre de processus et de durée. Le conteneur de test ne reçoit que le code source du paquet et les fichiers candidats. Les PDF temporaires, extraits, modèles et identifiants du dépôt n'entrent pas dans le paquet de révision.

## Vérification et relance

Les tests hors ligne couvrent les événements, les sources ouvertes, les extraits, les correctifs et les paramètres des conteneurs, à l'aide de fixtures écrites à la main pour simuler les processus externes. L'inférence réelle exige d'exécuter le workflow sur la branche par défaut de GitHub. Les mainteneurs peuvent le déclencher à la main, sans ouvrir de nouvelle issue publique.

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

Ouvrez l'exécution correspondante et vérifiez son état et ses artefacts. Pour les exécutions manuelles, le nom de l'artefact utilise le numéro d'exécution à la place du numéro d'issue. Lors d'une relance de la même tâche, distinguez les artefacts par le nombre d'exécutions.
