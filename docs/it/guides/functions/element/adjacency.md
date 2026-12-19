# Codifica e recupera permutazioni con matrici di adiacenza

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Registrare una classifica parziale in una cornice fissa {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

Le classifiche condividono lo stesso ordine di righe e colonne. Nell'esempio B precede A, quindi la seconda riga e la prima colonna valgono 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Ricostruire una classifica da una matrice di adiacenza {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Passa le etichette nell'ordine di righe e colonne usato in codifica. Se la matrice ha un solo nodo attivo, la decodifica dà una permutazione di un elemento.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Scartare codifiche di permutazione non valide {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

Nell'esempio entrambe le voci compaiono ma non sono collegate, quindi l'ordine non si può determinare. Quando serve il motivo specifico si chiama direttamente la funzione di decodifica.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Eliminare candidati in mezzo a una classifica {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

Dopo aver selezionato il primo e il terzo elemento, la nuova matrice li collega direttamente alla riga uno, colonna tre.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Distinguere membri uguali da ordine uguale {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

Nell'esempio entrambi i membri compaiono nella classifica originale, ma in ordine inverso. Per controllare solo i membri si può passare `ordered=False`.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Decidere quale classifica seguono i candidati comuni {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

Il lato sinistro mette A prima di C, il destro ha l'ordine opposto. L'intersezione destra dà C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Controllare le etichette di una permutazione {#usage-dstz.element.adjacency._labels}

[`_labels` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Passa a questa funzione un elemento focale a permutazione per leggerne l'ordine originale. Anche la cornice viene controllata con le stesse regole.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Leggere le voci grezze di una matrice discreta {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · Vedi principio e parametri](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Controlla i valori grezzi prima di estrarre gli archi, per evitare di arrotondare i decimali e classificare per errore un percorso come valido.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
