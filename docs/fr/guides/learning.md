---
title: Entraîner des modèles de classification et de régression évidentielle avec PyTorch
description: Prédire la pluie et la quantité de précipitations avec DSTZ et PyTorch, entraîner une tête de classification évidentielle, fusionner deux vues et estimer l'incertitude de prédiction à partir de la sortie du modèle de régression.
image: assets/forecast-density.png
---

# Entraîner des modèles de classification et de régression évidentielle

Dans la continuité de l'exemple de [prévision météorologique](evidence.md). La station météorologique fournit maintenant un ensemble de lectures de capteurs, et nous entraînons un réseau à prédire s'il pleuvra. Le modèle doit fournir une quantité de soutien pour chaque classe et conserver la part qu'il ne sait pas distinguer.

En exécutant `python -m pip install -e '.[edl,torch,jax]'` depuis la racine du dépôt, on peut faire tourner tous les exemples de cette page ; Python 3.12 est recommandé. Le calcul sur tenseurs PyTorch ne demande que `.[torch]`. Les fonctions spéciales et la lecture des données MAT dans les exemples NumPy demandent SciPy ; pour reproduire seul l'expérience à six vues, installez `.[edl,torch]`.

## Une même probabilité prédite peut correspondre à différentes évidences

Le réseau produit un nombre non négatif `e` pour chaque classe. Sous une base uniforme, ajouter un priori unitaire à chacune des `K` classes donne la concentration `α = e + 1`. L'intensité totale `S = sum(α)` détermine la masse encore laissée à l'univers.

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

Les deux prédictions donnent une probabilité de pluie de 75 %. La première évidence laisse la moitié de sa masse à l'univers, la seconde n'en laisse que le sixième. Ne conserver que la probabilité perd cette différence.

