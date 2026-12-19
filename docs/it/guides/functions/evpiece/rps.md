# Calcola supporto e classifiche per evidenza a permutazioni

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Sommare la massa dei gruppi candidati ignorando l'ordine {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

Due classifiche differiscono solo per lo scambio di A e B; dopo l'unione tutta la massa ricade sullo stesso insieme.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Quantificare l'effetto dell'inversione su una classifica {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B, A e A, B condividono tutti i membri, quindi la plausibilità di supporto è 1. Le due classifiche hanno ordine relativo in conflitto,
quindi la plausibilità coerente con l'ordine è 0. La massa entra in quest'ultima solo se i membri comuni sono non vuoti e le proiezioni dei due lati coincidono.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Confrontare l'ordine dei due lati e controllare la massa di conflitto {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

Per impostazione predefinita combina secondo l'ordine sinistro e normalizza sugli eventi non vuoti. Con `normalize=False` si legge il conflitto dalla chiave della tupla vuota.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Stimare una distribuzione di classifiche da più punteggi {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Passare le ripetizioni dei punteggi dati da un valutatore a ogni candidato. Nell'esempio A e B hanno punteggi fissi e C ha un solo punteggio,
quindi in tutti i campioni la classifica è A, B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Unire fonti di punteggio con copertura diversa {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Elencare i risultati di `sample_rankings` delle fonti nell'ordine di input. Nell'esempio i punteggi di entrambe le parti sono stabili;
la fonte che copre tutti i candidati ottiene un punteggio più alto. I candidati comuni sono solo A, quindi alla fine resta solo A.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Ottenere le probabilità dei candidati da classifiche opposte {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

La massa di A al primo posto è 0.6 e al secondo posto 0.4. Con ripartizione 0.7, 0.3 si ottiene 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Verificare che la distribuzione sia utilizzabile per i calcoli di probabilità {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

Dopo aver passato l'evidenza, la funzione verifica voce per voce permutazione, massa dell'evento vuoto e massa totale.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Verificare la proporzione assegnata a ogni posizione {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · Vedi principio e parametri](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

In una classifica di due elementi il primo ottiene direttamente la proporzione di preferenza data. Una classifica con un solo elemento ottiene sempre tutta la massa.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
