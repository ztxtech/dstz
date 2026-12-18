# Find functions by task

[`dstz` API](../../api/index.md)

Find the task you want in the left column, then open it to see how to prepare the data, choose options, and read the result. If you already know a function name, follow the API link in the right column.

Each example runs on its own. `>>>` and `...` are Python input prompts, and lines without a prompt are expected output. To run an example in a script, copy only the code after the prompts and preserve indentation on continuation lines.

In the API, start with the signature and the `Parameters` table. `required` marks arguments you must pass; the others can be omitted and then use the value in the `Default` column. `Returns` describes each returned item, `Raises` lists error conditions, and `References` points to the paper or source. Use “View usage” to return to the example.

- [Evidential clustering](clustering.md) · `dstz.clustering`
- [Represent evidence](core/index.md) · `dstz.core`
- [Train classification and regression models](edl.md) · `dstz.edl`
- [Construct focal elements](element/index.md) · `dstz.element`
- [Compute masses from prototype distances](enn.md) · `dstz.enn`
- [Combine evidence and perform inference](evpiece/index.md) · `dstz.evpiece`
- [Numerical computation](math/index.md) · `dstz.math`
- [Save and load evidence](serialization.md) · `dstz.serialization`
- [Plot evidence distributions](visualization.md) · `dstz.visualization`

## Evidential clustering

