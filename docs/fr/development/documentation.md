# Maintenir la documentation et publier

## Où placer les modifications

| Contenu | Emplacement à modifier | Mode de synchronisation |
| --- | --- | --- |
| Tutoriels | `docs/guides/tutorial/` | Organisez les chapitres dans `tutorial_navigation` comme un cours, avec l'entrée du cours en premier |
| Documentation d'utilisation | Guides pratiques sous `docs/guides/` | Partez d'un problème concret et donnez les étapes complètes. Ajoutez les nouvelles pages à `guide_navigation` |
| Guides d'utilisation des fonctions | `Usage:` et `Examples:` dans `dstz/` | `docs/guides/functions/` est généré automatiquement. Les titres chinois des modules se configurent dans `usage_titles` |
| API | Docstrings des modules et fonctions sous `dstz/` | Style Google : types, options, valeurs de retour, exceptions et `Examples` cohérents avec la signature. `docs/api/` est maintenu par le générateur |
| Documentation de développement | `docs/development/` | Consignez les frontières entre modules, les sources des algorithmes, les méthodes de validation et les processus d'ingénierie. Ajoutez les nouvelles pages à `development_navigation` |

`docs/index.md` ne sert que de guide. Le dépôt et le paquet distribué utilisent `README.md`. Le fichier source du thème du site, de la navigation et des dépendances documentaires est `mkgenerate/mkinfo.json` ; ses sorties générées sont `mkdocs.yml`, `docs/requirements.txt`, les guides d'utilisation des fonctions et les pages API.

## Documentation des fonctions

Chaque classe, fonction et méthode correspond à une entrée d'utilisation, y compris les fonctions privées et locales. Un même objet réexporté partage l'entrée de son site de définition. Comparez l'[utilisation](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) et la [documentation API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) de la même fonction.

Ajoutez `Usage:` après l'objet et le principe dans un docstring de style Google, et avant le tableau des paramètres. La première ligne est un titre de tâche lisible de façon autonome ; après une ligne vide, expliquez quand utiliser la fonction, comment préparer les entrées et comment lire la sortie réelle de l'exemple. Le code d'exemple s'écrit uniquement dans `Examples:` ; les deux sections le partagent.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

La page d'utilisation extrait le descriptif de tâche de `Usage:` et y joint la session interactive de `Examples:`. La page API utilise les modèles sous `docs/templates/` pour transformer `Usage:` en lien vers cette entrée. Les deux repèrent les entrées par le module de définition et le nom de l'objet ; modifier le titre chinois ne change pas le lien.

1. La première phrase énonce l'usage. Pour un algorithme, définissez les symboles avant de donner la formule cohérente avec l'implémentation. Les docstrings contenant du LaTeX commencent par `r"""`. Utilisez `$...$` pour les formules en ligne et `$$` sur des lignes distinctes pour ouvrir et fermer les formules autonomes, avec une ligne vide avant et après et un alignement sur la marge gauche du texte. Une indentation supplémentaire de quatre espaces transforme le texte en bloc de code.
2. `Args:` décrit pour chaque paramètre son sens, sa plage de valeurs, son comportement par défaut et toutes ses options finies. Le type peut figurer dans la signature ou entre parenthèses après le nom du paramètre. Si `self` est le seul paramètre ou s'il n'y a aucun paramètre, écrivez `**Args:** 无需传参。` dans le corps et indiquez l'objet ou le contexte utilisé.
3. `Returns:` indique le type de retour et le sens de chaque élément ; même pour une opération en place, écrivez que `None` est renvoyé. Précisez au besoin les formes, l'ordre des axes, la masse de l'ensemble vide, la normalisation, les unités, les appareils et les effets de bord. Le générateur ajoute `Yields:`, et les exceptions figurent sous `Raises:`.
4. `References:` donne les articles localisables, les numéros d'équation, les liens vers la documentation ou les emplacements de code sources versionnés. Précisez les adaptations que ce paquet apporte à la méthode d'origine. Pour une fonction utilitaire générale, indiquez les interfaces et les conventions du paquet dont elle dépend.
5. `Examples:` utilise `>>>` pour montrer les imports complets, des entrées concrètes, les appels et des sorties vérifiables. Les résultats flottants peuvent être arrondis de façon appropriée. Les fonctions locales sont présentées via leur point d'entrée englobant ; le générateur ajoute leur description à la fin de la page du module.

