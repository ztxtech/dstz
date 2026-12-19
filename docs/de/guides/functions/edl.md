# Klassifikations- und Regressionsmodelle trainieren

[`dstz.edl` API](../../api/edl.md)

## Klassifikationswahrscheinlichkeiten von der Evidenz unterscheiden, die Klassen direkt stützt {#usage-dstz.edl.Opinion}

[`Opinion` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.Opinion)

Bei einem Klassifikationsbericht können Sie die vorhergesagten Wahrscheinlichkeiten zusammen mit der Masse anzeigen, die keiner konkreten Klasse zugewiesen ist.
Im Beispiel erhält die erste Klasse direkt Masse 0.5, weitere 0.5 verbleiben bei der Gesamtmenge.
Nachdem beide Klassen diese Masse gleichmäßig teilen, wird die vorhergesagte Wahrscheinlichkeit der ersten Klasse 0.75.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## Vorhersagestandardabweichung für eine einzelne Beobachtung berechnen {#usage-dstz.edl.Prediction}

[`Prediction` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.Prediction)

Um den Schwankungsbereich der nächsten Beobachtung anzugeben, addieren Sie zuerst beide Varianzen und ziehen dann die Quadratwurzel.
Im folgenden Beispiel beträgt der Vorhersagemittelwert 5, die Rauschvarianz 2 und die Posteriorvarianz des Mittelwerts 1; die Vorhersagestandardabweichung liegt daher bei etwa 1.732.
Wenn Sie nur die Standardabweichung des Mittelwerts selbst interessiert, ziehen Sie die Quadratwurzel nur für den zweiten Term.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## Evidenz des Klassifikationskopfs in vorhergesagte Wahrscheinlichkeiten umrechnen {#usage-dstz.edl.dirichlet}

[`dirichlet` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.dirichlet)

Geben Sie nichtnegative Evidenz in der Klassenreihenfolge des Trainings an und erhalten Sie ihre Größenordnung; skalieren Sie die Summe nicht zuerst auf 1.
Im Beispiel erhält nur die erste Klasse 2 Einheiten Evidenz, die zweite Klasse hat dennoch eine vorhergesagte Wahrscheinlichkeit von 0.25, weil beide Klassen denselben gleichförmigen Prior teilen.
Wenn Sie eine Klasse auswählen müssen, nehmen Sie die Spalte mit der höchsten Wahrscheinlichkeit und schlagen Sie das Label in derselben Reihenfolge nach.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## Wetterklassifikationsergebnisse an Evidenzkombinationsregeln übergeben {#usage-dstz.edl.to_evidence}

[`to_evidence` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.to_evidence)

Entnehmen Sie eine Vorhersage aus der Charge und tragen Sie Regen und kein Regen in der Reihenfolge der Ausgabespalten ein.
Die im Beispiel abgefragte 0.5 gehört zur Gesamtmenge beider Labels und bedeutet, dass die Hälfte der Masse die beiden Wetterarten nicht unterscheiden kann.
Vor der Fusion mit dem Ergebnis einer anderen Wetterstation prüfen Sie, ob beide Seiten dieselben Labels verwenden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## Evidenz derselben Probe aus verschiedenen Ansichten zusammenführen {#usage-dstz.edl.fuse_views}

[`fuse_views` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.fuse_views)

Ordnen Sie die Ansichten derselben Probe zeilenweise an und stellen Sie sicher, dass dieselbe Spalte stets dieselbe Klasse betrifft.
Beide Ansichten geben der ersten Klasse 2 Einheiten Evidenz; nach der Fusion ergibt sich 6, und die andere Klasse, die nur von der zweiten Ansicht gestützt wird, erhält 1.
Diese beiden Zahlen können 1 überschreiten; wenn Sie Wahrscheinlichkeiten angeben möchten, übergeben Sie das Fusionierungsergebnis an dirichlet.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## Den Klassifikationsverlust an einer Probe mit Evidenz null prüfen {#usage-dstz.edl.classification_loss}

[`classification_loss` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.classification_loss)

