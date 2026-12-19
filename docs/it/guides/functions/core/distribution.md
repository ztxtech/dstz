# Costruisci e aggiorna funzioni di massa

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Registra la massa di una singola categoria e di un gruppo di candidati {#usage-dstz.core.distribution.Evidence}

[`Evidence` · Vedi principio e parametri](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

Una previsione meteo può supportare direttamente la pioggia oppure stabilire soltanto uno tra pioggia e sereno. Registra le due masse rispettivamente su un singoletto e su un insieme di candidati; l'esempio ottiene due voci con massa totale 1. Prima di combinare l'evidenza occorre verificare anche che ogni peso sia non negativo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Costruisci una distribuzione di evidenza da una mappatura esistente {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · Vedi principio e parametri](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

Quando si importano più giudizi in una sola volta, incapsula prima gli elementi focali come elementi e organizza i pesi come float. L'1 nell'esempio indica una sola voce. Per verificare la normalizzazione occorre calcolare a parte anche la somma di tutti i pesi.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Scrivi o aggiorna un peso esistente una voce alla volta {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · Vedi principio e parametri](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

Leggendo i risultati dei sensori uno alla volta, crea prima una distribuzione vuota e poi assegna ciascun peso con la stessa rappresentazione dell'elemento focale. L'esempio rilegge 1.0, a conferma che la massa è stata salvata. Assegnare di nuovo la stessa chiave sovrascrive il vecchio valore; per accumulare occorre leggere prima il valore esistente.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Cerca per etichetta il peso di una voce esistente {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · Vedi principio e parametri](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

Usa per la ricerca lo stesso tipo di etichetta della scrittura; non serve conservare l'oggetto chiave creato in origine. L'esempio riavvolge la stringa A e legge comunque 1.0. Se un elemento focale mancante va trattato come zero, controlla il tipo della chiave e usa poi `get` con un valore predefinito.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
