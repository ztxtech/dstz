# Dokumentation pflegen und veröffentlichen

## Wo Änderungen hingehören

| Inhalt | Bearbeitungsort | Synchronisierung |
| --- | --- | --- |
| Tutorials | `docs/guides/tutorial/` | Die Kapitel in `tutorial_navigation` als Kurs organisieren, wobei der erste Eintrag den Kurseinstieg bildet |
| Benutzerdokumentation | Leitfäden unter `docs/guides/` | Von einem konkreten Problem ausgehen und vollständige Schritte angeben. Neue Seiten in `guide_navigation` aufnehmen |
| Funktionsleitfäden | `Usage:` und `Examples:` in `dstz/` | `docs/guides/functions/` wird automatisch erzeugt. Chinesische Modultitel werden in `usage_titles` konfiguriert |
| API | Modul- und Funktions-Docstrings unter `dstz/` | Google-Stil verwenden; Typen, Optionen, Rückgabewerte, Ausnahmen und `Examples` stimmen mit der Signatur überein. `docs/api/` wird vom Generator gepflegt |
| Entwicklungsdokumentation | `docs/development/` | Modulgrenzen, Algorithmusherkunft, Prüfmethoden und Arbeitsabläufe festhalten. Neue Seiten in `development_navigation` aufnehmen |

`docs/index.md` dient nur der Navigation. Repository und Distributionspaket verwenden `README.md`. Die Quelldatei für Seitenthema, Navigation und Dokumentationsabhängigkeiten ist `mkgenerate/mkinfo.json`; ihre erzeugten Ergebnisse sind `mkdocs.yml`, `docs/requirements.txt`, die Funktionsleitfäden und die API-Seiten.

## Funktionsdokumentation

Jede Klasse, jede Funktion und jede Methode entspricht einem Nutzungseintrag, einschließlich privater und lokaler Funktionen. Wieder exportierte Aliasse desselben Objekts teilen den Eintrag an der Definitionsstelle. Man kann für dieselbe Funktion den [Nutzungseintrag](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) und die [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) vergleichen.

In einem Google-Docstring fügt man `Usage:` nach Zweck und Grundprinzipien und vor der Parametertabelle ein. Die erste Zeile enthält einen eigenständig lesbaren Aufgabentitel; nach einer Leerzeile erklärt man, wann man die Funktion einsetzt, wie man Eingaben vorbereitet und wie man die tatsächliche Ausgabe des Beispiels liest. Beispielcode steht nur in `Examples:`; beide Stellen verwenden ihn gemeinsam.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

Die Nutzungsseite entnimmt die Aufgabenbeschreibung aus `Usage:` und hängt das interaktive Protokoll aus `Examples:` an. Die API-Seite wandelt `Usage:` über Vorlagen unter `docs/templates/` in einen Link auf diesen Eintrag um. Beide verorten Einträge über das definierende Modul und den Objektnamen, sodass eine Änderung des chinesischen Titels den Link nicht ändert.

1. Der erste Satz nennt den Zweck. Beim Algorithmus definiert man zuerst die Symbole und gibt dann die zur Implementierung passende Formel an. Docstrings mit LaTeX beginnen mit `r"""`. Formeln im Fließtext verwenden `$...$`, abgesetzte Formeln beginnen und enden mit `$$` in eigenen Zeilen, mit Leerzeilen davor und danach und linksbündig zum Text. Eine zusätzliche Einrückung um vier Leerzeichen macht den Text zum Codeblock.
2. `Args:` erklärt für jeden Parameter Bedeutung, Wertebereich, Standardverhalten und alle endlichen Optionen. Typen dürfen in der Signatur oder in Klammern nach dem Parameternamen stehen. Gibt es nur `self` oder gar keine Parameter, schreibt man im Text `**Args:** Keine Argumente erforderlich.` und beschreibt das verwendete Objekt oder den Kontext.
3. `Returns:` nennt den Rückgabetyp und die Bedeutung jedes Teils; auch bei In-place-Operationen gibt man an, dass `None` zurückgegeben wird. Bei Bedarf beschreibt man Form, Achsenreihenfolge, Masse der leeren Menge, Normalisierung, Einheiten, Geräte und Seiteneffekte. Den Abschnitt `Yields:` ergänzt der Generator, Ausnahmen stehen unter `Raises:`.
4. `References:` gibt auffindbare Aufsätze, Formelnummern, Dokumentationslinks oder versionierte Quellcodeangaben an. Man erklärt die Anpassungen dieses Pakets gegenüber der Originalmethode. Bei allgemeinen Hilfsfunktionen beschreibt man die verwendeten Schnittstellen und die Konventionen dieses Pakets.
5. `Examples:` zeigt mit `>>>` vollständige Importe, konkrete Eingaben, Aufrufe und nachprüfbare Ausgaben. Gleitkommaergebnisse dürfen angemessen gerundet werden. Lokale Funktionen werden über ihren äußeren Einstiegspunkt demonstriert; der Generator hängt ihre Beschreibung an das Ende der Modulseite an.

