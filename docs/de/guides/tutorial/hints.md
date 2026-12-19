# 16　Hinweismodelle, epistemische Logik und Prüfungsrisiko

!!! abstract "Kernpunkte des Kapitels"
    - **Problem**: Die Zuordnung zwischen Messwert und Antwortmenge hängt vom Gerätezustand ab. Wie lassen sich solche annahmebehafteten Zuordnungen als Masse registrieren?
    - **Leitfragen**: Welche Antwortmenge gehört zu einem Messwert unter einer bestimmten Geräteannahme? Folgt aus dem Wissen, dass der Bereich Nord vorliegt, auch das Wissen um die konkrete Station? Wird das Prüfungsrisiko über- oder unterschätzt, wenn ein Beleg gleicher Herkunft als zwei unabhängige Evidenzen gilt?
    - **Vorgehen**: Tripel aus (Annahme, Wahrscheinlichkeit, vereinbare Antwortmenge) registrieren und die Wahrscheinlichkeiten nach gleicher Antwortmenge summieren; die epistemische Logik als $\operatorname{Bel}(E)=P(K(E))$ schreiben.
    - **Grenzen**: Zustandswahrscheinlichkeiten und Vereinbarkeitsrelation müssen beide eigens registriert werden. Die Deduplizierung der Quellen erfolgt nach Namen; ein umbenannter Beleg gleicher Herkunft ist nicht erkennbar.

**Kapitelstruktur**

```mermaid
mindmap
  root((Hinweismodelle und Prüfungsrisiko))
    16.1 Hinweismodell
      Annahme mit Vereinbarkeitsrelation
      Nach Antwortmenge summieren
    16.2 Epistemische Logik
      A oder B wissen
      Wissen, welches
    16.3 Prüfungsrisiko
      Unabhängige Belege multiplizieren
      Kopie zählt nur einmal
    Grenzen und Kosten
      Registrierung ist eine Zusatzannahme
      Deduplizierung nur bei gleichem Namen
```

### Rückblick auf die vorherigen Einheiten

Einheit 1 ordnete jede Aufzeichnung über die mehrwertige Abbildung $\Gamma$ einer Kandidatenmenge zu und addierte die Wahrscheinlichkeiten der Aufzeichnungen mit gleicher Bildmenge zur Masse $m(B)=P\{s:\Gamma(s)=B\}$; die vollständig im Ereignis liegenden Massen ergaben durch Addition die untere Schranke, die das Ereignis schneidenden Massen die obere Schranke, woraus die Regenaufzeichnung als 0,42 und 0,82 gelesen wurde. Einheit 4 multiplizierte zwei Berichte paarweise und fasste sie nach dem Schnitt zusammen, wobei die nichtleeren Terme durch $1-K$ geteilt wurden. Einheit 15 schrieb die Beobachtungen zweier Maschinen als die vier gleich wahrscheinlichen Werte derselben latenten Zufallszahl $U\in\{1,2,3,4\}$; nach Beobachtung von A blieben nur die vereinbaren Werte 1, 2, 3 übrig und wurden gleichmäßig normiert, woraus $\operatorname{Bel}(\{neu\})=2/3$ und $\operatorname{Pl}(\{neu\})=1$ abgelesen wurden.

Alle diese Rechnungen behandelten Messwerte unmittelbar als Bezeichner: Auf welche Menge der Messwert zeigte, dorthin wurde die Masse geschrieben, und die Zuordnung von Messwert zu Antwortmenge war vorab gegeben. Einheit 15 unterstellte, der Messwert gebe das wahre Ziel unmittelbar wieder. Läuft ein Messwert durch ein Gerät, kann derselbe Messwert je nach funktionsfähigem oder blockiertem Gerät zu verschiedenen Antwortmengen gehören; die Wahrscheinlichkeit des blockierten Falls hatte in der Tabelle keinen Platz. Die bisherigen Bel- und Pl-Größen addierten nur Massen und fragten nicht, aus wie vielen Belegen sie stammten. Dieses Kapitel registriert zuerst Gerätezustände und Vereinbarkeitsrelationen in einem Hinweismodell und behandelt danach die Quellenwiederholung in der Prüfung.

