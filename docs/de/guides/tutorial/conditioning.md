# 3　Nachdem ein Ereignis eingetreten ist

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Wie wird die Masstabelle aktualisiert, nachdem die Behauptung $E=\{甲,乙\}$ hinzugefügt wurde, und welche Bedingung verlangt jede der beiden Lesarten?
    - **Wegweiser**: Wie sind nach dem Hinzufügen der Behauptung Kandidatenmengen und Stichproben jeweils zu filtern? Liefern die beiden Filter für die Stützung von A dasselbe Ergebnis?
    - **Vorgehen**: Lesart eins schneidet Kandidatenmengen mit $E$ und normalisiert, woraus sich für A eine Glaubwürdigkeit von 0.7 ergibt; Lesart zwei filtert nur verträgliche Stichproben, sodass die bedingte Wahrscheinlichkeit in $[0.4,0.7]$ liegt.
    - **Grenzen**: Lesart eins verlangt $\operatorname{Pl}(E)>0$; Lesart zwei lässt sich bei $\operatorname{Bel}(E)>0$ (sodass der Nenner positiv ist) in geschlossener Form aus der ursprünglichen Tabelle berechnen; auch die Nachricht selbst kann falsch sein.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Nachdem ein Ereignis eingetreten ist))
    3.1 Kandidatenmengen verengen
      Mit der Nachricht schneiden
      Nach Pl E normalisieren
    3.2 Stichproben filtern
      Nur Stichproben in E behalten
      Bedingte Wahrscheinlichkeit als Intervall
    3.3 Zuerst die Station aufteilen
      Schrankfach 1 von 0–0.7 auf 0–1
      Zusätzliche Gleichaufteilung ergibt 0.35 und 0.5
    Grenzen und Bedingungen
      Die beiden Lesarten haben verschiedene Bedingungen
      Entfernte Masse geht nicht ins Ergebnis ein
