# Von Aufsätzen erzeugte Patches prüfen

Das Einreichungsverfahren steht unter [Reproduktion eines Aufsatzalgorithmus beantragen](../guides/paper.md). Jeder Lauf bearbeitet eine DOI, und der Kandidatencode wird nur in den Actions-Artefakten aufbewahrt. Der Workflow hat keine Berechtigung, ins Repository zu schreiben, Kommentare zu veröffentlichen, zusammenzuführen oder zu veröffentlichen.

Beim Lesen des Originals vergleicht man mit dem [Index der Forschungszweige](../guides/tutorial/index.md#branches). Führt der Aufsatz eine Forschungsrichtung ein, die der Kurs noch nicht abdeckt, ergänzt man nach [Forschungszweige aus Aufsätzen erweitern](index.md#research-branches) eine Übung. Dieser Schritt lässt sich anhand des Originals auch dann ausführen, wenn die Erzeugung des Kandidatenpatches fehlschlägt oder bereits eine gleichwertige Implementierung existiert.

## Zahlenwerte am Original prüfen

1. In `report.json` prüft man die `run_id` gegen die ID am Ende der URL der Actions-Laufseite. `run_attempt` bezeichnet den wievielten Versuch dieses Laufs. Dann prüft man `base`, `doi`, `host`, `pdf_sha256` und die PDF-Seitenzahlen. Die Seitenzahlen werden ab der ersten Seite der Datei gezählt. Kommt `layout_fractions` vor, öffnet man das Original-PDF und prüft Zähler und Nenner einzeln. Nach einer überarbeiteten Preprint-Version vergleicht man zuerst den Dateidigest und prüft dann, ob sich die Formeln geändert haben.
2. Man liest die Funktion und die beiden Rechenbeispiele in `candidate.patch`. Man bestätigt die Konventionen für leere Menge, Gesamtmenge, Konflikt, Normalisierung und Basis des Logarithmus. Stellt ein numerischer Vektor die Potenzmenge dar, sind die Indizes Bitmasken der Teilmengen, und Index 0 entspricht der leeren Menge. Die Erwartungswerte rechnet man mit Beispielen aus dem Original oder einer unabhängigen Herleitung nach. Funktion und Rechenbeispiele stammen aus demselben Modell und können denselben Fehler enthalten.
3. In einem isolierten Arbeitsverzeichnis prüft man den Umfang des Patches und bestätigt, dass er nur `dstz/paper_*.py` und `tests/test_paper_*.py` hinzufügt. Bis zum Abschluss der Prüfung darf man den Patch nicht auf dem eigenen Rechner ausführen.
4. Man vergleicht mit der vorhandenen API. Existiert bereits eine gleichwertige Implementierung, ergänzt man vorzugsweise ein unabhängiges Rechenbeispiel. Wird eine neue Funktion benötigt, wählt man das zuständige Modul nach [Architektur und Erweiterung](architecture.md), führt Stapelberechnungen über `dstz.math.backend` aus und ergänzt Tests für Grenzfälle, Ausnahmen und Backend-Konsistenz. Das Aufrufbeispiel schreibt man in die Benutzerdokumentation, erzeugt die API-Seiten nach [Dokumentation pflegen und veröffentlichen](documentation.md) und prüft die Navigation.

Schritt 3 lässt sich mit den folgenden zwei Befehlen ausführen, um den Umfang der Änderungen anzusehen und zu prüfen, ob der Patch anwendbar ist. Keiner der beiden Befehle schreibt in den Arbeitsbaum.

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## Phasen des Workflows

| Phase | Verarbeitung und Einschränkungen | Fehlersuche |
| --- | --- | --- |
| Anfrage | `scripts/paper_request.py` liest DOI und Ziel aus der Ereignisdatei. Im Formular ist das DOI-Feld maßgeblich. Unzugehörige Bearbeitungen werden direkt übersprungen | Mit der Formularbeschriftung abgleichen und prüfen, ob mehrere verschiedene DOIs vorhanden sind |
| `download` | `scripts/paper_source.py` erkennt arXiv-DOIs; für andere DOIs fragt es bei [OpenAlex](https://developers.openalex.org/) nach offenen Fundorten. Es greift nur auf erlaubte HTTPS-Seiten zu, prüft bei jedem Weiterleitungsschritt die öffentliche Adresse und begrenzt PDFs auf 32 MiB | Offene Version, Dienstratenbegrenzungen und Domänen prüfen. Keine beliebigen URLs in den Downloader aufnehmen |
| `extract` | `pdftotext` extrahiert die ersten 100 Seiten. `scripts/paper_text.py` wählt anhand von Hinweisen wie Ziel, Methode und Beispielen höchstens 9500 Zeichen aus. Lässt sich eine einzelne Formelnummer eindeutig verorten, wird nur der Ausschnitt der betreffenden Seite verwendet und Seitenzahl sowie Nummer werden in die Erzeugungsbeschränkungen geschrieben | `pages` und `equation` prüfen. Bei mehrdeutiger Seitenzahl anhand eines Ausschnitts über mehrere Seiten prüfen. Lässt sich die angegebene Nummer nicht erkennen, kann der Methodenname aus dem Original verwendet werden |
| `model` | Verwendet [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) und [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3) mit CPU-Inferenz. Der Workflow prüft die SHA-256-Prüfsumme von Programm und GGUF | Downloads, Prüfwerte, Exit-Codes und Zeitüberschreitungen prüfen. Bei Aktualisierung der Abhängigkeiten Quellen und Digests erneut prüfen |
| `validate` | `scripts/paper_draft.py` prüft Seitenzahlen, Formelnummern oder Phrasen aus dem Original, beschränkt die Syntax des Funktionskörpers und konstruiert zwei Zusicherungen mit numerischen Konstanten. Unterstützt werden Skalare und eindimensionale Zahlenlisten; boolesche Werte werden aus den Tests ausgeschlossen. Die beiden Erwartungswertgruppen müssen sich innerhalb der Testtoleranz unterscheiden lassen | `validation_errors` hält das konkrete Feld oder die Abbruchstelle fest. Findet das Modell eindeutig keine Belege, wird direkt abgebrochen |
| `pytest`, `failed`, `review` | `scripts/paper_workflow.py` führt die beiden Tests in einer temporären Kopie aus. Nicht beendete Ausführung, Fehlschlag und ausstehende manuelle Prüfung entsprechen diesen drei Zuständen | Bei Testfehlschlag `pytest.txt` prüfen. Die von Hand gerechneten Erwartungswerte nicht durch Funktionsausgaben ersetzen |

Bei der Umwandlung von PDF in Text können Bruchstriche verschwinden. `fraction_hints` verlangt, dass die Nummer im Seitenausschnitt nur einmal vorkommt, rechts vom Gleichheitszeichen Leerraum steht und Zähler und Nenner in derselben Spalte stehen. Zwei einfache Brüche können nebeneinander erscheinen. Enthält eine Zeile noch andere Operationen oder Fließtext, behält der Workflow nur den Originaltext, damit `K / S + 1` nicht zu `K / S` abgeschnitten wird. Endet der Ausschnitt mitten in der Nennerzeile, zeigen Auslassungspunkte am Ende an, dass die Zeile unvollständig ist; der Workflow lässt dann den Bruchhinweis weg. Modell und Prüfer sehen dieselben Bruchhinweise.

`attempt` bezeichnet die Zahl der Modellerzeugungen innerhalb des aktuellen Laufs; jede Inferenz dauert höchstens 660 Sekunden. Wird die erste Ausgabe abgeschnitten, verwirft der Workflow den unvollständigen Inhalt und bittet das Modell um eine kürzere Antwort. Hat der erste Entwurf einen Formatfehler, korrigiert das Modell ihn anhand des gemeldeten Feldes. Beide Fälle zusammen erlauben höchstens eine Wiederholung; Testausgaben werden nicht an das Modell zurückgegeben.

Bei der Prüfung eines Rechenbeispiels liest man zuerst `inputs` in der Reihenfolge der Parameter. Akzeptiert die Funktion nur ein `list[float]`, bedeuten sowohl `[2, 0]` als auch `[[2, 0]]` die Übergabe eines Vektors. Zwei skalare Parameter verwendet man als `[2, 0]`. Ist der Funktionskörper wegen mehrfach maskierter Zeilenumbrüche nicht parsbar, stellt man zuerst die Zeilenumbrüche wieder her und führt dann dieselbe Syntax- und Parameterprüfung aus. Die Diagnose unterscheidet Syntaxfehler, nicht definierte Variablen, Parameterumschreibung und fehlende Rückgabewerte.

PDF-Umwandlung, Inferenz und Tests verwenden jeweils einen netzwerkisolierten, unprivilegierten Nur-Lese-Container. Pro Lauf wird nur das Eingabeverzeichnis der jeweiligen Phase eingehängt, und Speicher, Prozesszahl sowie Laufzeit werden begrenzt. Der Testcontainer erhält nur Paketquelltext und Kandidatendateien. Temporäre PDFs, Ausschnitte, Modelle und Repository-Zugangsdaten gelangen nicht in das Prüfpaket.

## Prüfung und Wiederholung

Offline-Tests decken Ereignisse, offene Quellen, Ausschnitte, Patches und Containerparameter ab und verwenden von Hand geschriebene Fixtures zur Simulation externer Prozesse. Echte Inferenz erfordert den Workflow-Lauf im Standardzweig von GitHub. Betreuer können ihn manuell auslösen, ohne ein öffentliches Issue anzulegen.

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

Man öffnet den entsprechenden Lauf und prüft Status und Artefakte. Bei manuellen Läufen ersetzt die Laufnummer die Issue-Nummer im Namen des Artefakts. Bei der Wiederholung derselben Aufgabe unterscheidet man Artefakte anhand der Laufzählung.
