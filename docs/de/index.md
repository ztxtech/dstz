---
title: "Python-Bibliothek: Dokumentation und Tutorien"
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ Evidenztheorie {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Package on PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT License](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Source on GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

Eine Wetterstation hat 0.42 Evidenz für Regen und 0.18 für keinen Regen; die restlichen 0.40 lassen sich derzeit nicht zuordnen. Wie kann man diesen Anteil bewahren? Und wie berechnet man den Konflikt, wenn ein anderes Gerät die entgegengesetzte Beurteilung liefert?

[![Wetterstation mit 0.42 für Regen, 0.40 für beide Ausgänge und 0.18 für keinen Regen](assets/weather.png){ .lesson-figure }](assets/weather.png)

Beginnen Sie mit [einer Wettervorhersage](guides/evidence.md), berechnen Sie mit DSTZ in Python das Glaubensintervall, vergleichen Sie die [Dempster–Shafer-Kombinationsregel](guides/tutorial/combination.md) und zeichnen Sie das Ergebnis. Mit [zufälligen Permutationsmengen und zufälligen Graphmengen](guides/tutorial/graphset.md) lassen sich außerdem Reihenfolge und Zusammenhang erhalten, und mit [evidentiellem Deep Learning](guides/tutorial/deep.md) lässt sich die Vorhersageunsicherheit schätzen.

Für ein systematisches Studium beginnen Sie mit [Evidenztheorie durch eigenes Tun](guides/tutorial/index.md). Erklären Sie zuerst, worin sich zwei Aufzeichnungen unterscheiden, die beide eine Regenwahrscheinlichkeit von 50 % melden, und folgen Sie dann den Beispielen bis zu den Funktionsimplementierungen. Suchen Sie schließlich im [Lieferexperiment](guides/tutorial/lab.md) eine doppelte Nachricht, die die Entscheidung verändert.

In der [Methodenbibliothek zur Evidenztheorie](https://ztxtech.github.io/dstz/de/) finden Sie Algorithmen nach Aufsatz oder Funktionsname, können Originalabbildungen und -tabellen, mathematische Herleitungen und Funktionsimplementierungen ansehen sowie Python-Beispiele und Tests kopieren. Einen Einstieg bietet [evidentielles Deep Learning zur Klassifikation](https://ztxtech.github.io/dstz/de/#method/edl): Wählen Sie im [Aufsatz-Stammbaum](https://ztxtech.github.io/dstz/de/#map/edl) Vorgänger, Nachfolger und ähnliche Schlagwörter, um klassische und aktuelle Arbeiten der einzelnen Richtungen zu vergleichen. Alternativ können Sie die [Chronologie nach Schlagwörtern](https://ztxtech.github.io/dstz/de/#map/all) durchblättern oder die [täglich aktualisierte Aufsatzbibliothek](https://ztxtech.github.io/dstz/de/#papers) durchsuchen.

| Einstieg | Was Sie hier finden |
| --- | --- |
| [Tutorial](guides/tutorial/index.md) | Übungen aus „Evidenztheorie durch eigenes Tun“, die [Forschungslinien](guides/tutorial/traditions.md), die [30 Kapitel der klassischen Anthologie](guides/tutorial/classics.md) und [Themenaufsätze](guides/tutorial/papers.md) |
| [Benutzerhandbuch](guides/index.md) | Installation und Schnellstart oder [Funktionen nach Aufgabe suchen](guides/functions/index.md) mit Hinweisen zu Eingaben, Optionen und Ausgaben |
| [API](api/index.md) | Funktionssignaturen, Parameter, Rückgabewerte, Ausnahmen und Aufrufbeispiele nach Modul |
| [Entwicklungsdokumentation](development/index.md) | Codeschichten, Backend-Erweiterungen, Algorithmusherkunft, Reproduktionsexperimente, Tests und Dokumentationspflege |