```

### Rückblick auf das Vorherige

Einheit 1 behandelt die Kandidatenmenge, auf die jede Aufzeichnung verweist, als Trägerin von Stützung: Die Massen der vollständig in ein Ereignis fallenden Fokalelemente werden zur unteren Schranke addiert, die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke. Einheit 2 ergänzt die umgekehrte Richtung: In aufsteigender Mengengröße werden von der unteren Schranke $\operatorname{Bel}$ die Massen echter Teilmengen abgezogen, um $m(A)$ zurückzugewinnen; dieselbe Seite definiert auch die Commonality-Funktion $Q(A)=\sum_{B\supseteq A}m(B)$, die die Massen der $A$ enthaltenden Fokalelemente addiert. Diese Umrechnungen laufen nur innerhalb einer Masstabelle ab, und die Tabelle selbst ändert sich nicht mit Nachrichten.

Einheiten 1 und 2 liefern beides Ergebnisse innerhalb gegebener Evidenz und erklären nicht, wie die Tabelle neu berechnet wird, nachdem ein Ereignis beobachtet wurde. Dieses Kapitel geht von $m(\{甲\})=0.2$, $m(\{乙\})=0.3$ und $m(\{甲,丙\})=0.5$ aus und muss beim Eintreffen der Nachricht $E=\{甲,乙\}$ zwei Lesarten unterscheiden: Die eine verengt die Kandidatenmenge jeder Aufzeichnung, die andere filtert Stichproben außerhalb des Ereignisses aus. Beide haben verschiedene Voraussetzungen und liefern für dasselbe Ereignis verschiedene Antworten.

### Bisherige Einschränkungen

- **Statische Beziehungen**: Masse, Bel/Pl und Commonality-Funktion aus Einheit 2 sind wechselseitig umkehrbar, und keine davon ändert sich mit einer Nachricht.
- **Alleiniges Löschen genügt nicht**: Bei $E=\{甲,乙\}$ schneiden alle drei Fokalelemente die Nachricht, sodass Löschen ohne Änderung der Tabelle die Stützung von A bei 0.2 lässt; nach gliedweisem Schnitt schrumpft $\{甲,丙\}$ zu $\{甲\}$ und ergibt Stützung 0.7.
- **Nach der Ausscheidung ist auch ein Schnitt nötig**: Verengt sich die Nachricht auf A, wird das $\{乙\}$ mit Masse 0.3 ganz ausgeschieden und das verbleibende 0.7 auf 1 normalisiert; scheidet man nur aus, ohne $\{甲,丙\}$ mit A zu schneiden, erhält A nur $0.2/0.7\approx0.29$, während der Schnitt den ganzen Block $\{甲,丙\}$ zu A verschiebt und Stützung 1 ergibt.
- **Lesarten nicht getrennt**: Filtert die Nachricht nur bereits zugestellte Pakete, verlässt der an C zugestellte Teil der Aufzeichnungen der dritten Kategorie den Nenner, und die Wahrscheinlichkeit von A liegt bei $[0.4,0.7]$ statt bei 0.7.

### Einsichten dieses Kapitels

- **Dempster-Konditionierung**: Die Nachricht wird als Einheitsmasse auf $E$ geschrieben; nach der Konjunktion mit dem Original und der Normalisierung ist der Nenner $\operatorname{Pl}(E)$.
- **Äquivalente Umformung**: $B\cap E$ fällt in $A$ genau dann, wenn das ursprüngliche Fokalelement $B$ in $A\cup E^c$ fällt; Fokalelemente, die ganz in $E^c$ liegen, sind abzuziehen.
- **Dieses Beispiel**: Alle drei Fokalelemente schneiden $E$, sodass der Nenner 1 ist; $\{甲,丙\}$ schrumpft zu $\{甲\}$, seine Masse bleibt 0.5, und die Masse von A beträgt $0.2+0.5=0.7$.
- **Nur Stichproben filtern**: Der Anteil der Aufzeichnungen der dritten Kategorie, der A zugeteilt wird, sei $x\in[0,0.5]$; die bedingte Wahrscheinlichkeit $(0.2+x)/(0.5+x)$ hat die Endpunkte 0.4 und 0.7.
- **Bedingter Glaube**: Fagin und Halpern nehmen das Infimum dieser Menge bedingter Wahrscheinlichkeiten; bei $\operatorname{Bel}(E)>0$ (positiver Nenner) lässt sich die untere Schranke in geschlossener Form aus der ursprünglichen Tabelle berechnen, und hier ist der Nenner $0.2+0.3$.

!!! important "Kernformel"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### Grenzen und Kosten

- **Getrennte Bedingungen**: Lesart eins verlangt $\operatorname{Pl}(E)>0$; für Lesart zwei gilt die geschlossene Formel für die untere Schranke aus der ursprünglichen Tabelle bei $\operatorname{Bel}(E)>0$ (sodass der Nenner positiv ist); der Code dieser Seite behandelt geschlossenweltliche Evidenz und verlangt $m(\varnothing)=0$ sowie Gesamtmasse 1.
- **Auch die Nachricht kann falsch sein**: Beide Wege erben die Zuverlässigkeitsanforderungen der Vereinigungsregel; die Behauptung selbst stammt aus einer Beobachtung.
- **Wohin die ausgeschiedene Masse geht**: Die ausgeschiedene Masse ist $1-\operatorname{Pl}(E)$; Lesart eins lässt ihre Wirkung nur über den Nenner bestehen, sodass sich allein aus dem Ergebnis nicht ablesen lässt, wie viel ausgeschieden wurde.
- **Verfeinerung fügt eine Annahme hinzu**: Abschnitt 3.3 teilt die Station A in zwei Schließfächer; die Schranke von Schließfach 1 wechselt von $[0,0.7]$ zu $[0,1]$, und erst die zusätzliche Gleichaufteilungsannahme ergibt 0.35 und 0.5.

!!! warning "Leicht in die Irre zu führen"
    Lesart eins verlangt $\operatorname{Pl}(E)>0$ und ergibt 0.7; Lesart zwei filtert Stichproben und liefert den Bereich bedingter Wahrscheinlichkeiten $[0.4,0.7]$, dessen Infimum (bedingter Glaube) 0.4 beträgt, berechnet in geschlossener Form aus der ursprünglichen Tabelle bei $\operatorname{Bel}(E)>0$ (positiver Nenner). Die Bedingungen unterscheiden sich, sodass die beiden nicht gegeneinander ausgetauscht werden können.

## 3.1　Verfahren eins　Die Kandidatenmenge jeder Aufzeichnung verengen {#_1}

Die erste Lesart behandelt die Nachricht als Einschränkung der Kandidatenmengen: Sie beschränkt, wie weitreichend eine Zusage jede Aufzeichnung noch machen kann. Die neue Evidenz wird als $m_E(E)=1$ geschrieben, wobei $E=\{甲,乙\}$. Jede ursprüngliche Kandidatenmenge wird mit $E$ geschnitten. Verträgliche Aufzeichnungen werden behalten, völlig unverträgliche werden entfernt, und die verbleibende Masse wird proportional normalisiert. Dies heißt Dempster-Konditionierung. Für ein Abfrageereignis $A$ wird $\operatorname{Pl}(E)>0$ verlangt.

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

Hier ist $E^c$ das Komplement von $E$ im Rahmen. Wie ergibt sich der Zähler? Dass der Schnitt $B\cap E$ in $A$ fällt, ist äquivalent dazu, dass das ursprüngliche Fokalelement $B$ in $A\cup E^c$ fällt. Fokalelemente, die ganz in $E^c$ liegen, werden durch den Schnitt mit $E$ leer und müssen daher abgezogen werden. Der Nenner ist die Gesamtmasse aller Fokalelemente, die $E$ schneiden.

In diesem Beispiel schneiden alle drei ursprünglichen Fokalelemente $E$, sodass der Nenner 1 ist. Die Kandidatenmenge der Aufzeichnungen der dritten Kategorie schrumpft von {A, C} auf {A}, und ihre Masse bleibt 0.5. Die Masse von A beträgt daher $0.2+0.5=0.7$.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2　Verfahren zwei　Bereits zugestellte Pakete filtern {#_2}

Die erste Lesart schreibt den ganzen Block von 0.5 A zu; nach der Lesart des Filterns von Stichproben verlässt der an C zugestellte Teil dieses Blocks den Nenner, und die Wahrscheinlichkeit von A ist kein fester Wert mehr. Ist das Paket bereits zugestellt und filtert das Logistiksystem nur Stichproben, die „tatsächlich bei A oder B“ sind, so wird der Teil der Aufzeichnungen der dritten Kategorie, der ursprünglich an C zugestellt wurde, herausgefiltert. Die Masse, die innerhalb der Aufzeichnungen der dritten Kategorie A zugeteilt ist, sei $x$; sie kann Werte von 0 bis 0.5 annehmen. Die Gesamtmasse, die bereits bei A oder B ist, beträgt $0.5+x$.

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

Schreibt man den Bruch als $1-0.3/(0.5+x)$, erkennt man, dass er mit wachsendem $x$ zunimmt. Wurden alle Pakete der dritten Kategorie an C zugestellt, bleiben nach dem Filtern nur die ersten beiden Kategorien, und A macht $0.2/0.5=0.4$ aus. Wurden alle an A zugestellt, bleiben alle drei Kategorien, und A macht 0.7 aus. Daraus ergibt sich das Intervall $[0.4,0.7]$. Der bedingte Glaube, den Fagin und Halpern untersuchen, nimmt das Infimum dieser Menge bedingter Wahrscheinlichkeiten. Bei $\operatorname{Bel}(E)>0$ ist der Nenner positiv gesichert, und die untere Schranke lässt sich direkt aus der ursprünglichen Tabelle berechnen.

[![Die Konditionierung jeder Wahrscheinlichkeit ergibt eine ansteigende Kurve von 0.4 bis 0.7. Der Schnitt jeder Aufzeichnung ergibt 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

In diesem Beispiel ist der Nenner $0.2+0.3$. Das erste Verfahren lässt die neue Einschränkung auf Kandidatenmengen wirken und bewahrt die relativen Gewichte zwischen verträglichen Aufzeichnungen. Das zweite konditioniert jede verträgliche Verteilung auf $E$, und der Anteil von A unter den verbleibenden Stichproben ändert sich mit $x$. Wie die Aufzeichnungen entstanden sind, bestimmt, welche Deutung zu verwenden ist. [Fagin und Halpern, Theorem 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray, Kapitel 22 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3　Variante　Zuerst die Station aufteilen {#_3}

Verfahren eins liefert eine einzige Zahl für die Station A als Ganzes; wie die Schranken auf die Ebene der Schließfächer folgen, muss gesondert dargelegt werden. Man teilt die Station A in zwei Schließfächer, und Station B besitzt nur ein Schließfach. Ausgehend vom Ergebnis von Verfahren eins weiß man zunächst nur, dass das Paket bei A oder B angekommen ist. Können nun beide Schließfächer der Station A je 0.35 erhalten? Wie ändert sich die Antwort, wenn eine Kurznachricht anschließend bestätigt, dass das Paket bei Station A angekommen ist?

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**Lösung.** Vor Eintreffen der Kurznachricht gehen die 0.7 von A an die Vereinigung der beiden Schließfächer, und die Schranke von Schließfach 1 lautet $[0,0.7]$. Nach Eintreffen der Nachricht ist B ausgeschlossen, die Vereinigung der beiden Schließfächer erhält 1, und die Schranke von Schließfach 1 wird $[0,1]$. Fügt man eine Gleichaufteilungsannahme hinzu, betragen die Werte, die in den beiden Stufen auf Schließfach 1 entfallen, 0.35 bzw. 0.5. Eine Nachricht, die die Station bestimmt, lässt weiterhin jedes der beiden Schließfächer zu.

Zuerst liest man die [Verwendung der ereignisbasierten Aktualisierung](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning) und dann, wie [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) Einheitsmasse konstruiert und `ds_rule` aufruft. Das zweite Verfahren zählt auf dieser Seite unmittelbar die Endpunkte auf. Rahmenumformungen stehen unter [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement).

Die offen gelassene Frage ist gerade diese Nachricht: Hier wird sie als unbedingt sichere Evidenz behandelt, tatsächlich stammt sie aber ebenfalls aus einer Beobachtung und kann falsch sein. Das nächste Kapitel vereinigt gerade zwei Quellen, die beide falsch sein können.

## 3.4　Verwandte Ressourcen {#resources}

[BFTA 2025 Vorlesung 6 · Unpräzise Wahrscheinlichkeit](https://www.bfasociety.org/BFTA2025/index.html#programme) stellt öffentliche Vorlesungsunterlagen bereit. Zuerst konditioniert man jede verträgliche Wahrscheinlichkeit, danach sucht man das Minimum und Maximum der bedingten Wahrscheinlichkeit.

## 3.5　Literaturverzeichnis (References) {#references}

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[Nächste Einheit　Wie zwei Nachrichten vereinigt werden](combination.md) · [Lernpfad](index.md)
