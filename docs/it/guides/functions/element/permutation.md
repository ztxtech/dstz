# Conserva l'ordine dei candidati

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## Elencare tutte le classifiche non vuote di due candidati {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · Vedi principio e parametri](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

Quando occorre considerare sia il caso di un solo elemento scelto sia quello di due elementi scelti, si passano i due candidati mantenendo le impostazioni predefinite.
L'esempio elenca quattro risultati, dove A in testa e B in testa contano come casi distinti.
Se serve rappresentare anche il conflitto, si può attivare l'opzione della permutazione vuota.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Filtrare i candidati comuni secondo l'ordine della lista principale {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · Vedi principio e parametri](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Si mette a sinistra la lista di cui conservare la posizione; l'altra lista serve solo da filtro.
Nel primo esempio 3 resta prima di 2; nel secondo entrambi gli 1 vengono eliminati perché non compaiono a destra.
Se si scambiano le due liste, l'ordine conservato può cambiare.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Unire due classifiche e riconoscere le posizioni in parità {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · Vedi principio e parametri](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

Entrambe le classifiche vanno lette più volte, quindi si converte prima un iteratore a uso singolo in una tupla.
Nel primo esempio il codice unito di c precede quello di b, quindi c'è un solo risultato.
Nel secondo esempio a e b sono in parità, si ottengono due candidati di un solo elemento e nell'assegnare la massa occorre considerare entrambi i risultati.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Verificare l'ordine delle etichette prima dell'espansione in permutazioni {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · Vedi principio e parametri](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

Quando nella classifica compaiono insieme elementi incapsulati ed etichette grezze, si controlla che i membri passati al costruttore di permutazioni siano già spacchettati.
L'esempio legge B, A, mostrando che il primo elemento resta in testa anche dopo lo spacchettamento.
Se l'input è già un insieme, non è possibile ricostruire da esso la classifica iniziale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Rintracciare i più risultati prodotti da posizioni in parità {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · Vedi principio e parametri](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

Per eseguire il debug dell'intersezione per codice d'ordine si possono usare due classifiche di colori completamente opposte per attivare il passo interno di raggruppamento.
Rosso e blu cadono entrambi al codice di posizione 1; nello stesso gruppo si sceglie un solo colore alla volta, quindi la chiamata esterna dà due tuple di un solo elemento.
Questo passo avviene dentro la funzione e se ne può controllare l'effetto sugli ordini candidati restituiti.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
