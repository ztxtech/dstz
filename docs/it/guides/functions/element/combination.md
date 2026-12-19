# Genera insiemi e sottoinsiemi

[`dstz.element.combination` API](../../../api/element/combination.md)

## Unire registrazioni con scalari e insiemi singoletti {#usage-dstz.element.combination.focal_set}

[`focal_set` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination.focal_set)

Fonti diverse possono scrivere lo stesso colore come stringa o come insieme di un solo elemento; prima di aggregare le masse si può uniformare la rappresentazione.
L'esempio conferma che red diventa l'insieme contenente un solo colore.
Con una permutazione occorre prima decidere se scartare l'ordine e poi convertire esplicitamente.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## Distinguere candidati in attesa di distinzione da eventi veri simultaneamente {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination.ternary_features)

Fissa l'ordine delle proposizioni e genera le caratteristiche dei vertici, elemento focale per elemento focale. Se è noto che A e B valgono entrambi, si assegna direttamente 1 a entrambi.
La registrazione qui sotto indica che A e B sono ancora in attesa di distinzione e che C è già escluso.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## Costruire la tavola di verità ternaria completa {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

Fissa prima l'ordine delle proposizioni, poi abbina ogni codice di riga alla proposizione. Con due controlli ci sono nove registrazioni,
comprese quelle in cui entrambi sono rilevati, entrambi esclusi e quelle in cui un controllo è semivero.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## Verificare quanti stati contiene ogni elemento focale nella distribuzione a entropia massima {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

Fissa la dimensione della cornice e per ogni posizione esclude −1, conservando gli atomi corrispondenti a 0 e 1.
Con due atomi ci sono cinque codici di uguale massa, tre dei quali si proiettano sullo stesso insieme di due elementi.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## Preparare etichette alfabetiche per calcoli manuali di piccola scala {#usage-dstz.element.combination.simple_space}

[`simple_space` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination.simple_space)

Per calcolare tre ipotesi mutuamente esclusive basta passare il numero di ipotesi e si ottengono etichette facili da scrivere.
L'esempio ordina prima di mostrare A, B, C; l'insieme originale non ha un ordine fisso.
Se serve come indice di vettore, bisogna conservare questo ordine ordinato.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## Elencare eventi candidati compreso l'insieme vuoto {#usage-dstz.element.combination.powerset}

[`powerset` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination.powerset)

Per verificare il conflitto prodotto dalle combinazioni, metti due atomi nella stessa cornice e attiva l'opzione dell'insieme vuoto.
Nell'esempio le quattro voci rappresentano nell'ordine l'insieme vuoto, solo A, l'insieme formato da entrambi e solo B.
La prima voce appare come tupla vuota solo per l'ordinamento; l'elemento focale reale conserva l'insieme.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Individuare membri di sottoinsiemi incapsulati due volte {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · Vedi principio e parametri](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

Quando si mescolano atomi creati a mano ed elementi generati dagli strumenti, si può controllare il valore intermedio prima di formare il sottoinsieme.
Nell'esempio A perde un livello di incapsulamento e B resta com'è; l'insieme costruito dopo si confronta direttamente con le etichette grezze.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
