# Entscheidungen aus Evidenz treffen

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Bei gleichrangigen Kandidaten entscheiden, ob abgelehnt werden soll {#usage-dstz.evpiece.decision.decide}

[`decide` · Prinzip und Parameter ansehen](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

Wenn nur eine Klasse gewählt werden darf, prüft man zuerst, ob das Standardkriterium eine eindeutige Antwort liefert. Im Beispiel liegt die gesamte Masse auf der Menge aus A und B; nach gleicher Aufteilung sind beide gleichrangig, und die Wahl des ersten Mengeneintrags verlöre die Gleichstandsinformation.
Soll eine Ablehnungsoption erhalten bleiben, verwendet man `bel_reject`; im zweiten Beispiel liegt A mit 0.4 unter dem Komplement mit 0.6, daher wird die leere Menge zurückgegeben, und die Probe kann zur Prüfung weitergeleitet werden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## Klassifikationswahrscheinlichkeiten in geschachtelte Mengenevidenz zurückführen {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · Prinzip und Parameter ansehen](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

Nachdem man die Ausgabewahrscheinlichkeiten eines Klassifikators erhalten hat, prüft man zuerst, ob die Klassen paarweise disjunkt sind und sich die Wahrscheinlichkeiten zu 1 summieren.
Im Beispiel betragen die Wahrscheinlichkeiten von A und B 0.75 bzw. 0.25; die Menge aus beiden erhält 0.5, und die restlichen 0.5 gehen allein an A. Wendet man anschließend BetP an, lassen sich die ursprünglichen Wahrscheinlichkeiten prüfen, doch dieselben Wahrscheinlichkeiten können auch aus anderen Massezuweisungen stammen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
