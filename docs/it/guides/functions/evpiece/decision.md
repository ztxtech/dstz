# Prendi decisioni dall'evidenza

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Decidere dai candidati a pari merito se rifiutare la decisione {#usage-dstz.evpiece.decision.decide}

[`decide` · Vedi principio e parametri](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

Quando si può scegliere una sola classe, controllare prima se il criterio predefinito dà una risposta unica. Nell'esempio tutta la massa è sull'insieme formato da
A e B; dopo la ripartizione uguale i due sono a pari merito, e prendere il primo elemento dell'insieme perde l'informazione di parità.
Per conservare l'opzione di rifiuto si può usare `bel_reject`; nel secondo esempio lo 0.4 di A è inferiore allo 0.6 del suo complemento,
quindi si restituisce l'insieme vuoto e si può inviare questa istanza a revisione.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## Riconvertire probabilità di classificazione in evidenza su insiemi annidati {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · Vedi principio e parametri](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

Dopo aver ottenuto le probabilità dall'uscita di un classificatore, verificare innanzitutto che le classi siano mutuamente esclusive e che la somma delle probabilità sia 1.
Nell'esempio A e B hanno probabilità 0.75 e 0.25; l'insieme formato dai due riceve 0.5,
e lo 0.5 rimanente va da solo ad A. Ricalcolando BetP si possono verificare le probabilità originali, ma le stesse probabilità possono derivare da un'altra distribuzione di massa.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
