# Trova atomi per indice

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Ripristinare gli elementi candidati a partire dall'indice del vettore {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · Vedi principio e parametri](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

Quando si esegue il debug di un vettore di massa, si prendono prima gli indici delle voci non nulle. Nell'esempio `5` corrisponde alle posizioni `0` e `2`;
se la cornice è `['A', 'B', 'C']`, quella voce appartiene all'insieme `{'A', 'C'}`.
Per ripristinare l'intera distribuzione, si passano direttamente vettore e cornice originale a `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