Die Seite parst mathematische Auszeichnungen mit Arithmatex; MathJax wird von `unpkg.com` geladen und setzt Formeln als SVG. Bei Offline-Ansicht ohne Skriptcache behält die Seite den TeX-Quelltext. `tests/test_documentation.py` prüft Parameter gegen die Signatur, Rückgabewerte, Referenzen, Beispiele und exportierte Seiten. Die berechneten Ergebnisse der Beispiele prüft zusätzlich doctest.

## Mehrsprachige Dokumentation

Die Seite bietet vereinfachtes Chinesisch, English, Français, Español, Deutsch, Português, Русский, Italiano, 日本語 und 한국어. Vereinfachtes Chinesisch ist die Standardsprache, und die Quellseiten liegen direkt unter `docs/`; die übrigen Sprachen behalten dieselben relativen Pfade und liegen unter `docs/<locale>/`. Sprachnamen, Seiteninformationen und Oberflächentexte stehen einheitlich unter `localization` in `mkgenerate/mkinfo.json`.

Die Übersetzungen des handgeschriebenen Textes werden in allen Sprachen zusammen mit dem Quelltext gepflegt. Beim Übersetzen von Überschriften, Beschreibungen und Tabellentexten bleiben Codeblöcke, Formeln, Linkziele, Bildpfade, explizite Anker, Vorlagenanweisungen und Literaturkennungen erhalten. Übersetzungen von Python-Docstrings liegen pro Modul unter `docs/i18n/<locale>/docstrings/<module>.json`, wobei die Schlüssel die vollständigen Objektpfade von Modul, Klasse, Methode und Funktion sind. Die Google-Abschnittsnamen bleiben auf Englisch; `Examples` muss mit dem Quelltext wortwörtlich übereinstimmen, weil die Tests die Beispiele darin ausführen.

Für Nicht-Standardsprachen ist der seitenweise Rückfall deaktiviert. Fehlt eine Seite, ein Modulkatalog, eine Objektübersetzung oder eine Oberflächenressource, schlagen der strenge Build und die Tests sofort fehl; übersetzte Seiten mit chinesischen Resten werden nicht veröffentlicht. Der Build ergänzt für jede Sprachseite Validierungsaliase für gemeinsame Bilder und Medien, damit Übersetzungen bei Beibehaltung der relativen Originalpfade die strenge Linkprüfung bestehen. Am Ende des Builds teilt er den Material-Suchindex nach Sprachen auf: Die Standardsprache verwendet `search/search_index.json`, die übrigen Sprachen verwenden jeweils `<locale>/search/search_index.json`, und XHR- sowie fetch-Anfragen der Seite durchsuchen nur den Index der aktuellen Sprache. Jede Sprache erhält außerdem eine eigene 404-Seite; die Wurzel-404 behält chinesische Inhalte und leitet anhand des Sprachpräfixes der fehlgeschlagenen URL auf die passende Seite weiter.

API-Seiten und Funktionsleitfäden schreibt der Generator sprachweise nach `docs/<locale>/api/` und `docs/<locale>/guides/functions/`; sie dürfen nicht von Hand geändert werden. Nach dem Hinzufügen oder Entfernen eines Objekts mit Docstring aktualisiert man die Kataloge der Sprachen und die zugehörigen Modulseiten und führt dann aus:

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

