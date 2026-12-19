---
title: Evidenzklassifikations- und Regressionsmodelle mit PyTorch trainieren
description: Mit DSTZ und PyTorch vorhersagen, ob es regnet und wie viel, einen evidenziellen Klassifikationskopf trainieren, zwei Sichten fusionieren und aus den Ausgaben eines Regressionsmodells die Vorhersageunsicherheit schätzen.
image: assets/forecast-density.png
---

# Evidenzklassifikations- und Regressionsmodelle trainieren

Wir setzen das Beispiel der [Wettervorhersage](evidence.md) fort. Die Wetterstation liefert nun eine Reihe von Sensorwerten, und wir trainieren ein Netz, das vorhersagt, ob es regnet. Das Modell muss für jede Klasse die Stützung angeben und zugleich Raum für das lassen, was es nicht unterscheiden kann.

Mit `python -m pip install -e '.[edl,torch,jax]'` im Wurzelverzeichnis des Repositorys lassen sich alle Beispiele dieser Seite ausführen; empfohlen wird Python 3.12. Für die Tensorrechnung mit PyTorch genügt `.[torch]`. Die Spezialfunktionen in den NumPy-Beispielen und das Einlesen der MAT-Daten benötigen beide SciPy; für die alleinige Reproduktion des Sechs-Sichten-Experiments installieren Sie `.[edl,torch]`.

## Dieselbe vorhergesagte Wahrscheinlichkeit kann zu verschiedener Evidenz gehören

Das Netz gibt für jede Klasse eine nichtnegative Zahl `e` aus. Bei gleichmäßiger Basisrate erhält jede der K Klassen einen Einheitsprior, woraus die Konzentration `α = e + 1` entsteht. Die Gesamtstärke `S = sum(α)` bestimmt, wie viel Masse noch für die Gesamtmenge übrig bleibt.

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

Beide Vorhersagen liefern eine Regenwahrscheinlichkeit von 75 %. Die erste Evidenz behält die Hälfte ihrer Masse für die Gesamtmenge, die zweite nur ein Sechstel. Speichert man nur die Wahrscheinlichkeit, geht dieser Unterschied verloren.

