# Gestisci sorgenti duplicate

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Estrarre i fattori di supporto semplice da un singolo corpo di evidenza {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · Vedi principio e parametri](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

Per confrontare il supporto che due fonti danno alla stessa proposizione, scegliere prima una cornice comune e verificare che la massa sull'insieme completo sia positiva.
Nell'esempio il peso canonico di A è 0.25, corrispondente a un fattore che dà ad A supporto 0.75.
Nel salvare il risultato della decomposizione occorre salvare anche la cornice: guardando solo le chiavi restituite si perderebbe B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Ricostruire l'assegnazione di massa originale dai pesi salvati {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · Vedi principio e parametri](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

Nel leggere un risultato di decomposizione, passare di nuovo insieme ad esso la cornice completa originale. Nell'esempio una tabella di pesi vuota dà 1.0 all'insieme completo,
indicando nessuna preferenza per una singola categoria. Aggiungendo il peso 0.25 di A, A da solo ottiene 0.75;
questo esempio può controllare se in fase di salvataggio la massa di supporto è stata scritta per errore come peso.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Fondere rapporti che possono citare più volte la stessa osservazione {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · Vedi principio e parametri](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

Quando due rapporti possono riutilizzare la stessa osservazione, verificare prima che entrambi conservino massa positiva sulla stessa cornice completa.
L'esempio passa due volte lo stesso rapporto e il risultato è uguale al rapporto originale, quindi il confronto è True.
Se il risultato deve guidare una decisione, controllare prima se la congiunzione conserva massa sull'insieme vuoto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
