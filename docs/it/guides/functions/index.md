# Trova funzioni per attività

[`dstz` API](../../api/index.md)

Trova l'attività che desideri nella colonna di sinistra, poi aprila per vedere come preparare i dati, scegliere le opzioni e leggere il risultato. Se conosci già il nome di una funzione, segui il collegamento API nella colonna di destra.

Ogni esempio è eseguibile da solo. `>>>` e `...` sono i prompt di input di Python, e le righe senza prompt sono l'output atteso. Per eseguire un esempio in uno script, copia solo il codice dopo i prompt e mantieni l'indentazione nelle righe di continuazione.

Nell'API, inizia dalla firma e dalla tabella `Parameters`. `required` indica gli argomenti da passare obbligatoriamente; gli altri possono essere omessi e usano il valore nella colonna `Default`. `Returns` descrive ogni elemento restituito, `Raises` elenca le condizioni di errore e `References` rimanda al paper o alla fonte. Usa «Vedi utilizzo» per tornare all'esempio.

- [Clustering evidenziale](clustering.md) · `dstz.clustering`
- [Rappresenta l'evidenza](core/index.md) · `dstz.core`
- [Addestra modelli di classificazione e regressione](edl.md) · `dstz.edl`
- [Costruisci elementi focali](element/index.md) · `dstz.element`
- [Calcola masse dalle distanze dai prototipi](enn.md) · `dstz.enn`
- [Combina evidenza ed esegui inferenza](evpiece/index.md) · `dstz.evpiece`
- [Calcolo numerico](math/index.md) · `dstz.math`
- [Salva e carica evidenza](serialization.md) · `dstz.serialization`
- [Traccia distribuzioni di evidenza](visualization.md) · `dstz.visualization`

## Clustering evidenziale

| Attività | API |
| --- | --- |
| [Individuare campioni esattamente a metà tra due centri di cluster][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Controllare l'assegnazione del clustering con due centri noti][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Definisci e confronta elementi focali

| Attività | API |
| --- | --- |
| [Scegliere i campi di identità per un elemento focale personalizzato][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Verificare che la sottoclasse abbia completato l'inizializzazione della classe base][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Verificare quali campi di identità dichiara una sottoclasse][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Decidere se due registrazioni possono condividere lo stesso elemento focale][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Verificare le chiavi di dizionario con ordini di inserimento diversi][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Distinguere un insieme di candidati da un elenco ordinato di candidati][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Salvare una classifica esistente come elemento focale di permutazione][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Individuare perché le informazioni aggiuntive non influiscono sulla deduplicazione][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Mostrare in legenda una singola etichetta meteorologica][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Riconoscere l'ordine di una permutazione nell'output di debug][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Contare quanti candidati contiene un elemento focale insiemistico][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Leggere uno per uno le etichette di permutazione nell'ordine originale][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Contare gli atomi distinti coperti dalle etichette][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Costruisci e aggiorna funzioni di massa

| Attività | API |
| --- | --- |
| [Registra la massa di una singola categoria e di un gruppo di candidati][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Costruisci una distribuzione di evidenza da una mappatura esistente][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Scrivi o aggiorna un peso esistente una voce alla volta][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Cerca per etichetta il peso di una voce esistente][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Addestra modelli di classificazione e regressione

| Attività | API |
| --- | --- |
| [Distinguere le probabilità di classificazione dall'evidenza che supporta direttamente ciascuna classe][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Calcolare la deviazione standard prevista per una singola osservazione][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Convertire l'evidenza del classificatore in probabilità previste][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Consegnare il risultato di classificazione meteo alle regole di fusione dell'evidenza][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Unire l'evidenza dello stesso campione in viste diverse][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Verificare la perdita di classificazione con un campione a evidenza zero][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Verificare la somma dei termini di perdita nell'addestramento multi-vista][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Trasformare i punteggi grezzi della testa di regressione in parametri validi][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Diagnosticare errori di ordine delle colonne e di valore nei parametri di regressione][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Osservare separatamente il rumore di osservazione e l'incertezza della media][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Verificare la perdita quando la previsione di regressione coincide con il target][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Codifica e recupera permutazioni con matrici di adiacenza

| Attività | API |
| --- | --- |
| [Controllare le etichette di una permutazione][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Registrare una classifica parziale in una cornice fissa][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Leggere le voci grezze di una matrice discreta][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Ricostruire una classifica da una matrice di adiacenza][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Scartare codifiche di permutazione non valide][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Eliminare candidati in mezzo a una classifica][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Distinguere membri uguali da ordine uguale][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Decidere quale classifica seguono i candidati comuni][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Genera insiemi e sottoinsiemi

| Attività | API |
| --- | --- |
| [Unire registrazioni con scalari e insiemi singoletti][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Individuare membri di sottoinsiemi incapsulati due volte][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Distinguere candidati in attesa di distinzione da eventi veri simultaneamente][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Costruire la tavola di verità ternaria completa][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Verificare quanti stati contiene ogni elemento focale nella distribuzione a entropia massima][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Preparare etichette alfabetiche per calcoli manuali di piccola scala][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [Elencare eventi candidati compreso l'insieme vuoto][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Costruisci e fondi grafi diretti

| Attività | API |
| --- | --- |
| [Registrare con archi diretti le relazioni tra candidati][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Verificare se i vertici senza archi vengono conservati][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Convertire i passi operativi in dipendenze tra elementi adiacenti][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Confrontare giudizi diversi sullo stesso vertice in due grafi][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Trovare le direzioni concordi in due flussi][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Raccogliere i passi comparsi in più record][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Conserva l'ordine dei candidati

| Attività | API |
| --- | --- |
| [Verificare l'ordine delle etichette prima dell'espansione in permutazioni][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [Elencare tutte le classifiche non vuote di due candidati][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Filtrare i candidati comuni secondo l'ordine della lista principale][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Unire due classifiche e riconoscere le posizioni in parità][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Rintracciare i più risultati prodotti da posizioni in parità][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Calcola masse dalle distanze dai prototipi

| Attività | API |
| --- | --- |
| [Esaminare la massa dell'insieme completo con prototipi di opinione opposta][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Inferisci distribuzioni di gradi con una base di regole di credenza

| Attività | API |
| --- | --- |
| [Convertire un valore misurato in gradi di corrispondenza per ciascun livello][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Controllare quali regole sono attivate dall'input corrente][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Inferire una distribuzione di gradi da più regole di credenza][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Rappresenta e combina evidenza continua con intervalli

| Attività | API |
| --- | --- |
| [Verificare il tipo dei dati di intervallo][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Descrivere l'intervallo di misura con la distribuzione degli estremi][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Regolare la precisione dell'integrazione di una densità liscia][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Integrare un singolo estremo][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Distinguere densità e massa di un intervallo][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Controllare la densità sui nodi di integrazione][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Gestire piccoli intervalli lontani dallo zero][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Calcolare la massa che cade interamente nell'intervallo obiettivo][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Calcolare la massa che ha almeno un punto in comune con la query][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Interrogare la massa che contiene l'intero intervallo obiettivo][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Integrare sull'estremo sinistro dell'intersezione][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Verificare la massa di un intervallo di query stretto][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Verificare la densità locale dopo più fusioni][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Verificare dopo la fusione la proporzione di conflitto][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Verificare una query puntiforme][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Prendi decisioni dall'evidenza

| Attività | API |
| --- | --- |
| [Decidere dai candidati a pari merito se rifiutare la decisione][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Riconvertire probabilità di classificazione in evidenza su insiemi annidati][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Gestisci sorgenti duplicate

| Attività | API |
| --- | --- |
| [Estrarre i fattori di supporto semplice da un singolo corpo di evidenza][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Ricostruire l'assegnazione di massa originale dai pesi salvati][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Fondere rapporti che possono citare più volte la stessa osservazione][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Combina evidenza di insiemi, permutazioni e grafi

| Attività | API |
| --- | --- |
| [Combinare due rapporti con un'operazione sugli insiemi personalizzata][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Sottrarre il conflitto dal risultato della combinazione e ridistribuirlo][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Decidere sulla parte compatibile di due rapporti indipendenti][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Conservare le classi possibili supportate da almeno una fonte][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Conservare la quota di contraddizione nella fusione di rapporti][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Estrarre la struttura condivisa supportata da due grafi di relazione][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Filtrare dalla prima classifica le opzioni comuni a entrambe][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Filtrare le opzioni con una vecchia lista e adottare la nuova classifica][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Gestire opzioni con ordini tra loro contraddittori in due classifiche][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Usa operatori di pattern per fondere evidenza e inferire classifiche

| Attività | API |
| --- | --- |
| [Distinguere un grafo senza archi da un grafo vuoto][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Escludere gli eventi a massa nulla dalla fusione o dalla decisione][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Fondere un gruppo di rapporti nell'ordine delle fonti][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Scegliere una regola di decisione per lo stesso risultato di fusione][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Scoprire quali candidati un'osservazione riesce a distinguere][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Convertire più gruppi di punteggi in un ordine parziale con massa][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Trovare l'ultimo passo dei cammini più lunghi a pari lunghezza][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Eliminare le scorciatoie che saltano voci intermedie][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Fondere ordinamenti con direzioni divergenti][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Estrarre gli ordinamenti locali sostenuti dall'evidenza][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Converti tra frame

| Attività | API |
| --- | --- |
| [Uniformare la notazione degli elementi focali singoli prima della trasformazione][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Controllare che una categoria fine abbia un solo assegnatario][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Mappare un rapporto di classificazione grossolana su un catalogo di classi fini][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Verificare quali sottoclassi contiene un elemento focale grossolano dopo l'espansione][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Riassumere una previsione a classi fine in un'evidenza per classi grossolane][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Completare un rapporto univariato con l'altra dimensione sconosciuta][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Estrarre l'evidenza di una colonna da una registrazione congiunta a due colonne][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Verificare se la deduplicazione è corretta dopo la proiezione di più righe][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Confronta e gestisci il conflitto

| Attività | API |
| --- | --- |
| [Verificare il formato dell'evidenza a mondo chiuso prima della fusione][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Verificare se due fonti sono completamente incompatibili][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Restituire tutti i candidati quando i giudizi sono inconciliabili][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Limitare la divergenza ai candidati in conflitto][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Ridistribuire il conflitto dei due rapporti secondo il supporto originale][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Gestire in una volta più rapporti di classificazione in conflitto][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Regolare i pesi di intersezione e unione in base al conflitto][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Costruire una baseline di media a pesi uguali per più rapporti di classificazione][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Misurare la differenza tra due rapporti con classi composte][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Restringere l'insieme dei candidati con una condizione confermata][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Predici il passo temporale successivo

| Attività | API |
| --- | --- |
| [Prevedere il passo successivo quando lo stato corrente è incerto][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Inferisci distribuzioni marginali da relazioni multivariate

| Attività | API |
| --- | --- |
| [Verificare i nomi delle colonne prima di unire le tabelle][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Fondere più percorsi che portano alla stessa relazione][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Allineare le colonne comuni di due rapporti di sensori][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Trovare la causa dell'assenza di righe abbinate per una colonna con lo stesso nome][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Controllare la massa di compatibilità dopo aver eliminato l'ultima colonna][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Inferire lo stato della strada dalla relazione tra clima e strada][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Calcola supporto e classifiche per evidenza a permutazioni

| Attività | API |
| --- | --- |
| [Verificare che la distribuzione sia utilizzabile per i calcoli di probabilità][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Sommare la massa dei gruppi candidati ignorando l'ordine][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Quantificare l'effetto dell'inversione su una classifica][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Confrontare l'ordine dei due lati e controllare la massa di conflitto][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Stimare una distribuzione di classifiche da più punteggi][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Unire fonti di punteggio con copertura diversa][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Verificare la proporzione assegnata a ogni posizione][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Ottenere le probabilità dei candidati da classifiche opposte][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Genera o campiona evidenza da osservazioni

| Attività | API |
| --- | --- |
| [Controllare i valori di verosimiglianza in una tabella esterna][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Stabilire quali ipotesi richiedono un'estrazione casuale][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Ottenere la massa di ogni insieme dalle verosimiglianze condizionate dell'osservazione][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Verificare che candidati di campionamento e pesi corrispondano][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Preparare una sorgente casuale indipendente per un esperimento di campionamento][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Estrarre direttamente campioni validi quando gli eventi non vuoti sono rari][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Generare un lotto di campioni di elementi focali secondo le proporzioni desiderate][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Controllare il contributo di ogni successo nel campionamento condizionato][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Stimare l'intersezione di due rapporti con un numero finito di campioni][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Conservare la massa non ancora determinata da poche osservazioni][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Sconto e conversione in probabilità

| Attività | API |
| --- | --- |
| [Distribuire il supporto di eventi compositi tra singole classi][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Riordinare le classi comparse nei rapporti esistenti][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Ridurre il supporto puntuale in base all'affidabilità della fonte][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [Vedere quanto supporto compatibile riceve ogni classe][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Ripartire la probabilità in proporzione al supporto compatibile di ciascuna classe][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Confrontare i pesi dopo la trasformazione di elementi focali di dimensioni diverse][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Calcolare la plausibilità di una proposizione da registrazioni a tre valori][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Cambia backend di array

| Attività | API |
| --- | --- |
| [Confermare quale libreria useranno i calcoli successivi][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Cambiare backend solo per un tratto di calcolo][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Scrivere le stesse operazioni sugli array per più backend][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Portare i dati di input sul dispositivo del modello][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Preparare matrici di base fisse per le regole di trasformazione][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Calcolare la funzione gamma logaritmica nelle perdite evidenziali][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Individuare i numeri non positivi prima di prendere il logaritmo][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Calcola limiti di credenza e plausibilità

| Attività | API |
| --- | --- |
| [Stimare il limite superiore del supporto che può ricevere una classe candidata][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Trovare l'evidenza che permette ancora più classi candidate insieme][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Verificare il supporto esplicito già ricevuto da una singola classe][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Costruisci matrici di trasformazione

| Attività | API |
| --- | --- |
| [Estendere la trasformazione di un singolo atomo all'intera cornice][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [Vedere quali masse si sommano nella congiunzione][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Controllare se le somme sui sottoinsiemi usate per la disgiunzione includono l'insieme vuoto][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Combina e ritrai evidenza con matrici

| Attività | API |
| --- | --- |
| [Individuare le componenti nulle nella combinazione inversa][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Stabilire se il risultato dell'inversione può essere una distribuzione di massa][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Verificare la trasformazione scelta da una regola di combinazione][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Verificare una regola di combinazione con una matrice scelta][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Conservare il disaccordo tra due dispositivi][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Ritirare un dispositivo da un risultato congiuntivo][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Raccogliere i candidati supportati da almeno un dispositivo][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Ripristinare l'altra evidenza a partire dai candidati uniti][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Trova atomi per indice

| Attività | API |
| --- | --- |
| [Ripristinare gli elementi candidati a partire dall'indice del vettore][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Calcola e inverti spettri di Fourier e Walsh–Hadamard

| Attività | API |
| --- | --- |
| [Osserva la risposta di un'assegnazione in più punti di frequenza][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Recupera la massa di ciascun elemento focale da campioni complessi][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Calcola in una volta tutti i punti di frequenza fatti di zero e π][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Elabora vettori di massa in batch

| Attività | API |
| --- | --- |
| [Convertire un dizionario di elementi focali in un vettore calcolabile in lotti][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Leggere gli elementi focali di un campione in un'operazione in lotti][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Calcolare i limiti inferiore e superiore del supporto di un candidato][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Sommare in lotti senza costruire matrici grandi][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Unire in una volta vettori di massa prodotti da due lotti di modelli][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Costruisci distribuzioni a massima entropia

| Attività | API |
| --- | --- |
| [Costruire un riferimento a massima entropia secondo una regola personalizzata degli eventi][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Calcolare il limite superiore dell'entropia di Deng per cornici di discernimento di piccole dimensioni][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Costruire un riferimento a massima entropia per eventi con ordine][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Calcola entropia, contenuto informativo e momenti

| Attività | API |
| --- | --- |
| [Calcolare la media ponderata del quadrato del contenuto informativo][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Misurare l'incertezza quando le classi candidate non sono ancora distinte][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Controllare l'intervallo di input per l'entropia massima][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Calcolare l'entropia massima di Deng direttamente dal numero di atomi][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Ispezionare le voci a massa zero saltate nel calcolo dell'entropia][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Confrontare quanto è dispersa la massa fra elementi focali diversi][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Quantificare quante scelte lascia ancora ogni evidenza][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Verificare il numero di stati interni di un elemento focale di permutazione][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Valutare l'incertezza nell'evidenza di ordinamento][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Calcolare il limite superiore dell'entropia conservando l'ordine delle permutazioni][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Controllare quanto differiscono i contenuti informativi di elementi focali diversi][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Confrontare il contenuto informativo di eventi singoli e ordinati][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Individuare gli elementi focali con contenuto informativo superiore alla media della distribuzione][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Salva e carica evidenza

| Attività | API |
| --- | --- |
| [Ripristinare etichette composite usabili come chiavi di dizionario][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Controllare la rappresentazione di un elemento focale non ordinato prima della scrittura][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Salvare una distribuzione vuota come testo leggibile][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Riconoscere nomi di campo duplicati durante l'analisi][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Ripristinare array annidati come membri di un insieme][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Leggere un'evidenza esterna e controllare il peso di una voce][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Traccia distribuzioni di evidenza

| Attività | API |
| --- | --- |
| [Controllare la direzione della classifica e i collegamenti in un grafo][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Confrontare intervallo e probabilità decisionale di un giudizio meteorologico][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