### Grenzen des bisherigen Vorgehens

- **Messwert als Evidenz behandelt**: In den Einheiten 1 bis 15 wurde die Masse auf die Menge geschrieben, auf die ein Bezeichner zeigte (die mehrwertige Abbildung aus Einheit 1, das paarweise Schneiden aus Einheit 4), und die Entsprechung zwischen Messwert und Zustand galt als bekannt.
- **Die 0,2 hat keinen Platz**: Beim Messwert „Bereich Nord“ betragen die Wahrscheinlichkeiten für funktionsfähig und blockiert 0,8 und 0,2. Wird der Messwert unmittelbar als Masse 1 auf $\{A,B\}$ geschrieben, steigt $\operatorname{Bel}(\text{Bereich Nord})$ von 0,8 auf 1, und die 0,2 des blockierten Falls haben keinen eigenen Platz.
- **Zwei Arten des Wissens vermischt**: Wird 0,8 auf $\{A,B\}$ geschrieben, so gilt $\operatorname{Bel}(\{A,B\})=0.8$, aber $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$. Unterteilt man die 0,8 in je 0,4 für A und B, so gilt $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$, während $\operatorname{Bel}(\{A,B\})$ weiterhin 0,8 beträgt. Allein an $\operatorname{Bel}(\{A,B\})$ sind diese beiden Registrierungen nicht zu unterscheiden; man braucht $K(E)$, um „sicher innerhalb $\{A,B\}$“ von „sicher, welches davon“ zu trennen.
- **Herkunft wird nicht gefragt**: $\operatorname{Bel}$ und $\operatorname{Pl}$ addieren nur Massen; stammen zwei Belege aus derselben Quelle, drückt das zweimalige Multiplizieren derselben 0,2 das Risiko von 0,2 auf 0,04, ohne Begründung.

### Einsichten aus dieser Einheit

- **Registrierung**: Das Hinweismodell (16.1) schreibt eine Evidenz als Menge von Annahmen mit Wahrscheinlichkeiten, jede mit einer Vereinbarkeitsrelation $\Gamma$, die auf eine zulässige Antwortmenge abbildet.
- **Masse entsteht durch Summieren**: Die Masse ist keine ursprünglich registrierte Größe mehr, sondern die Summe der Wahrscheinlichkeiten der Annahmen mit derselben Antwortmenge; funktionsfähig mit 0,8 gehört zu $\{A,B\}$, blockiert mit 0,2 gehört zu $\{A,B,C\}$. Der Messwert bestimmt zuerst, welche Zustände registriert werden; nach der Registrierung wird die Masse nach vereinbarer Antwortmenge zusammengefasst, und die zum Messwert gehörende Menge wird nicht mehr unmittelbar als Fokalelement behandelt.
- **Lesart**: $K(E)=\{s:\Gamma(s)\subseteq E\}$ ist die Menge der Annahmen, die $E$ zu bestimmen erlauben, daher $\operatorname{Bel}(E)=P(K(E))$. Da $\Gamma(\text{funktionsfähig})=\{A,B\}$ im Bereich Nord enthalten ist, gilt $\operatorname{Bel}(\text{Bereich Nord})=0.8$; da er weder in $\{A\}$ noch in $\{B\}$ enthalten ist, gilt $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$.
- **Verfeinerte Registrierung**: Abschnitt 16.2 teilt die 0,8 des Bereichs Nord ganz A zu; `bel(a)` steigt von 0 auf 0,8, und dieser Zuwachs stammt vollständig aus der bei der Registrierung hinzugefügten Annahme.
- **Prüfung**: Hier zählt nur die Herkunft der Masse, nicht $\Gamma$; zwei unabhängige Belege lassen jeweils 0,2 für die Gesamtmenge, und der nach dem Schnitt noch vereinbare Teil beträgt $0.2\times0.2=0.04$. Eine Kopie überschneidet sich in der Quelle und zählt nur einmal, der Indikator bleibt bei 0,2 (16.3).

