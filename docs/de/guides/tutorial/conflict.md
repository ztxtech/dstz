# 5　Konflikt, Zuverlässigkeit und wiederholte Quellen

!!! abstract "Kernpunkte des Kapitels"
    - **Problem**: Was bedeutet die Masse 0,18 der leeren Menge nach der Paarung, und darf man sie Konflikt nennen? Wie ist dieselbe Tabelle zu lesen, wenn Quellen wiederholt vorkommen oder die Gesamtmenge unvollständig ist?
    - **Leitfragen**: Welche Wege gibt es für die Masse der leeren Menge, und wohin trägt jeder von ihnen den Konflikt? Was messen die Größe der leeren Menge, der Abstand zwischen den pignistischen Wahrscheinlichkeitsverteilungen (BetP-Vektoren) zweier Evidenzen und der Jousselme-Abstand jeweils? Lässt sich allein aus einer dieser Zahlen auf einen Konflikt schließen? Warum darf dieselbe Aufzeichnung nicht als zwei unabhängige Quellen zählen, wenn sie zweimal weitergeleitet wurde?
    - **Vorgehen**: Die vier Wege für die Masse der leeren Menge vergleichen, mit Lius BetP-Abstand $\operatorname{difBetP}$ und dem Jousselme-Abstand getrennt messen und wiederholte Quellen bei $m(\Omega)>0$ mit der vorsichtigen Konjunktion deduplizieren.
    - **Grenzen**: Konfliktmessung und -behandlung sind getrennt; die Verteilung hängt von der Gruppierung der Quellen ab, und der Diskontierungsfaktor wird von außen vorgegeben; die Normierungsregel von Dempster ist bei $K=1$ nicht definiert, während das Belassen der leeren Menge oder eine andere Behandlungsregel weiterhin rechenbar bleibt.

**Kapitelstruktur**

```mermaid
mindmap
  root((Konflikt, Zuverlässigkeit und wiederholte Quellen))
    5.1 Vier Wege
      In der leeren Menge lassen und auf die Gesamtmenge übertragen
      Der Vereinigung geben und anteilig zurückverteilen
    5.2 Reihenfolge der Kombination
      Paarweises Kombinieren ändert die Verteilung
      Mehrere Quellen auf einmal übergeben
    5.3-5.5 Koexistenz, offene Gesamtmenge und Phase
      Bei Koexistenz ist Konflikt kein Streit
      Die leere Menge bedeutet unvollständig aufgeführte Gesamtmenge
      Summe und Betrag komplexer Massen sind zu trennen
    5.6-5.7 Deduplizierung und Diskontierung
      Vorsichtige Konjunktion nimmt das kleinere Gewicht
      Wiederholte Eingabe vergrößert nicht
      Diskontierung ersetzt keine Deduplizierung
```

### Rückblick auf die vorherigen Einheiten

Einheit 4 multiplizierte die Kandidatenmengen zweier Berichte paarweise und fasste die Produkte nach dem Schnitt zusammen: Das Radar gibt Regen 0,6 und Gesamtmenge 0,4, die Bodenstation gibt trocken 0,3 und Gesamtmenge 0,7. Von den vier Paarprodukten liefert das Paar mit leerem Schnitt $K=0.6\times0.3=0.18$, die drei übrigen fallen nach dem Schnitt auf Regen 0,42, trocken 0,12 und Gesamtmenge 0,28. Unter der Vereinbarkeitsbedingung werden die nichtleeren Terme durch $1-K=0.82$ geteilt, und die Masse von Regen wird zu $0.42/0.82\approx0.5122$. Einheit 4 ersetzte den Schnitt außerdem nach der Disjunktionsregel durch die Vereinigung; in diesem Beispiel blieb nur die Gesamtmenge mit 1.

