# 8　Mehrattributive Bewertung und Glaubensregelbasis (BRB)

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Eine Bewertung wird von mehreren Attributen abgegeben, jedes Attribut hat ein Präferenzgewicht und eine Datenzuverlässigkeit; können beide Arten von Koeffizienten in dieselbe Ergebnistabelle eingehen?
    - **Wegweiser**: In 8.1 wird der Rest nach der Zuverlässigkeitsdiskontierung an die Gesamtmenge übertragen; verwendet man stattdessen die ER-Regel aus 8.2, in welchem Term erscheinen dann Zuverlässigkeit und Gewicht?
    - **Vorgehen**: Die Zuverlässigkeit diskontiert die echten Teilmengen einer einzelnen Quelle (8.1); das Gewicht geht erst beim Zusammenfassen zwischen Attributen in die ER-Regel ein (8.2).
    - **Grenzen**: Regelgewicht, Attributgewicht und Zuverlässigkeitskoeffizient sind in den Rechenbeispielen extern vorgegeben; 8.3.3 passt die Konksequenten zusätzlich anhand von Auftragsbewertungen an (das Original erlaubt die Anpassung aus Daten unter Nebenbedingungen); beim Verketten von Attributen wächst die Zahl der Fokalelementkombinationen, die eine gemeinsame Masstabelle aufzählen muss, exponentiell mit der Variablenzahl.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Mehrattributive Bewertung und Glaubensregelbasis))
    8.1 Zuverlässigkeitsdiskontierung
      Echte Teilmengen mit r multiplizieren
      Verminderter Teil geht an die Gesamtmenge
      Konflikt und Masse der Gesamtmenge
    8.2 ER-Regel
      Gewichtete Unterstützung v
      Sonderfall vollständiger Zuverlässigkeit
    8.3 Glaubensregelbasis
      Aktivierungsgewicht
      Konksequente und Gewichtsrest
      Training und Regeln hinzufügen oder entfernen
    Grenzen
      Parameter extern vorgegeben oder gelernt
      Verkettung der Attribute für die nächste Einheit