!!! important "Kernformel"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### Grenzen und Kosten

- **Registrierungsaufwand**: Um 0,8 zu berechnen, braucht man sowohl den Anteil jedes Zustands als auch die Antworten, die jeder Zustand zulässt; Zustandswahrscheinlichkeiten allein genügen nicht (16.1).
- **Jede Registrierung ist eine Annahme**: Verteilt man stattdessen die 0,8 des Bereichs Nord zwangsweise auf einzelne Stationen, so beträgt $\operatorname{Bel}(\text{Bereich Nord})$ in beiden Registrierungen 0,8, während $\operatorname{Bel}(A)$ von 0 auf 0,8 wechselt (16.2).
- **Herkunft**: Die Deduplizierung in 16.3 richtet sich nach dem Namen der Quelle; gleiche Namen gelten als dieselbe Quelle. Belege mit verschiedenen Namen, aber gleicher Herkunft, etwa eine Inventurliste nach einer Empfangsbestätigung, erfordern weiterhin manuelle Rückverfolgung.
- **Umfang**: Kommen Geräte einzeln hinzu, kombinieren sich Zustände und Antwortmengen, und die Zahl der Fokalelemente wächst rasch mit der Zahl der Variablen; das nächste Kapitel verdichtet dieses Wachstum mit hierarchischen Annahmen.

!!! warning "Leicht in die Irre"
    Den Messwert „Bereich Nord“ unmittelbar als Stationsnachweis zu nehmen heißt, zuerst die Funktionsfähigkeit des Geräts zu unterstellen; $\operatorname{Bel}(\text{Bereich Nord})$ steigt dann von 0,8 auf 1. Die 0,2 an blockierter Masse müssen in der Tabelle einen Platz haben.
## 16.1　Von Gerätezuständen zur Masse von Stationsmengen {#_1}

Zwei Gerätezustände liefern je eine Antwortmenge; als Nächstes ist zu entscheiden, wie viel Masse jede Vereinbarkeitsrelation trägt und auf welcher Menge die Masse schließlich landet. Das Hinweismodell von Kohlas und Monney beschreibt Evidenz durch eine Menge von Annahmen mit Wahrscheinlichkeiten und eine Vereinbarkeitsrelation. Hier bleiben bei funktionsfähigem Gerät nur A und B, bei blockiertem Gerät sind alle drei Stationen möglich. Addiert man die Wahrscheinlichkeiten der Zustände mit gleicher Antwortmenge, erhält man die Basis-Glaubenszuweisung. [Kapitel 26 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_26)

