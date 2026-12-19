# Transformationsmatrizen konstruieren

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Die Transformation eines einzelnen Atoms auf den gesamten Rahmen erweitern {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · Prinzip und Parameter ansehen](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

Liegt eine Basismatrix für ein Atom vor, übergeben Sie die Atomzahl des Rahmens als `n`. Das Beispiel erweitert `QFRM`
auf zwei Atome und liefert vier Zeilen und vier Spalten; die zweite Zeile wählt die Teilmengen 1 und 3 aus.
Wird nur die Standard-Commonality-Matrix benötigt, kann direkt `get_qfrm` verwendet werden.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## Erkennen, welche Massen bei der Konjunktion addiert werden {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · Prinzip und Parameter ansehen](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Beginnen Sie mit der Prüfung der Matrix für ein Atom. Die beiden Einsen der ersten Zeile addieren die Massen der leeren Menge und der Einzelmenge,
die zweite Zeile nimmt nur die Einzelmenge. Für eine Konjunktion in `matrix_rule` übergeben Sie eine Matrix, die der Atomzahl des Rahmens entspricht.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Prüfen, ob die Teilmengensumme für die Disjunktion die leere Menge enthält {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · Prinzip und Parameter ansehen](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

Wenn Sie die Disjunktion termweise nachprüfen möchten, erzeugen Sie die Matrix mit `get_bfrm`. Im Beispiel nimmt die erste Zeile nur die Leermengenmasse,
die zweite Zeile addiert zwei Positionen. Wenn Sie die Glaubensfunktion ohne leere Menge möchten, verwenden Sie `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
