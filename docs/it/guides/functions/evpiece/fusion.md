# Confronta e gestisci il conflitto

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Verificare se due fonti sono completamente incompatibili {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Prima di scegliere una combinazione normalizzata, allineare la codifica delle classi e calcolare il conflitto.
Nell'esempio una fonte riconosce solo la classe 1 e l'altra solo la classe 2; il valore restituito 1.0 indica che non c'è massa compatibile.
In tal caso la congiunzione normalizzata non ha denominatore utilizzabile: si possono ricontrollare le osservazioni o scegliere esplicitamente una regola che conservi il conflitto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Restituire tutti i candidati quando i giudizi sono inconciliabili {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

Se in caso di contraddizione tra rapporti si vogliono riconsiderare tutte le classi, passare la cornice completa, comprese le classi non citate da nessuno dei due rapporti.
Nell'esempio le classi 1 e 2 sono completamente in conflitto, quindi l'insieme completo con 1, 2, 3 ottiene 1.0.
Se si omette la cornice, la classe 3 non compare nel risultato.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Limitare la divergenza ai candidati in conflitto {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

Quando entrambi i rapporti restringono lo spazio dei candidati ma giudicano diversamente la classe specifica, si possono conservare tutte le opzioni proposte da questa coppia di rapporti.
Nell'esempio le classi 1 e 2 sono mutuamente esclusive e l'insieme che le riunisce ottiene 1.0.
Anche se in catalogo esiste la classe 3, questa coppia in conflitto non la include tra i candidati.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Ridistribuire il conflitto dei due rapporti secondo il supporto originale {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Quando si vuole che la massa controversa ritorni al giudizio originale, conservare la massa originale che ciascuna fonte assegna a ogni elemento focale.
Nell'esempio i due lati supportano con 1.0 classi diverse e hanno lo stesso peso, quindi la classe 1 riceve 0.5
e l'altra metà va alla classe 2. Se partecipano tre o più fonti insieme, passarle alla regola multi-fonte.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Gestire in una volta più rapporti di classificazione in conflitto {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Passare insieme tutte le fonti da includere, per evitare che la fusione a coppie cambi la ripartizione.
Nell'esempio due rapporti supportano solo la classe 1 e un altro solo la classe 2; il primo ottiene due terzi e
il confronto restituisce True. Passare due volte lo stesso rapporto lo conta anche due volte: controllare prima i duplicati.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Regolare i pesi di intersezione e unione in base al conflitto {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Se si vuole conservare il giudizio comune quando i rapporti concordano e ampliare i candidati quando divergono molto, si può usare questa regola.
Nell'esempio i due rapporti sono completamente in conflitto: il peso della parte di intersezione scende a zero e l'unione delle classi 1 e 2 ottiene 1.0.
Se a valle bisogna scegliere una sola classe, occorre anche scegliere un criterio di decisione.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Costruire una baseline di media a pesi uguali per più rapporti di classificazione {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

Dopo aver allineato le classi dei rapporti, passare ogni fonte una volta; gli elementi focali mancanti di una fonte contano zero.
Nell'esempio c'è un solo rapporto, quindi la massa della classe 1 resta 1.0 e si può verificare la scrittura delle chiavi.
Se si aggiunge un altro rapporto che supporta solo la classe 2, le due classi ottengono metà ciascuna.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Misurare la differenza tra due rapporti con classi composte {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

Confrontando gli output di due metodi, conservare gli elementi focali composti e unificare gli identificatori delle classi, così gli insiemi con sovrapposizione esprimono similarità.
Nell'esempio la distanza dello stesso rapporto da sé è 0.0, utile come controllo di coerenza.
Confrontando più rapporti, si può ordinarli per distanza crescente e trovare il più vicino al rapporto di riferimento.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Restringere l'insieme dei candidati con una condizione confermata {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Solo quando la nuova informazione può essere trattata come fatto certo si usa come evento di condizionamento.
Nell'esempio il rapporto originale ammette 1 o 2; dopo aver confermato l'evento 1, la massa del singolo punto 1 diventa 1.0.
Se la condizione non interseca nessun elemento focale con massa positiva, controllare la fonte della condizione: non è possibile normalizzare direttamente.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Verificare il formato dell'evidenza a mondo chiuso prima della fusione {#usage-dstz.evpiece.fusion._closed}

[`_closed` · Vedi principio e parametri](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

Importando un report di classificazione, controllare prima che tutte le classi possibili siano nella cornice e che l'insieme vuoto non abbia massa positiva.
Nell'esempio si inserisce lo scalare 1 e lo si interroga con l'insieme singleton, ottenendo comunque 1.0.
Se il report originale assegnava massa all'insieme vuoto, capire prima che cosa rappresenta quella massa e poi decidere se applicare le regole a mondo chiuso.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