[![Ein funktionsfähiger Scanner lässt A oder B zu. Ein blockierter Scanner lässt auch C zu.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　Weiß man A oder B, folgt daraus das Wissen um eines davon? {#knowledge}

Die Masse 0,8 auf $\{A,B\}$ sagt noch nicht, ob A oder B bestimmt sind; das sieht man erst, wenn man die Masse auf die Zustände zurückführt. Sei $\Gamma(s)$ die Antwortmenge, die Zustand $s$ zulässt. In diesem endlichen Modell bezeichnet $K(E)=\{s:\Gamma(s)\subseteq E\}$ alle Zustände, unter denen das Ereignis $E$ sicher eintritt, daher $\operatorname{Bel}(E)=P(K(E))$. Bei funktionsfähigem Gerät liegt $\{A,B\}$ insgesamt im Bereich Nord, ist aber weder in der einpunktigen Menge $\{A\}$ noch in $\{B\}$ enthalten. Bei blockiertem Gerät ist auch C zulässig, also lässt keiner der beiden Zustände eine konkrete Station bestimmen. [Kapitel 17 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

Daher beträgt die Wahrscheinlichkeit der Zustände, die „im Bereich Nord“ bestimmen, 0,8, während die Wahrscheinlichkeit der Zustände, die „in A“ oder „in B“ bestimmen, jeweils 0 ist. Wird bei der Registrierung nur der Punkt „Bereich Nord“ zwangsweise auf einzelne Stationen aufgeteilt, etwa die 0,8 des Bereichs Nord ganz A zugeteilt und die 0,2 der Gesamtmenge belassen, so steigt das neu berechnete `bel(a, report)` von 0 auf 0,8; man kann die 0,8 auch in je 0,4 für A und B zerlegen, dann steigen `bel(a)` und `bel(b)` auf 0,4, und auch diese Änderung stammt aus der bei der Registrierung hinzugefügten Aufteilungsannahme. Der ganze Zuwachs kommt aus der zusätzlichen Annahme bei der Registrierung. [Kapitel 6 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_6) · [Kapitel 13](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　Das Prüfungsrisiko zweier Belege {#audit}

$\operatorname{Bel}$ und $\operatorname{Pl}$ addieren nur Massen und fragen nicht, aus wie vielen Unterlagen die Masse stammt; stammen zwei Belege aus derselben Quelle, multipliziert die Kombination dieselbe 0,2 zweimal, und das Risiko wird dadurch gedrückt. Bei der Prüfung, ob die Ware tatsächlich eingelagert wurde, misst dieses Beispiel das Prüfungsrisiko mit $\operatorname{Pl}(\text{nicht eingelagert})$, also die Gesamtmasse, die mit einer nicht erfolgten Einlagerung noch vereinbar ist. Eine Empfangsbestätigung gibt „eingelagert“ 0,8 und lässt die restlichen 0,2 der Gesamtmenge. Der zweite Beleg kann eine Kopie der Empfangsbestätigung sein oder eine unabhängig erstellte Bestandsaufnahme mit derselben Massenverteilung. Der Code dedupliziert nach dem Namen der Quelle.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

Sobald ein Fokalelement eines Belegs „eingelagert“ lautet, schließt der Schnitt „nicht eingelagert“ aus. Zwei unabhängige Belege behalten jeweils die Masse $0.2\times0.2=0.04$ für die Gesamtmenge, und das ist der Risikoindikator nach der Kombination. Eine Kopie zählt nur einmal, der Risikoindikator bleibt 0,2. In beiden Fällen gibt es kein Fokalelement, das „nicht eingelagert“ allein stützt, daher ist Bel dafür jeweils 0. Schreibt ein Prüfer die Empfangsbestätigung ab, so ist trotz verschiedener Formularnummern auf dieselbe Quelle zurückzuführen. Dieses Beispiel betrachtet nur eine Feststellung; für mehrere Konten mit gemeinsamem Kontrollprogramm seien auf das [Schlussfolgerungssystem in Kapitel 16](https://doi.org/10.1007/978-3-540-44792-4_16), das [Prüfungsrisiko in Kapitel 23](https://doi.org/10.1007/978-3-540-44792-4_23) und das [Laborexperiment mit unsicherer Quelle](lab.md#uncertain-source) verwiesen.

Offen bleibt der Umfang: Die beiden Zustände und drei Stationen dieses Beispiels ergeben nur zwei Fokalelemente; kommen Geräte einzeln hinzu, kombinieren sich Zustände und Antwortmengen, und die Fokalelemente wachsen rasch mit der Zahl der Variablen. Das nächste Kapitel verdichtet dieses Wachstum mit hierarchischen Annahmen.

## 16.4　Verwandte Quellen {#resources}

[BFTA 2025, Vorlesung 1](https://www.bfasociety.org/BFTA2025/index.html#programme) führt in Glaubensfunktionen ein. Stellen Sie die möglichen Antworten jedes Gerätezustands als Menge zusammen und bestimmen Sie den Grad der Stützung mit den Definitionen des Skripts.

## 16.5　Literatur (References) {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[Nächste Einheit　Hierarchische Annahmen und ausgedünnte Kombination](hierarchy.md) · [Lernpfad](index.md)