| Task | API |
| --- | --- |
| [Find samples that fall exactly between two cluster centers][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Check clustering assignments with two known centers][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Define and compare focal elements

| Task | API |
| --- | --- |
| [Choose identity fields for a custom focal element][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Check that a subclass has completed base-class initialization][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Confirm which identity fields a subclass declares][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Determine whether two records can share a focal element][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Check dictionary keys under different input orders][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Distinguish a candidate set from an ordered candidate list][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Save an existing ranking as a permutation focal element][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Diagnose why extra information does not affect deduplication][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Display a single weather label in a legend][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Identify permutation order in debugging output][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Count how many candidates a set-valued focal element contains][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Read permutation labels one by one in their original order][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Count distinct atoms covered by labels][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Build and update mass functions

| Task | API |
| --- | --- |
| [Record the mass of a single category and a candidate group][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Build an evidence distribution from an existing mapping][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Write or update an existing weight one entry at a time][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Look up the weight of an existing record by label][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Train classification and regression models

| Task | API |
| --- | --- |
| [Distinguish classification probabilities from evidence that directly supports each class][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Compute the predictive standard deviation for a single observation][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Convert evidence from a classification head into predicted probabilities][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Pass a weather classification result to an evidence combination rule][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Merge evidence for the same sample across views][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Check the classification loss with a zero-evidence sample][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Verify the total loss across terms in multi-view training][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Turn the raw scores of a regression head into valid parameters][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Diagnose column order and value errors in regression parameters][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Inspect observation noise and mean uncertainty separately][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Check the regression loss when the prediction hits the target][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Encode and recover permutations with adjacency matrices

| Task | API |
| --- | --- |
| [Check labels in a permutation][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Record a partial ranking in a fixed frame][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Read raw entries of a discrete matrix][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Restore a ranking from an adjacency matrix][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Filter out invalid permutation encodings][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Delete candidates in the middle of a ranking][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Distinguish same membership from same order][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Decide which ranking the common candidates should follow][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Generate sets and subsets

| Task | API |
| --- | --- |
| [Merge records that use scalars and singleton sets interchangeably][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Diagnose repeated wrapping of subset members][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Distinguish candidates still to be resolved from events that hold simultaneously][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Construct a complete ternary truth table][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Check how many states each focal element contains in the maximum-entropy distribution][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Prepare letter labels for small hand calculations][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [List candidate events including the empty set][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Build and merge directed graphs

| Task | API |
| --- | --- |
| [Record relations between candidates with directed edges][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Check whether vertices without edges are preserved][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Turn operational steps into adjacent dependencies][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Compare different judgments for the same vertex in two graphs][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Find directions that agree in two workflows][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Collect steps appearing in multiple records][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Preserve candidate order

| Task | API |
| --- | --- |
| [Check the label order before expanding permutations][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [List all nonempty rankings of two candidates][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Filter common candidates in the order of the master list][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Merge two rankings and identify ties][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Trace the multiple results produced by tied positions][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Compute masses from prototype distances

| Task | API |
| --- | --- |
| [Inspect the full-set mass when prototype opinions disagree][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Infer grade distributions with a belief rule base

| Task | API |
| --- | --- |
| [Convert a measured value into matching degrees for each level][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Inspect which rules are activated by the current input][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Infer a grade distribution from multiple belief rules][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Represent and combine continuous evidence with intervals

| Task | API |
| --- | --- |
| [Check interval data types][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Describe a measurement range with an endpoint distribution][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Adjust the integration accuracy of a smooth density][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Integrate over one endpoint][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Distinguish density from interval mass][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Check the density at integration nodes][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Handle small intervals far from zero][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Compute mass wholly inside the target range][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Compute mass sharing at least one point with the query][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Query the mass that contains the entire target interval][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Integrate over the left endpoint of the intersection][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Verify the mass of a narrow query interval][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Verify local density after repeated fusion][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Check the conflict proportion after fusion][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Check a singleton query][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Make decisions from evidence

| Task | API |
| --- | --- |
| [Decide whether to reject among tied candidates][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Recover nested set evidence from classification probabilities][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Handle duplicate sources

| Task | API |
| --- | --- |
| [Extract simple support factors from a single body of evidence][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Restore the original mass assignment from saved weights][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Combine reports that may cite the same observation more than once][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Combine set, permutation, and graph evidence

| Task | API |
| --- | --- |
| [Combine two reports with a custom set operation][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Remove conflict from a combination result and redistribute the mass][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Make decisions on the compatible part of two independent reports][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Keep possible classes supported by at least one source][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Keep the share of contradiction when combining reports][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Extract structure supported by two relational graphs][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Filter the options shared by both sides using the first ranking][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Filter options with an old list while keeping the new ranking][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Handle options whose orders contradict each other in two rankings][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Use pattern operators to fuse evidence and infer rankings

| Task | API |
| --- | --- |
| [Distinguish a graph with no edges from an empty graph][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Exclude zero-mass events before fusion or decision][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Fuse a group of reports in source order][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Choose a decision rule for the same fused result][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Find out which candidates an observation can distinguish][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Turn several sets of scores into a mass-bearing partial order][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Find the last step of tied longest paths][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Remove shortcuts that jump across intermediate items][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Merge rankings that disagree in direction][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Extract the local orders supported by evidence][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Convert between frames

| Task | API |
| --- | --- |
| [Unify the notation of singleton focal elements before a transformation][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Check that each fine category has exactly one owner][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Map coarse-category reports to a fine-category catalog][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Check which subclasses are included when a coarse focal element is expanded][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Summarize fine-category predictions into broad-category evidence][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Add an unknown second dimension to a univariate report][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Extract one column of evidence from a two-column joint record][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Check whether projecting multiple rows removes duplicates correctly][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Compare and handle conflict

| Task | API |
| --- | --- |
| [Check the format of closed-world evidence before fusion][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Check whether two sources are completely mutually exclusive][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Return irreconcilable judgments to all candidates][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Confine disagreement to the candidates involved in the conflict][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Return the conflict of two reports according to their original support][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Process multiple conflicting classification reports at once][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Adjust the weights of intersection and union according to conflict][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Establish an equal-weight average baseline for multiple classification reports][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Measure the difference between two reports that contain composite classes][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Narrow the candidate set with a confirmed condition][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Predict the next time step

| Task | API |
| --- | --- |
| [Predict the next step when the current state is uncertain][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Infer marginal distributions from multivariate relationships

| Task | API |
| --- | --- |
| [Verify variable column names before joining tables][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Combine multiple paths leading to the same relation][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Align shared columns of two sensor reports][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Find why shared columns have no matching rows][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Check consistent mass after eliminating the last column][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Infer road condition from weather and road-surface relations][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Compute support and rankings for permutation evidence

| Task | API |
| --- | --- |
| [Verify that a distribution can be used for probability calculations][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Sum the mass of candidate groups after ignoring order][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Quantify the effect of an inversion on a ranking][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Compare the orders on both sides and check the conflict mass][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Estimate a ranking distribution from multiple rounds of scores][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Combine score sources with different coverage][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Check the proportion assigned to each rank][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Obtain candidate probabilities from opposing rankings][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Generate or sample evidence from observations

| Task | API |
| --- | --- |
| [Check likelihood values in an external table][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Find which hypotheses need to be drawn randomly][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Derive set masses from the conditional likelihoods of an observation][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Check that sampling candidates correspond to weights][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Prepare an independent random source for a sampling experiment][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Draw valid samples directly when non-empty events are rare][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Generate a batch of focal-element samples at target proportions][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Check the contribution of each hit in conditional sampling][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Estimate the intersection of two reports from a finite number of samples][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Keep undetermined mass from a small number of observations][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Discounting and probability conversion

| Task | API |
| --- | --- |
| [Distribute support for compound events to individual categories][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Organize the categories that have appeared in existing reports][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Reduce singleton support according to how trustworthy the source is][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [See how much compatible support each category receives][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Allocate probability in proportion to each category's compatible support][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Compare the transformed weights of focal elements of different sizes][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Compute the plausibility of a proposition from ternary records][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Switch array backends

| Task | API |
| --- | --- |
| [Confirm which library upcoming computations will use][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Switch backends only for one computation][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Write the same array operations for multiple backends][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Put input data on the device where the model resides][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Prepare a fixed basis matrix for transformation rules][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Compute the log-gamma function in evidential losses][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Check for non-positive numbers before taking a logarithm][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Compute belief and plausibility bounds

| Task | API |
| --- | --- |
| [Estimate the upper bound on support a candidate class can receive][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Find evidence that still permits several candidate classes simultaneously][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Verify the explicit support already received by a single class][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Construct transformation matrices

| Task | API |
| --- | --- |
| [Extend the transform for one atom to the entire frame][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [See which masses get added together under conjunction][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Check whether subset sums used for disjunction include the empty set][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Combine and retract evidence with matrices

| Task | API |
| --- | --- |
| [Troubleshoot zero components in inverse combination][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Determine whether an inversion result is a valid mass assignment][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Check which transform a combination rule uses][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Verify a combination rule with a custom matrix][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Retain disagreement between two devices][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Retract a device from a conjunctive result][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Aggregate candidates supported by at least one device][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Recover the other piece of evidence from a union of candidates][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Find atoms by index

| Task | API |
| --- | --- |
| [Decode a vector index into candidate items][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Compute and invert Fourier and Walsh–Hadamard spectra

| Task | API |
| --- | --- |
| [Inspect the response of one piece of evidence at multiple frequency points][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Recover the mass of each focal element from complex samples][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Compute all frequency points made of zero and π at once][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Process mass vectors in batches

| Task | API |
| --- | --- |
| [Convert a focal-element dictionary into a vector suitable for batch computation][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Read the focal elements of one sample from a batch operation][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Compute lower and upper bounds of support for one candidate][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Batch-sum without constructing a large matrix][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Combine mass vectors from two batches of models at once][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Construct maximum-entropy distributions

| Task | API |
| --- | --- |
| [Build a maximum-entropy baseline under custom event rules][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Compute the Deng entropy upper bound for a small frame of discernment][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Establish a maximum-entropy reference for events with an order][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Compute entropy, information content, and moments

| Task | API |
| --- | --- |
| [Compute the weighted mean of squared information content][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Measure uncertainty before candidate classes are distinguished][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Check the input range for maximum entropy][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Compute maximum Deng entropy directly from the number of atoms][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Inspect zero-mass entries skipped during entropy calculations][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Compare how dispersed mass is among focal elements][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Quantify how many choices each evidence item still leaves][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Verify the internal state count of a permutation focal element][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Assess uncertainty in ordering evidence][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Compute the entropy upper bound while preserving permutation order][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Check how widely the information content of different focal elements varies][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Compare the information content of singleton and ordered events][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Find focal elements whose information content exceeds the distribution mean][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Save and load evidence

| Task | API |
| --- | --- |
| [Restore composite labels usable as dictionary keys][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Inspect the representation of unordered focal elements before writing][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Save an empty distribution as readable text][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Detect duplicate field names during parsing][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Restore nested arrays as set members][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Read external evidence and verify an individual weight][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Plot evidence distributions

| Task | API |
| --- | --- |
| [Check ranking direction and connections in a graph][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Compare the interval and decision probability of a weather judgment][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