Aufsatzwand, Aufsatzbibliothek und Wissensgraph werden im Wurzelverzeichnis der Seite als vereinfachtes Chinesisch erzeugt und in jedem Sprachverzeichnis als Seite der jeweiligen Sprache. Oberflächentexte sowie Anzeigeübersetzungen von Aufsätzen, Labels, Beziehungen und Bildunterschriften liegen unter `data/i18n/gallery/<locale>/`; stabile Kennungen, Abgleichsaliasse, Formeln, Code und Suchbegriffe bleiben in den chinesischen Quelldateien. Jede Sprachseite trägt einen kanonischen Link, Links zu den anderen Sprachen und einen Einstieg in die Dokumentation dieser Sprache; beim Wechsel der Sprache bleiben Abfrageparameter und aktuelle Position innerhalb der Seite erhalten. Auch geöffnete Methoden- und Aufsatzdetails werden in Abfrageparametern festgehalten, sodass sie nach dem Sprachwechsel wieder geöffnet werden. Bei neuen Anzeigetexten sind zugleich die Übersetzungen aller Sprachen zu ergänzen und `python -m pytest tests/test_gallery.py` auszuführen.

## Synchronisierung und Prüfung

Im Wurzelverzeichnis des Repositorys ausführen. Nach Änderungen an einem Modul, an `Usage:`, an `Examples:` oder an der Beschreibung einer lokalen Funktion synchronisiert und prüft man beide Rubriken.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` behält handgeschriebene Seiten. Fehlt einem Objekt die Nutzungsbeschreibung oder die erwartete Ausgabe, oder verliert eine erzeugte Seite ihr zugehöriges Modul, nennt der Generator die Stelle und bricht das Schreiben ab. `--check` prüft die erzeugten Dateien nur lesend und stellt sicher, dass die handgeschriebenen Seiten jeder Sprache dieselben Pfade und dieselbe Zahl wie die Standardsprache haben; fehlende oder zusätzliche Seiten lassen die Prüfung fehlschlagen. Der strenge Build prüft zudem Markdown-Seiten ohne Navigationseintrag, Seitenlinks und die Auflösung von Python-Objekten.

Ändert man das Verhalten einer Funktion, aktualisiert man zugleich die Tutorials und Beispiele, die sie verwenden. Nach [Vollständige Prüfung](index.md) führt man die API- und Markdown-Beispiele aus, damit die Dokumentation nicht zwar baut, aber nicht läuft.

## Eigenständiger Export

`-o` exportiert Konfiguration, Startseite, Tutorials, Benutzerdokumentation, API, Entwicklungsdokumentation und Abbildungen in ein eigenständiges Verzeichnis. Der Build verwendet das aktuell installierte Paket. Der folgende Befehl erzeugt eine Vorschau in einem temporären Verzeichnis, ohne `site/` im Repository zu ändern.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

Gibt man mit `--config` eine andere Konfiguration an und verwendet dabei die Tutorials oder die Benutzerdokumentation dieses Repositorys weiter, ergänzt der Generator fehlende Einträge für `usage_titles`, `markdown_extensions`, `extra_css` und `extra_javascript` aus `mkgenerate/mkinfo.json`. Führt eine ältere Konfiguration „Evidenztheorie durch eigenes Tun“ bereits in `guide_navigation` auf, kann man den gesamten Kurseintrag nach `tutorial_navigation` verschieben und die bisherigen Seitenadressen beibehalten.

Auf dem Desktop scrollt das lange Inhaltsverzeichnis in der linken Spalte. `docs/stylesheets/sidebar.css` zieht von der Viewporthöhe die `2.4rem` der oberen Leiste und je `1.2rem` Abstand oben und unten der Seitenleiste ab. Bei der Aktualisierung des Themes prüft man mit [Mengen, Permutationen und Graphen zusammenführen](../guides/functions/evpiece/dual.md), ob das Seitenende bis zum letzten Verzeichniseintrag scrollbar ist, und bestätigt zugleich, dass das Schubladenmenü auf Mobilgeräten weiterhin öffnet.

## Projektseite pflegen

Die [Methodenbibliothek](https://ztxtech.github.io/dstz/de/) und die API-Dokumentation werden aus demselben Commit gebaut. In `example/gallery.yml` trägt man für jede Methode bibliographische Angaben, Schnittstelle, Variablendefinitionen, LaTeX-Formeln und Herleitungen ein. Beispiele und Tests importieren jeweils die benötigten Funktionen und hängen nur vom Basispaket ab. Tests verwenden `assert`, um ein unabhängiges Rechenbeispiel zu prüfen, und zwei Codeblöcke geben die erwarteten Ergebnisse getrennt aus. Beim Build wird die Funktionsimplementierung aus demselben Commit extrahiert und die Formeln werden in MathML umgewandelt.

In `assets/gallery/figures/index.yml` hält man geprüfte Abbildungsnummern, Versionen, Seitenzahlen, Herkunft und Deutungen fest. Kann man die Originalabbildung anzeigen, trägt man `image` ein; gibt es nur Bildunterschrift oder Seitenzahl, bewahrt man einen Einstieg zum Originaltext. Methodenkarten ohne Abbildungsquelle zeigen eine Formel.

Die erste Seite (Aufsatzwand) enthält die Top 200 der am häufigsten zitierten Einträge des aktuellen Suchkorpus, die tatsächlich von der MkDocs-Dokumentation, `data/paper_methods.yml` und `example/gallery.yml` zitierten Aufsätze sowie Regel-Aufsätze; aus diesen drei Gruppen wird die Vereinigung gebildet und nach Zitationszahl sortiert. Karten und Filter kennzeichnen nur Zitationsstufen: Top 10, Top 20, Top 50, Top 200; die Stufen sind kumulativ, daher gehört ein Top-10-Aufsatz auch zu Top 20, Top 50 und Top 200. Das Kartenbild stammt der Reihe nach aus einer Originalabbildung der Methodenbibliothek, einer Abbildung des Aufsatzes oder einer Formel des Aufsatzes; fehlen alle drei, erzeugt der Build eine reproduzierbare SVG-Hülle. Lädt die Originalabbildung nicht, fällt die Karte im Browser auf die Formel zurück, ohne Formel auf die Hülle. Aufsatzformeln stehen in `data/paper_visuals.yml`, geschlüsselt nach `citation` des Hauptdatensatzes (DOI oder arXiv-Kennung); jeder Eintrag enthält `formula` (vollständiges LaTeX), optional `preview_formula` (kompakte Formel für die Karte), die Fundstelle `note` im Originaltext und `source` zur Prüfung. Gibt es eine weiterverbreitbare Originalabbildung, trägt man zusätzlich `image`, `label`, `caption`, `source_url` und `credit` ein. Der Build prüft die Schlüssel, die Umwandlung von LaTeX in MathML, HTTPS-Links und lokale Bildpfade.

### Forschungsschlagwörter und Aufsatzzusammenhänge pflegen

Die [Forschungslandkarte](https://ztxtech.github.io/dstz/de/#map) zeigt standardmäßig den gesamten Wissensgraphen der Forschung: alle Forschungsschlagwörter (derzeit 27) und die Aufsatzknoten der ersten Seite erscheinen gemeinsam; Aufsätze, die noch keiner Richtung zugeordnet sind, werden in der Gruppe „Nicht zugeordnete Aufsätze“ gesammelt. Die Schlagwörter sind durch Vorgänger-, Nachfolger- und Ähnlichkeitsbeziehungen verbunden, und Aufsatzknoten verweisen auf ihre Richtung. Die Seite erlaubt ohne vorherige Auswahl von Aufsatz oder Richtung direkt Ziehen, Zoomen, Suchen, Filtern nach Aufsatzquelle sowie Wechsel von Verbindungstyp und Layout; Klicken auf ein Schlagwort zeigt klassische Aufsätze, die neuesten Aufsätze der Bibliothek und weitere Aufsätze derselben Richtung, Klicken auf einen Aufsatz zeigt visuelle Vorschauen, Forschungsrichtungen, verwandte Aufsätze und öffnet Methoden- oder Aufsatzdetails. Über die Schlagwort-Chronologieansicht lassen sich alle Richtungen nach Jahr durchsuchen. Die Schlagwortdaten des Graphen stammen aus `data/labels.yml`, die Aufsatzknoten aus der Aufsatzwand der ersten Seite und die Zitationsbeschreibungen aus `data/relations.yml`; die Implementierung liegt in `assets/gallery/graph.js`, und der Build bettet die Daten über `#graph-index` ein.