Einheit 4 zeigte nur zwei Wege, mit der Masse der leeren Menge umzugehen: Die unnormalisierte Konjunktion lässt sie in der leeren Menge, die Dempster-Regel schließt den Leermengenterm aus dem Zähler aus und teilt durch die nichtleere Gesamtmasse $1-K$. Was $0.18$ selbst bedeutet, ob man es Konflikt nennen darf und welche Unterbringungen es außer diesen beiden gibt, blieb offen; das paarweise Multiplizieren verlangt unabhängige Ziehungen, und für wiederholte Quellen und Zuverlässigkeit war ebenfalls kein Platz. Dieses Kapitel vergleicht zuerst die vier Wege der Masse der leeren Menge und behandelt danach diese Herkunftsfragen.

### Grenzen des bisherigen Vorgehens

- **Bedeutung und Weg des Konflikts unbestimmt**: Einheit 4 zeigte nur das Wegnormieren und das Belassen in der leeren Menge; wofür die 0,18 nach der Paarung steht, ob man von Konflikt sprechen darf, und wann die Übertragung auf die Gesamtmenge, die Vereinigung oder die anteilige Rückverteilung zu verwenden ist, hatte keine Grundlage.
- **Unabhängigkeit und wiederholte Quellen**: Das paarweise Multiplizieren gilt nur bei unabhängigen Quellen; zwei Geräte, die dieselbe Aufzeichnung lesen, zählen dieselbe Stützung zweimal. Bei je 0,5 für a und b ist der Jousselme-Abstand (und das später eingeführte $\operatorname{difBetP}$) null, während der Konflikt der Paarung $2\times0.5\times0.5=0.5$ beträgt.
- **Normierung verstärkt Aussagen**: Quelle A gibt a 0,99 und c 0,01, Quelle B gibt b 0,99 und c 0,01; die vereinbare Masse beträgt $1-K=0.0001$, nach der Normierung gilt $m(\{c\})=1$; bei $K=1$ ist der Nenner null und die Regel nicht definiert (4.2, 4.3).