Le site utilise Arithmatex pour analyser le balisage mathématique ; MathJax se charge depuis `unpkg.com` et compose les formules en SVG. En consultation hors ligne sans cache de scripts, la page conserve le source TeX. `tests/test_documentation.py` vérifie les paramètres par rapport aux signatures, les valeurs de retour, les références, les exemples et les pages exportées. Les résultats calculés des exemples sont vérifiés séparément par doctest.

## Documentation multilingue

Le site propose le chinois simplifié, English, Français, Español, Deutsch, Português, Русский, Italiano, 日本語 et 한국어. Le chinois simplifié est la langue par défaut et les pages sources se trouvent directement sous `docs/` ; les autres langues conservent les mêmes chemins relatifs sous `docs/<locale>/`. Les noms de langues, les informations du site et les textes d'interface sont définis ensemble dans `localization` de `mkgenerate/mkinfo.json`.

Les traductions du texte rédigé à la main sont maintenues pour chaque langue avec le texte source. Pour traduire les titres, les descriptions et le texte des tableaux, conservez les blocs de code, les formules, les cibles des liens, les chemins d'images, les ancres explicites, les directives de modèle et les identifiants de citation. Les traductions des docstrings Python sont rangées par module dans `docs/i18n/<locale>/docstrings/<module>.json`, avec pour clés le chemin complet de l'objet : module, classe, méthode ou fonction. Les noms de sections de style Google restent en anglais ; `Examples` doit être identique au source caractère par caractère, car les tests exécutent les exemples qu'il contient.

Le repli sur la page complète est désactivé pour les langues non par défaut. En cas de page, de catalogue de modules, de traduction d'objet ou de ressource d'interface manquants, la construction stricte et les tests échouent directement, sans publier de page traduite contenant du chinois. La construction ajoute à chaque page de langue des alias de validation pour les images et médias partagés, afin que les traductions gardent les chemins relatifs d'origine tout en passant le contrôle strict des liens. À la fin de la construction, l'index de recherche de Material est aussi découpé par langue : la langue par défaut utilise `search/search_index.json`, les autres langues leur propre `<locale>/search/search_index.json`, et les requêtes XHR comme fetch des pages n'interrogent que l'index de la langue courante. Chaque langue génère aussi sa propre page 404 ; la page 404 racine conserve le contenu chinois et redirige vers la page correspondante d'après le préfixe de langue de l'URL invalide.

Les pages API et les guides d'utilisation des fonctions sont écrits par le générateur dans `docs/<locale>/api/` et `docs/<locale>/guides/functions/` pour chaque langue ; ne les modifiez pas à la main. Après l'ajout ou la suppression d'un objet doté d'un docstring, mettez à jour les catalogues de chaque langue et les pages des modules correspondants, puis exécutez :

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

Le mur des articles, la bibliothèque d'articles et le graphe de connaissances sont générés en chinois simplifié à la racine du site, avec des pages correspondantes dans chaque répertoire de langue. Les textes d'interface et les traductions d'affichage des articles, étiquettes, relations et légendes de figures se trouvent dans `data/i18n/gallery/<locale>/` ; les identifiants stables, alias de correspondance, formules, code et termes de recherche restent dans les fichiers sources chinois. Chaque page de langue comporte un lien canonique, des liens entre langues et une entrée vers la documentation de cette langue ; le changement de langue conserve les paramètres de requête et la position courante dans le site. L'ouverture des détails d'une méthode ou d'un article est aussi inscrite dans les paramètres de requête, si bien que changer de langue rouvre le même contenu. À l'ajout d'un texte affiché, complétez les traductions de toutes les langues et exécutez `python -m pytest tests/test_gallery.py`.

