# Funktionen nach Aufgabe finden

[`dstz` API](../../api/index.md)

Suchen Sie die gewünschte Aufgabe in der linken Spalte und öffnen Sie sie, um zu sehen, wie Daten vorbereitet, Optionen gewählt und Ergebnisse gelesen werden. Wenn Sie bereits einen Funktionsnamen kennen, folgen Sie dem API-Link in der rechten Spalte.

Jedes Beispiel läuft eigenständig. `>>>` und `...` sind Python-Eingabeaufforderungen, Zeilen ohne Aufforderung sind erwartete Ausgaben. Um ein Beispiel in einem Skript auszuführen, kopieren Sie nur den Code nach den Aufforderungen und behalten die Einrückung in Fortsetzungszeilen bei.

Beginnen Sie in der API mit der Signatur und der Tabelle `Parameter`. `erforderlich` markiert Argumente, die Sie übergeben müssen; die anderen können weggelassen werden und verwenden dann den Wert in der Spalte `Standard`. `Rückgabe` beschreibt jeden Rückgabewert, `Löst aus` listet Fehlerbedingungen auf und `Referenzen` verweist auf das Paper oder die Quelle. Mit „Verwendung ansehen“ kehren Sie zum Beispiel zurück.

- [Evidenzielles Clustering](clustering.md) · `dstz.clustering`
- [Evidenz darstellen](core/index.md) · `dstz.core`
- [Klassifikations- und Regressionsmodelle trainieren](edl.md) · `dstz.edl`
- [Fokalelemente konstruieren](element/index.md) · `dstz.element`
- [Massen aus Prototypabständen berechnen](enn.md) · `dstz.enn`
- [Evidenz kombinieren und Inferenz durchführen](evpiece/index.md) · `dstz.evpiece`
- [Numerische Berechnung](math/index.md) · `dstz.math`
- [Evidenz speichern und laden](serialization.md) · `dstz.serialization`
- [Evidenzverteilungen darstellen](visualization.md) · `dstz.visualization`

## Evidenzielles Clustering