[![Beta(3, 1) et Beta(9, 3) ont la même moyenne de 0.75. La seconde distribution est plus concentrée.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

En classification binaire, en isolant la composante de la probabilité de pluie, on peut tracer sa densité avec une loi bêta. La ligne pointillée marque la moyenne commune aux deux prédictions.

| Quantité | Formule | Usage |
| --- | --- | --- |
| Masse d'une classe `belief` | `e / S` | Part qui soutient une classe |
| Masse de l'univers `uncertainty` | `K / S` | Part qui n'est encore attribuée à aucune classe |
| Probabilité prédite `probability` | `α / S` | Décision après répartition uniforme de la masse de l'univers |

## Raccordement à la DST classique

Un autre appareil indépendant produit `[0, 2]`, ce qui le penche vers le beau temps. Convertissons les évidences des deux appareils en allocations de masse, puis appliquons la combinaison de Dempster.

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

Les deux avis sont opposés et la masse de conflit vaut `0.5 × 0.5 = 0.25`. Les trois autres éléments focaux reçoivent chacun un tiers. On peut utiliser `plot_evidence(result)` pour visualiser l'intervalle. Si l'on souhaite que les éléments focaux graphes expriment des arêtes ou des chemins causaux, il faut fournir séparément les opérations sur les arêtes et les graphes ; les scores de classification ne contiennent pas ces informations.

## Entraîner une tête de classification avec PyTorch

`classification_loss` demande une **évidence non négative** et des étiquettes one-hot de même forme. On applique Softplus à la sortie brute du réseau. La valeur renvoyée conserve la dimension du lot, et c'est à l'appelant de décider comment l'agréger.

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` est l'erreur quadratique attendue incluant la variance prédite, `"log"` est la vraisemblance marginale logarithmique négative, et `"digamma"` est l'entropie croisée attendue. On en choisit une. `kl_weight` vaut 0 par défaut. En passant `min(1.0, epoch / 10)`, on peut augmenter progressivement pendant les dix premières époques la pénalité appliquée à l'évidence des classes erronées. Vérifier une étape de baisse de la perte permet de contrôler la connexion des gradients ; la généralisation doit être mesurée à part sur des données mises de côté.

## Entraîner deux vues ensemble

Empilons les évidences de différents capteurs selon `(..., nombre de vues, nombre de classes)` ; l'ordre des classes doit être le même pour toutes les vues. `fuse_views` n'utilise que les masses des singletons et celle de l'univers, ce qui évite l'énumération de l'ensemble des parties. Dans le cas de deux vues, il calcule pour chaque classe `e₁ + e₂ + e₁ e₂ / K`, ce qui se déduit du rapport entre la masse d'un singleton et la masse de l'univers après combinaison de Dempster.

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` additionne les risques `digamma` de chaque vue et du résultat de la fusion avec la régularisation KL. L'entrée doit être différentes mesures des mêmes échantillons. Si l'on duplique deux fois la sortie d'un même appareil, la combinaison de Dempster compte deux fois la quantité de soutien. Pour des sources susceptibles de se recouper, on peut comparer à la [conjonction prudente](evidence.md) dans la phase d'inférence.

### Effectuer un entraînement sur des chiffres manuscrits à six vues

Téléchargez les [fichiers MAT d'origine du dépôt des auteurs de TMC](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat), puis exécutez depuis la racine du dépôt la commande ci-dessous en remplaçant le dernier élément par le chemin du fichier. Le script vérifie l'empreinte des données ; les données ne sont pas distribuées avec le paquet.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

Les six groupes de caractéristiques proviennent du même chiffre. Chaque groupe utilise une couche linéaire et Softplus pour produire l'évidence sur dix classes. À la fin de l'exécution, `accuracy` est la proportion de prédictions correctes, `uncertainty` est la masse moyenne de l'univers, et `brier` mesure l'erreur quadratique entre la probabilité prédite et l'étiquette réelle. Pour le partitionnement des données, le prétraitement et un ensemble de résultats comparables, voir [Validation et reproductibilité des algorithmes](../development/validation.md).

## Une tête de régression prédit les précipitations

Remplaçons la tête de classification par quatre sorties, qui donnent par `nig_parameters` les paramètres `(γ, ν, α, β)` d'une distribution normale-inverse-gamma. `γ` est la moyenne prédite, `ν` représente le poids de précision de cette moyenne, et `α` et `β` sont respectivement la forme et l'échelle de la loi inverse-gamma. On exige `ν > 0`, `α > 1` et `β > 0`.

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

Dans le premier exemple, la cible égale exactement la moyenne, la régularisation de l'erreur est nulle, et la vraisemblance logarithmique négative de Student t vaut `ln(8/3)`. Si l'unité est le millimètre, la variance du bruit des données `β / (α − 1)` et la variance a posteriori de la moyenne `β / (ν (α − 1))` valent toutes deux 1 millimètre carré, et la variance prédite vaut 2 millimètres carrés. Une même densité prédite peut provenir de combinaisons de paramètres différentes. En application réelle, il faudrait aussi vérifier la couverture des intervalles de prédiction ; on ne peut pas juger le modèle calibré sur ces deux seules valeurs.

## Passer à JAX, ou remplacer la tête de classification par des prototypes

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` atténue le soutien selon la distance entre l'échantillon et chaque prototype, puis fusionne par la règle de Dempster. La sortie ci-dessus est déjà une masse : les deux premiers termes concernent les deux classes, le dernier l'univers. La longueur du dernier axe de ce tableau est `K + 1`, ce qui n'a pas le même sens que les `K` valeurs d'évidence d'une tête de classification ni que les `2**K` composantes de l'ensemble des parties complet.

Pendant l'entraînement, on garde la forme tenseur. `to_evidence` convertit un échantillon individuel en flottants Python, ce qui convient à l'interprétation et à la décision après l'entraînement. En compilation JAX, les valeurs invalides sortent sous forme de `NaN` ; vérifiez les entrées dès le point d'entrée des données. Consultez [Algorithmes et sources](../development/validation.md) pour trouver les articles, le code des auteurs et la portée de l'implémentation de ce paquet.

## Lorsqu'il n'y a pas d'étiquettes de classe

Le clustering par c-moyennes évidentielles (ECM) permet d'affecter un échantillon à un ensemble formé de plusieurs grappes. Plaçons deux centres initiaux en 0 et en 2 ; l'échantillon intermédiaire 1 se trouve exactement sur la moyenne des deux centres.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

Dans cet exemple, toute la masse de l'échantillon est sur l'élément focal composé. La première colonne correspond à l'ensemble vide, qui représente la part de valeur aberrante. Plus `delta` est grand, plus le coût d'attribuer de la masse à l'ensemble vide est élevé. L'ECM sur l'ensemble des parties complet stocke `2**nombre de grappes` valeurs par échantillon, ce qui convient à un petit nombre de grappes. Sur des données réelles, il faut comparer plusieurs centres initiaux et juger le résultat à l'aide de `objective` et `converged`.
