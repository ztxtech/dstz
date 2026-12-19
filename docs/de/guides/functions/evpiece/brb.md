# Gradverteilungen mit einer Glaubensregelbasis inferieren

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Einen Messwert in Übereinstimmungsgrade zu den Stufen umsetzen {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · Prinzip und Parameter ansehen](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Jedes Attribut verwendet seine eigenen aufsteigenden Referenzwerte. Im Beispiel liegt 70 zwischen 60 und 100;
die Übereinstimmungsgrade zur mittleren und hohen Stufe betragen 0.75 bzw. 0.25. Je nach Vordersatz der Regel wählt man die entsprechende Spalte.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Prüfen, welche Regeln durch die aktuelle Eingabe aktiviert werden {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · Prinzip und Parameter ansehen](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Jede Zeile ist eine Regel, jede Spalte ist die Übereinstimmung der Eingabe mit einem Vordersatz dieser Regel.
Im Beispiel wird das Gewicht der zweiten Regel halbiert, das Aktivierungsverhältnis ändert sich von 3 zu 2 auf 3 zu 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Eine Stufenverteilung aus mehreren Glaubensregeln ableiten {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · Prinzip und Parameter ansehen](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Die Regeln werden zeilenweise ausgerichtet, die Spalten der Konksequenten in derselben Stufenreihenfolge ausgefüllt. Im Beispiel sind beide Regeln gleich stark aktiviert;
die Konfidenz der ersten Regel ist zur Hälfte nicht zugewiesen. Der letzte Ausgabewert ist der Anteil, der nach der Kombination noch keiner Stufe zugeteilt ist.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
