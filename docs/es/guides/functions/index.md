# Buscar funciones por tarea

[`dstz` API](../../api/index.md)

Busque la tarea que desea en la columna izquierda y ábrala para ver cómo preparar los datos, elegir opciones y leer el resultado. Si ya conoce el nombre de una función, siga el enlace a la API de la columna derecha.

Cada ejemplo se ejecuta por sí solo. `>>>` y `...` son los indicadores de entrada de Python, y las líneas sin indicador son la salida esperada. Para ejecutar un ejemplo en un script, copie solo el código que sigue a los indicadores y conserve la sangría en las líneas de continuación.

En la API, empiece por la firma y la tabla `Parámetros`. `obligatorio` marca los argumentos que debe pasar; los demás pueden omitirse y usan el valor de la columna `Predeterminado`. `Devuelve` describe cada elemento devuelto, `Excepciones` enumera las condiciones de error y `Referencias` señala el artículo o la fuente. Use «Ver uso» para volver al ejemplo.

- [Agrupamiento evidencial](clustering.md) · `dstz.clustering`
- [Representar la evidencia](core/index.md) · `dstz.core`
- [Entrenar modelos de clasificación y regresión](edl.md) · `dstz.edl`
- [Construir elementos focales](element/index.md) · `dstz.element`
- [Calcular masas a partir de distancias a prototipos](enn.md) · `dstz.enn`
- [Combinar evidencia y realizar inferencias](evpiece/index.md) · `dstz.evpiece`
- [Cálculo numérico](math/index.md) · `dstz.math`
- [Guardar y cargar evidencia](serialization.md) · `dstz.serialization`
- [Graficar distribuciones de evidencia](visualization.md) · `dstz.visualization`

## Agrupamiento evidencial

