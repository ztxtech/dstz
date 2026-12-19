# Architektur und Erweiterung

## Welche Module eine Evidenz durchläuft

Am Beispiel zweier Wettervorhersagen bestimmt `Element({"雨"})` die Bedeutung eines Ereignisses, `Evidence` zeichnet die ihm zugewiesene Masse auf. `ds_rule` schneidet die Fokalelemente, summiert die Produkte der Massen und normalisiert mit der Summe der nichtleeren Massen. Wird stattdessen eine Permutation verwendet, entscheidet die Permutationsschnittmenge, welche Seite die Reihenfolge behält. Die Schritte zur Massenkombination lassen sich weiterhin wiederverwenden.

| Zuständigkeit | Modul | Bei Erweiterung zu beachtende Konvention |
| --- | --- | --- |
| Ereignisse und Verteilungen | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | Der Wert des Schlüssels bestimmt die Gleichheit. Schlüssel nach dem Einfügen in ein Wörterbuch nicht ändern. Gewichte sind Gleitkommazahlen, jeder Algorithmus prüft die Normalisierungsanforderungen getrennt |
| Struktur der Fokalelemente | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | Mengen, Permutationen und Graphen haben unterschiedliche leere Werte und Schnittoperationen. Tupelatome des Produktrahmens liegen innerhalb einer Menge |
| Evidenzoperationen | [evpiece](../api/evpiece/index.md) | Einwertige binäre Operationen verwenden `combine_focals` wieder. Ob Konflikt behalten, normalisiert oder neu verteilt wird, entscheidet die Regel |
| Numerische Darstellung | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | Die letzte Achse des Arrays kodiert Teilmengen nach derselben Atomreihenfolge, führende Achsen dienen der Stapelung. Unterschiede zwischen den numerischen Bibliotheken sind im Backend gebündelt |
| Lernen | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | Drei Ausgabearten unterscheiden: Klassen-Evidenz, Masse einer einzelnen Klasse plus Gesamtmenge, vollständige Basiswahrscheinlichkeitszuweisung |
| Speichern und Zeichnen | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | JSON zeichnet Fokalelementtyp und Gewichte auf. Zeichnen lädt Matplotlib bei Bedarf |

## Ein numerisches Backend hinzufügen

Array-Algorithmen beziehen über `dstz.math.backend` den Namensraum der Arrays, die Umwandlung in doppelte Genauigkeit und spezielle Funktionen. Das aktuelle Backend liegt in einem `ContextVar`; beim Verlassen von `use_backend` wird die vorherige Wahl wiederhergestellt. Auch wenn in einem Codeblock eine Ausnahme geworfen wird, bleibt die äußere Einstellung wirksam.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

Beim Hinzufügen eines Backends registriert man den Namen in `dstz/math/backend.py` und behandelt in demselben Modul die Unterschiede bei Gerät, Genauigkeit, Ausstrahlung (Broadcasting) und speziellen Funktionen. Übergeordnete Algorithmen, die die gemeinsamen Operatoren verwenden, müssen nicht geändert werden. `tests/test_backend.py` prüft die Importstellen numerischer Bibliotheken im Paket, die Wiederherstellung des Kontexts sowie die Übereinstimmung spärlicher und Arrays-Ergebnisse. Ein neues Backend muss außerdem die entsprechenden Gradienten- und Stapeltests ergänzen.

Die spärliche `Evidence` speichert Python-Gleitkommazahlen. `mass_vector` kodiert sie in ein Array, `from_mass_vector` und `edl.to_evidence` wandeln ein einzelnes Ergebnis zurück in ein Objekt. Trainingsverluste sollten direkt Tensoren verwenden; nach der Rückwandlung in Objekte lässt sich auf diesem Pfad nicht mehr rückwärts differenzieren.

## Wie partielle Elimination Konflikt bewahrt

Die [Netzwerkinferenz](../api/evpiece/network.md) stellt multivariate Fokalelemente als Gruppe zulässiger Belegungen dar. Beim Eliminieren einer Variablen verbindet man zuerst die Faktoren, die diese Variable enthalten, verlangt Gleichheit aller gleichnamigen Spalten, entfernt dann diese Spalte und fasst Fokalelemente mit gleicher Projektion zusammen. Variablen werden in der Reihenfolge ihres ersten Auftretens verarbeitet, der Rückgabewert wird in Abfragereihenfolge geordnet.

Unabhängige Komponenten mit nur noch null Spalten haben weiterhin zwei Ergebnisse. `{()}` bedeutet, dass eine zulässige Belegung existiert, die leere Menge bedeutet, dass es keine gibt. Eine Komponente zu verwerfen unterschätzt den Konflikt. Für unnormalisierte Massen verwendet die Verbindung Produkte der Massen. Für normalisierte Massen kann die leere Menge nicht wieder nichtleer werden und darf vorher verworfen werden. Der nichtleere Pfad summiert im logarithmischen Bereich und zieht am Ende den größten logarithmischen Massenwert ab, bevor er exponenziert, um sehr kleine verträgliche Massen nicht fälschlich als null zu deuten.
