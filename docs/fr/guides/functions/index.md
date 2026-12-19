# Trouver les fonctions par tâche

[`dstz` API](../../api/index.md)

Trouvez la tâche souhaitée dans la colonne de gauche, puis ouvrez-la pour voir comment préparer les données, choisir les options et lire le résultat. Si vous connaissez déjà le nom d'une fonction, suivez le lien API dans la colonne de droite.

Chaque exemple s'exécute de manière autonome. `>>>` et `...` sont les invites d'entrée Python, et les lignes sans invite sont la sortie attendue. Pour exécuter un exemple dans un script, copiez uniquement le code après les invites et conservez l'indentation des lignes de continuation.

Dans l'API, commencez par la signature et le tableau `Parameters`. `required` marque les arguments que vous devez passer ; les autres peuvent être omis et prennent alors la valeur de la colonne `Default`. `Returns` décrit chaque élément retourné, `Raises` liste les conditions d'erreur et `References` renvoie à l'article ou à la source. Utilisez « Voir l'utilisation » pour revenir à l'exemple.

- [Regroupement évidentiel](clustering.md) · `dstz.clustering`
- [Représenter les preuves](core/index.md) · `dstz.core`
- [Entraîner des modèles de classification et de régression](edl.md) · `dstz.edl`
- [Construire des éléments focaux](element/index.md) · `dstz.element`
- [Calculer les masses à partir des distances aux prototypes](enn.md) · `dstz.enn`
- [Combiner les preuves et effectuer l'inférence](evpiece/index.md) · `dstz.evpiece`
- [Calcul numérique](math/index.md) · `dstz.math`
- [Enregistrer et charger des preuves](serialization.md) · `dstz.serialization`
- [Tracer les distributions de preuves](visualization.md) · `dstz.visualization`

## Regroupement évidentiel

| Tâche | API |
| --- | --- |
| [Trouver un échantillon situé exactement entre deux centres d'amas][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Vérifier l'affectation du regroupement avec deux centres connus][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Définir et comparer les éléments focaux

| Tâche | API |
| --- | --- |
| [Choisir les champs d'identité d'un élément focal personnalisé][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Vérifier qu'une sous-classe a bien exécuté l'initialisation de la classe de base][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Confirmer quels champs d'identité la sous-classe déclare][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Déterminer si deux enregistrements peuvent partager un élément focal][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Vérifier les clés de dictionnaire dans différents ordres de saisie][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Distinguer un ensemble de candidats d'une liste ordonnée de candidats][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Enregistrer un classement existant comme élément focal de permutation][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Diagnostiquer pourquoi des informations supplémentaires n'affectent pas la déduplication][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Afficher une étiquette météo dans une légende][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Reconnaître l'ordre d'une permutation dans la sortie de débogage][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Compter combien de candidats contient un élément focal ensembliste][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Lire les étiquettes d'une permutation une à une dans leur ordre d'origine][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Compter les atomes distincts couverts par des étiquettes][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Construire et mettre à jour les fonctions de masse

| Tâche | API |
| --- | --- |
| [Enregistrer la masse d'une catégorie unique et d'un groupe candidat][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Construire une distribution d'evidence à partir d'un mappage existant][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Écrire ou mettre à jour un poids existant une entrée à la fois][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Rechercher le poids d'un enregistrement existant par étiquette][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Entraîner des modèles de classification et de régression

| Tâche | API |
| --- | --- |
| [Distinguer les probabilités de classification de l'évidence qui soutient directement chaque classe][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Calculer l'écart type de prédiction pour une observation unique][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Convertir l'évidence d'une tête de classification en probabilités prédites][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Confier un résultat de classification météorologique aux règles de fusion d'évidences][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Fusionner l'évidence du même échantillon obtenue sous différentes vues][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Vérifier la perte de classification avec un échantillon d'évidence nulle][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Vérifier la somme des termes de perte dans un entraînement multi-vues][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Transformer les scores bruts d'une tête de régression en paramètres valides][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Diagnostiquer l'ordre des colonnes et les valeurs des paramètres de régression][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Examiner séparément l'incertitude du bruit d'observation et celle de la moyenne][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Vérifier la perte lorsque la prédiction de régression atteint la cible][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Encoder et reconstruire des permutations avec des matrices d'adjacence

| Tâche | API |
| --- | --- |
| [Vérifier les labels d'une permutation][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Enregistrer un classement partiel dans un cadre fixe][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Lire les entrées brutes d'une matrice discrète][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Restaurer un classement à partir d'une matrice d'adjacence][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Écarter les encodages de permutation invalides][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Supprimer des candidats au milieu d'un classement][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Distinguer l'égalité des membres de l'égalité de l'ordre][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Décider quel classement les candidats communs reprennent][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Générer des ensembles et des sous-ensembles

| Tâche | API |
| --- | --- |
| [Fusionner les enregistrements d'un scalaire et d'un singleton][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Dépanner des membres de sous-ensembles emballés deux fois][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Distinguer les candidats encore à départager des événements simultanés][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Construire la table de vérité ternaire complète][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Vérifier combien d'états contient chaque élément focal de la distribution d'entropie maximale][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Préparer des étiquettes alphabétiques pour un petit calcul à la main][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [Lister les événements candidats, ensemble vide compris][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Construire et fusionner des graphes orientés

| Tâche | API |
| --- | --- |
| [Consigner par des arêtes orientées les relations entre candidats][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Vérifier que les sommets sans arête sont conservés][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Transformer des étapes d'opération en dépendances entre étapes adjacentes][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Comparer deux jugements de deux graphes sur un même sommet][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Trouver les directions concordantes de deux processus][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Rassembler les étapes apparues dans plusieurs relevés][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Préserver l'ordre des candidats

| Tâche | API |
| --- | --- |
| [Vérifier l'ordre des étiquettes avant le développement des permutations][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [Lister tous les classements non vides de deux candidats][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Filtrer les candidats communs dans l'ordre de la liste principale][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Fusionner deux classements et repérer les ex æquo][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Retrouver les résultats multiples produits par des positions ex æquo][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Calculer les masses à partir des distances aux prototypes

| Tâche | API |
| --- | --- |
| [Voir la masse de l'ensemble complet lorsque les opinions des prototypes se contredisent][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Inférer des distributions de grades avec une base de règles de croyance

| Tâche | API |
| --- | --- |
| [Convertir une valeur mesurée en degrés de correspondance pour chaque niveau][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Vérifier quelles règles sont activées par l'entrée courante][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Inférer une distribution de niveaux à partir de plusieurs règles de croyance][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Représenter et combiner des preuves continues avec des intervalles

| Tâche | API |
| --- | --- |
| [Vérifier le type des données d'intervalle][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Décrire une plage de mesure par la distribution des extrémités][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Régler la précision d'intégration d'une densité lisse][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Intégrer une extrémité unique][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Distinguer densité et masse d'intervalle][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Vérifier la densité aux nœuds d'intégration][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Traiter un petit intervalle éloigné de zéro][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Calculer la masse entièrement contenue dans la plage visée][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Calculer la masse ayant au moins un point commun avec la requête][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Interroger la masse qui contient tout l'intervalle visé][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Intégrer l'extrémité gauche de l'intersection][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Vérifier la masse d'un intervalle de requête étroit][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Vérifier la densité locale après plusieurs fusions][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Vérifier la proportion de conflit après fusion][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Vérifier une requête ponctuelle][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Prendre des décisions à partir des preuves

| Tâche | API |
| --- | --- |
| [Décider s'il faut rejeter parmi des candidats ex æquo][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Restaurer une évidence ensembliste imbriquée à partir de probabilités de classification][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Traiter les sources en double

| Tâche | API |
| --- | --- |
| [Extraire les facteurs de support simple d'une seule preuve][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Restaurer l'affectation de masse d'origine à partir des poids enregistrés][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Fusionner des rapports qui peuvent citer plusieurs fois la même observation][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Combiner des preuves d'ensembles, de permutations et de graphes

| Tâche | API |
| --- | --- |
| [Combiner deux rapports avec une opération d'ensemble personnalisée][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Déduire le conflit d'un résultat de combinaison et redistribuer la masse][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Décider sur la partie compatible de deux rapports indépendants][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Conserver les classes possibles soutenues par au moins une source][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Conserver la part de contradiction lors de la combinaison de rapports][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Extraire la structure soutenue conjointement par deux graphes de relations][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Filtrer selon le premier classement les options communes aux deux côtés][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Filtrer les options avec une ancienne liste tout en conservant le nouveau classement][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Traiter les options dont les ordres se contredisent dans deux classements][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Utiliser des opérateurs de motifs pour fusionner des preuves et inférer des classements

| Tâche | API |
| --- | --- |
| [Distinguer un graphe sans arête d'un graphe vide][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Exclure les événements de masse nulle avant la fusion ou la décision][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Fusionner un groupe de rapports dans l'ordre des sources][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Choisir une règle de décision pour un même résultat fusionné][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Trouver quels candidats une observation peut distinguer][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Transformer plusieurs jeux de scores en un ordre partiel porteur de masse][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Trouver la dernière étape des plus longs chemins ex æquo][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Supprimer les raccourcis qui sautent des éléments intermédiaires][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Fusionner des classements qui divergent en direction][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Extraire les ordres locaux soutenus par la preuve][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Convertir entre cadres

| Tâche | API |
| --- | --- |
| [Unifier l'écriture des éléments focaux singletons avant une transformation][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Vérifier qu'une catégorie fine n'a qu'un seul rattachement][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Projeter un rapport de classification grossière sur un catalogue fin][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Vérifier quelles sous-classes contient un élément focal grossier une fois développé][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Regrouper des prédictions fines en preuve sur les grandes classes][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Compléter un rapport monovariable par la dimension inconnue][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Extraire la preuve d'une colonne à partir d'un enregistrement joint à deux colonnes][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Vérifier que la projection de plusieurs lignes dédoublonne correctement][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Comparer et gérer les conflits

| Tâche | API |
| --- | --- |
| [Vérifier le format d'une évidence à monde fermé avant fusion][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Vérifier si deux sources sont entièrement mutuellement exclusives][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Renvoyer les jugements inconciliables sur tous les candidats][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Restreindre le désaccord aux candidats en conflit][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Répartir le conflit de deux rapports selon leurs soutiens d'origine][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Traiter en une fois plusieurs rapports de classification contradictoires][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Ajuster le poids de l'intersection et de l'union selon l'ampleur du conflit][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Établir une référence par moyenne équipondérée de plusieurs rapports de classification][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Mesurer l'écart entre deux rapports contenant des classes composées][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Restreindre l'ensemble des candidats à l'aide d'une condition confirmée][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Prédire le pas de temps suivant

| Tâche | API |
| --- | --- |
| [Prédire le pas suivant lorsque l'état courant est incertain][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Inférer des distributions marginales à partir de relations multivariées

| Tâche | API |
| --- | --- |
| [Contrôler les noms de colonnes avant de joindre des tables][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Fusionner plusieurs chemins menant à une même relation][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Aligner les colonnes communes de deux rapports de capteurs][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Trouver la raison de l'absence de lignes appariées dans les colonnes de même nom][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Vérifier la masse compatible après élimination de la dernière colonne][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Inférer l'état de la chaussée à partir de la relation temps-chaussée][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Calculer le support et les classements pour les preuves de permutation

| Tâche | API |
| --- | --- |
| [S'assurer qu'une distribution peut servir aux calculs de probabilité][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Additionner la masse des groupes de candidats en ignorant l'ordre][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Quantifier l'effet d'une inversion sur un classement][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Comparer l'ordre des deux côtés et vérifier la masse de conflit][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Estimer une distribution de classement à partir de plusieurs notations][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Fusionner des sources de scores aux couvertures différentes][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Vérifier la part attribuée à chaque rang][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Obtenir des probabilités par candidat à partir de classements inverses][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Générer ou échantillonner des preuves à partir d'observations

| Tâche | API |
| --- | --- |
| [Vérifier les valeurs de vraisemblance d'une table externe][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Trouver quelles hypothèses doivent être tirées au hasard][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Dériver la masse des ensembles à partir des vraisemblances conditionnelles d'une observation][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Vérifier que les candidats d'échantillonnage correspondent aux poids][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Préparer une source aléatoire indépendante pour une expérience d'échantillonnage][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Tirer directement des échantillons valides quand les événements non vides sont rares][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Générer un lot d'échantillons d'éléments focaux aux proportions cibles][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Vérifier la contribution de chaque occurrence dans l'échantillonnage conditionnel][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Estimer par un nombre fini de tirages l'intersection de deux rapports][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Conserver la masse indéterminée à partir de peu d'observations][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Remise (discounting) et conversion en probabilité

| Tâche | API |
| --- | --- |
| [Répartir le support d'événements composés entre les catégories individuelles][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Organiser les catégories apparues dans les rapports existants][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Réduire le support d'un singleton selon la confiance accordée à la source][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [Voir quel support compatible reçoit chaque catégorie][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Répartir la probabilité proportionnellement au support compatible de chaque catégorie][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Comparer les poids transformés d'éléments focaux de tailles différentes][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Calculer la plausibilité d'une proposition à partir d'enregistrements ternaires][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Changer de backend de tableaux

| Tâche | API |
| --- | --- |
| [Confirmer quelle bibliothèque utiliseront les calculs suivants][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Changer de backend uniquement pour un calcul][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Écrire le même calcul de tableaux pour plusieurs backends][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Placer les données d'entrée sur l'appareil du modèle][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Préparer une matrice de base fixe pour les règles de transformation][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Calculer la fonction log-gamma dans les pertes évidentielles][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Repérer les nombres non positifs avant de prendre le logarithme][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Calculer les bornes de croyance et de plausibilité

| Tâche | API |
| --- | --- |
| [Estimer la borne supérieure de soutien que peut recevoir une classe candidate][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Trouver la preuve qui laisse survivre plusieurs classes candidates à la fois][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Vérifier le soutien explicite déjà reçu par une classe unique][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Construire des matrices de transformation

| Tâche | API |
| --- | --- |
| [Étendre la transformation d'un atome au cadre entier][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [Voir quelles masses s'additionnent lors de la conjonction][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Vérifier si les sommes sur les sous-ensembles utilisées pour la disjonction incluent l'ensemble vide][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Combiner et rétracter des preuves avec des matrices

| Tâche | API |
| --- | --- |
| [Diagnostiquer les composantes nulles d'une combinaison inverse][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Déterminer si un résultat d'inversion peut servir d'allocation de masse][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Vérifier la transformée choisie par une règle de combinaison][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Vérifier une règle de combinaison avec une matrice personnalisée][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Conserver le désaccord entre deux appareils][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Retirer un appareil d'un résultat conjonctif][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Regrouper les candidats soutenus par au moins un appareil][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Restaurer l'autre pièce d'évidence à partir d'une union de candidats][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Trouver les atomes par indice

| Tâche | API |
| --- | --- |
| [Restaurer un indice de vecteur en candidats][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Calculer et inverser les spectres de Fourier et de Walsh–Hadamard

| Tâche | API |
| --- | --- |
| [Examiner la réponse d'une preuve à plusieurs fréquences][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Restaurer la masse de chaque élément focal à partir d'échantillons complexes][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Calculer en une fois toutes les fréquences composées de zéro et π][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Traiter les vecteurs de masse par lots

| Tâche | API |
| --- | --- |
| [Convertir un dictionnaire d'éléments focaux en vecteur calculable par lots][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Lire les éléments focaux d'un échantillon dans un calcul par lots][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Calculer les bornes inférieure et supérieure du support d'un candidat][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Additionner par lots sans construire de grande matrice][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Fusionner en une fois les vecteurs de masses produits par deux lots de modèles][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Construire des distributions à entropie maximale

| Tâche | API |
| --- | --- |
| [Construire une référence d'entropie maximale avec une règle d'événements personnalisée][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Calculer la borne supérieure de l'entropie de Deng pour un cadre de petite taille][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Établir une référence d'entropie maximale pour des événements ordonnés][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Calculer l'entropie, le contenu informationnel et les moments

| Tâche | API |
| --- | --- |
| [Calculer la moyenne pondérée du carré du contenu informationnel][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Mesurer l'incertitude tant que les classes candidates ne sont pas distinguées][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Vérifier le domaine d'entrée de l'entropie maximale][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Calculer directement l'entropie de Deng maximale à partir du nombre d'atomes][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Repérer les entrées de masse nulle ignorées lors du calcul d'entropie][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Comparer la dispersion de la masse entre éléments focaux][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Quantifier combien de choix chaque preuve laisse encore][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Vérifier le nombre d'états internes d'un élément focal de permutation][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Évaluer l'incertitude dans une preuve d'ordre][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Calculer la borne supérieure d'entropie en conservant l'ordre des permutations][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Vérifier à quel point le contenu informationnel des différents éléments focaux diffère][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Comparer le contenu informationnel d'un événement singleton et d'un événement ordonné][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Repérer les éléments focaux de contenu informationnel supérieur à la moyenne de la distribution][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Enregistrer et charger des preuves

| Tâche | API |
| --- | --- |
| [Restaurer une étiquette composée utilisable comme clé de dictionnaire][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Vérifier la représentation d'un élément focal non ordonné avant l'écriture][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Enregistrer une distribution vide sous forme de texte lisible][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Détecter les noms de champs répétés pendant l'analyse][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Restaurer des membres d'ensemble à partir de tableaux imbriqués][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Lire une évidence externe et vérifier le poids d'une entrée][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Tracer les distributions de preuves

| Tâche | API |
| --- | --- |
| [Vérifier le sens du classement et les liaisons dans un graphe][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Comparer l'intervalle et la probabilité de décision d'un jugement météo][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
