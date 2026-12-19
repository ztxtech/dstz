# Atome nach Index finden

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Einen Vektorindex in Kandidatenelemente zurückführen {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · Prinzip und Parameter ansehen](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

Beim Debuggen eines Massenvektors zieht man zuerst die Indizes der von null verschiedenen Einträge heraus. Im Beispiel entspricht `5` den Positionen `0` und `2`; ist der Rahmen `['A', 'B', 'C']`, so gehört dieser Eintrag zur Menge `{'A', 'C'}`. Um die ganze Verteilung zurückzuführen, übergibt man den Vektor und den ursprünglichen Rahmen direkt an `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
