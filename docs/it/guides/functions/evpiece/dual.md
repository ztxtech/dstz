# Combina evidenza di insiemi, permutazioni e grafi

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Combinare due rapporti con un'operazione sugli insiemi personalizzata {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

Se si ha già una regola che gestisce due insiemi e produce un solo risultato, usarla qui.
Nell'esempio lo stesso rapporto che supporta solo A viene unito con sé stesso; il risultato è uguale al rapporto originale, quindi l'output è True.
Se l'operazione può produrre l'insieme vuoto, in seguito occorre decidere separatamente come trattarne la massa.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Decidere sulla parte compatibile di due rapporti indipendenti {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

Allineare prima le classi dei due rapporti e poi controllare quanto conflitto vi sia tra loro.
Nell'esempio il conflitto diretto tra A e B è 0.4 e il restante 0.6 funge da denominatore,
quindi il supporto singolo di A passa da 0.4 a circa 0.667. Se si vuole anche analizzare il conflitto, conservare prima il risultato congiunto non normalizzato.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Conservare le classi possibili supportate da almeno una fonte {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

Quando si sa solo che almeno uno dei due rapporti è affidabile, si può unire ogni coppia di insiemi candidati.
Nell'esempio le due parti hanno due singoli punti di peso uguale; i quattro accoppiamenti valgono 0.25 ciascuno e solo quando entrambi scelgono B resta il singolo punto B.
Gli altri tre termini restano eventi composti: non si può assegnare tutta la massa di ciascun termine a una sola classe.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Conservare la quota di contraddizione nella fusione di rapporti {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

Per confrontare la coerenza di due osservazioni, conservare tutte le intersezioni e osservare prima l'insieme vuoto nell'output.
Nell'esempio i due rapporti danno metà massa ad A e metà a B; questa coppia contribuisce con 0.25 di conflitto,
e gli altri tre termini valgono 0.25 ciascuno. Per decidere escludendo il conflitto si normalizza poi la parte non vuota.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Estrarre la struttura condivisa supportata da due grafi di relazione {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

Unificare prima gli identificatori dei nodi e la direzione degli archi; l'intersezione predefinita conserva vertici e archi comuni a entrambi.
Nell'esempio i due grafi hanno solo il vertice a e nessun arco; il risultato della combinazione è ancora uguale al grafo originale, quindi restituisce True.
Se si vuole sapere anche quanta massa dei due rapporti ricade sul caso senza vertici comuni, si può disattivare la normalizzazione.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Filtrare dalla prima classifica le opzioni comuni a entrambe {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Mettere a sinistra la classifica affidabile e a destra quella che fornisce solo la lista degli ammessi.
Nell'esempio 1 viene eliminato, 3 resta prima di 2 e l'unica permutazione conservata ottiene 1.0.
Usando invece l'ordine di destra, le due opzioni si invertono di posizione.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Filtrare le opzioni con una vecchia lista e adottare la nuova classifica {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Mettere a sinistra la vecchia lista e a destra la classifica più recente, rappresentando ogni classifica come tupla ordinata.
Nell'esempio le due liste hanno gli stessi membri in ordine inverso; il risultato coincide con la classifica di destra, quindi il confronto è True.
Se si vuole conservare la vecchia classifica, usare la regola di intersezione sinistra.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Gestire opzioni con ordini tra loro contraddittori in due classifiche {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

Quando entrambe le classifiche devono partecipare all'ordinamento, usare tuple che conservino la posizione originale. Nel primo esempio si ordina per mostrare i membri;
il risultato contenente b e c vale circa 0.783; per leggere l'ordine effettivo bisogna usare direttamente la tupla.
Nel secondo esempio le due classifiche sono esattamente opposte: a e b hanno lo stesso codice di posizione, ciascuno forma un candidato e la massa si divide in 0.5.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Sottrarre il conflitto dal risultato della combinazione e ridistribuirlo {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · Vedi principio e parametri](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

Se serve conservare il conflitto originale per l'analisi, annotare prima la massa della chiave vuota e poi passare una chiave vuota dello stesso tipo degli elementi focali.
Nell'esempio, dopo aver rimosso 0.75 resta solo A, e il vecchio 0.25 normalizzato diventa 1.0.
Questa operazione modifica direttamente la tabella passata e dopo non sarà più possibile leggerne il conflitto originale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
