# Evidenzielles Clustering

[`dstz.clustering` API](../../api/clustering.md)

## Stichproben finden, die genau zwischen zwei Clusterzentren liegen {#usage-dstz.clustering.ECMResult}

[`ECMResult` · Prinzip und Parameter ansehen](../../api/clustering.md#dstz.clustering.ECMResult)

Bestätigen Sie zuerst, dass das Clustering konvergiert ist, und prüfen Sie dann je Cluster-Teilmenge die Masse jeder Zeile.
Im Beispiel unten liegt die mittlere Stichprobe genau auf der mittleren Position der beiden Zentren; die letzte Spalte ist 1, was bedeutet, dass die gesamte Masse auf die Menge aus diesen beiden Clustern geht.
Wenn Sie diese Art unscharfer Zugehörigkeit erhalten wollen, sollten Sie die kombinierte Spalte ebenfalls speichern und nicht nur das Maximum der ersten beiden Einzelcluster-Spalten nehmen.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## Mit zwei bekannten Zentren das Zuordnungsergebnis des Clusterings prüfen {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · Prinzip und Parameter ansehen](../../api/clustering.md#dstz.clustering.evidential_cmeans)

Ordnen Sie zuerst Stichproben und Anfangszentren zu Matrizen, in denen jede Zeile ein Punkt und jede Spalte ein Merkmal ist, und wählen Sie den Ausreißerabstand anhand des Merkmalsmaßstabs.
Im Beispiel fällt jede der beiden Stichproben mit einem Zentrum zusammen, daher hat jede Zeile nur für den entsprechenden Einzelcluster die Masse 1.
Schon die erste Aktualisierung bringt keine Verschiebung, der Zielfunktionswert ist null und das Konvergenzmerkmal ist wahr. Weist reale Daten eine größere Masse auf der leeren Menge auf, prüfen Sie, ob der Ausreißerabstand zu klein gesetzt ist.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