Beim Debuggen des binären Trainings verwenden Sie zuerst Evidenz null und das One-Hot-Label der ersten Klasse und halten das Regularisierungsgewicht null.
Der Standardquadratfehler enthält die Varianz der Wahrscheinlichkeit und ergibt 0.6667. Mit Logarithmusverlust beträgt die Wahrscheinlichkeit der wahren Klasse die Hälfte, was 0.6931 entspricht.
Vergleichen Sie Verluste verschiedener Epochen stets mit derselben Berechnungsart. Wollen Sie `kind="digamma"` oder einen von null verschiedenen `kl_weight` mit NumPy ausprobieren,
führen Sie im Wurzelverzeichnis des Repositorys zuerst `python -m pip install -e '.[edl]'` aus, um SciPy zu installieren.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## Die Summe der Verlustterme im Mehransichtstraining nachprüfen {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.multiview_loss)

Das folgende Beispiel berechnet die Digamma-Funktion mit NumPy; führen Sie im Wurzelverzeichnis des Repositorys zuerst `python -m pip install -e '.[edl]'` aus, um SciPy zu installieren.
Mehrere Ansichten derselben Probe teilen sich ein One-Hot-Label; dem Label muss keine Ansichtsdimension hinzugefügt werden.
Im Beispiel tragen beide Ansichten keine Evidenz, jede erzeugt 1 Verlust, das Fusionierungsergebnis trägt weitere 1 bei, zusammen 3.
Benötigt das Training einen Batch-Mittelwert, mitteln Sie das Rückgabeergebnis über die Proben.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## Rohwerte des Regressionskopfs in gültige Parameter umwandeln {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.nig_parameters)

Die letzte Netzwerkschicht gibt für jedes Ziel vier reelle Zahlen aus; übergeben Sie diese vier Spalten gemeinsam an die Umwandlung.
Im Beispiel bleibt der Mittelwert 2 aus der ersten Spalte erhalten. Die letzten drei Spalten erhalten die Eingabe null; nach der Umwandlung beträgt der Formparameter etwa 1.6931 sowie Präzisionsgewicht und Skala etwa 0.6931.
Für Vorhersagevarianz und Trainingsverlust werden dieselben Parameter verwendet, damit die Umwandlung nicht doppelt erfolgt.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## Beobachtungsrauschen und Unsicherheit des Mittelwerts getrennt betrachten {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.regression_prediction)

Beim Vergleich zweier Regressionsmodelle verwenden Sie Ziele in derselben Einheit und bereits umgewandelte vierspaltige Parameter und betrachten beide Varianzen getrennt.
Die 1.0 im Beispiel beschreibt nur die Posteriorvarianz des Mittelwerts; das Datenrauschen trägt weitere 2.0 bei.
Zur Beurteilung des Vorhersagefehlerbereichs einer einzelnen Beobachtung verwenden Sie die zusammengefasste Vorhersagevarianz von 3.0.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## Den Regressionsverlust prüfen, wenn die Vorhersage das Ziel trifft {#usage-dstz.edl.regression_loss}

[`regression_loss` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl.regression_loss)

Das folgende Beispiel berechnet die Logarithmus-Gammafunktion mit NumPy; führen Sie im Wurzelverzeichnis des Repositorys zuerst `python -m pip install -e '.[edl]'` aus, um SciPy zu installieren.
Bereiten Sie für jede Parametergruppe einen Zielwert vor und setzen Sie das Ziel zunächst genau auf den Vorhersagemittelwert.
Im Beispiel verschwindet das Residuum, damit auch die Evidenzbestrafung; die Vorhersageverteilung hat dennoch Breite, und die negative Log-Likelihood beträgt 0.9808.
Um die Wirkung des Regularisierungskoeffizienten zu sehen, setzen Sie das Ziel auf 1 und vergleichen das Ergebnis mit Koeffizient null und mit dem Standardwert.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Spaltenreihenfolge und Wertefehler der Regressionsparameter aufspüren {#usage-dstz.edl._nig_components}

[`_nig_components` · Prinzip und Parameter ansehen](../../api/edl.md#dstz.edl._nig_components)

Prüfen Sie bei Anbindung eines externen Modells zuerst eine Zeile bereits umgewandelter Parameter, ob die dritte Spalte den Formparameter enthält.
Der im Beispiel zerlegte dritte Term ist 2 und erfüllt damit die Forderung, dass er beim Berechnen der Varianz größer als 1 sein muss.
Wenn diese Spalte noch Rohwerte des Netzwerks enthält, wandeln Sie die ganze Zeile zuerst mit nig_parameters um.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