[![Beta(3, 1) und Beta(9, 3) haben denselben Mittelwert 0.75. Die zweite Verteilung ist stärker konzentriert.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

Im binären Fall genügt es, die eine Komponente der Regenwahrscheinlichkeit herauszugreifen, um ihre Dichte mit einer Beta-Verteilung zu zeichnen. Die gestrichelte Linie markiert den gemeinsamen Mittelwert der beiden Vorhersagen.

| Größe | Formel | Wo sie verwendet wird |
| --- | --- | --- |
| Einzelklassenmasse `belief` | `e / S` | Der Teil, der eine Klasse stützt |
| Massen der Gesamtmenge `uncertainty` | `K / S` | Der Teil, der noch keiner Klasse zugewiesen ist |
| Vorhergesagte Wahrscheinlichkeit `probability` | `α / S` | Die Entscheidung nach gleichmäßiger Aufteilung der Gesamtmengenmasse |

## Anschluss an klassisches DST

Ein zweites, unabhängiges Gerät gibt `[0, 2]` aus und neigt zu keinem Regen. Wandeln Sie die Evidenzen beider Geräte in Massenzuweisungen um und kombinieren Sie sie dann nach Dempster.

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

Die beiden Meinungen stehen einander entgegen, die Konfliktmasse beträgt `0.5 × 0.5 = 0.25`. Die übrigen drei Fokalelemente erhalten je ein Drittel. Mit `plot_evidence(result)` lassen sich die Intervalle ansehen. Sollen Graphenfokalelemente kausale Kanten oder Pfade ausdrücken, müssen Kanten und Graphenoperationen getrennt übergeben werden; die Klassifikationswerte allein tragen diese Information nicht.

## Einen Klassifikationskopf mit PyTorch trainieren

`classification_loss` verlangt **nichtnegative Evidenz** und One-Hot-Etiketten gleicher Form. Behandeln Sie die Rohausgabe des Netzes mit Softplus. Der Rückgabewert behält die Stapeldimension; wie aggregiert wird, entscheidet die aufrufende Stelle.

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

`kind="mse"` ist der erwartete quadratische Fehler einschließlich Vorhersagevarianz, `"log"` die negative logarithmierte marginale Likelihood, `"digamma"` die erwartete Kreuzentropie. Wählen Sie eine der drei. `kl_weight` ist standardmäßig 0. Übergibt man `min(1.0, epoch / 10)`, wächst die Strafe für Evidenz der falschen Klasse in den ersten zehn Epochen schrittweise an. Zu prüfen, ob der Verlust nach einem Schritt sinkt, bestätigt die Gradientenverbindung; die Generalisierungsleistung muss man getrennt an zurückgehaltenen Daten messen.

## Zwei Sichten gemeinsam trainieren

Stapeln Sie die Evidenzen verschiedener Sensoren in der Form `(..., Sichten, Klassen)`, wobei die Klassenreihenfolge in allen Sichten gleich sein muss. `fuse_views` verwendet nur Einzelklassen und die Gesamtmenge und spart so die Aufzählung der Potenzmenge. Bei zwei Sichten berechnet es für jede Klasse `e₁ + e₂ + e₁ e₂ / K`, was sich aus dem Verhältnis von Einzelklassenmasse zu Gesamtmengenmasse nach der Dempster-Kombination ergibt.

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

`multiview_loss` addiert das `digamma`-Risiko jeder Sicht und des fusionierten Ergebnisses zusammen mit einer KL-Regularisierung. Die Eingabe sind verschiedene Messungen derselben Stichproben. Kopiert man die Ausgabe eines Geräts zweimal, zählt die Dempster-Kombination die Stützung doppelt. Bei Quellen, die sich überlappen können, kann man in der Inferenzphase die [vorsichtige Konjunktion](evidence.md) heranziehen.

### Ein Trainingslauf auf handschriftlichen Ziffern mit sechs Sichten

Laden Sie die [ursprüngliche MAT-Datei aus dem Repository der TMC-Autoren](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat) herunter und führen Sie den folgenden Befehl im Wurzelverzeichnis des Repositorys aus; ersetzen Sie das letzte Argument durch den Dateipfad. Das Skript prüft die Prüfsumme der Daten; die Daten werden nicht mit dem Paket verteilt.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

Die sechs Merkmalsgruppen stammen von derselben Ziffer. Jede Gruppe erzeugt mit einer linearen Schicht und Softplus Evidenz für zehn Klassen. Am Ende des Laufs gibt `accuracy` den Anteil korrekter Vorhersagen an, `uncertainty` ist die mittlere Gesamtmengenmasse, und `brier` misst den quadratischen Fehler zwischen vorhergesagten Wahrscheinlichkeiten und wahren Etiketten. Datenaufteilung, Vorverarbeitung und eine Reihe vergleichbarer Ergebnisse finden Sie unter [Algorithmusvalidierung und Reproduktion](../development/validation.md).

## Ein Regressionskopf sagt die Regenmenge voraus

Ersetzen Sie den Klassifikationskopf durch vier Ausgaben und wandeln Sie sie mit `nig_parameters` in die Parameter `(γ, ν, α, β)` der Normal-Invers-Gamma-Verteilung um. `γ` ist der vorhergesagte Mittelwert, `ν` das Präzisionsgewicht dieses Mittelwerts, und `α` und `β` sind Form bzw. Skala der inversen Gamma-Verteilung. Gefordert werden `ν > 0`, `α > 1` und `β > 0`.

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

Im ersten Beispiel stimmt das Ziel genau mit dem Mittelwert überein, die Fehlerregularisierung ist null, und die negative Log-Likelihood der Student-t-Verteilung beträgt `ln(8/3)`. Ist die Einheit Millimeter, so betragen die Datenrauschvarianz `β / (α − 1)` und die Posterior-Varianz des Mittelwerts `β / (ν (α − 1))` jeweils 1 Quadratmillimeter, und die Vorhersagevarianz ist 2 Quadratmillimeter. Dieselbe Vorhersagedichte kann aus verschiedenen Parameterkombinationen entstehen. Eine reale Anwendung sollte zusätzlich die Abdeckung der Vorhersageintervalle prüfen; allein aus diesen beiden Werten folgt nicht, dass das Modell kalibriert ist.

## Auf JAX wechseln oder den Klassifikationskopf durch Prototypen ersetzen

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

`prototype_masses` dämpft die Stützung nach dem Abstand zwischen Stichprobe und den einzelnen Prototypen und fusioniert dann mit der Dempster-Regel. Die obige Ausgabe ist bereits eine Masse: die ersten beiden Einträge gehen an die beiden Klassen, der letzte an die Gesamtmenge. Die letzte Achse des Arrays hat die Länge `K + 1`, was etwas anderes bedeutet als die `K` Evidenzwerte des Klassifikationskopfs und die `2**K` Komponenten der vollständigen Potenzmenge.

Während des Trainings bleibt man in Tensorform. `to_evidence` wandelt eine einzelne Stichprobe in Python-Fließkommazahlen um und eignet sich für Auslegung und Entscheidung nach dem Training. Bei der JAX-Kompilierung laufen ungültige Werte als `NaN` weiter; prüfen Sie die Eingaben daher zuerst am Datenzugang. Unter [Algorithmen und Quellen](../development/validation.md) finden Sie die Paper, den Autorencode und den Umfang der Implementierung dieses Pakets.

## Wenn keine Klassiketiketten vorliegen

Evidenzielles C-Mittel-Clustering (ECM) erlaubt es, eine Stichprobe einer Menge aus mehreren Clustern zuzuordnen. Legt man die beiden Anfangszentren auf 0 und 2, so liegt die mittlere Stichprobe 1 genau auf dem Mittelwert der beiden Zentren.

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

Die gesamte Masse dieser Stichprobe liegt auf dem zusammengesetzten Fokalelement. Die erste Spalte ist die leere Menge und steht für den Ausreißeranteil. Je größer `delta`, desto höher die Kosten dafür, Masse der leeren Menge zuzuweisen. Vollständiges Potenzmengen-ECM speichert für jede Stichprobe `2**Clusterzahl` Werte und eignet sich für wenige Cluster. Bei echten Daten sollte man mehrere Anfangszentren vergleichen und das Ergebnis zusammen mit `objective` und `converged` beurteilen.
