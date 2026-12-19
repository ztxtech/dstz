# Entwicklungsumgebung und Arbeitsablauf

Die folgenden Befehle werden im Wurzelverzeichnis des Repositorys ausgeführt. Die Basistests benötigen nur NumPy und pytest. Für die Kombinationstests der drei Backends, der Diagrammausgabe, der Dokumentation und der unabhängigen Referenzbibliotheken wird Python 3.12 empfohlen.

```bash
python -m pip install -e . pytest
python -m pytest
```

## Vollständige Validierung

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` listet die übersprungenen Tests und deren Gründe auf. Bei Installation nur der Basispakete werden die Tests der optionalen Backends und der Referenzbibliotheken übersprungen. Bevor man Änderungen an diesen Modulen einreicht, soll man sie in einer Umgebung mit den entsprechenden Abhängigkeiten erneut ausführen.

## Forschungszweige aus Aufsätzen erweitern {#research-branches}

Beim Lesen der in der Aufsatzbibliothek erfassten Literatur, bei der Bearbeitung von Reproduktionsanfragen oder beim Nachschlagen anderer Aufsätze gilt: Zuerst in einem Satz die Frage notieren, die der Aufsatz beantwortet, und dann mit den [Forschungszweigen des praxisorientierten Lernens](../guides/tutorial/index.md#branches) abgleichen. Schon ein einziger Originalaufsatz kann einen neuen Zweig einbringen. Klassische Anthologien, Methodenbibliotheken und vorhandene APIs sind nur Einstiegspunkte zum Auffinden verwandter Inhalte.

Jedes Mal, wenn man auf eine verortbare Formel, einen Algorithmus oder eine Aussage stößt, hält man sie nach der [Kennzeichnung nach dem Original](documentation.md#paper-methods) fest und prüft, wie weit die derzeitige Implementierung und das Tutorium reichen.

Zum Beispiel behandelt das vorhandene Kursmaterial die Frage, welche Elemente in einer Menge enthalten sind. Fragt der Aufsatz weiter, wie die Reihenfolge gleicher Mitglieder die Unterstützung beeinflusst, so verliert die ursprüngliche Mengendarstellung die zur Beantwortung nötige Information. Dann muss man die [zufällige Permutationsmenge](../guides/tutorial/ranking.md) einführen. Unter derselben Darstellung kann man durch einen Wechsel der Rangordnungs-Fusionsregel direkt in jenem Abschnitt ein Vergleichsexperiment ergänzen.

Nachdem ein neuer Zweig bestätigt ist, erledigt man in derselben Aktualisierung die folgenden Arbeiten.

1. In einer geeigneten Einheit einen Unterabschnitt ergänzen oder für eine Richtung, die eine eigenständige Darstellung braucht, eine neue Einheit anlegen. Das neue Problem, die zentralen Annahmen und die Fundstelle im Original klar schreiben und eine nachrechenbare [Vergleichsübung](../guides/tutorial/papers.md#extend) angeben. Rein theoretische Arbeiten lassen sich über Definitionen, Aussagen oder Gegenbeispiele erklären; fehlen geeignete Schnittstellen, demonstriert man zuerst von Hand oder mit einfachem Python.
2. In der Tabelle der Forschungszweige von `docs/guides/tutorial/index.md` die Richtung eintragen und direkt auf die Übung verlinken. In `papers.md` die repräsentativen Aufsätze und die dazugehörigen Übungen auflisten. Bei neuen Einheiten zugleich die Reihenfolge für das Selbststudium und `tutorial_navigation` in `mkgenerate/mkinfo.json` aktualisieren.
3. Die Navigation gemäß dem [Ablauf zur Dokumentationspflege](documentation.md) synchronisieren, die Tutoriumsbeispiele und den strengen Build ausführen und prüfen, dass Leserinnen und Leser die Übung sowohl über die Zweigtabelle als auch über den Aufsatzeintrag finden.

## Einen Algorithmus ergänzen

Erhält man eine DOI über ein Issue, prüft man zunächst nach dem [Ablauf zur Aufsatzreproduktion](paper.md) das Original, die vorgeschlagenen Änderungen und die Ergebnisse der isolierten Tests.

1. Zuerst ein minimales, von Hand nachrechenbares Beispiel schreiben und den Rahmen der Unterscheidung, die Bedeutung der leeren Menge und die Normalisierung der Massen erklären. Tests für Konflikt, Grenzfälle und ungültige Eingaben ergänzen.
2. Das Modul nach [Architektur und Erweiterung](architecture.md) auswählen. Fokalelement-Operationen und numerische Backends wiederverwenden, die vorhandene Aufrufweise beibehalten.
3. In der Funktionsdokumentation Eingaben, Rückgabewerte, Ausnahmen, Beispiele und die Herkunft der Formeln angeben. Beim Vergleich mit anderen Bibliotheken Version, abweichende Konventionen und den [tatsächlich validierten Umfang](validation.md) festhalten.
4. In der Benutzerdokumentation eine vollständige Aufgabe vorführen. Neue Module oder Navigationsänderungen gemäß dem [Ablauf zur Dokumentationspflege](documentation.md) synchronisieren, die erzeugten Unterschiede prüfen und anschließend die vollständige Validierung ausführen.

Die Konfiguration der kontinuierlichen Integration liegt in `.github/workflows/ci.yml`. Die Basistests decken Python 3.9, 3.11 und 3.13 ab. Python 3.9 verwendet Ubuntu 24.04, weil `actions/setup-python` auf Ubuntu 26.04 kein entsprechendes x64-Installationspaket hat. Numerische Aufgaben verwenden Python 3.12, Dokumentationsaufgaben Python 3.13. Das Erstellen des Distributionspakets und die Veröffentlichung auf PyPI verwenden unterschiedliche Arbeitsabläufe.