## Synchronisation et vérifications

À exécuter depuis la racine du dépôt. Après avoir modifié un module, un `Usage:`, un `Examples:` ou la description d'une fonction locale, synchronisez et vérifiez les deux rubriques.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` conserve les pages rédigées à la main. Si un objet n'a pas de guide d'utilisation ou de sortie attendue, ou si une page générée perd son module correspondant, le générateur indique l'emplacement et cesse d'écrire. `--check` contrôle en lecture seule les fichiers générés et vérifie que les pages rédigées à la main de chaque langue ont les mêmes chemins et le même nombre que la langue par défaut ; une page manquante ou en trop fait échouer la vérification. La construction stricte vérifie en outre les pages Markdown absentes de la navigation, les liens entre pages et la résolution des objets Python.

Lorsque vous modifiez le comportement d'une fonction, mettez aussi à jour les tutoriels et exemples qui l'utilisent. Exécutez les exemples API et Markdown comme décrit dans la [validation complète](index.md), pour éviter qu'une documentation se construise sans que ses exemples fonctionnent.

## Export autonome

`-o` exporte la configuration, la page d'accueil, les tutoriels, la documentation d'utilisation, l'API, la documentation de développement et les illustrations vers un répertoire autonome. La construction utilise le paquet actuellement installé. La commande ci-dessous génère un aperçu dans un répertoire temporaire sans modifier `site/` dans le dépôt.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

Lorsque `--config` désigne une autre configuration qui réutilise les tutoriels ou la documentation d'utilisation de ce dépôt, le générateur complète les entrées manquantes `usage_titles`, `markdown_extensions`, `extra_css` et `extra_javascript` à partir de `mkgenerate/mkinfo.json`. Si une ancienne configuration place déjà *Apprendre la théorie de l'évidence par la pratique* dans `guide_navigation`, déplacez toute l'entrée du cours vers `tutorial_navigation` en conservant les adresses de pages d'origine.

Sur ordinateur, la longue table des matières défile dans la barre latérale gauche. `docs/stylesheets/sidebar.css` retranche de la hauteur de la fenêtre la barre supérieure de `2.4rem` et les marges de `1.2rem` en haut et en bas de la barre latérale. Lors d'une mise à jour du thème, utilisez [Combiner ensembles, permutations et graphes](../guides/functions/evpiece/dual.md) pour vérifier que le bas de la page défile jusqu'au dernier élément de la table des matières, tout en confirmant que le menu tiroir s'ouvre encore sur mobile.

## Maintenir le site du projet

