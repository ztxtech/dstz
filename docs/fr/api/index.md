# Index de l'API

::: dstz
    options:
      show_source: false
      extra:
        submodules: |
          | Membre direct | Type | Objet |
          | --- | --- | --- |
          | [`dstz.clustering`](clustering.md) | Module | Regroupement par c-moyennes évidentielles sur l'ensemble des parties complet. |
          | [`dstz.core`](core/index.md) | Sous-paquet | Représenter les éléments focaux avec `Element` et enregistrer avec `Evidence` la masse attribuée à chaque élément focal. |
          | [`dstz.edl`](edl.md) | Module | Sorties de classification et de régression, pertes par échantillon et conversion DST pour l'apprentissage profond évidentiel. |
          | [`dstz.element`](element/index.md) | Sous-paquet | Représente les éléments focaux par des ensembles, des permutations ou des graphes orientés, et les compare et les combine selon leurs règles respectives. |
          | [`dstz.enn`](enn.md) | Module | Calcule un support à partir de la distance entre chaque échantillon et chaque prototype, puis le fusionne en une affectation de masse. |
          | [`dstz.evpiece`](evpiece/index.md) | Sous-paquet | Opérations de combinaison, décomposition, transformation et échantillonnage organisées selon la sémantique de l'evidence. |
          | [`dstz.math`](math/index.md) | Sous-paquet | Interroge le support des événements, transforme des vecteurs de masse par lots, calcule entropie et information, et sélectionne le backend numérique. |
          | [`dstz.serialization`](serialization.md) | Module | Texte JSON versionné d'évidences creuses. |
          | [`dstz.visualization`](visualization.md) | Module | Affiche les intervalles de croyance d'une preuve ensembliste ainsi que la structure des éléments focaux permutation et graphe. |
