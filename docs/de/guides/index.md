---
title: DSTZ installieren und zwei Evidenzen in Python fusionieren
description: DSTZ mit pip installieren und das erste Evidenz-Fusionsbeispiel ausführen. Erweiterungen für Zeichnen, PyTorch-Training und JAX-Ableitungen nach Bedarf installieren.
---

# Installation und Schnellstart

Wenn Sie das zu lösende Problem bereits kennen, können Sie direkt [nach Aufgaben suchen](functions/index.md).
Um beispielsweise zu sehen, wie stark zwei Geräte voneinander abweichen, lesen Sie zuerst [wie sich der Konflikt berechnen lässt](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) und springen dann vom Beispiel zur zugehörigen API, um Formel, Parameter und Rückgabewert zu prüfen.

## Installation

Veröffentlichte Versionen lassen sich mit `python -m pip install dstz` installieren. Dieser Leitfaden wird mit dem Quelltext des Repositorys synchron gehalten; um alle neuen Funktionen auszuführen, installieren Sie die aktuelle Version im Wurzelverzeichnis des Repositorys.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

Das Basispaket benötigt Python 3.9 oder neuer und NumPy. Die Erweiterungen `plot`, `edl` und `torch` unterstützen ebenfalls Python 3.9 oder neuer; die Erweiterung `jax` installiert JAX 0.8.1 oder neuer, was Python 3.11 oder neuer erfordert. Um alle Tutorials auszuführen, wird Python 3.12 empfohlen; installieren Sie die Erweiterungen nach Bedarf.

| Zweck | Python-Mindestversion | Installationsbefehl |
| --- | --- | --- |
| Evidenzdiagramme zeichnen und exportieren | 3.9 | `python -m pip install -e '.[plot]'` |
| Verluste mit Spezialfunktionen über NumPy berechnen | 3.9 | `python -m pip install -e '.[edl]'` |
| PyTorch-Training und Einlesen der Sechs-Sichten-MAT-Daten | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| JAX-Arrays und automatische Differenzierung | 3.11 | `python -m pip install -e '.[jax]'` |
| Alle Beispiele dieses Abschnitts ausführen | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## Erste Fusion

Das Radar weist 0.6 der Masse dem Regen zu und lässt die übrigen 0.4 für die beiden Wetterlagen. Die Bodenstation hat 0.3 der Masse, die kein Regen unterstützt. Prüfen Sie zuerst, wie viel Konflikt zwischen den beiden Vorhersagen besteht.

[![Radar- und Stationsberichte überlappen sich auf vier Arten. Regen und kein Regen stehen mit Masse 0.18 im Konflikt.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

Wenn die beiden Quellen unabhängig sind, teilt die Dempster-Regel die nichtleeren Massen durch `1 − 0.18`. Nach der Fusion beträgt die Masse, die den Regen ausdrücklich unterstützt, 0.5122. Zählt man auch die Fälle hinzu, in denen der Regen nicht ausgeschlossen ist, erreicht die obere Schranke 0.8537.

## Die API parallel zum Beispiel lesen

Von [der Verwendung zweier unabhängiger Berichte](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule) folgen Sie dem Link zu [der API von `ds_rule`](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) und prüfen `forecast = ds_rule(radar, station)` Punkt für Punkt.

| Was Sie prüfen möchten | Welche Spalte | Wie man diesen Aufruf liest |
| --- | --- | --- |
| Warum werden nur zwei Argumente übergeben? | `Parameters` | `ev1` und `ev2` erhalten `radar` bzw. `station`. `curItem` konstruiert Fokalelemente standardmäßig mit `Element` und kann weggelassen werden. |
| Kann das Ergebnis direkt als Regenwahrscheinlichkeit gelten? | `Returns` | `forecast` ist eine neue `Evidence`. Mit `forecast[rain]` lesen Sie die Masse eines einzelnen Fokalelements, mit `bel` und `pl` prüfen Sie den Stützbereich eines Ereignisses. |
| Warum ist der Nenner 0.82? | Formel und `References` | Setzen Sie die Konfliktmasse `K = 0.18` in `1 − K` ein. Hier beträgt die Gesamtmasse beider Eingaben jeweils 1. |
| Was, wenn die beiden Geräte völlig entgegengesetzt sind? | `Raises` | Bei völligem Konflikt ist der Nenner null, und `ds_rule` löst `ValueError` aus. Mit `conflict_mass` lässt sich der Konflikt vorab prüfen. |

Wenn Sie auf eigene Daten umstellen, führen Sie zuerst `Examples` allein aus, prüfen die erwartete Ausgabe unter der Eingabeaufforderung und ersetzen dann die Eingabewerte. Über „Verwendung anzeigen“ kehren Sie zu den Bedienungshinweisen derselben Funktion zurück.

## Nach Aufgaben weiterlesen

Wenn Sie verstehen möchten, warum die Formeln so definiert sind, lesen Sie [Evidenztheorie zum Anfassen](tutorial/index.md). In [Wie zwei Nachrichten zusammengeführt werden](tutorial/combination.md) sehen Sie, woher die vier Massenprodukte oben stammen; anschließend probieren Sie in [Konflikt und Quellenabhängigkeit](tutorial/conflict.md) den Fall aus, dass dieselbe Vorhersage zweimal weitergeleitet wird.

| Was Sie tun möchten | Beispiel |
| --- | --- |
| Bel, Pl und BetP verstehen, die Konfliktbehandlung vergleichen und Intervalle zeichnen | [Aus einer Vorhersage Evidenz lesen](evidence.md) |
| Von der Schnittmengentabelle zur gliedweisen Multiplikation gelangen und viele Berichte stapelweise kombinieren | [Smets' Matrixmethode und schnelle Kombination](matrix.md) |
| Reihenfolge und Konnektivität ausdrücken, Array-Bibliotheken wechseln und Informationsmaße berechnen | [Mengen, Permutationen, Graphen und numerische Backends](structure.md) |
| Aus dem Wetter auf den Straßenzustand schließen oder den nächsten Zeitpunkt vorhersagen | [Multivariate Inferenz und Zustandsvorhersage](network.md) |
| Aus Netzausgaben Evidenz konstruieren und Klassifikations-, Regressions- und Mehrsichtenmodelle trainieren | [Evidenzklassifikations- und Regressionsmodelle trainieren](learning.md) |
| Mengen, Permutationen, Graphen und explizite Nullmassen speichern | [Evidenz mit JSON speichern und wiederherstellen](serialization.md) |
| Konflikt-, Diskontierungs- und Transformationskonventionen mit anderen Bibliotheken abgleichen | [Migration von anderen Evidenzbibliotheken](coverage.md) |
| Eine Paper-DOI einreichen und Kandidatenfunktionen sowie numerische Beispiele ansehen | [Reproduktion eines Paper-Algorithmus beantragen](paper.md) |