```

Die Rechenbeispiele dieses Kapitels stehen in der folgenden Tabelle:

| Quelle | Gut | Mittel | Gewicht $w$ | Zuverlässigkeit $r$ |
| --- | ---: | ---: | ---: | ---: |
| Schnelligkeit | 0.8 | 0.2 | 0.6 | 0.8 |
| Service | 0.3 | 0.7 | 0.4 | 0.5 |

### Rückblick auf die vorherigen Einheiten

Die Operationen der Einheiten 1 bis 7 wirken alle auf der Fokalelementtabelle, eine Zeilenstruktur zwischen Attributen gibt es noch nicht. Bei der Abfrage eines Ereignisses $A$ addiert man die Massen der vollständig in $A$ liegenden Fokalelemente zu $\operatorname{Bel}(A)$ und die Massen der $A$ schneidenden Fokalelemente zu $\operatorname{Pl}(A)$ (Einheit 1); die Einheit 4 paart zwei Tabellen nach Schnittmengen und multipliziert ihre Massen, die Teile mit leerem Schnitt heißen insgesamt $K$, die übrigen werden durch $1-K$ geteilt; die Einheit 5 diskontiert eine einzelne Quelle mit der Zuverlässigkeit $r$, multipliziert die Massen der echten Teilmengen mit $r$ und überträgt den verminderten Teil auf die Gesamtmenge, zum Beispiel werden 0.6 und 0.4 mit $r=0.8$ zu 0.48 und 0.52 abgezinst (wobei 0.4 bereits die Masse der Gesamtmenge ist und abgezinst $0.4\times0.8+(1-0.8)=0.52$ ergibt). Die Einheit 7 gibt der Tabelle dagegen einen Ursprung: Sie erzeugt die Masstabelle aus einem Singleton-Profil, Plausibilitäten, einer unscharfen Beschreibung oder Stichprobenzählungen.

Diese Operationen ändern alle nur die Gewichte oder die Massenverteilung innerhalb der Fokalelementtabelle, eine Struktur zwischen Attributen entsteht nicht. Die Konjunktion der Einheit 4 ist symmetrisch bezüglich der beiden Berichte, die Diskontierung der Einheit 5 ändert nur die Massen der Fokalelemente innerhalb einer Quelle; keine von beiden erzeugt Gewichte zwischen Attributen, und keine unterscheidet Datenzuverlässigkeit von Attributwichtigkeit. Wenn Attribute Präferenzkomponenten liefern und jedes Attribut zusätzlich eine Zuverlässigkeit hat, war bisher nicht definiert, ob man zuerst die Zuverlässigkeit in jede Zeile einrechnet und dann kombiniert oder ob man unmittelbar die ursprüngliche Unterstützung, das Gewicht und den Zuverlässigkeitsrest in einem Schritt zusammenfasst.

### Bisherige Einschränkungen

- **Nur Fokalelementtabelle**: Die Operationen der Einheiten 1 bis 6 laufen auf der Fokalelementtabelle ab (Einheit 4 führt zwei Berichte zusammen, Einheit 5 behandelt eine Quelle), Einheit 7 erzeugt sie aus einem Profil; dieses Kapitel erweitert sie nach Attributen zu mehreren Zeilen.
- **Zwei Operationen erzeugen keine Gewichte**: Weder die Konjunktion der Einheit 4 noch die Diskontierung der Einheit 5 erzeugt Gewichte, und weder unterscheidet sie zwischen Datenvertrauen und Attributwichtigkeit.
- **Derselbe Zahlenwert**: Der Anteil guter Bewertungen bei der Schnelligkeit, 0.8, und die Zuverlässigkeit 0.8 haben denselben Wert; das Gewicht 0.6 mal der Klassenunterstützung 0.8 ergibt 0.48, und die Masse 0.6 mal der Zuverlässigkeit 0.8 ergibt ebenfalls 0.48. Am Produkt allein lässt sich nicht ablesen, wodurch multipliziert wurde, doch die beiden Größen haben unterschiedliche Bedeutung und Wirkungsschritte.
- **Konjunktion ist symmetrisch**: Im ER-Sonderfall dieser Seite lässt sich das Attributgewicht nicht direkt in die Konjunktion schreiben; es geht nur in den linearen Koeffizienten und das Produkt von 8.2 ein.

### Einsichten dieses Kapitels

- **Zwei Wege**: 8.1 ist Shafer-Diskontierung plus Dempster-Kombination und verwendet nur die Zuverlässigkeit; die ER-Formel in 8.2 verwendet direkt die ursprünglichen $p$, das Gewicht $w$ und $(1-r)$ und nicht die Ausgabe von 8.1; Gewicht und Zuverlässigkeit stehen im selben Schritt an unterschiedlichen Stellen.
- **8.1 verwendet nur die Zuverlässigkeit**: Man multipliziert die Massen der echten Teilmengen mit $r$ und überträgt den verminderten Teil auf die Gesamtmenge; die beiden diskontierten Tabellen werden anschließend mit der Dempster-Regel kombiniert, Konflikt und Masse der Gesamtmenge werden durch beide Schritte gemeinsam bestimmt.
- **Das Gewicht geht in 8.2 ein**: Gewichtete Unterstützung $v_{ji}=w_i p_{ji}$; die ersten beiden Terme entsprechen dem Zuverlässigkeitsrest der einen Seite mal der Unterstützung der anderen Seite für dieselbe Klasse, der dritte Term entspricht der gemeinsamen Ausrichtung beider Seiten auf dieselbe Klasse.
- **Kontrolle des ER-Sonderfalls**: Sind beide Berichte vollständig zuverlässig, verschwinden die ersten beiden Terme, und für „Gut“ stimmt $0.24/(0.24+0.14)\approx0.6316$ mit der normalisierten Konjunktion der ursprünglichen Singleton-Massen überein.
- **Konksequente getrennt gespeichert**: Eine Regel kann gleichzeitig mehrere Schlussfolgerungen unterstützen; der unentschiedene Teil muss nicht auf ein Singleton zusammengedrückt werden.

!!! important "Kernformel"
    $$t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2},\qquad p_j=\frac{t_j}{\sum_k t_k}$$

    Der Geltungsbereich steht in 8.2: zwei unabhängige Evidenzen, jede Evidenz hat Fokalelemente, die nur eine einzelne Klasse enthalten (keine zusammengesetzten Mengen), dieselbe Evidenz kann gleichzeitig mehrere Klassen unterstützen, die Zeilensummen der Unterstützung betragen 1, und es gilt $0\le w_i\le1$, $0\le r_i\le1$, $\sum_k t_k>0$.

### Grenzen und Kosten

- **Parameter extern vorgegeben**: 8.3.3 auf dieser Seite passt nur die Konksequente an (das Original erlaubt zusätzlich, Regelgewichte und Attributgewichte unter Nebenbedingungen anzupassen); nimmt man für die Regel „schnell“ und „langsam“ die Konfidenz für „Gut“ als 0.7 bzw. 0.2 an (Konksequentenvektoren $(0.3,0.7)$ bzw. $(0.8,0.2)$), beträgt der mittlere quadratische Fehler (MSE) 0.006667 und die Summe der quadratischen Fehler 0.02; Gewichte und Diskontierungskoeffizienten bleiben im Rechenbeispiel extern vorgegeben.
- **Regelzahl bis zu Hundertern oder Tausenden**: Konfidenz der Konksequenten, Regelgewicht und Attributgewicht jeder Regel lassen sich kaum allein durch subjektives Urteil bestimmen (Yang et al. 2007).
- **Umfang des Sonderfalls**: Die Formel in 8.2 verlangt, dass die Fokalelemente jeder Evidenz nur eine einzelne Klasse enthalten (keine zusammengesetzten Mengen) und die Summe der Unterstützung jeder Zeile 1 beträgt; gibt ein Bericht nur die Hälfte an oder treten zusammengesetzte Fokalelemente auf, muss man zur allgemeinen Formel zurückkehren und die Schnittmengen der Fokalelemente aufzählen.
- **Unterschiedlicher Ausgaberaum**: Die diskontierte Kombination in 8.1 enthält einen Term der Gesamtmenge, die drei Spalten lauten $(0.5931,0.2739,0.1330)$; der ER-Sonderfall in 8.2 liefert nur $(0.6825,0.3175)$; skaliert man die ersten beiden Spalten von 8.1 auf Summe 1, erhält man $(0.6840,0.3160)$, was nicht gleich dem ER-Ergebnis ist, und eine erzwungene Skalierung auf Summe 1 löscht außerdem den Term der Gesamtmenge. Der Unterschied liegt nicht nur im Ausgaberaum: ER normalisiert Gewicht und Zuverlässigkeit zusätzlich und schreibt sie in denselben Schritt, es ist nicht dasselbe Rechenschema wie die Shafer-Diskontierung in 8.1; die beiden Wege können nicht durcheinander durch Skalierung ineinander überführt werden.
- **Regeln hinzufügen und entfernen**: Fügt man der schnellen Regel eine Kopie hinzu, steigt „Gut“ von 0.4370 auf 0.5413; die Schwierigkeit der Verkettung von Attributen bleibt für Einheit 9.

!!! warning "Leicht in die Irre zu führen"
    Fasst man Gewicht, Klassenunterstützung und Zuverlässigkeit zu einem Koeffizienten zusammen, geht die Unterscheidbarkeit verloren: Gewicht 0.6 mal Klassenunterstützung 0.8 und Masse 0.6 mal Zuverlässigkeit 0.8 ergeben beide 0.48, am Produkt allein lässt sich nicht ablesen, ob 0.8 die Klassenunterstützung oder die Zuverlässigkeit ist.

## 8.1　Zuerst die Zuverlässigkeitsdiskontierung berechnen {#_1}

Zuerst wird die Spalte der Zuverlässigkeit abgerechnet, denn die Diskontierung erfolgt Fokalelement für Fokalelement und wirkt auf andere Objekte als das Attributgewicht. Die Zuverlässigkeitsdiskontierung multipliziert die Massen der echten Teilmengen mit $r$ und überträgt die verminderte Masse auf die Gesamtmenge; damit ist ausgedrückt, dass diese Unterstützung die Klassen nicht unterscheiden kann. In der Reihenfolge „Gut, Mittel, Gesamtmenge“ lautet der Schnelligkeitsbericht nach der Diskontierung $(0.64,0.16,0.20)$ und der Servicebericht $(0.15,0.35,0.50)$. Unter der Annahme, dass beide Berichte unabhängige Evidenzen für dieselbe Bewertung sind, kombiniert man sie mit der Dempster-Regel.

[![Die Zuverlässigkeitsdiskontierung lässt 0.20 für die Schnelligkeit und 0.50 für den Service ungebunden.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

Unterstützen die beiden Berichte entgegengesetzte Klassen, entsteht ein Konflikt mit der Masse $K=0.64\times0.35+0.16\times0.15=0.248$. Nur wenn beide Seiten die Gesamtmenge behalten, ist der Schnitt die Gesamtmenge. Nach der Normalisierung erhält die Gesamtmenge daher die Masse $0.20\times0.50/(1-K)\approx0.1330$. Dieser Schritt verwendet nur die Zuverlässigkeit; der nächste Abschnitt führt das Attributgewicht ein.

## 8.2　Die ER-Regel von Yang und Xu von Hand berechnen {#yang-xu-er}

Die im vorigen Abschnitt berechneten 0.133 hängen von keinem der beiden Gewichte ab; die 0.6 und 0.4 der Tabelle wirken erst zwischen den Attributen. Die ER-Regel schreibt genau diese Wirkung und schreibt den Rest der Zuverlässigkeit als Koeffizienten $(1-r_i)$. Man nehme den Sonderfall aus dem Aufsatz von 2013 mit zwei unabhängigen Evidenzen, wobei die Fokalelemente jeder Evidenz nur eine einzelne Klasse enthalten (keine zusammengesetzten Mengen) und die Zeilensummen der Unterstützung 1 betragen. ER ist die Abkürzung für evidential reasoning. Die Unterstützung, die der $i$-te Bericht der Klasse $j$ gibt, heißt $p_{ji}$, die gewichtete Unterstützung $v_{ji}=w_i p_{ji}$. In diesem Sonderfall bilden das Produkt gemeinsamer Ausrichtung auf dieselbe Klasse und die beiden Beiträge, bei denen nur eine Seite behalten wird, den unnormalisierten Score.

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

Am Beispiel „Gut“ betragen die gewichteten Unterstützungen von Schnelligkeit und Service 0.48 bzw. 0.12. Eingesetzt ergibt sich $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$. Die gewichteten Unterstützungen für „Mittel“ sind 0.12 und 0.28, der Score lautet $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$. Nach Gleichung (40) in Korollar 3 des Originals erhält man diese beiden Scores; anschließend teilt man nach Gleichung (29) durch die Gesamtsumme 0.4712. Der für alle Klassen gemeinsame Skalierungsfaktor kürzt sich beim Teilen heraus. [Yang und Xu 2013, ER-Regel für zwei Quellen](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

Dieser ER-Sonderfall verteilt die endgültige Unterstützung nur auf die Bewertungsklassen. Die diskontierte Kombination des vorigen Schritts gibt zusätzlich die Gesamtmenge aus; die Ausgaberräume beider unterscheiden sich. Enthält ein Bericht selbst einen Eintrag „gut oder mittel“, muss man in der allgemeinen Formel die Schnittmengen der Fokalelemente aufzählen und den Teil, für den keine Bewertung gegeben wurde, vom Zuverlässigkeitsrest unterscheiden. Erzwingt man für die ersten beiden Spalten die Skalierung auf Summe 1, geht diese Information verloren.

**Variante.** Beide Berichte seien vollständig zuverlässig, die Gewichte bleiben positiv. Die ersten beiden Terme der Formel werden null, das gemeinsame Gewichtsprodukt in Zähler und Nenner kürzt sich heraus. Für „Gut“ lautet das Ergebnis $0.24/(0.24+0.14)\approx0.6316$. Dies ist gerade gleich der normalisierten Konjunktion der beiden ursprünglichen Singleton-Massen. Ist die Summe der Scores beider Seiten für jede Klasse null (etwa bei vollständiger Zuverlässigkeit und disjunkten Unterstützungsklassen der beiden Berichte), ist auch der Nenner null.

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　Wie eine Glaubensregelbasis eine Bewertung liefert {#brb}

Die Formel in 8.2 verlangt, dass die Fokalelemente jeder Evidenz nur eine einzelne Klasse enthalten und die Summe der Unterstützung jeder Zeile 1 beträgt (keine zusammengesetzten Mengen); gibt ein Bericht nur die Hälfte an oder treten zusammengesetzte Fokalelemente auf, muss man zur allgemeinen Formel zurückkehren und die Schnittmengen der Fokalelemente aufzählen. Eine Glaubensregelbasis (Belief Rule Base, BRB, auch belief rule base genannt) schreibt solche Zusammenfassungen als Regeltabelle, die Konksequenten werden getrennt gespeichert, und eine Regel darf gleichzeitig mehrere Schlussfolgerungen unterstützen. Zum Beispiel meint ein Experte, wenn die Lieferung schnell ist, betrage die Konfidenz für „Gut“ 0.8 und die Konfidenz für „Mittel“ 0.2. Stellt man solche Regeln zusammen, kann man mit einer konkreten Schnelligkeitsaufzeichnung als Eingabe mit RIMER die endgültige Bewertung inferieren. Zuerst seien diese beiden Regeln betrachtet.

| Regelvorbedingung | Regelgewicht | Konksequente Gut | Konksequente Mittel |
| --- | ---: | ---: | ---: |
| Schnell | 1 | 0.8 | 0.2 |
| Langsam | 0.5 | 0.1 | 0.9 |

Man rechnet die Schnelligkeit in eine Punktzahl von 0 bis 100 um, je höher, desto schneller. Als Referenzwerte für langsam und schnell werden 0 und 100 genommen. Die Punktzahl 60 liegt zwischen beiden; lineare Interpolation ergibt langsam 0.4 und schnell 0.6. Beachte, dass die Referenzwerte in aufsteigender Reihenfolge angegeben sind, die Regeltabelle „Schnell“ aber in die erste Zeile setzt.

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　Wie die beiden Regeln auf Aktivierungsgewichte verteilt werden {#activation}

Halte die Vorbedingung „Schnelligkeit“ fest; die beiden Regeln entsprechen schnell und langsam. Die Eingabematchgrade betragen 0.6 und 0.4, die Regelgewichte 1 bzw. 0.5. Bei einem einzelnen Attribut mit relativem Attributgewicht 1 teilt man jedes Produkt durch die Summe der Produkte und erhält das Aktivierungsgewicht.

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

Die Stärken der beiden Regeln betragen $1\times0.6=0.6$ und $0.5\times0.4=0.2$. Das Aktivierungsgewicht der ersten Regel ist $0.6/0.8=0.75$, daher weist sie „Gut“ die Masse $0.75\times0.8=0.6$ zu. Sind die Matchgrade beider Regeln zugleich null, muss man eine Regel ergänzen, die diesen Eingang abdeckt; direktes Teilen träfe auf einen Nenner null.

Verlangt jede Regel, dass mehrere Bedingungen zugleich gelten, potenziert man den Matchgrad $\alpha_{ki}$ jeder Vorbedingung der $k$-ten Regel mit dem normalisierten Exponenten $\delta_i/\max_j\delta_j$ und multipliziert mit dem Regelgewicht $\theta_k$. Zuerst berechnet man die relative Stärke $s_k$, dann normalisiert man über die Summe der Stärken aller Regeln. [Yang et al. 2006, RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang et al. 2007, Gleichung (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

Der Bereich von $\delta_i/\max_j\delta_j$ wird hier über die von der Regel verwendeten Vorbedingungsattribute berechnet; DSTZ verwendet gemeinsame Attributgewichte, alle Regeln teilen sich also dieselbe Gruppe von $\delta_i$.

Attributgewichte müssen nichtnegativ sein, und mindestens eines muss positiv sein. Attribute mit Gewicht null gehen nicht in das Produkt ein; daher kann eine Regel auch dann aktiviert werden, wenn der Matchgrad dieses Attributs null ist. Bei Attributen mit positivem Gewicht genügt ein Matchgrad von null, damit die Stärke der gesamten Regel null wird. Die Normalisierung verlangt außerdem, dass mindestens die Stärke einer Regel positiv ist.

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

Warum erhält „Gut“ 0.6994? Die beiden Regeln verteilen auf „Gut“, „Mittel“ und den Gewichtsrest Massen von $(0.6,0.15,0.25)$ bzw. $(0.025,0.225,0.75)$. Unterstützen beide Regeln „Gut“, oder unterstützt eine Regel „Gut“ und die andere behält nur den Gewichtsrest, so ist der Schnitt jeweils „Gut“. Addiert man diese drei Terme, erhält man 0.47125. Analog erhält „Mittel“ 0.2025. Die Konksequenten beider Regeln sind vollständig, der unentschiedene Anteil ist null. Bei der Normalisierung schließt man Konflikt und den von beiden Seiten wegen der Gewichte behaltenen Teil aus; der Nenner lautet $0.47125+0.2025=0.67375$.

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　Die Konksequente ist nur zur Hälfte angegeben: Wohin geht die übrige Unterstützung? {#incomplete}

Man ändert die Schnelligkeit auf 50 Punkte und setzt die beiden Regeln auf gleiches Gewicht. Die erste Regel gibt „Gut“ nur 0.5, die andere Hälfte bleibt unentschieden. Die zweite Regel unterstützt vollständig „Mittel“. Nun muss man zwei Größen unterscheiden, die auf der Gesamtmenge verbleiben.

| Regel | Gut | Mittel | Konksequente unentschieden | Wegen Gewicht behalten |
| --- | ---: | ---: | ---: | ---: |
| Schnell | 0.25 | 0 | 0.25 | 0.5 |
| Langsam | 0 | 0.5 | 0 | 0.5 |

Die Masse mit leerem Schnitt beträgt $0.25\times0.5=0.125$, die von beiden Regeln wegen des Gewichts behaltene Masse beträgt $0.5^2=0.25$. Nach Abzug dieser beiden Terme lautet der Nenner 0.625. Die unentschiedene Masse der ersten Regel multipliziert mit dem Gewichtsrest der zweiten Regel ergibt weiterhin $0.25\times0.5=0.125$, die keine Klasse bestimmen kann. Daher lautet der letzte Eintrag des Rückgabevektors $0.125/0.625=0.2$.

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**Übungsaufgabe.** Man füge eine weitere Vorbedingung „Service reagiert rechtzeitig“ hinzu, die beide Regeln verlangen. Ihr Matchgrad sei 1, und das Attributgewicht sei doppelt so hoch wie das der Schnelligkeit. Die Matchgrade schnell und langsam der Schnelligkeit werden auf 0.2 und 0.8 geändert, die beiden Regeln bleiben gleichgewichtig. Der Matchgrad des Service ist 1 und trägt zur Stärke beider Regeln gleich bei. Der Exponent für die Schnelligkeit ist 0.5: Ohne Attributgewicht beträgt das Verhältnis schnell zu langsam 1 zu 4, nach der Gewichtung 1 zu 2 (das Verhältnis ist $\sqrt{0.2}/\sqrt{0.8}=1/2$). Bei der Berechnung der endgültigen Bewertung greift man wieder auf die vollständigen Konksequenten `beliefs` aus 8.3.1 zurück.

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　Die Konksequente aus Auftragsbewertungen zurückrechnen {#training}

Es liegen die tatsächlichen Bewertungen dreier Aufträge vor. Zwei schnelle Aufträge erhielten 0.6 und 0.8, ein langsamer Auftrag 0.2. Setzt man die Nutzen von „Mittel“ und „Gut“ in dieser Reihenfolge auf 0 und 1, schreibt sich die Konksequente als $[1-p,p]$, die vorhergesagte Bewertung ist dann $p$. Aktiviert jeder Auftrag nur eine Regel, lassen sich die beiden Regeln getrennt anpassen.

Für die schnellen Aufträge beträgt die Summe der quadratischen Fehler $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$, minimal bei $p=0.7$. Für den langsamen Auftrag gibt es nur eine Beobachtung, der Optimalwert ist 0.2. Mit Vorwärtsinferenz prüft man diese beiden Konksequenten; beachte, dass die Klassenreihenfolge hier „Mittel, Gut“ lautet.

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

Dies ist ein Sonderfall des numerischen Trainingsmodells von [Yang et al. 2007, §III-B](https://doi.org/10.1109/TSMCA.2007.897606). Werden beide Regeln gleichzeitig aktiviert, hängt der Fehler desselben Auftrags von beiden Konksequenten ab. Das Original erlaubt zusätzlich, Regelgewichte und Attributgewichte unter Nebenbedingungen anzupassen.

### 8.3.4　Gleiche Bewertung, gleicher Fehler je Klasse? {#distribution-training}

Man ändert die Klassen auf schlecht, mittel, gut mit Nutzenwerten 0, 0.5, 1 in dieser Reihenfolge. Die erste Kundin gibt nur die mittlere Bewertung ab; eine andere Kundengruppe gibt zur Hälfte schlechte und zur Hälfte gute Bewertungen ab. Wenn die Regel für beide die mittlere Bewertung vorhersagt, welche Rückmeldung geben die Durchschnittsbewertung und der Fehler je Klasse?

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

Erfasst man nur die Bewertung, ist der Fehler beider Vorhersagen null. Erfasst man dagegen die Klassenverteilung, steigt der quadratische Fehler des Eintrags „Mittel“ von 0 auf 1. [Yang et al. 2007, §III-C, D](https://doi.org/10.1109/TSMCA.2007.897606) behandelt getrennt das Training mit Verteilungsausgabe und das mit gemischter Ausgabe. Hat der erste Auftrag nur eine Bewertung und der zweite eine Verteilung, kann man den Bewertungsfehler des ersten und die drei Klassenfehler des zweiten getrennt berechnen. Diese Übung liefert die Bestandteile des Optimierungsziels; wie man verschiedene Ziele gegeneinander abwägt, steht in den Gleichungen (13)–(22) des Originals.

### 8.3.5　Wie zwei Regelstufen ihr Urteil weitergeben {#hierarchical}

Die erste Stufe gibt anhand der Schnelligkeit die Verteilung „Mittel, Gut“ aus, die zweite Stufe sagt daraus vorher, ob Kundinnen und Kunden erneut bestellen. Die beiden Regeln der zweiten Stufe entsprechen „Mittel“ und „Gut“; ihre Konfidenzen für eine erneute Bestellung betragen 0.1 bzw. 0.9. Man vergleicht zwei Eingabearten: zuerst das vollständige Urteil der ersten Stufe behalten, dann nur die Klasse mit dem höchsten Score behalten.

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

Die erste Stufe liefert $(0.3,0.7)$; die beiden gleichgewichtigen Regeln der oberen Stufe verwenden dies als Aktivierungsgewichte; die beiden Spalten jeder Zeile von `repeat` stehen in dieser Reihenfolge für „keine erneute Bestellung, erneute Bestellung“. Die unnormalisierte Masse für eine erneute Bestellung fasst man nach der Methode von 8.3.2 Term für Term zusammen: $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$, für keine erneute Bestellung 0.1489; nach der Normalisierung beträgt die Konfidenz für eine erneute Bestellung etwa 0.759. Die zweite Berechnung behält nur „Gut“, daher verliert die Regel für „Mittel“ ihr ursprüngliches Aktivierungsgewicht von 0.3. Gibt es in den Trainingsdaten nur das Ergebnis der erneuten Bestellung, kann man anhand des Vorhersagefehlers der obersten Stufe die Parameter beider Stufen gemeinsam anpassen. [Yang et al. 2007, §IV Gleichungen (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) behandelt dieses gemeinsame Training. Das obige Beispiel hält die Parameter fest und zeigt die Weitergabe Stufe für Stufe.

### 8.3.6　Muss man bei einem neuen Auftrag eine Regel ergänzen? {#online}

Was geschieht, wenn eine neue Aufzeichnung genau dieselbe Vorbedingung wie eine vorhandene hat und man eine doppelte Regel hinzufügt? Man verwendet die oben gelernten Konksequenten, gibt der schnellen Regel eine Kopie und vergleicht einen Auftrag, der zwischen schnell und langsam liegt.

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

Nach dem Kopieren entfallen auf jede der drei Regeln ein Drittel, das gesamte Aktivierungsgewicht der schnellen Regel steigt von der Hälfte auf zwei Drittel. Die Konfidenz für „Gut“ steigt damit von 0.4370 auf 0.5413, obwohl die Kopie keine neue Bewertungsinformation liefert. [Zhou et al. 2010](https://doi.org/10.1016/j.eswa.2009.07.067) beurteilt in §4 mit statistischem Nutzen, wann Regeln hinzugefügt oder entfernt werden, und aktualisiert die Parameter Auftrag für Auftrag. Als Beispiel für Gleichung (9) seien angenommen, die Summen der unnormalisierten Matchstärken zweier Regeln auf den bisherigen Aufträgen betragen 8 bzw. 2 und die durchschnittlichen Bewertungen der Konksequenten 0.7 bzw. 0.2. Multipliziert man die Bewertung jeder Regel mit ihrem Anteil an der kumulierten Stärke, erhält man ihren jeweiligen Beitrag.

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

Steigt künftig der Anteil langsamer Aufträge, wächst auch der Beitrag der zweiten Regel. Man probiere, die Stärken auf `[2, 8]` zu ändern, und betrachte die Reihenfolge der Beiträge der beiden Regeln. Zur vollständigen Online-Aktualisierung gehören außerdem die Bedingungen für das Hinzufügen neuer Regeln und die Schwellenwerte für das Beschneiden.

### 8.3.7　Wann muss man die Glaubensregelbasis erweitern? {#extended}

Die traditionelle BRB oben legt für jede Vorbedingung genau eine Referenzklasse fest. Lautet eine historische Aufzeichnung „schnell 0.7, langsam 0.3“, verliert man durch Behalten nur des „Schnellen“ mit dem höchsten Matchgrad die 0.3 des „Langsamen“. Eine erweiterte Glaubensregelbasis (EBRB) erlaubt, in den Vorbedingungen der Regeln eine Verteilung zu speichern. Die folgenden beiden historischen Aufzeichnungen wählen denselben größten Eintrag; erst wenn man die ganze Zeile behält, zeigt sich ihr Unterschied. [Liu et al. 2013, Darstellung und Erzeugung erweiterter Regeln](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

Dieser Schritt vergleicht nur die Darstellung der Vorbedingung. Die derzeitige [BRB-Schnittstelle](../functions/evpiece/brb.md) verarbeitet vollständige Eingaben, konjunktive Regeln mit gemeinsamen Attributgewichten und den Vorbedingungsabgleich mit einer einzigen Referenzklasse (eine Regel gibt für ein Attribut genau einen Matchgrad an); die Konksequenten können eine Verteilung über mehrere Klassen sein und auch einen unentschiedenen Anteil behalten. Man folge dem [Quelltext von brb_inference](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference), um zu sehen, wie `unknown` und `unused` jeweils fortgerechnet werden. Will man Gewichte aus Stichproben lernen oder Regeln mit Verteilung erzeugen, lese man weiter die [Aufsätze zum Parametertraining und zu erweiterten Regeln](papers.md#rule-papers).

Die Rechenbeispiele dieses Kapitels und die Anpassung in 8.3.3 behandeln Regelgewicht, Attributgewicht und Zuverlässigkeits- (Diskontierungs-)Koeffizienten nur als extern vorgegeben; das Original und spätere Arbeiten erlauben, diese Parameter unter Nebenbedingungen aus Daten anzupassen oder zu schätzen, siehe die Aufsätze zum Parametertraining und zu erweiterten Regeln. Eine weitere Sache bleibt unbehandelt: Die Attribute stehen hier nebeneinander, in einer realen Bewertung ist die Ausgabe eines Attributs häufig die Eingabe des nächsten; wird die Variablenzahl größer, wächst die Zahl der Fokalelementkombinationen, die eine gemeinsame Masstabelle aufzählen muss, exponentiell mit der Variablenzahl. Einheit 9 behandelt diese Verkettung.

## 8.4　Verwandte Ressourcen {#resources}

Die Rechenbeispiele dieses Kapitels haben alle nur zwei oder drei Attribute und wenige Regeln; bei größerem Umfang braucht man andere Implementierungen und eine extern abgeglichene Kontrolle. [BFTA 2025, Vorlesung 3](https://www.bfasociety.org/BFTA2025/index.html#programme) führt in die Kombination von Glaubensfunktionen ein. Mit den beiden vollständigen Bewertungen dieses Kapitels als Vergleich setze man zuerst Gewicht und Zuverlässigkeit beide auf 1 und senke dann ein einzelnes Gewicht.

## 8.5　Literaturverzeichnis (References) {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[Nächste Einheit　Multivariate Ausbreitung und Zustandsvorhersage](networks.md) · [Lernpfad](index.md)