La [bibliothèque de méthodes](https://ztxtech.github.io/dstz/fr/) et la documentation API sont construites à partir du même commit. Dans `example/gallery.yml`, renseignez pour chaque méthode la référence bibliographique, l'interface, les définitions de variables, les formules LaTeX et les dérivations. Les exemples et les tests importent chacun les fonctions dont ils ont besoin et ne dépendent que du paquet de base. Les tests vérifient un exemple indépendant avec `assert`, et deux blocs de code affichent séparément les résultats attendus. À la construction, l'implémentation de la fonction est extraite du même commit et les formules sont converties en MathML.

Dans `assets/gallery/figures/index.yml`, consignez les numéros de figure vérifiés, la version, la page, la source et l'interprétation. Renseignez `image` lorsqu'il est possible d'afficher la figure d'origine ; si seule la légende ou le numéro de page est disponible, conservez l'entrée vers le texte original. Une carte de méthode sans source de figure affiche une formule.

La première face (le mur des articles) réunit les 200 références les plus citées du corpus courant, les articles réellement cités par la documentation MkDocs, `data/paper_methods.yml` et `example/gallery.yml`, ainsi que les articles de règles ; elle prend l'union de ces trois catégories et les trie par nombre de citations. Les cartes et les filtres n'indiquent que les paliers de citations : Top 10, Top 20, Top 50 et Top 200 ; les paliers sont inclusifs, de sorte qu'un article Top 10 appartient aussi à Top 20, Top 50 et Top 200. Le visuel d'une carte est choisi dans l'ordre parmi la figure d'origine de la bibliothèque de méthodes, une figure de l'article et une formule de l'article ; si les trois manquent, une couverture SVG reproductible est générée à la construction ; si l'image d'origine échoue au chargement, la carte se rabat dans le navigateur sur la formule, puis sur la couverture en l'absence de formule. Les formules des articles sont écrites dans `data/paper_visuals.yml`, avec pour clé la `citation` de l'enregistrement principal (DOI ou identifiant arXiv) ; chaque enregistrement renseigne `formula` (LaTeX complet), `preview_formula` facultatif (formule compacte pour la carte), `note` pour l'emplacement dans le texte original et `source` pour la vérification. Lorsqu'une image d'origine redistribuable est disponible, renseignez aussi `image`, `label`, `caption`, `source_url`, `credit`. La construction valide les clés, la conversion LaTeX vers MathML, les liens HTTPS et les chemins d'images locaux.

### Maintenir les étiquettes de recherche et les liens entre articles

Par défaut, [Liens entre articles](https://ztxtech.github.io/dstz/fr/#map) affiche tout le graphe de connaissances de la recherche : toutes les étiquettes de recherche (27 actuellement) et les nœuds d'articles du mur des articles apparaissent ensemble, tandis que les articles non encore affectés à une direction sont regroupés dans le groupe « Articles non classés ». Les étiquettes sont reliées par des relations de prédécesseur, de successeur et de similarité, et les nœuds d'articles se connectent à leur direction. Sans devoir choisir d'abord un article ou une direction, la page permet de faire glisser, zoomer, rechercher, filtrer par provenance d'article, changer le type de liaison et la disposition ; sélectionner une étiquette montre les articles classiques, les articles les plus récents de la bibliothèque et les autres articles de la même direction, et sélectionner un article montre ses aperçus visuels, sa direction de recherche et les articles associés, avec accès aux détails de la méthode ou de l'article. La vue chronologique des étiquettes permet de parcourir toutes les directions par année. Les données d'étiquettes du graphe viennent de `data/labels.yml`, les nœuds d'articles du mur des articles et les descriptions de citations de `data/relations.yml` ; l'implémentation se trouve dans `assets/gallery/graph.js`, et la construction intègre les données via `#graph-index`.

Modifier `data/labels.yml` suffit à mettre à jour le graphe. L'identifiant anglais de chaque entrée sert aux liens, et `name` est le nom affiché.

| Champ | Mode de maintenance |
| --- | --- |
| `classic` | Choisissez un article représentatif qui expose la méthode centrale de la direction. Indiquez un identifiant de méthode ou un DOI de `data/papers.jsonl`. Le graphe préfère l'année de publication indiquée sur la page de la méthode, sinon l'année de la référence. |
| `methods` | Identifiants de méthodes appartenant clairement à cette direction. Une méthode peut appartenir à plusieurs directions ; indiquez aussi ici les méthodes utilisées comme articles classiques. |
| `include` | Facultatif. Pour les articles difficiles à classer précisément d'après leur titre, indiquez après vérification une liste de DOI de la bibliothèque de départ. |
| `aliases` | Noms chinois et anglais et abréviations d'une même technique, par exemple `EDL` et `evidential deep learning`. Les alias complets servent à la recherche et à l'étiquetage. |
| `terms` | Expressions servant à faire correspondre les titres. La construction ignore la casse, les accents et les traits d'union, et limite la correspondance aux expressions séparées par des virgules ou des points-virgules. Une correspondance avec l'une des expressions suffit à ajouter l'article. Les nouvelles références quotidiennes suivent la même règle. |
| `previous` | Étiquettes de prédécesseur direct, représentant des travaux antérieurs à connaître avant d'aborder cette direction. L'année d'un article classique prédécesseur doit être antérieure ; le script de construction complète les successeurs en sens inverse. |
| `similar` | Directions apparentées. N'indiquez qu'un côté ; la construction génère les liens dans les deux sens. |

Les articles les plus récents de la bibliothèque sont choisis par `published` décroissant, avec la précision de date de la source. Une prépublication peut être antérieure à la date de publication officielle. Pour les articles partageant l'étiquette, les références qui partagent le plus d'étiquettes avec l'article sélectionné s'affichent d'abord, puis par date. Après l'ajout d'une direction, vérifiez les résultats de correspondance, en particulier les expressions communes à plusieurs domaines.

Les citations réelles et les correspondances de méthodes sont enregistrées dans `data/relations.yml`. Une citation va de l'article cité vers l'article citant et comporte `reference` et `url`. Les correspondances de méthodes renseignent `note`. Sur la page d'une méthode, dépliez « Citations et renvois aux méthodes » pour consulter la source d'origine. Les références non encore associées à une étiquette s'affichent comme « Non classé » et restent cherchables dans la bibliothèque d'articles.

### Chercher des articles par technique et par problème de recherche

La [bibliothèque d'articles](https://ztxtech.github.io/dstz/fr/#papers) permet de filtrer simultanément par technique, problème de recherche et année. Par exemple, sélectionnez [apprentissage profond évidentiel et diagnostic de défaut](https://ztxtech.github.io/dstz/fr/#papers/edl/faults) ; cliquez sur l'étiquette bleue de direction de recherche pour ouvrir le graphe des liens, ou sur l'étiquette verte de problème pour voir des tâches similaires. La recherche de `EDL`, `deep evidential learning` ou « apprentissage profond évidentiel » renvoie au même identifiant `edl`.

Les directions de recherche existantes réutilisent les identifiants de `data/labels.yml`. Les autres techniques et problèmes s'écrivent dans `data/tags.yml`, chaque ligne contenant dans l'ordre l'identifiant, la catégorie (`technique` ou `problem`), le nom affiché et les expressions de correspondance. Avant d'ajouter une entrée, vérifiez les noms et alias existants et ajoutez les synonymes à l'entrée d'origine. La construction contrôle les identifiants en double et les conflits de noms entre étiquettes, en ignorant casse, accents, espaces et ponctuation dans la comparaison. Chaque construction réétiquette toute la bibliothèque ; une révision du vocabulaire met aussi à jour les anciens articles.

Les justifications d'étiquetage comprennent les méthodes vérifiées, les articles désignés, les expressions de titre, les mots-clés de la source et les termes du résumé. En l'absence de justification pour un problème de recherche, le champ peut rester vide. Dans le `papers.json` téléchargé, les `tags` de premier niveau constituent le vocabulaire, et les `tags` de chaque article associent les identifiants à leurs justifications. `labels` contient les identifiants de technique pouvant entrer dans le graphe des liens.

La recherche incrémentale extrait les expressions composées du vocabulaire dans les résumés fournis par arXiv, OpenAlex et Crossref. `abstract_terms` enregistre les expressions trouvées ; `abstract:` signifie que le résumé mentionne le concept, éventuellement dans le contexte ou une expérience comparative. Pour confirmer quelle algorithmique un article propose ou adopte, consultez l'emplacement dans le texte original indiqué par `paper:`.

Après avoir vérifié le lien de code fourni par les auteurs sur l'article ou la page du projet, écrivez la page d'accueil du dépôt GitHub dans le champ `repository` de la référence. La bibliothèque d'articles accepte la recherche par nom de dépôt. Les entrées non encore associées se retrouvent dans SQLite avec `WHERE repository IS NULL`.

`papers.sqlite` associe les références et les étiquettes par `citation`. La clé primaire composée de `paper_tags` garantit qu'une même étiquette n'apparaît qu'une fois pour un article. `tags` enregistre les noms affichés et les catégories, `tag_aliases` les alias de recherche et `sources` la date de la dernière recherche réussie. La requête ci-dessous liste les articles utilisant l'EDL pour le diagnostic de défaut et la justification de chaque étiquette.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

Les références conservent, selon ce que fournit la source, le type de document, l'éditeur, la langue, le volume et le numéro, les pages, le numéro d'article, l'identifiant OpenAlex et l'entrée de méthode. `keywords`, `issn`, `isbn` et `authors` utilisent des tableaux JSON. `keywords` conserve les classifications ou mots-clés fournis par la source ; les étiquettes normalisées s'interrogent via `paper_tags`.

### Annoter les méthodes d'après le texte original {#paper-methods}

Les titres et les mots-clés aident à choisir les articles. Une fois une étape reproductible repérée dans le texte original, consignez la méthode dans `data/paper_methods.yml`. Par exemple, l'article de Yang et al. (2007) utilise l'activation de règles et discute plusieurs objectifs d'entraînement. La recherche de `brb-activation` retrouve les deux articles qui partagent cette étape, tandis que `brb-numerical-training` localise le modèle d'optimisation pour les sorties numériques.

1. Vérifiez le DOI ou l'identifiant arXiv et la version dans `data/papers.jsonl`. Pour un nouvel article, ajoutez d'abord la référence en conservant les deux identifiants d'un même travail. Lorsque le chapitre et la publication d'origine ont chacun un DOI, citez la version effectivement lue.
2. Réutilisez l'`id` d'une méthode existante dans `data/paper_methods.yml` et ajoutez à `sources` `[identifiant de la référence, emplacement dans le texte original et contenu calculé]`. Écrivez une prépublication sous la forme `1806.01768v3`. Pour une nouvelle méthode, créez une entrée avec un `id` unique, un `name` et un `branch` de `data/labels.yml`. Un même article peut soutenir plusieurs méthodes. Un travail purement théorique peut consigner une définition, une proposition ou un contre-exemple. Lorsqu'une nouvelle direction apparaît, [ajoutez aussi une branche et un exercice](index.md#research-branches).
3. `api` reçoit le nom complet de la fonction qui met en œuvre cette étape. `tutorial` pointe vers la sous-section de *Apprendre la théorie de l'évidence par la pratique* qui démontre la méthode, par exemple `reasoning.md#activation`. Utilisez `exercise` lorsque seul un cas particulier ou une étape partielle est montré. Omettez le champ lorsqu'il n'y a pas de point d'entrée correspondant. Vérifiez les annotations et les exemples avec `python -m pytest tests/test_gallery.py tests/test_documentation.py`.

Exécutez `python -m scripts.paper_coverage` pour vérifier localement les citations et les points d'entrée des méthodes. `--site` peut désigner un répertoire d'aperçu contenant `papers.json`, et `--resume-pages` peut lire un instantané publié. Les références et les annotations sont fusionnées par identifiant. Après un changement de version d'une prépublication, relisez le passage concerné avant de mettre à jour l'identifiant. Lors de la construction du site du projet, `papers.json` et `paper_tags.evidence` dans SQLite conservent les localisations dans le texte original commençant par `paper:`, filtrables par identifiant de méthode. Chaque annotation n'indique que la source de l'étape listée.

### Construction et recherche quotidienne

Exécutez les commandes suivantes depuis la racine du dépôt. Ouvrez `index.html` dans le répertoire temporaire pour prévisualiser la page d'accueil. Omettre `--refresh` permet de construire la bibliothèque de méthodes hors ligne.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` publie lors d'une mise à jour de `main`, chaque jour à 02:17 UTC ou lors d'une exécution manuelle depuis `main`. Le processus exécute chaque exemple et test de la page et vérifie les sorties et les liens API. `--resume-pages` lit le `papers.json` publié, tandis qu'en local l'instantané par défaut est celui du répertoire d'aperçu. Les deux sont fusionnés avec `data/papers.jsonl`, puis les sources sont re-recherchées sur les sept jours précédant leur dernière date de succès.

arXiv interroge en priorité les dates de révision et, lorsque le service est chargé, complète par lots selon la date de première soumission. Crossref recherche les DOI nouvellement enregistrés, OpenAlex les expressions de titre selon la date de publication. Les termes de recherche se trouvent dans `scripts/paper_library.py`. La déduplication utilise le DOI, l'identifiant arXiv, le lien original, ainsi que le titre avec le patronyme du premier auteur : la version publiée officiellement devient l'enregistrement principal, et les autres identifiants des réimpressions de chapitres et des prépublications vont dans `versions` ; lorsqu'un titre a été réécrit et que les auteurs et l'ensemble des termes se recoupent fortement, `library.consolidate` fusionne la prépublication avec l'enregistrement principal. `published` conserve la précision de date d'origine.

Semantic Scholar complète les nombres de citations par lots ; les numéros manquants sont interrogés un par un via Crossref, et `citation_source` et `cited_at` enregistrent la source et la date de statistiques. Un article de conférence sans DOI ou pas encore indexé peut temporairement n'avoir aucun nombre, auquel cas l'entrée n'affiche que le nom de la publication. La bibliothèque d'articles trie par défaut par nombre de citations décroissant et peut basculer sur la date de publication ; en cas de limitation de débit de l'API, la commande peut être relancée, et `.agents/local/citation-cache.json` enregistre les DOI déjà interrogés.

`ccf`, `ccf_type` et `venue_short` proviennent de `data/venues.yml`, fichier généré à partir de la [liste recommandée CCF 2026](https://ccf.atom.im/) :

```bash
python -m scripts.paper_venues --update
```

La correspondance couvre le nom complet des revues, le nom complet des conférences, les abréviations et les alias. Pour les revues, seuls le nom exact et les alias sont comparés, afin d'éviter de classer à tort « Journal of Advanced Computational Intelligence and Intelligent Informatics » comme « Computational Intelligence » ; pour les conférences, le préfixe « Proceedings of » et une année en préfixe sont admis. Les rangs changent avec la version du catalogue ; reconstruisez après mise à jour.

Les actes sans DOI (NeurIPS, ICML, ICLR, UAI, etc.) sont ajoutés lors de la construction quotidienne via le filtre de conférences de Semantic Scholar. Les conférences UAI et AISTATS publiées par PMLR ne proposent qu'une page web ; leur référence conserve la page d'origine dans `link`, que le site utilise comme entrée « Version originale » ; les autres conférences ont un DOI Crossref et entrent dans la base à mesure que de nouveaux DOI apparaissent. Pour le complément et le nettoyage en une fois :

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

Cette commande recherche successivement les conférences CCF de catégories A et B, complète les citations, fusionne les titres identiques, attribue les rangs, puis réécrit `data/papers.jsonl` et met à jour `.agents/local/paper-duplicates.md`. `--enrich` interroge Semantic Scholar par lots, saute un lot en cas de limitation de débit, puis Crossref complète un par un les entrées restantes.

En cas d'échec d'une source unique, ses anciens enregistrements et sa date de recherche sont conservés. La publication s'arrête si toutes les sources échouent ou si la validation d'un instantané historique échoue. On peut télécharger l'archive du site depuis le dernier workflow Pages réussi, extraire `papers.json` dans le répertoire d'aperçu, puis relancer la commande de construction ci-dessus pour rétablir le site. Les nouvelles références peuvent demander une implémentation via le [formulaire de reproduction](../guides/paper.md).

## Vérifications avant publication

Read the Docs utilise l'environnement Python spécifié dans `.readthedocs.yaml`, `docs/requirements.txt` et le `mkdocs.yml` versionné. Les fichiers générés doivent être versionnés avec le code source. Avant de publier le paquet Python, vérifiez la version dans `pyproject.toml`, le contenu du paquet distribué et l'installation dans un environnement propre.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

Les commandes ci-dessus ne font que construire et vérifier localement. Les publications par étiquette et les essais TestPyPI sont gérés par `.github/workflows/publish.yml` ; voir les [instructions de publication du README](https://github.com/ztxtech/dstz#发布) du dépôt.
