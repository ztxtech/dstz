# Converti tra frame

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Mappare un rapporto di classificazione grossolana su un catalogo di classi fini {#usage-dstz.evpiece.frame.refinement}

[`refinement` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

Quando il vecchio rapporto fornisce solo la classe a e il nuovo catalogo la divide in 1 e 2, si fornisce per a il blocco formato da queste due sottoclassi.
Nell'esempio 1.0 resta sull'intero blocco, indicando che si sa solo che vale uno dei due.
In seguito si può combinare con un'evidenza a classi fine, senza dover dividere metà e metà tra le due sottoclassi.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Riassumere una previsione a classi fine in un'evidenza per classi grossolane {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

Nel riportare il risultato per grandi classi si usa lo stesso catalogo del raffinamento, con le grandi classi come chiavi e gli insiemi di sottoclassi come valori.
Nell'esempio la classe fine 1 basta a determinare l'appartenenza ad a, quindi la grande classe a ottiene 1.0.
Se un elemento focale attraversa due grandi classi, la massa resta sull'insieme formato da queste due grandi classi.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Completare un rapporto univariato con l'altra dimensione sconosciuta {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

Per combinare un rapporto univariato con un rapporto congiunto, elenca prima tutti i valori possibili dell'altra dimensione e allinea l'ordine delle colonne.
Nell'esempio il valore noto a è a sinistra e a destra c'è solo 1, quindi l'insieme singleton di coppie ottiene 1.0.
Se a destra ci sono altri valori, vanno tutti elencati nell'insieme completo: tutte le combinazioni possibili condividono la massa originale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Estrarre l'evidenza di una colonna da una registrazione congiunta a due colonne {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

La registrazione congiunta mette le coppie in un insieme, poi si indica la colonna da conservare.
L'esempio conserva la colonna sinistra, quindi l'insieme singleton contenente a ottiene 1.0. Se interessa la colonna destra, si sceglie la coordinata 1
e si interroga il risultato con i valori della colonna destra.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Uniformare la notazione degli elementi focali singoli prima della trasformazione {#usage-dstz.evpiece.frame._transform}

[`_transform` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

Quando si trattano dati che mescolano scalari e insiemi, si può usare come mappatura il costruttore di insiemi.
Nell'esempio lo scalare 1 diventa l'insieme contenente solo 1 e la massa interrogata resta 1.0.
Con una propria mappatura occorre coprire tutte le chiavi: anche le voci a massa zero passano per il controllo della mappatura.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Controllare che una categoria fine abbia un solo assegnatario {#usage-dstz.evpiece.frame._owners}

[`_owners` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Prima di aggregare le categorie fini, elenca per ogni categoria grossolana le categorie fini che contiene.
Nell'esempio la tabella inversa riporta la categoria fine 1 alla categoria grossolana a, così si può classificare direttamente.
Se due categorie grossolane includono entrambe 1, si corregga prima questa partizione e poi si proceda all'ingrandimento.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Verificare quali sottoclassi contiene un elemento focale grossolano dopo l'espansione {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

Per individuare omissioni nel risultato del raffinamento, si passa tramite la funzione esterna di raffinamento un elemento focale contenente solo a e il suo blocco.
Nell'esempio si ottiene True, indicando che l'insieme espanso contiene sia 1 sia 2.
Se l'elemento focale originale contiene più classi grossolane, il risultato atteso è l'unione di tutti i blocchi corrispondenti.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Verificare se la deduplicazione è corretta dopo la proiezione di più righe {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · Vedi principio e parametri](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Tramite la funzione esterna di marginalizzazione si passano due righe con la colonna sinistra uguale e quella destra diversa, conservando la colonna sinistra.
Nell'esempio il confronto dà True, indicando che dopo la proiezione resta un solo a.
Le due righe appartenevano allo stesso elemento focale, quindi la massa di quell'elemento focale va contata una sola volta.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
