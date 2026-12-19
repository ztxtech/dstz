# Costruisci matrici di trasformazione

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Estendere la trasformazione di un singolo atomo all'intera cornice {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · Vedi principio e parametri](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

Se si ha la matrice di base che gestisce un atomo, passare a `n` il numero di atomi nella cornice. L'esempio estende `QFRM`
a due atomi, ottenendo quattro righe e quattro colonne; la seconda riga seleziona i sottoinsiemi numero 1 e 3.
Se serve solo la matrice standard della funzione di comunanza si può usare direttamente `get_qfrm`.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## Vedere quali masse si sommano nella congiunzione {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · Vedi principio e parametri](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Partire da un atomo per controllare la matrice. I due 1 della prima riga sommano massa dell'insieme vuoto e dell'insieme singleton,
la seconda riga prende solo l'insieme singleton. Per fare la congiunzione in `matrix_rule`, passare la matrice corrispondente al numero di atomi della cornice.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Controllare se le somme sui sottoinsiemi usate per la disgiunzione includono l'insieme vuoto {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · Vedi principio e parametri](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

Per verificare voce per voce la disgiunzione, generare la matrice con `get_bfrm`. Nell'esempio la prima riga prende solo la massa dell'insieme vuoto,
la seconda riga somma le due posizioni. Se serve la funzione di credenza che esclude l'insieme vuoto, usare `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