Durch Bearbeiten von `data/labels.yml` wird der Graph aktualisiert. Die englische Kennung jedes Eintrags wird für Links verwendet, `name` ist der Anzeigename.

| Feld | Pflege |
| --- | --- |
| `classic` | Wähle einen repräsentativen Aufsatz, der die Kernmethode dieser Richtung erklärt. Trage eine Methodenkennung oder eine DOI aus `data/papers.jsonl` ein. Für das Jahr im Graphen wird bevorzugt das auf der Methodenseite angegebene Erscheinungsjahr verwendet, sonst das Jahr der bibliographischen Angabe. |
| `methods` | Methodenkennungen, die eindeutig zu dieser Richtung gehören. Eine Methode kann mehreren Richtungen angehören; auch als klassische Aufsätze verwendete Methoden trägt man hier ein. |
| `include` | Optional. Für Aufsätze, die sich allein anhand des Titels schwer genau zuordnen lassen, nach Prüfung eine Liste von DOIs aus der Startbibliothek eintragen. |
| `aliases` | Chinesische und englische Namen sowie Abkürzungen derselben Technik, etwa `EDL` und `evidential deep learning`. Vollständige Aliasse werden für Suche und Kennzeichnung verwendet. |
| `terms` | Phrasen zum Abgleich von Titeln. Der Build ignoriert Groß- und Kleinschreibung, Akzente und Bindestriche; geprüft werden nur durch Komma oder Semikolon getrennte Phrasen. Ein Treffer bei einer beliebigen Wortgruppe genügt für die Aufnahme. Auch täglich neue bibliographische Einträge durchlaufen dieselbe Regel. |
| `previous` | Unmittelbar vorausgehende Schlagwörter, die frühere Arbeiten bezeichnen, die man vor dieser Richtung kennenlernen kann. Das Jahr eines vorausgehenden klassischen Aufsatzes muss früher sein; Nachfolger ergänzt das Build-Skript in umgekehrter Richtung. |
| `similar` | Verwandte Richtungen. Nur eine Seite eintragen; der Build erzeugt Links in beide Richtungen. |

