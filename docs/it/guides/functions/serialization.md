# Salva e carica evidenza

[`dstz.serialization` API](../../api/serialization.md)

## Salvare una distribuzione vuota come testo leggibile {#usage-dstz.serialization.dumps}

[`dumps` · Vedi principio e parametri](../../api/serialization.md#dstz.serialization.dumps)

Quando non è ancora arrivata alcuna osservazione, si può salvare una distribuzione vuota per aggiungere record in seguito, dopo la lettura.
Nell'esempio il numero di versione è 1 e l'array dei record è vuoto, a indicare che non è stato scritto alcun elemento focale.
Per salvare su file si scrive in UTF-8 la stringa restituita.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## Leggere un'evidenza esterna e controllare il peso di una voce {#usage-dstz.serialization.loads}

[`loads` · Vedi principio e parametri](../../api/serialization.md#dstz.serialization.loads)

Ricevuto un file di evidenza, si legge prima tutto il testo in UTF-8 e poi lo si passa al parser.
Nell'esempio, interrogando l'etichetta stringa 甲 si ottiene 0.5, a indicare che il peso originale è stato conservato.
Per usarlo come distribuzione di probabilità completa occorre controllare anche l'altra metà di massa mancante.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Ripristinare etichette composite usabili come chiavi di dizionario {#usage-dstz.serialization._label}

[`_label` · Vedi principio e parametri](../../api/serialization.md#dstz.serialization._label)

Quando si legge da JSON un'etichetta formata da regione e numero, si attiva l'opzione di decodifica per accettare gli array.
L'esempio conserva l'ordine di 甲 e del numero 2; la tupla ottenuta si può inserire direttamente in un insieme.
Nella scrittura inversa si devono passare tuple lasciando l'opzione predefinita.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### Controllare la rappresentazione di un elemento focale non ordinato prima della scrittura {#usage-dstz.serialization._encode}

[`_encode` · Vedi principio e parametri](../../api/serialization.md#dstz.serialization._encode)

Quando si confrontano due esportazioni, si può prima controllare come un insieme viene convertito in un oggetto con marcatore di tipo.
Nell'esempio i due numeri di input compaiono sotto il campo set, ordinati come testo codificato in 1, 2.
L'ordine testuale di numeri con più cifre può differire dall'ordine numerico.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### Riconoscere nomi di campo duplicati durante l'analisi {#usage-dstz.serialization._object}

[`_object` · Vedi principio e parametri](../../api/serialization.md#dstz.serialization._object)

Per controllare JSON esterni, si fa prima conservare al parser le coppie originali di campi, evitando che un campo con lo stesso nome venga sovrascritto dall'ultimo valore.
Nell'esempio il campo version è presente una sola volta, quindi si può ricostruire il dizionario.
Se compare due volte, si segnala un errore anche se entrambe le volte vale 1.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### Ripristinare array annidati come membri di un insieme {#usage-dstz.serialization._members}

[`_members` · Vedi principio e parametri](../../api/serialization.md#dstz.serialization._members)

Quando si leggono etichette dello spazio prodotto, l'array esterno elenca i membri e quello interno rappresenta un'etichetta composta.
L'esempio ripristina una sola tupla composta da 1 e 2.
Se si vogliono rappresentare due atomi indipendenti, vanno affiancati nell'array esterno.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