[![Die beiden Ergebnisse außerhalb der Diagonalen tragen jeweils 0,25 zum Konflikt bei.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` misst die Masse mit leerem Schnitt in der unnormalisierten Konjunktion (der Summe der Paarprodukte beider Tabellen); ob die Unabhängigkeitsbedingung erfüllt ist, ist gesondert zu prüfen. Der Jousselme-Abstand vergleicht zuerst die beiden Massenvektoren und rechnet dann überlappenden Fokalelementen über das Verhältnis von Schnitt und Vereinigung eine Ähnlichkeit an. Weiru Liu betrachtet zwei Größen gemeinsam: die Masse der leeren Menge und den Abstand zwischen den pignistischen Wahrscheinlichkeitsverteilungen (BetP, in Einheit 6 definiert) der beiden Evidenzen

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

wobei $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$ gilt; ein Konflikt wird nur dann festgestellt, wenn beide Größen eine gegebene Schwelle überschreiten. In diesem Beispiel sind die beiden BetP-Verteilungen gleich, $\operatorname{difBetP}=0$, und auch der hier zusätzlich berechnete Jousselme-Abstand ist null. Zum Vergleich: In 4.1 lauten die BetP-Werte von Radar und Bodenstation Regen 0,8/trocken 0,2 beziehungsweise Regen 0,35/trocken 0,65, $\operatorname{difBetP}=0.45$, während $K=0.18$ gilt; die beiden Zahlen betrachten verschiedene Seiten der Sache. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier und Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### Einsichten aus dieser Einheit

- **Die Masse der leeren Menge lässt sich unterbringen**: 5.1 vergleicht an zwei Evidenzen, die sich gegenseitig ausschließende Singletons stützen und deren Schnitt leer ist, vier Wege: die unnormalisierte Konjunktion lässt sie in der leeren Menge, Yager gibt sie der Gesamtmenge, Dubois–Prade der Vereinigung, PCR5 verteilt sie anteilig zurück.
- **Die Pl von c ist nur bei Yager 1**: Bei den anderen drei Wegen ist sie 0; Konfliktmessung und -behandlung sind getrennt, die Behandlung allein ändert die Schlussfolgerung.
- **Unabhängigkeit wird gesondert behandelt**: Weiterleitung und Kopie zerstören die Unabhängigkeit; die vorsichtige Konjunktion von Denœux zerlegt zuerst in dieselbe Gruppe einfacher Stützfaktoren, nimmt für denselben Faktor das kleinere Gewicht, und wiederholte Eingaben vergrößern nichts (5.6).
- **Drei getrennte Aufgaben**: Messung, Deduplizierung und Diskontierung gehören an ihren jeweiligen Platz und lassen sich nicht durch einen einzigen Koeffizienten erledigen.

!!! important "Kernaussage"
    Die drei Größen sind verschieden definiert: Für dasselbe Berichtspaar gilt $K=0.5$, während der Abstand der beiden BetP-Verteilungen und der Jousselme-Abstand beide 0 sind.

### Grenzen und Kosten

- **Gemeinsame Gesamtmenge**: Die Masse der leeren Menge und $\operatorname{difBetP}$ müssen auf derselben Gesamtmenge berechnet werden; bei wiederholter Quelle wird die Masse der leeren Menge vergrößert, und wenn beide pignistischen Verteilungen gleich sind und $\operatorname{difBetP}=0$ gilt, ist $K=0.5$ nur ein Ergebnis der Paarung und nach Liu 2006 kein Konflikt.
- **Alle Quellen auf einmal**: PCR6 und paarweise angewandtes PCR5 liefern verschiedene Ergebnisse; die Gruppierung der drei Quellen ändert, an welche Seite der Konflikt zurückgeht (5.2).
- **Bedingungen der vorsichtigen Konjunktion**: Die Zerlegung verlangt dieselbe Gesamtmenge und eine strikt positive Masse der Gesamtmenge; kanonische Gewichte können größer als 1 sein, und die unmittelbare Deutung als Wahrscheinlichkeit gilt nur für gewöhnliche einfache Stützfaktoren (5.6).
- **Diskontierung und leere Menge**: Der Diskontierungsfaktor ist nicht aus den Daten hergeleitet; die leere Menge kann auch bedeuten, dass die Gesamtmenge nicht vollständig aufgeführt ist (Abschnitt 5.4). Welche Gesamtmasse die Normierung teilen muss, beantwortet Abschnitt 6.1, indem er BetP nach der nichtleeren Gesamtmasse bildet und die ursprüngliche Tabelle zur Konfliktprüfung erhält.
- **Abgegebene Grenze**: Diese Einheit liefert Schranken, Wege und Kriterien; die Rangfolge der Handlungen bleibt Einheit 6 vorbehalten.

!!! warning "Leicht in die Irre"
    Wird dieselbe Aufzeichnung zweimal weitergeleitet, so spiegelt der Paarungskonflikt $K=0.5$ bei je 0,5 für a und b nur die gegenseitige Ausschließlichkeit von a und b sowie die doppelte Zählung wider und darf nicht als Konflikt zweier unabhängiger Quellen gelten; in diesem Beispiel ist $m(\Omega)=0$, diese Implementierung kann keine kanonische Zerlegung direkt durchführen, und solche Evidenz kann nur einmal behalten oder mit einer eigenen Regel behandelt werden. Will man mit Diskontierung $m(\Omega)>0$ erreichen, so muss man erklären, dass sie die Evidenz ändert, und die Parameter nennen; von einem neutralen Vergleich kann keine Rede sein.

## 5.1　Ein Konflikt, vier Wege {#_1}

Um die Konfliktmasse einer Menge zuzuordnen, greifen wir zuerst zu einem extremen Beispiel. Die Gesamtmenge habe drei sich gegenseitig ausschließende Atome a, b, c. Zwei Evidenzen behaupten a beziehungsweise b. Der Schnitt der beiden Fokalelemente ist leer, die Konfliktmasse beträgt 1. Vergleichen Sie die folgenden vier Regeln und entscheiden Sie, bei welcher c noch möglich bleibt.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| Regel | Deutung dieses Konfliktpaars | Bei teilweisem Konflikt |
| --- | --- | --- |
| Unnormalisierte Konjunktion | Hält ausdrücklich fest, dass beide nicht zugleich gelten können | Die leere Menge sammelt alle Konfliktprodukte |
| Yager | Nimmt das Urteil zurück, innerhalb der Gesamtmenge ist alles offen | Übergibt den gesamten Konflikt an die ausdrücklich genannte Gesamtmenge |
| Dubois–Prade-Mischregel | Behält mindestens die von beiden Konfliktseiten genannten Kandidaten | Jedes Konfliktpaar geht in seine eigene Vereinigung, vereinbare Paare werden weiter geschnitten |
| PCR5 | Die strittige Masse geht an beide Seiten zurück | Sind die beiden Massen $x,y>0$, so kehren von den Produkten $xy$ genau $x^2y/(x+y)$ zum ersten Term zurück |

Von diesen vier Ergebnissen weist nur die Yager-Regel den Konflikt der Gesamtmenge zu, die c enthält; daher ist die Pl von c gleich 1. Die Dubois–Prade-Regel weist das Konfliktpaar {a,b} zu, daher ist die Pl von c gleich 0.

Die Disjunktion bildet die Vereinigung über **alle** Paare. Ersetzt man eine Seite durch {a,b} und lässt die andere bei {a}, so erkennt man den Unterschied zwischen Disjunktion und Dubois–Prade-Mischregel. Das Mehrquellen-PCR6 muss alle Quellen auf einmal übernehmen; wird der Konflikt vorher schon einmal aufgeteilt, kann sich das Ergebnis ändern. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois und Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　Warum einmaliges und paarweises Kombinieren verschiedene Ergebnisse liefern {#redistribution}

Wird der Konflikt an beide Seiten zurückverteilt, hängt der Anteil davon ab, wie viele Quellen am Konflikt beteiligt sind; die Reihenfolge der Kombination ändert diese Zahl. Drei unabhängige Quellen verteilen ihre ganze Masse auf a, a, b. PCR6 verteilt das Konfliktprodukt im Verhältnis der Massen, die jede Quelle zum Konflikt beiträgt. Die drei Massen sind alle 1, jede Quelle erhält $1/3$, davon entfallen zwei auf a, zusammen $2/3$. Kombiniert man zuerst die beiden Berichte, die a stützen, so behält das Zwischenergebnis nur die Masse 1 auf a und kann die ursprüngliche Zahl der Quellen nicht mehr zeigen. Bei der Kombination mit b erhalten beide Seiten je $1/2$. PCR6 und PCR5 sind bei zwei Quellen gleichwertig, daher wird das paarweise Kombinieren im Folgenden mit zweimaligem PCR5 vorgeführt.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

Die letzten vier Zeilen verwenden stattdessen das vereinbare a und ab. Der Schnitt behält a, die Vereinigung behält ab, und der Mittelwert entspricht der gleichwahrscheinlichen Wahl eines der beiden Berichte. Die symmetrischen Gewichte von Florea liefern bei Konflikt null den Schnitt und erhöhen bei steigendem Konflikt den Anteil der Vereinigung; die Regel gewichtet Schnitt und Vereinigung nach $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$. Gibt die zweite Evidenz zur Hälfte b und zur Hälfte ab, so beträgt der Konflikt 0,5, und die Masse von a wird zu $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$. [Florea et al.](https://doi.org/10.1016/j.inffus.2008.08.007) · [Gewichtsvereinbarung](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

Die letzte Zeile vergleicht zwei Berichte mit je einem einzigen Fokalelement. In diesem Fall ist das Abstandsquadrat gleich 1 minus dem Verhältnis von Schnitt und Vereinigung. Für a und ab beträgt dieses Verhältnis ein Halb, für a und b null. Zwei verschiedene Mengen, die ein gemeinsames Element teilen, zeigen das im Abstand.

## 5.3　Wenn zwei Beschreibungen zugleich gelten können {#overlap}

Alle vier Wege oben setzen voraus, dass a und b sich ausschließen. Können zwei Beschreibungen von Natur aus nebeneinander bestehen, so gilt die Voraussetzung des leeren Schnitts nicht, und die Konfliktmasse zeigt auf keinen echten Streit. Ersetzen wir a und b durch „zerbrechlich“ und „gekühlt zu lagern“. Zwei Sensoren bestätigen je einen der beiden Punkte. Gilt die Aussage des leeren Schnitts dann noch?

Die DSmT von Dezert und Smarandache geht von Aussagen aus und erlaubt Ausdrücke aus Schnitt und Vereinigung. Das freie Modell behält den Schnitt beider Punkte, das Mischmodell kann bestimmte Fälle aufgrund von Bereichsbeschränkungen ausschließen. Beim Lesen des Originals suchen Sie zuerst heraus, welche Schnitte im Modell als leer festgelegt sind, und betrachten dann die Kombinationsregel. [Einführung in DSmT](https://arxiv.org/abs/0903.0279) Das folgende Beispiel verfeinert die Aussagen zuerst zu sich ausschließenden Verpackungszuständen und rechnet dann auf der verfeinerten Gesamtmenge mit gewöhnlichem Mengenschnitt und der Dempster-Regel; die Kombinationsformeln des freien Modells und des Mischmodells von DSmT werden auf dieser Seite nicht entfaltet.

In diesem kleinen Beispiel lässt sich die Sache als vier sich ausschließende Verpackungszustände verstehen: drei werden gestützt, der vierte „weder noch“ wird von beiden Sensoren zugleich ausgeschlossen und hat Masse null. Jedes Atom ist eine vollständige Beschreibung, und jeder der beiden Sensoren lässt zwei davon stehen. So lässt sich der Vergleich mit gewöhnlicher Mengenrechnung durchführen.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

Der vierte Zustand „weder noch“ kommt in der Gesamtmenge des Codes nicht vor und steht für Masse null. Verbietet die Geschäftsregel den Zustand „beides zugleich“ tatsächlich, so ist dieser Zustand zu streichen, und der Konflikt wird wieder 1. Im Beispiel sind es die zugelassenen Zustände, die das Ergebnis ändern. Das PCR5 oben verteilt dagegen einen bereits entstandenen Konflikt innerhalb der gegebenen Gesamtmenge.

## 5.4　Was die leere Menge bedeutet, wenn Kandidaten fehlen können {#open-world}

Die Masse in der leeren Menge hat einen weiteren Ursprung: nicht „für unmöglich erklärt“, sondern „von der Gesamtmenge nicht erfasst“. Zwei Sortierer wählen unter a und b einen Ort, tatsächlich gibt es aber noch einen nicht eingetragenen Ort. Betrachten wir zwei Tabellen mit Gesamtmasse 1. Die erste stammt von einer einzigen Quelle und lässt 0,2 für eine Möglichkeit außerhalb der Gesamtmenge. Die zweite stammt von zwei Quellen in geschlossener Welt: Der eine stützt nur a, der andere gibt b 0,2 und behält den Rest. Lassen sich diese beiden Ursprünge nach der Konjunktion unterscheiden?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

In der Offene-Welt-Deutung der [generalisierten Evidenztheorie](https://doi.org/10.1007/s10489-015-0661-2) drückt der Leermengenterm der ersten Tabelle eine unvollständige Gesamtmenge aus. Die 0,2 der zweiten Tabelle stammt aus einem sich ausschließenden Bericht. Beide Tabellen haben dieselben Terme mit positiver Masse, die Behandlung hängt aber vom Erhebungsvorgang ab. Ist ein zusätzlicher Ort c bestätigt, so lässt sich die Gesamtmenge ausdrücklich erweitern, ihm diesen Term zuweisen und dann die Obergrenze für „in a oder b“ abfragen. Dieses Beispiel vergleicht nur Darstellung und Bedeutung. `conflict_mass` und der Jousselme-Abstand verlangen eine geschlossene Welt als Eingabe; um diese beiden Größen auf einer Offene-Welt-Tabelle zu berechnen, muss man zuerst die Gesamtmenge erweitern oder den Leermengenterm gesondert behandeln. [Einheit 6](decisions.md) bildet auf einer Tabelle, die den Leermengenterm behält, BetP durch Normierung nach der nichtleeren Gesamtmasse und stellt zusätzlich 0,56 mit Nenner 1 zum Vergleich hin.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　Wie D-Zahlen den noch nicht zugeteilten Anteil bewahren {#d-numbers}

Zwei Bewertungsgruppen geben auf derselben Hundert-Punkte-Skala 60 und 90 Punkte. Gruppe A gibt den beiden Stufen 0,4 und 0,4 Unterstützung und lässt 0,2 unverteilt; Gruppe B gibt beiden Stufen je 0,5. Bildet man den gewichteten Mittelwert nur über die bereits gegebenen Stützungen, so ergeben sich für beide Gruppen 75 Punkte. Lässt sich an diesem Mittelwert noch ablesen, welche Gruppe eine Meinung zurückgehalten hat?

Definition 9 des [Originalbeitrags zu den D-Zahlen](https://arxiv.org/abs/1405.3175v1) erlaubt eine Gesamtmasse kleiner als 1, und Kandidatenbeschreibungen können sich überlappen. Hier wird der numerische Einzelfall von Gleichung (16) genommen und der Leermengenterm null gesetzt. Die Integraldarstellung von Gleichung (17) lautet $I(D)=\sum_i b_i v_i$, wobei $b_i$ die Punktzahl und $v_i$ die Stützung dieser Punktzahl ist.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

Die drei Spalten sind der Reihe nach der unverteilte Anteil, der Integralwert und der nach dem verteilten Anteil berechnete Mittelwert. Der Integralwert der Gruppe A liegt um 15 Punkte unter den 75 Punkten der Gruppe B; das ist nur eine arithmetische Beziehung im Vergleich zu Gruppe B und entspricht zufällig $0.2\times75$; der unverteilte Anteil selbst vergibt keine Punktzahl. Erst die ersten beiden Spalten machen den Unterschied zwischen „alle geben 60 Punkte“ und „nur achtzig Prozent der Stützung sind verteilt, und der verteilte Teil liegt im Mittel bei 75 Punkten“ erkennbar.

## 5.5　Wenn die Masse selbst eine Phase trägt {#complex}

Die bisherigen Abschnitte setzen voraus, dass die Masse reell ist und sich Term für Term addieren lässt. Die [komplexe Glaubenszuweisung](https://doi.org/10.1007/s10489-019-01617-y) schreibt die Masse als komplexe Zahl mit Betrag und Phase. Mit den komplexen Zahlen von Python wird ein Beispiel mit zwei Atomen gebildet: die Masse der leeren Menge ist null, und die Imaginärteile der beiden Singletons heben sich auf. Prüfen Sie „erst summieren, dann Betrag“ und „erst Betrag, dann summieren“.

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

Die Beträge der beiden komplexen Massen sind kleiner als 1, ihre Summe beträgt aber $1.4142>1$; man darf die Beträge also nicht unmittelbar als Wahrscheinlichkeiten addieren. Versucht man es mit zwei reellen 0,5, so verschwindet der Phasenunterschied und beide Reihenfolgen stimmen überein. Hier werden die Bedingungen komplexer Massen mit Python durchgerechnet. Die `Evidence` von DSTZ speichert reelle Massen. Die komplexen Zahlen in der [Fourier-Transformation](spectral.md#fourier) entstehen dagegen daraus, dass die reellen Massen mit Frequenzfaktoren multipliziert werden.

## 5.6　Wie viel Glauben ein einmaliges Weiterleiten hinzufügt {#_2}

Hier zeigt sich die Folge wiederholter Quellen: Die Konjunktion verlangt, dass beide Berichte unabhängig sind, und Weiterleitung wie Kopie verletzen genau das. Ein neuer Bericht gibt a 0,6 und lässt den Rest der Gesamtmenge. Berichten zwei unabhängige Quellen so, so lässt sich a nur dann nicht bestätigen, wenn beide Male die Gesamtmenge bleibt; die ausdrückliche Stützung für a beträgt daher $1-0.4^2=0.84$. Wurde dieselbe Nachricht nur zweimal weitergeleitet, genügt die Quellenangabe zur Deduplizierung.

Können sich die Quellen teilweise überschneiden, so zerlegt die vorsichtige Konjunktion von Denœux beide zuerst in dieselbe Gruppe einfacher Stützfaktoren. Für dieses Beispiel genügt ein einziger Faktor. Er gibt der Gesamtmenge die Masse $w=0.4$ und $\{a\}$ die Masse $1-w=0.6$. Die unabhängige Konjunktion multipliziert die beiden Gewichte, die vorsichtige Konjunktion nimmt für denselben Faktor das kleinere Gewicht. Gibt man dasselbe Gewicht zweimal ein, so bleibt das Minimum gleich diesem Gewicht.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

Die letzte Zeile zeigt die Zuverlässigkeitsdiskontierung. Die Quelle sei mit Wahrscheinlichkeit 0,8 zuverlässig; ist sie unzuverlässig, so stützt sie nur die Gesamtmenge. Nach der Diskontierung beträgt die Masse von a $0.8\times0.6=0.48$ und die Masse der Gesamtmenge $0.8\times0.4+0.2=0.52$. Die Diskontierung beschreibt die Zuverlässigkeit einer einzelnen Quelle. Die vorsichtige Konjunktion behandelt die Informationsüberlappung mehrerer Quellen. Allgemeine kanonische Gewichte können größer als 1 sein; die unmittelbare Deutung als Wahrscheinlichkeit gilt nur für gewöhnliche einfache Stützfaktoren. Die derzeitige Zerlegung in DSTZ verlangt dieselbe Gesamtmenge und eine strikt positive Masse der Gesamtmenge. [Denœux, Kombination nicht unabhängiger Quellen](https://doi.org/10.1016/j.artint.2007.05.008)

Um aus einem Konjunktionsergebnis mehrere einfache Stützen zurückzurechnen, lesen Sie weiter bei [kanonischer Zerlegung, innerem Konflikt und Evidenzrücknahme](decomposition.md).

## 5.7　Variante　Ersetzt die Zuverlässigkeitsdiskontierung einer Kopie die Deduplizierung {#_3}

Kann es die Deduplizierung ersetzen, das Original und eine Kopie mit Zuverlässigkeit 0,8 als unabhängige Quellen zu kombinieren?

**Antwort.** Die Diskontierung behandelt Zuverlässigkeit, die Deduplizierung behandelt Wiederholung; die beiden Dinge sind nicht austauschbar. Kombiniert man das Original und eine Kopie mit Zuverlässigkeit 0,8 als unabhängige Quellen, so beträgt die Masse von a $1-0.4\times0.52=0.792$ und bleibt höher als die 0,6 des Originals. Suchen Sie in [wie diskontiert wird](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting) und im [Quelltext der vorsichtigen Konjunktion](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) die Stellen, an denen die Zuverlässigkeit multipliziert beziehungsweise das kleinere Gewicht genommen wird. Zurück zu Radar 0,6 und Bodenstation 0,3 aus 4.1: Der Konflikt 0,18 wird im Verhältnis der Massen der beiden Seiten zurückverteilt, Regen erhält $0.18\times0.6/0.9=0.12$ und trocken 0,06; zusammen mit den vereinbaren Termen ergeben sich 0,54 und 0,18, die Gesamtmenge bleibt 0,28. [Quelltext von PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Mit all diesen Ergebnissen lassen sich Handlungen noch nicht ordnen: Unter der Yager-Regel ist die Pl von c gleich 1, PCR5 verteilt Masse statt eine Wahl zu treffen, und der Diskontierungsfaktor muss weiter von außen vorgegeben werden. Einheit 6 geht von diesen Schranken aus und macht sie zu vergleichbaren Zahlen.

## 5.8　Verwandte Quellen {#resources}

[BFTA 2025, Vorlesung 2 · Messung der Inkonsistenz](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Prüfen Sie mit den beiden völlig gleichen Berichten dieses Kapitels Punkt für Punkt, welche Kennzahlen null sind und welche nicht, und erklären Sie den Unterschied.

## 5.9　Literatur (References) {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Nächste Einheit　Vom Glauben zum Handeln](decisions.md) · [Lernpfad](index.md)