| Aufgabe | API |
| --- | --- |
| [Stichproben finden, die genau zwischen zwei Clusterzentren liegen][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Mit zwei bekannten Zentren das Zuordnungsergebnis des Clusterings prüfen][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Fokalelemente definieren und vergleichen

| Aufgabe | API |
| --- | --- |
| [Identitätsfelder für ein eigenes Fokalelement wählen][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Prüfen, ob eine Unterklasse die Basisklasseninitialisierung ausgeführt hat][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Bestätigen, welche Identitätsfelder eine Unterklasse deklariert][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Entscheiden, ob zwei Aufzeichnungen dasselbe Fokalelement verwenden können][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Wörterbuchschlüssel bei unterschiedlicher Eingabereihenfolge prüfen][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Kandidatenmenge und geordnete Kandidatenliste unterscheiden][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Eine vorhandene Rangfolge als Permutationsfokalelement speichern][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Nachvollziehen, warum Zusatzinformationen die Deduplizierung nicht beeinflussen][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Ein einzelnes Wetterlabel in der Legende anzeigen][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Permutationsreihenfolge in Debug-Ausgaben erkennen][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Zählen, wie viele Kandidaten ein Mengenfokalelement enthält][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Permutationslabels in ihrer ursprünglichen Reihenfolge einzeln lesen][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Verschiedene von Beschriftungen abgedeckte Atome zählen][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Massenfunktionen erstellen und aktualisieren

| Aufgabe | API |
| --- | --- |
| [Die Masse einer einzelnen Kategorie und einer Kandidatengruppe festhalten][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Aus einer vorhandenen Zuordnung eine Evidenzverteilung aufbauen][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Gewichte einzeln schreiben oder vorhandene aktualisieren][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Das Gewicht eines vorhandenen Eintrags über die Beschriftung suchen][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Klassifikations- und Regressionsmodelle trainieren

| Aufgabe | API |
| --- | --- |
| [Klassifikationswahrscheinlichkeiten von der Evidenz unterscheiden, die Klassen direkt stützt][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Vorhersagestandardabweichung für eine einzelne Beobachtung berechnen][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Evidenz des Klassifikationskopfs in vorhergesagte Wahrscheinlichkeiten umrechnen][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Wetterklassifikationsergebnisse an Evidenzkombinationsregeln übergeben][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Evidenz derselben Probe aus verschiedenen Ansichten zusammenführen][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Den Klassifikationsverlust an einer Probe mit Evidenz null prüfen][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Die Summe der Verlustterme im Mehransichtstraining nachprüfen][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Rohwerte des Regressionskopfs in gültige Parameter umwandeln][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Spaltenreihenfolge und Wertefehler der Regressionsparameter aufspüren][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Beobachtungsrauschen und Unsicherheit des Mittelwerts getrennt betrachten][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Den Regressionsverlust prüfen, wenn die Vorhersage das Ziel trifft][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Permutationen mit Adjazenzmatrizen kodieren und wiederherstellen

| Aufgabe | API |
| --- | --- |
| [Bezeichner in einer Permutation prüfen][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Eine lokale Rangordnung in einem festen Rahmen erfassen][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Die rohen Einträge einer diskreten Matrix lesen][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Eine Rangordnung aus der Adjazenzmatrix wiederherstellen][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Ungültige Permutationskodierungen aussortieren][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Einen Kandidaten in der Mitte der Rangordnung löschen][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Gleiche Mitglieder und gleiche Reihenfolge unterscheiden][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Entscheiden, welche Rangordnung die gemeinsamen Kandidaten übernehmen][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Mengen und Teilmengen erzeugen

| Aufgabe | API |
| --- | --- |
| [Aufzeichnungen mit Skalaren und Einpunktmengen zusammenführen][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Das Problem mehrfach gekapselter Teilmengenmitglieder untersuchen][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Noch zu unterscheidende Kandidaten und gleichzeitig geltende Ereignisse auseinanderhalten][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Die vollständige dreiwertige Wahrheitstabelle bilden][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Prüfen, wie viele Zustände jedes Fokalelement in der Maximum-Entropie-Verteilung enthält][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Alphabetische Bezeichner für kleine Handrechnungen vorbereiten][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [Die Kandidatenereignisse einschließlich der leeren Menge auflisten][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Gerichtete Graphen erstellen und zusammenführen

| Aufgabe | API |
| --- | --- |
| [Beziehungen zwischen Kandidaten mit gerichteten Kanten aufzeichnen][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Prüfen, ob Knoten ohne Kanten erhalten bleiben][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Arbeitsschritte in Abhängigkeiten zwischen benachbarten Schritten umwandeln][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Unterschiedliche Beurteilungen zweier Graphen an demselben Knoten prüfen][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Übereinstimmende Richtungen in zwei Abläufen finden][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Die in mehreren Aufzeichnungen vorkommenden Schritte zusammenfassen][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Kandidatenreihenfolge bewahren

| Aufgabe | API |
| --- | --- |
| [Die Etikettenreihenfolge vor dem Entfalten der Permutationen prüfen][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [Alle nichtleeren Rangfolgen zweier Kandidaten auflisten][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Gemeinsame Kandidaten in der Reihenfolge der Hauptliste filtern][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Zwei Rangfolgen zusammenführen und Gleichstände erkennen][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Die aus gleichrangigen Positionen entstehenden mehrfachen Ergebnisse verfolgen][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Massen aus Prototypabständen berechnen

| Aufgabe | API |
| --- | --- |
| [Die Gesamtmengenmasse bei gegensätzlichen Prototypenmeinungen ansehen][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Gradverteilungen mit einer Glaubensregelbasis inferieren

| Aufgabe | API |
| --- | --- |
| [Einen Messwert in Übereinstimmungsgrade zu den Stufen umsetzen][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Prüfen, welche Regeln durch die aktuelle Eingabe aktiviert werden][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Eine Stufenverteilung aus mehreren Glaubensregeln ableiten][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Kontinuierliche Evidenz mit Intervallen darstellen und kombinieren

| Aufgabe | API |
| --- | --- |
| [Den Typ von Intervall-Daten prüfen][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Ein Messintervall durch eine Endpunktverteilung beschreiben][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Die Integrationsgenauigkeit einer glatten Dichte anpassen][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Über einen einzelnen Endpunkt integrieren][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Dichte und Intervallmasse unterscheiden][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Die Dichte an Integrationsknoten prüfen][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Kleine Intervalle weit entfernt vom Nullpunkt behandeln][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Die Masse berechnen, die vollständig im Zielbereich liegt][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Die Masse berechnen, die das Abfrageintervall an mindestens einem Punkt überschneidet][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Die Masse der Fokalelemente abfragen, die das gesamte Zielintervall enthalten][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Über den linken Endpunkt des Schnitts integrieren][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Die Masse eines schmalen Abfrageintervalls prüfen][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Die lokale Dichte mehrfacher Kombinationen prüfen][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Den Konfliktanteil nach der Kombination prüfen][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Eine Einpunktabfrage prüfen][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Entscheidungen aus Evidenz treffen

| Aufgabe | API |
| --- | --- |
| [Bei gleichrangigen Kandidaten entscheiden, ob abgelehnt werden soll][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Klassifikationswahrscheinlichkeiten in geschachtelte Mengenevidenz zurückführen][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Doppelte Quellen behandeln

| Aufgabe | API |
| --- | --- |
| [Einfache Stützfaktoren aus einer einzelnen Evidenz herauslösen][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Die ursprüngliche Massenzuweisung aus gespeicherten Gewichten wiederherstellen][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Berichte zusammenführen, die dieselbe Beobachtung mehrfach zitieren können][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Mengen-, Permutations- und Graphenevidenz kombinieren

| Aufgabe | API |
| --- | --- |
| [Zwei Berichte mit einer eigenen Mengenoperation kombinieren][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Den Konflikt aus dem Kombinationsergebnis abziehen und neu verteilen][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Auf dem verträglichen Teil zweier unabhängiger Berichte entscheiden][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Mögliche Klassen behalten, die mindestens eine Quelle stützt][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Beim Zusammenführen von Berichten den Anteil des Widerspruchs behalten][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Die von zwei Beziehungsgraphen gemeinsam gestützte Struktur extrahieren][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Aus der ersten Rangliste die gemeinsamen Optionen beider Seiten herausfiltern][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Optionen mit der alten Liste filtern und die neue Rangfolge übernehmen][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Optionen behandeln, deren Rangfolgen in zwei Ranglisten widersprüchlich sind][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Musteroperatoren zur Evidenzfusion und Rangfolgeinferenz verwenden

| Aufgabe | API |
| --- | --- |
| [Graphen ohne Kanten von leeren Graphen unterscheiden][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Ereignisse mit Masse null von Fusion oder Entscheidung ausschließen][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Eine Gruppe von Berichten in Quellenreihenfolge fusionieren][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Eine Entscheidungsregel für dasselbe Fusionsergebnis wählen][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Herausfinden, welche Kandidaten ein beobachteter Wert unterscheiden kann][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Mehrere Bewertungsgruppen in eine gewichtete Partialordnung umwandeln][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Den letzten Schritt gleich langer längster Wege finden][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Abkürzungen entfernen, die Zwischeneinträge überspringen][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Rangordnungen mit Richtungsabweichungen zusammenführen][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Durch Evidenz gestützte lokale Rangordnungen extrahieren][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Zwischen Rahmen wechseln

| Aufgabe | API |
| --- | --- |
| [Vor der Transformation die Schreibweise von Einzelpunkt-Fokalelementen vereinheitlichen][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Prüfen, ob eine feine Klasse nur eine Zugehörigkeit besitzt][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Einen Grobklassifikationsbericht auf einen Feinordnungskatalog abbilden][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Prüfen, welche Unterklassen ein grobes Fokalelement nach der Ausweitung enthält][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Feinklassifikationsvorhersagen zu Grobklassenevidenz zusammenfassen][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Einen univariaten Bericht um die unbekannte andere Dimension ergänzen][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Aus einer gemeinsamen Aufzeichnung mit zwei Spalten die Evidenz einer Spalte extrahieren][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Prüfen, ob nach der Projektion mehrerer Zeilen korrekt Duplikate entfernt werden][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Konflikt vergleichen und behandeln

| Aufgabe | API |
| --- | --- |
| [Das Format der Evidenz in geschlossener Welt vor der Fusion prüfen][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Prüfen, ob sich zwei Quellen vollständig gegenseitig ausschließen][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Unvereinbare Beurteilungen an alle Kandidaten zurückgeben][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Den Dissens auf die Kandidaten beschränken, zwischen denen Konflikt besteht][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Den Konflikt zweier Berichte nach ihrer ursprünglichen Stützung zurückverteilen][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Mehrere widersprüchliche Klassifikationsberichte auf einmal verarbeiten][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Die Gewichte von Schnittmenge und Vereinigung nach Konfliktstärke abstimmen][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Eine gleichgewichtige Mittelungsbasis für mehrere Klassifikationsberichte bilden][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Den Unterschied zweier Berichte mit zusammengesetzten Klassen messen][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Den Kandidatenbereich mit einer bestätigten Bedingung verkleinern][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Den nächsten Zeitschritt vorhersagen

| Aufgabe | API |
| --- | --- |
| [Den nächsten Schritt vorhersagen, wenn der aktuelle Zustand unsicher ist][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Marginalverteilungen aus multivariaten Beziehungen inferieren

| Aufgabe | API |
| --- | --- |
| [Vor dem Verknüpfen von Tabellen die Spaltennamen der Variablen prüfen][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Mehrere Pfade zusammenführen, die auf dieselbe Relation führen][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Die gemeinsamen Spalten zweier Sensorberichte abgleichen][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Herausfinden, warum gleichnamige Spalten keine passende Zeile haben][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Nach dem Eliminieren der letzten Spalte die verträgliche Masse prüfen][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Aus der Relation zwischen Wetter und Straßenzustand den Straßenzustand ableiten][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Unterstützung und Rangfolge für Permutationsevidenz berechnen

| Aufgabe | API |
| --- | --- |
| [Prüfen, ob eine Verteilung für Wahrscheinlichkeitsrechnungen verwendet werden kann][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Die Masse von Kandidatengruppen ohne Rücksicht auf die Reihenfolge zusammenfassen][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Den Einfluss einer Umkehrung auf eine Rangliste quantifizieren][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Die Reihenfolgen beider Seiten vergleichen und die Konfliktmasse prüfen][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Aus mehreren Kehrbewertungen eine Rangordnungsverteilung schätzen][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Bewertungsquellen mit unterschiedlicher Abdeckung zusammenführen][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Die jedem Rang zugeteilten Anteile nachprüfen][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Kandidatenwahrscheinlichkeiten aus entgegengesetzten Ranglisten gewinnen][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Evidenz aus Beobachtungen erzeugen oder abtasten

| Aufgabe | API |
| --- | --- |
| [Likelihood-Werte in einer externen Tabelle prüfen][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Ermitteln, welche Hypothesen zufällig gezogen werden müssen][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Die Masse der Mengen aus den bedingten Likelihoods einer Beobachtung berechnen][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Prüfen, ob Stichprobenkandidaten und Gewichte übereinstimmen][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Für ein Stichprobenexperiment eine eigenständige Zufallsquelle vorbereiten][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Direkt gültige Stichproben ziehen, wenn nichtleere Ereignisse selten sind][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Eine Gruppe von Fokalelementstichproben mit der Zielproportion erzeugen][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Den Beitrag jedes Treffers bei der bedingten Stichprobenziehung prüfen][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Den Durchschnitt zweier Berichte mit endlich vielen Stichproben schätzen][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Aus wenigen Beobachtungen die noch unentschiedene Masse behalten][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Diskontierung und Wahrscheinlichkeitsumwandlung

| Aufgabe | API |
| --- | --- |
| [Die Stützung eines zusammengesetzten Ereignisses auf einzelne Klassen verteilen][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Aus vorhandenen Berichten die aufgetretenen Klassen zusammentragen][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Die Einzelpunktstützung entsprechend der Glaubwürdigkeit der Informationsquelle verringern][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [Anzeigen, wie viel kompatible Stützung jede Klasse erhält][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Wahrscheinlichkeiten proportional zur kompatiblen Stützung der Klassen verteilen][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Die Gewichte unterschiedlich großer Fokalelemente nach der Transformation vergleichen][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Die Plausibilität einer Aussage aus dreiwertigen Aufzeichnungen berechnen][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Array-Backends wechseln

| Aufgabe | API |
| --- | --- |
| [Bestätigen, welche Bibliothek die nächsten Berechnungen verwendet][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Das Backend nur für einen Abschnitt der Berechnung umschalten][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Denselben Arraycode für mehrere Backends schreiben][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Eingabedaten auf das Gerät des Modells legen][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Feste Basismatrizen für Transformationsregeln vorbereiten][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Die Logarithmus-Gammafunktion in Evidenzverlusten berechnen][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Vor dem Logarithmieren nichtpositive Werte erkennen][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Glaubens- und Plausibilitätsgrenzen berechnen

| Aufgabe | API |
| --- | --- |
| [Die obere Schranke der Stützung schätzen, die eine Kandidatenklasse erhalten kann][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Evidenz finden, die mehrere Kandidatenklassen zugleich offen lässt][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Die bereits erreichte eindeutige Stützung einer einzelnen Klasse prüfen][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Transformationsmatrizen konstruieren

| Aufgabe | API |
| --- | --- |
| [Die Transformation eines einzelnen Atoms auf den gesamten Rahmen erweitern][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [Erkennen, welche Massen bei der Konjunktion addiert werden][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Prüfen, ob die Teilmengensumme für die Disjunktion die leere Menge enthält][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Evidenz mit Matrizen kombinieren und zurückziehen

| Aufgabe | API |
| --- | --- |
| [Nullkomponenten bei der umgekehrten Kombination nachspüren][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Beurteilen, ob ein Inversionsergebnis als Massenzuweisung taugt][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Die von einer Kombinationsregel verwendete Transformation prüfen][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Eine Kombinationsregel mit selbst gewählter Matrix prüfen][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Die Meinungsverschiedenheit zweier Geräte behalten][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Ein Gerät aus dem Konjunktionsergebnis zurücknehmen][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Kandidaten sammeln, die mindestens ein Gerät stützt][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Aus den Kandidatenvereinigungen die andere Evidenz wiederherstellen][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Atome nach Index finden

| Aufgabe | API |
| --- | --- |
| [Einen Vektorindex in Kandidatenelemente zurückführen][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Fourier- und Walsh–Hadamard-Spektren berechnen und invertieren

| Aufgabe | API |
| --- | --- |
| [Die Antwort einer Evidenz an mehreren Frequenzpunkten ansehen][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Die Masse jedes Fokalelements aus komplexen Abtastwerten zurückgewinnen][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Alle Frequenzpunkte aus null und π auf einmal berechnen][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Massenvektoren in Stapeln verarbeiten

| Aufgabe | API |
| --- | --- |
| [Ein Fokalelement-Wörterbuch in einen Vektor für Stapelberechnungen umwandeln][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Die Fokalelemente eines Beispiels aus einer Stapeloperation lesen][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Untere und obere Schranke der Unterstützung für einen Kandidaten berechnen][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Stapelweise summieren, ohne eine große Matrix aufzubauen][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Massenvektoren zweier Modellstapel auf einmal zusammenführen][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Maximum-Entropie-Verteilungen konstruieren

| Aufgabe | API |
| --- | --- |
| [Eine Maximum-Entropie-Referenz mit eigenen Ereignisregeln konstruieren][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Die Obergrenze der Deng-Entropie für kleine Identifikationsrahmen berechnen][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Eine Maximum-Entropie-Referenz für geordnete Ereignisse aufstellen][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Entropie, Informationsgehalt und Momente berechnen

| Aufgabe | API |
| --- | --- |
| [Den gewichteten Mittelwert des quadrierten Informationsgehalts berechnen][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Die Unsicherheit messen, solange die Kandidatenklassen noch nicht unterschieden sind][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Den Eingabebereich der maximalen Entropie prüfen][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Die maximale Deng-Entropie direkt aus der Atomanzahl berechnen][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Beim Nachvollziehen von Entropieberechnungen übersprungene Einträge mit Masse null finden][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Die Streuung der Masse über verschiedene Fokalelemente vergleichen][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Quantifizieren, wie viel Auswahl jede Evidenz offen lässt][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Die Zahl der inneren Zustände eines Permutations-Fokalelements prüfen][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Die Unsicherheit geordneter Evidenz bewerten][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Die Entropieobergrenze bei Erhalt der Permutationsreihenfolge berechnen][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Prüfen, wie stark sich die Informationsgehalte verschiedener Fokalelemente unterscheiden][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Den Informationsgehalt eines Einzelklassenereignisses und eines geordneten Ereignisses vergleichen][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Fokalelemente finden, deren Informationsgehalt über dem Mittel der Verteilung liegt][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Evidenz speichern und laden

| Aufgabe | API |
| --- | --- |
| [Zusammengesetzte Etiketten wiederherstellen, die als Wörterbuchschlüssel taugen][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Die Darstellung eines ungeordneten Fokalelements vor dem Schreiben prüfen][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Eine leere Verteilung als lesbaren Text speichern][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Doppelte Feldnamen beim Parsen erkennen][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Verschachtelte Arrays in Mitglieder einer Menge zurückführen][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Fremde Evidenz einlesen und das Gewicht eines einzelnen Eintrags prüfen][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Evidenzverteilungen darstellen

| Aufgabe | API |
| --- | --- |
| [Rangrichtung und Verbindungen in einem Graphen prüfen][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Intervall und Entscheidungswahrscheinlichkeit eines Wetterurteils vergleichen][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