Die neuesten Aufsätze der Bibliothek werden nach `published` absteigend ausgewählt, wobei die Datumsgenauigkeit aus der Datenquelle stammt. Ein Preprint kann vor dem formalen Erscheinungsdatum liegen. Bei Aufsätzen mit demselben Schlagwort zeigen wir zuerst Einträge, die mehr Schlagwörter mit dem ausgewählten Aufsatz teilen, danach wird nach Datum sortiert. Nach dem Hinzufügen einer Richtung prüft man die Treffer, besonders Phrasen, die mehrere Bereiche gemeinsam nutzen.

Tatsächliche Zitationen und Methodenzuordnungen stehen in `data/relations.yml`. Eine Zitation zeigt von der zitierten auf die zitierende Arbeit und enthält `reference` und `url`. Methodenzuordnungen tragen eine `note`. Auf einer Methodenseite lässt sich durch Aufklappen von „Zitationen und Methodenzuordnungen“ die Fundstelle im Original nachlesen. Einträge ohne passendes Schlagwort erscheinen als „Zuzuordnen“ und lassen sich in der Aufsatzbibliothek suchen.

### Aufsätze nach Technik und Forschungsproblem suchen

Die [Aufsatzbibliothek](https://ztxtech.github.io/dstz/de/#papers) kann gleichzeitig nach Technik, Forschungsproblem und Jahr filtern. Wählt man etwa [evidentielles Deep Learning und Fehlerdiagnose](https://ztxtech.github.io/dstz/de/#papers/edl/faults), gelangt ein Klick auf das blaue Forschungsschlagwort in die Landkarte, ein Klick auf das grüne Problemschlagwort zu ähnlichen Aufgaben. Die Suche nach `EDL`, `deep evidential learning` oder „证据深度学习“ findet dieselbe Kennung `edl`.

Bestehende Forschungsrichtungen übernehmen die Kennungen aus `data/labels.yml`. Andere Techniken und Probleme schreibt man in `data/tags.yml`; jede Zeile enthält der Reihe nach Kennung, Kategorie (`technique` oder `problem`), Anzeigename und Abgleichphrasen. Vor dem Hinzufügen prüft man bestehende Namen und Aliasse; Synonyme hängt man an den ursprünglichen Eintrag an. Der Build prüft doppelte Kennungen und Namenskonflikte zwischen Schlagwörtern und ignoriert beim Vergleich Groß- und Kleinschreibung, Akzente, Leerzeichen und Satzzeichen. Jeder Build kennzeichnet die gesamte Bibliothek neu, sodass Vokabeländerungen auch ältere Aufsätze aktualisieren.

Kennzeichnungsbelege umfassen geprüfte Methoden, zugewiesene Aufsätze, Titelphrasen, Quellenschlüsselwörter und Abstract-Begriffe. Fehlen Belege für ein Forschungsproblem, darf der Eintrag leer bleiben. In der heruntergeladenen `papers.json` ist `tags` auf oberster Ebene das Vokabular, und `tags` jedes Aufsatzes ordnet Kennungen Kennzeichnungsbelegen zu. `labels` speichert die Technikkennungen, die in die Landkarte eingehen können.

Die inkrementelle Suche extrahiert mehrwortige Phrasen des Vokabulars aus Abstracts von arXiv, OpenAlex und Crossref. `abstract_terms` speichert die getroffenen Phrasen; `abstract:` bedeutet, dass das Abstract den Begriff erwähnt, möglicherweise im Hintergrund oder in einem Vergleichsexperiment. Um zu bestätigen, welchen Algorithmus ein Aufsatz vorschlägt oder verwendet, prüft man die Fundstelle `paper:` im Originaltext.

Nach Prüfung des Code-Links, den die Autoren auf der Aufsatz- oder Projektseite angeben, trägt man die Startseite des GitHub-Repositorys in das Feld `repository` des bibliographischen Eintrags ein. Die Aufsatzbibliothek unterstützt die Suche nach Repository-Namen. Noch nicht verknüpfte Einträge findet man in SQLite mit `WHERE repository IS NULL`.

`papers.sqlite` verbindet bibliographische Einträge und Schlagwörter über `citation`. Der zusammengesetzte Primärschlüssel von `paper_tags` stellt sicher, dass dasselbe Schlagwort für einen Aufsatz nur einmal vorkommt. `tags` speichert Anzeigename und Kategorie, `tag_aliases` speichert Suchaliasse und `sources` das Datum der letzten erfolgreichen Suche. Die folgende Abfrage listet Aufsätze auf, die EDL zur Fehlerdiagnose einsetzen, samt Belegen.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

Bibliographische Einträge speichern nach den Angaben der Quelle Dokumenttyp, Verlag, Sprache, Band und Heft, Seiten, Artikelnummer, OpenAlex-Kennung und Methodeneinstieg. `keywords`, `issn`, `isbn` und `authors` verwenden JSON-Arrays. `keywords` behält die von der Quelle gelieferten Klassifikationen oder Stichwörter; normalisierte Schlagwörter fragt man über `paper_tags` ab.

### Methoden am Original kennzeichnen {#paper-methods}

Titel und Stichwörter helfen bei der Aufsatzauswahl. Findet man im Original einen nachrechenbaren Schritt, schreibt man die Methode in `data/paper_methods.yml`. Beispielsweise verwendet der Aufsatz von Yang et al. aus dem Jahr 2007 sowohl Regelaktivierung als auch mehrere Trainingsziele. Die Suche nach `brb-activation` findet die beiden Aufsätze, die diesen Schritt teilen, die Suche nach `brb-numerical-training` lokalisiert das Optimierungsmodell für numerische Ausgaben.

1. Prüfe DOI oder arXiv-Kennung und Version in `data/papers.jsonl`. Bei einem neuen Aufsatz ergänzt man zuerst den bibliographischen Eintrag und behält beide Kennungen derselben Arbeit. Haben Kapitel und Originalpublikation jeweils eigene DOIs, zitiert man die tatsächlich gelesene Version.
2. Verwende in `data/paper_methods.yml` die `id` einer bestehenden Methode und hänge an `sources` `[Literaturkennung, Fundstelle im Original und Berechnung]` an. Einen Preprint schreibt man als `1806.01768v3`. Für eine neue Methode legt man einen neuen Eintrag mit eindeutiger `id`, `name` und `branch` aus `data/labels.yml` an. Ein Aufsatz kann mehrere Methoden stützen. Rein theoretische Arbeiten dürfen Definitionen, Aussagen oder Gegenbeispiele festhalten. Bei einer neuen Richtung ergänzt man zugleich [Zweig und Übung](index.md#research-branches).
3. `api` enthält den vollständigen Funktionsnamen, der diesen Schritt implementiert. `tutorial` zeigt auf den Abschnitt in „Evidenztheorie durch eigenes Tun“, der die Methode demonstriert, etwa `reasoning.md#activation`. Wird nur ein Sonderfall oder Teilschritt gezeigt, verwendet man `exercise`. Gibt es keinen passenden Einstieg, lässt man das Feld weg. Mit `python -m pytest tests/test_gallery.py tests/test_documentation.py` prüft man Kennzeichnungen und Beispiele.

Mit `python -m scripts.paper_coverage` prüft man lokal Zitationen und Methodeneinstiege. `--site` kann ein Vorschauverzeichnis mit `papers.json` angeben, `--resume-pages` einen veröffentlichten Schnappschuss lesen. Bibliographische Einträge und Kennzeichnungen werden nach Kennung zusammengeführt. Nach einer geänderten Preprint-Version liest man die betreffenden Absätze erneut und aktualisiert dann die Kennung. Beim Bau der Projektseite behalten `papers.json` und `paper_tags.evidence` in SQLite die mit `paper:` beginnenden Fundstellen, die sich nach Methodenkennung filtern lassen. Jede Kennzeichnung nennt nur die Herkunft des aufgeführten Schritts.

### Build und tägliche Suche

Die folgenden Befehle werden im Wurzelverzeichnis des Repositorys ausgeführt. Öffnet man `index.html` im temporären Verzeichnis, kann man die Startseite in der Vorschau ansehen. Lässt man `--refresh` weg, lässt sich die Methodenbibliothek offline bauen.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` veröffentlicht bei einer Aktualisierung von `main`, täglich um 02:17 UTC oder bei manueller Ausführung aus `main`. Der Ablauf führt jedes Beispiel und jeden Test der Seite aus und prüft Ausgaben und API-Links. `--resume-pages` liest das veröffentlichte `papers.json`, lokal wird standardmäßig der Schnappschuss im Vorschauverzeichnis gelesen. Beide werden mit `data/papers.jsonl` zusammengeführt, danach sucht man für jede Quelle die sieben Tage vor ihrem letzten erfolgreichen Datum erneut ab.

arXiv fragt bevorzugt nach dem Revisionsdatum und ergänzt bei ausgelastetem Dienst in Stapeln nach dem Erstübermittlungsdatum. Crossref sucht neu registrierte DOIs, OpenAlex Titelphrasen nach Erscheinungsdatum. Die Suchbegriffe stehen in `scripts/paper_library.py`. Die Deduplizierung verwendet DOI, arXiv-Kennung, Original-Link sowie Titel und Nachnamen des Erstautors: Die formal veröffentlichte Version ist der Hauptdatensatz, andere Kennungen von Nachdrucken in Sammelbänden und Preprints kommen in `versions`; Preprints mit umgeschriebenem Titel und stark überlappenden Autoren- und Begriffsgruppen führt `library.consolidate` zurück. `published` behält die ursprüngliche Datumsgenauigkeit.

Semantic Scholar ergänzt Zitationszahlen in Stapeln; fehlende Nummern werden einzeln über Crossref nachgefragt, und `citation_source` sowie `cited_at` halten Quelle und Statistikdatum fest. Konferenzaufsätze ohne DOI oder noch nicht indexierte Beiträge haben möglicherweise vorübergehend keine Zahl, der Eintrag zeigt dann nur den Veranstaltungsort. Die Aufsatzbibliothek sortiert standardmäßig nach Zitationszahl von hoch nach niedrig und lässt sich auf Erscheinungszeit umstellen; bei Drosselung der Schnittstelle kann man den Lauf wiederholen, und `.agents/local/citation-cache.json` speichert bereits abgefragte DOIs.

`ccf`, `ccf_type` und `venue_short` stammen aus `data/venues.yml`; diese Datei wird aus der [CCF-2026-Empfehlungsliste](https://ccf.atom.im/) erzeugt:

```bash
python -m scripts.paper_venues --update
```

Abgeglichen werden vollständige Zeitschriftennamen, vollständige Konferenznamen, Kurzformen und Aliasse. Zeitschriften werden nur exakt und über Aliasse abgeglichen, damit „Journal of Advanced Computational Intelligence and Intelligent Informatics“ nicht fälschlich als „Computational Intelligence“ gilt; bei Konferenznamen werden das Präfix „Proceedings of“ und Jahrespräfixe erlaubt. Die Stufen ändern sich mit der Katalogversion; nach der Aktualisierung genügt ein neuer Build.

Tagungsbände ohne DOI (NeurIPS, ICML, ICLR, UAI usw.) werden im täglichen Build über den Konferenzfilter von Semantic Scholar ergänzt. Die von PMLR veröffentlichten UAI und AISTATS bieten nur Webseiten; der bibliographische Eintrag speichert die Originalseite in `link`, und die Seite verwendet sie als Einstieg „Original“. Die übrigen Konferenzen haben Crossref-DOIs und gelangen mit neuen DOIs in die Datenbank. Für einmaliges Ergänzen und Aufräumen dient:

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

Der Befehl durchsucht der Reihe nach CCF-A- und -B-Konferenzen, ergänzt Zitationen, führt gleiche Titel zusammen, vergibt Stufen und schreibt dann in `data/papers.jsonl` zurück und aktualisiert `.agents/local/paper-duplicates.md`. `--enrich` fragt Semantic Scholar in Stapeln ab, überspringt einen gedrosselten Stapel und ergänzt den Rest einzeln über Crossref.

Fällt eine einzelne Quelle aus, bleiben ihre alten Einträge und das Suchdatum erhalten. Fallen alle Quellen aus oder scheitert die Prüfung eines historischen Schnappschusses, wird die Veröffentlichung gestoppt. Man kann das Seitenarchiv aus dem letzten erfolgreichen Pages-Workflow herunterladen, `papers.json` entnehmen, in das Vorschauverzeichnis legen und die oben genannten Build-Befehle zur Wiederherstellung ausführen. Neue Einträge können über das [Reproduktionsformular](../guides/paper.md) einen Implementierungsantrag stellen.

## Prüfung vor der Veröffentlichung

Read the Docs verwendet die in `.readthedocs.yaml` angegebene Python-Umgebung, `docs/requirements.txt` und das eingecheckte `mkdocs.yml`. Erzeugte Dateien sollten zusammen mit dem Quelltext eingecheckt werden. Vor der Veröffentlichung eines Python-Pakets prüft man die Version in `pyproject.toml`, den Inhalt des Distributionspakets und die Installation in einer sauberen Umgebung.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

Die obigen Befehle führen nur lokale Builds und Prüfungen aus. Tag-Veröffentlichungen und TestPyPI-Probeläufe übernimmt `.github/workflows/publish.yml`; Einzelheiten stehen in den [Veröffentlichungshinweisen der README](https://github.com/ztxtech/dstz#发布) des Repositorys.
