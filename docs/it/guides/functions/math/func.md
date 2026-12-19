# Calcola limiti di credenza e plausibilità

[`dstz.math.func` API](../../../api/math/func.md)

## Stimare il limite superiore del supporto che può ricevere una classe candidata {#usage-dstz.math.func.pl}

[`pl` · Vedi principio e parametri](../../../api/math/func.md#dstz.math.func.pl)

Quando si selezionano classi candidate, si mettono le classi da conservare in un insieme e si controlla quanta massa è compatibile con esso. Nell'esempio 0.4 della massa supporta solo A, mentre l'altro 0.6 resta indeciso fra A e B, quindi B può ricevere al massimo 0.6. Per vedere la quota che supporta già esplicitamente B, si interroga la credenza sullo stesso insieme.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Trovare l'evidenza che permette ancora più classi candidate insieme {#usage-dstz.math.func.q}

[`q` · Vedi principio e parametri](../../../api/math/func.md#dstz.math.func.q)

Per sapere quanta evidenza consente ancora sia A sia B, si mettono entrambe nello stesso insieme di interrogazione. Nel primo esempio solo l'elemento focale che copre entrambe le classi soddisfa la condizione, quindi si ottiene 0.6. Nel secondo esempio interrogando l'insieme vuoto si accumulano tutti gli elementi focali non vuoti, ottenendo 0.75; il restante 0.25 è la massa già assegnata all'insieme vuoto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## Verificare il supporto esplicito già ricevuto da una singola classe {#usage-dstz.math.func.bel}

[`bel` · Vedi principio e parametri](../../../api/math/func.md#dstz.math.func.bel)

Se una decisione richiede che almeno metà della massa supporti esplicitamente A, si mette solo A nell'insieme di interrogazione. Nell'esempio 0.6 della massa permette anche B, e solo 0.4 si può attribuire esplicitamente ad A, quindi non si raggiunge ancora il requisito della decisione. In tal caso si possono conservare entrambe le classi candidate aspettando altra evidenza.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
