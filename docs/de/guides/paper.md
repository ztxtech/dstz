# Reproduktion eines Paper-Algorithmus beantragen

Öffnen Sie das [Formular für die Paper-Reproduktion](https://github.com/ztxtech/dstz/issues/new?template=paper.yml) und tragen Sie einen Titel und eine DOI ein. Je konkreter der Algorithmus ist, den Sie reproduzieren möchten, desto leichter lässt sich die passende Formel finden. Um beispielsweise die Unsicherheit aus dem Evidenzvektor eines Klassifikators zu berechnen, füllen Sie das Formular so aus.

| Feld | Beispiel |
| --- | --- |
| Paper-Titel | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| Zielfunktion oder -algorithmus | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

Die [Formel (1)](https://arxiv.org/pdf/1806.01768#page=3) dieses Papers teilt die Klassenanzahl durch die Gesamtstärke. Bei der Eingabe `[2, 0]` betragen die Stärken der beiden Klassen 3 und 1, die Unsicherheit ist `2 / 4 = 0.5`. Bei der Eingabe `[0, 0]` beträgt die Unsicherheit 1. Dieses Beispiel lässt sich direkt mit der vorhandenen [EDL-Schnittstelle](../api/edl.md) nachprüfen.

Im Zielfeld können Sie nur eine Formelnummer und einen Methodennamen angeben. Wenn Sie eine bestimmte Grenze prüfen möchten, geben Sie am besten Parameter und Rückgabewert klar an. Das `list[float]` im obigen Beispiel bedeutet, dass die Funktion einen Evidenzvektor annimmt, dessen Komponenten jeweils einer Klasse entsprechen. Bei der Suche nach Formeln werden die Beispielzahlen in eckigen Klammern übersprungen.

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

Beide Beispiele sind Zweiklassenfälle. Versuchen Sie es noch mit dem Dreiklassenfall `[1, 1, 1]`: Die Gesamtstärke beträgt `2 + 2 + 2 = 6`, also `u = 3 / 6 = 0.5`. Wenn der Code die Klassenanzahl fest auf 2 setzt, berechnet er `2 / (3 + 2) = 0.4`.

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## Ergebnisse ansehen

1. Suchen Sie nach dem Absenden in der [Liste der Paper-Reproduktionen in Actions](https://github.com/ztxtech/dstz/actions/workflows/paper.yml) das entsprechende `Issue #Nummer` und öffnen Sie die Laufzusammenfassung.
2. Nachdem Sie sich bei GitHub angemeldet haben, laden Sie unter **Artifacts** den Eintrag `paper-Nummer-Laufnummer` herunter. Das Archiv bleibt 14 Tage erhalten. `report.json` enthält DOI, Quellhost, Dateidigest und Fortschritt. Nach erfolgreicher Erzeugung gibt es zusätzlich `candidate.patch` und `pytest.txt`, die jeweils den Patch für Funktion und Tests sowie die tatsächliche Ausgabe enthalten.
3. Prüfen Sie Formel, Eingabereihenfolge und Rechenbeispiel anhand des Papers. Im obigen Beispiel ist der Zähler die Klassenanzahl `K`. Wenn die erzeugte Funktion und das Rechenbeispiel `K` beide weglassen, können beide Tests dennoch durchlaufen. Mit Nulleingaben lässt sich das Problem aufdecken: Bei zwei Klassen liefert `1 / S` nur `0.5`, während der ursprüngliche Ausdruck `K / S` `1` ergeben müsste. Die Maintainer prüfen vorhandene Schnittstellen und Geltungsbedingungen und entscheiden über die Übernahme.

## Wenn kein Patch entsteht

- **Volltext fehlt**. Das System fragt über die DOI nach einer öffentlichen PDF. Sie können die DOI durch die DOI eines öffentlichen Preprints ersetzen. Es ist weder ein Upload des Volltexts noch ein Konto nötig; der Ablauf öffnet keine beliebigen Anhänge oder Download-Links im Issue.
- **Formel nicht gefunden**. Scans, Formeln als Bilder und zweispaltiges Layout können die Erkennung beeinträchtigen. Geben Sie den Namen des Algorithmus und die Formelnummer aus dem Originaltext an; das Zielfeld liest höchstens 160 Zeichen. Konzentrieren Sie sich pro Anfrage auf eine Funktion, die sich mit einem Skalar oder einer eindimensionalen Zahlenliste prüfen lässt.
- **Rechenbeispiel fehlgeschlagen**. Öffnen Sie `pytest.txt` und sehen Sie sich erwarteten und tatsächlichen Wert an, und ergänzen Sie die Handrechnung im Issue. Maintainer können den [Prüfablauf](../development/paper.md) heranziehen, um das Problem einzugrenzen.

Auch ein einzelner DOI oder ein `doi.org`-Link in Titel oder Text eines gewöhnlichen Issues löst den Ablauf aus. Das Ändern der DOI oder des Ziels im Formular startet ihn neu. Änderungen nur an anderem Text oder Kommentare lösen keinen erneuten Lauf aus.