| Tarea | API |
| --- | --- |
| [Encontrar muestras situadas exactamente entre dos centros de conglomerado][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Comprobar las asignaciones de agrupamiento con dos centros conocidos][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Definir y comparar elementos focales

| Tarea | API |
| --- | --- |
| [Elegir campos de identidad para un elemento focal personalizado][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Comprobar si una subclase completó la inicialización de la clase base][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Confirmar qué campos de identificación declara una subclase][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Decidir si dos registros pueden compartir un elemento focal][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Verificar claves de diccionario con distinto orden de entrada][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Distinguir un conjunto de candidatos de una lista ordenada de candidatos][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Guardar una clasificación existente como elemento focal de permutación][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Depurar por qué la información adicional no afecta a la deduplicación][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Mostrar una sola etiqueta de clima en la leyenda][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Reconocer el orden de una permutación en la salida de depuración][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Contar cuántos candidatos contiene un elemento focal de conjunto][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Leer etiquetas de permutación una a una en el orden original][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Contar los átomos distintos que cubren las etiquetas][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Construir y actualizar funciones de masa

| Tarea | API |
| --- | --- |
| [Registrar la masa de una categoría individual y de un grupo candidato][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Construir una distribución de evidencia a partir de una asignación existente][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Escribir o actualizar pesos existentes uno a uno][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Buscar el peso de un registro existente por etiqueta][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Entrenar modelos de clasificación y regresión

| Tarea | API |
| --- | --- |
| [Distinguir las probabilidades de clasificación de la evidencia que apoya directamente a cada clase][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Calcular la desviación estándar predictiva de una observación individual][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Convertir la evidencia de la cabeza de clasificación en probabilidades previstas][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Entregar el resultado de una clasificación del tiempo a una regla de fusión de evidencia][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Combinar la evidencia de las distintas vistas de una misma muestra][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Comprobar la pérdida de clasificación con muestras de evidencia cero][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Comprobar la suma de las pérdidas de un entrenamiento con varias vistas][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Convertir las puntuaciones brutas de la cabeza de regresión en parámetros válidos][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Diagnosticar el orden de columnas y los valores incorrectos de los parámetros de regresión][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Ver por separado la incertidumbre del ruido de observación y la de la media][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Comprobar la pérdida cuando la predicción de regresión coincide con el objetivo][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Codificar y recuperar permutaciones con matrices de adyacencia

| Tarea | API |
| --- | --- |
| [Comprobar las etiquetas de una permutación][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Registrar una ordenación parcial en un marco fijo][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Leer las entradas brutas de una matriz discreta][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Restaurar una ordenación a partir de una matriz de adyacencia][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Filtrar codificaciones de permutación no válidas][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Eliminar candidatos intermedios de una ordenación][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Distinguir misma pertenencia de mismo orden][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Decidir qué ordenación siguen los candidatos comunes][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Generar conjuntos y subconjuntos

| Tarea | API |
| --- | --- |
| [Unificar registros que usan escalares y conjuntos unitarios][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Diagnosticar el envoltorio repetido de los miembros de un subconjunto][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Distinguir candidatos pendientes de resolver de eventos que se cumplen a la vez][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Construir una tabla de verdad ternaria completa][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Comprobar cuántos estados contiene cada elemento focal en la distribución de máxima entropía][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Preparar etiquetas de letras para cálculos manuales pequeños][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [Enumerar los eventos candidatos, incluido el conjunto vacío][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Construir y fusionar grafos dirigidos

| Tarea | API |
| --- | --- |
| [Registrar relaciones entre candidatos con aristas dirigidas][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Comprobar si se conservan los vértices sin aristas][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Convertir pasos de operación en dependencias adyacentes][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Comparar juicios distintos sobre un mismo vértice en dos grafos][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Encontrar direcciones coincidentes en dos flujos de trabajo][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Reunir los pasos que aparecen en varios registros][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Conservar el orden de los candidatos

| Tarea | API |
| --- | --- |
| [Comprobar el orden de las etiquetas antes de expandir las permutaciones][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [Enumerar todas las clasificaciones no vacías de dos candidatos][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Filtrar los candidatos comunes según el orden de la lista principal][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Combinar dos clasificaciones e identificar elementos empatados][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Rastrear los múltiples resultados que produce un empate de posición][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Calcular masas a partir de distancias a prototipos

| Tarea | API |
| --- | --- |
| [Ver la masa del conjunto completo cuando las opiniones de los prototipos se oponen][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Inferir distribuciones de grados con una base de reglas de creencia

| Tarea | API |
| --- | --- |
| [Convertir un valor medido en grados de coincidencia para cada nivel][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Comprobar qué reglas activa la entrada actual][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Inferir una distribución de grados a partir de varias reglas de creencia][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Representar y combinar evidencia continua con intervalos

| Tarea | API |
| --- | --- |
| [Comprobar los tipos de los datos del intervalo][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Describir un rango de medición con una distribución de extremos][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Ajustar la precisión de integración de una densidad suave][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Integrar sobre un solo extremo][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Distinguir la densidad de la masa del intervalo][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Comprobar la densidad en los nodos de integración][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Tratar intervalos pequeños alejados de cero][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Calcular la masa totalmente contenida en el rango objetivo][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Calcular la masa que comparte al menos un punto con la consulta][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Consultar la masa que contiene todo el intervalo objetivo][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Integrar sobre el extremo izquierdo de la intersección][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Comprobar la masa de un intervalo de consulta estrecho][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Comprobar la densidad local tras fusiones repetidas][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Comprobar la proporción de conflicto tras la fusión][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Comprobar una consulta de un solo punto][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Tomar decisiones a partir de la evidencia

| Tarea | API |
| --- | --- |
| [Decidir si se debe rechazar entre candidatos empatados][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Recuperar evidencia de conjuntos anidados a partir de probabilidades de clasificación][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Manejar fuentes duplicadas

| Tarea | API |
| --- | --- |
| [Extraer factores de apoyo simple de una sola pieza de evidencia][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Restaurar la asignación de masa original a partir de pesos guardados][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Combinar informes que pueden citar la misma observación más de una vez][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Combinar evidencia de conjuntos, permutaciones y grafos

| Tarea | API |
| --- | --- |
| [Combinar dos informes con una operación de conjuntos personalizada][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Restar el conflicto de un resultado de combinación y redistribuir la masa][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Decidir sobre la parte compatible de dos informes independientes][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Conservar las clases posibles que apoya al menos una fuente][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Conservar la parte de contradicción al combinar informes][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Extraer la estructura que comparten dos grafos de relaciones][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Filtrar según la primera clasificación las opciones comunes a ambas partes][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Filtrar opciones con una lista antigua y conservar la clasificación nueva][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Tratar opciones cuyo orden entra en conflicto entre dos clasificaciones][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Usar operadores de patrones para fusionar evidencia e inferir ordenaciones

| Tarea | API |
| --- | --- |
| [Distinguir un grafo sin aristas de un grafo vacío][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Excluir eventos de masa cero antes de la fusión o de la decisión][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Fusionar un grupo de informes en el orden de las fuentes][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Elegir una regla de decisión para el mismo resultado fusionado][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Averiguar qué candidatos puede distinguir una observación][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Convertir varios conjuntos de puntuaciones en un orden parcial con masa][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Encontrar el último paso de caminos más largos empatados][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Eliminar atajos que saltan elementos intermedios][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Fusionar ordenaciones que discrepan en la dirección][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Extraer las ordenaciones locales respaldadas por la evidencia][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Convertir entre marcos

| Tarea | API |
| --- | --- |
| [Unificar la notación de los elementos focales puntuales antes de una transformación][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Comprobar que cada categoría fina tiene un único propietario][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Llevar informes de categorías gruesas a un catálogo de categorías finas][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Comprobar qué subclases contiene un elemento focal grueso al expandirlo][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Resumir predicciones de categorías finas en evidencia de categorías amplias][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Añadir una segunda dimensión desconocida a un informe univariante][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Extraer la evidencia de una columna a partir de un registro conjunto de dos columnas][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Comprobar si al proyectar varias filas se eliminan bien los duplicados][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Comparar y manejar el conflicto

| Tarea | API |
| --- | --- |
| [Comprobar el formato de una evidencia de mundo cerrado antes de fusionar][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Comprobar si dos fuentes son completamente mutuamente excluyentes][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Devolver a todos los candidatos los juicios que no se pueden reconciliar][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Limitar la discrepancia a los candidatos que entran en conflicto][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Repartir el conflicto de dos informes según su apoyo original][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Tratar a la vez varios informes de clasificación que se contradicen][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Ajustar el peso de la intersección y de la unión según el grado de conflicto][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Establecer una línea base de promedio con igual peso para varios informes de clasificación][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Medir la diferencia entre dos informes con clases compuestas][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Reducir el conjunto de candidatos con una condición ya confirmada][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Predecir el siguiente paso temporal

| Tarea | API |
| --- | --- |
| [Predecir el paso siguiente cuando el estado actual es incierto][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Inferir distribuciones marginales a partir de relaciones multivariantes

| Tarea | API |
| --- | --- |
| [Verificar los nombres de las columnas de variables antes de conectar tablas][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Combinar varios caminos que conducen a la misma relación][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Alinear las columnas comunes de dos informes de sensores][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Averiguar por qué una columna del mismo nombre no tiene filas coincidentes][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Comprobar la masa compatible tras eliminar la última columna][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Inferir el estado de la carretera a partir de la relación entre clima y carretera][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Calcular soporte y ordenaciones para evidencia de permutaciones

| Tarea | API |
| --- | --- |
| [Verificar que una distribución se puede usar en cálculos de probabilidad][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Sumar la masa de los grupos candidatos después de ignorar el orden][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Cuantificar el efecto de una inversión sobre una clasificación][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Comparar el orden de ambos lados y comprobar la masa de conflicto][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Estimar una distribución de clasificaciones a partir de varias rondas de puntuaciones][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Combinar fuentes de puntuaciones con coberturas distintas][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Comprobar la proporción que recibe cada posición][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Obtener probabilidades de candidatos a partir de clasificaciones opuestas][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Generar o muestrear evidencia a partir de observaciones

| Tarea | API |
| --- | --- |
| [Comprobar los valores de verosimilitud de una tabla externa][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Averiguar qué hipótesis deben sortearse aleatoriamente][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Obtener las masas de los conjuntos a partir de las verosimilitudes condicionales de una observación][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Verificar que los candidatos de muestreo corresponden a los pesos][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Preparar una fuente aleatoria independiente para un experimento de muestreo][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Extraer muestras válidas directamente cuando los eventos no vacíos son raros][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Generar un lote de muestras de elementos focales con las proporciones objetivo][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Comprobar la contribución de cada acierto en el muestreo condicional][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Estimar la intersección de dos informes con un número finito de muestras][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Conservar masa sin determinar a partir de pocas observaciones][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Descuento y conversión a probabilidad

| Tarea | API |
| --- | --- |
| [Repartir entre las clases individuales el soporte de eventos compuestos][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Organizar las categorías que han aparecido en los informes existentes][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Reducir el soporte puntual según la confiabilidad de la fuente][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [Ver cuánto soporte compatible recibe cada categoría][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Asignar probabilidad proporcional al soporte compatible de cada categoría][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Comparar los pesos transformados de elementos focales de distinto tamaño][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Calcular la plausibilidad de una proposición a partir de registros ternarios][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Cambiar el backend de matrices

| Tarea | API |
| --- | --- |
| [Confirmar qué biblioteca usarán los próximos cálculos][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Cambiar de backend solo para un tramo de cálculo][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Escribir el mismo cálculo de arreglos para varios backends][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Llevar los datos de entrada al dispositivo donde está el modelo][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Preparar matrices base fijas para las reglas de transformación][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Calcular la función gamma logarítmica en las pérdidas de evidencia][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Detectar valores no positivos antes de tomar logaritmos][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Calcular cotas de creencia y plausibilidad

| Tarea | API |
| --- | --- |
| [Estimar la cota superior de apoyo que puede recibir una clase candidata][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Buscar evidencia que todavía permite varias clases candidatas a la vez][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Comprobar el apoyo explícito que ya ha recibido una sola clase][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Construir matrices de transformación

| Tarea | API |
| --- | --- |
| [Extender la transformación de un solo átomo a todo el marco][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [Ver qué masas se suman al hacer la conjunción][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Comprobar si la suma de subconjuntos usada para la disyuntiva incluye el conjunto vacío][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Combinar y retraer evidencia con matrices

| Tarea | API |
| --- | --- |
| [Diagnosticar componentes nulos en la combinación inversa][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Decidir si el resultado de la inversión sirve como asignación de masa][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Verificar la transformación que usa una regla de combinación][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Verificar una regla de combinación con una matriz elegida][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Conservar la discrepancia entre dos dispositivos][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Retraer un dispositivo de un resultado conjuntivo][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Reunir los candidatos que al menos un dispositivo apoya][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Restaurar la otra evidencia a partir de una unión de candidatos][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Encontrar átomos por índice

| Tarea | API |
| --- | --- |
| [Convertir un índice de vector en candidatos][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Calcular e invertir espectros de Fourier y Walsh–Hadamard

| Tarea | API |
| --- | --- |
| [Ver la respuesta de una evidencia en varios puntos de frecuencia][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Recuperar la masa de cada elemento focal a partir de muestras complejas][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Calcular de una vez todos los puntos de frecuencia formados por cero y π][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Procesar vectores de masa por lotes

| Tarea | API |
| --- | --- |
| [Convertir un diccionario de elementos focales en un vector apto para cálculo por lotes][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Leer los elementos focales de una muestra de una operación por lotes][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Calcular cotas inferior y superior de soporte para un candidato][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Sumar por lotes sin construir una matriz grande][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Combinar de una vez los vectores de masas de dos lotes de modelos][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Construir distribuciones de máxima entropía

| Tarea | API |
| --- | --- |
| [Construir una referencia de máxima entropía con reglas de eventos personalizadas][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Calcular la cota superior de la entropía de Deng para un marco de discernimiento pequeño][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Establecer una referencia de máxima entropía para eventos con orden][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Calcular entropía, contenido de información y momentos

| Tarea | API |
| --- | --- |
| [Calcular la media ponderada del cuadrado de la cantidad de información][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Medir la incertidumbre mientras las clases candidatas aún no se distinguen][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Comprobar el rango de entrada de la entropía máxima][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Calcular directamente la entropía de Deng máxima según el número de átomos][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Revisar las entradas de masa cero omitidas al calcular entropías][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Comparar cuán dispersa está la masa entre distintos elementos focales][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Cuantificar cuántas opciones deja todavía cada elemento de evidencia][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Comprobar el número de estados internos de un elemento focal de permutación][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Evaluar la incertidumbre de la evidencia de ordenación][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Calcular la cota superior de entropía cuando se conserva el orden de las permutaciones][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Comprobar cuánto difieren las cantidades de información de distintos elementos focales][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Comparar la cantidad de información de un evento de una sola clase y de un evento ordenado][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Encontrar los elementos focales cuya cantidad de información supera la media de la distribución][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Guardar y cargar evidencia

| Tarea | API |
| --- | --- |
| [Restaurar etiquetas compuestas utilizables como claves de diccionario][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Revisar la representación de un elemento focal no ordenado antes de escribirlo][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Guardar una distribución vacía como texto legible][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Identificar nombres de campo duplicados durante el análisis][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Restaurar arreglos anidados como miembros de un conjunto][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Leer evidencia externa y comprobar el peso de un elemento][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Graficar distribuciones de evidencia

| Tarea | API |
| --- | --- |
| [Comprobar la dirección del ordenamiento y las conexiones de un grafo][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Comparar el intervalo y la probabilidad de decisión de un juicio sobre el tiempo][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
