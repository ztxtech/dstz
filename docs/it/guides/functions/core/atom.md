# Definisci e confronta elementi focali

[`dstz.core.atom` API](../../../api/core/atom.md)

## Scegliere i campi di identità per un elemento focale personalizzato {#usage-dstz.core.atom.Item}

[`Item` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Item)

Quando si vuole usare un elemento focale personalizzato come chiave di dizionario, scegliere prima gli attributi che decidono se due elementi sono uguali, poi dichiarare questi nomi nella sottoclasse.
Nell'esempio si creano due elementi con lo stesso nome da una sottoclasse concreta; nel set resta una sola voce, il che mostra che sono riconosciuti come la stessa chiave.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## Verificare che la sottoclasse abbia completato l'inizializzazione della classe base {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

Quando si individua un problema di attributo interno mancante in un elemento personalizzato, verificare prima che il costruttore della sottoclasse chiami il metodo di inizializzazione della classe base.
Il True dell'esempio indica che l'attributo riservato è stato svuotato; l'etichetta A effettiva va comunque letta dalla proprietà pubblica value.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## Verificare quali campi di identità dichiara una sottoclasse {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

Progettando un nuovo tipo, elencare gli attributi necessari sia al confronto sia all'hash e non inserire informazioni variabili come i nomi visualizzati.
L'esempio legge direttamente l'implementazione predefinita della proprietà astratta e ottiene una tupla vuota, mentre un elemento concreto restituisce una lista contenente value, il che mostra che la sottoclasse ha indicato la base del confronto.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## Decidere se due registrazioni possono condividere lo stesso elemento focale {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

Prima di unire registrazioni di fonti diverse, uniformare le etichette dei due lati alla stessa forma di valore.
Nell'esempio due elementi focali insiemistici creati separatamente risultano uguali, quindi se ne può usare uno per cercare una registrazione scritta con l'altro.
Se un lato usa la stringa A e l'altro un insieme contenente solo A, occorre prima uniformare la rappresentazione.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## Verificare le chiavi di dizionario con ordini di inserimento diversi {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

Due registrazioni possono elencare gli stessi candidati in ordine diverso; in fase di indicizzazione si possono incapsulare come elementi focali insiemistici.
L'esempio restituisce True, il che mostra che invertendo l'ordine di inserimento il valore di hash rimane uguale.
Hash uguali possono comunque collidere; per decidere se gli elementi focali sono uguali si usa il confronto di uguaglianza.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## Distinguere un insieme di candidati da un elenco ordinato di candidati {#usage-dstz.core.atom.Element}

[`Element` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element)

Quando si sa solo che la risposta è tra A e B si usa un insieme; quando occorre registrare chi viene prima si usa una tupla.
Nell'esempio, scambiando l'ordine dei membri, gli elementi focali insiemistici restano uguali mentre quelli di permutazione diventano diversi.
Prima di costruire una distribuzione, stabilire se il compito deve conservare l'ordine.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## Salvare una classifica esistente come elemento focale di permutazione {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

Disporre la classifica in una tupla secondo l'ordine prima di passarla al costruttore, per evitare che un insieme perda le posizioni.
Nella tupla riletta B precede ancora A.
Se si usa invece un insieme mutabile, non modificarlo mai sul posto dopo averlo usato come chiave.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## Individuare perché le informazioni aggiuntive non influiscono sulla deduplicazione {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

Dopo aver aggiunto una nota a un elemento, se due registrazioni vengono ancora unite nella stessa chiave, controllare i campi usati nel confronto.
La lista dell'esempio contiene solo value, il che mostra che due elementi dello stesso tipo con lo stesso valore restano uguali anche se le note sono diverse.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## Mostrare in legenda una singola etichetta meteorologica {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

Nel mostrare una classe prevista si può convertire l'elemento in testo e passarlo alla legenda.
L'esempio ottiene rain, senza il nome della classe di incapsulamento.
Testi con lo stesso nome possono provenire da tipi diversi; quando in seguito si cerca un peso, conservare l'elemento originale.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## Riconoscere l'ordine di una permutazione nell'output di debug {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

Quando si controlla un lotto di permutazioni, osservare prima come viene mostrato un singolo elemento all'interno di un contenitore.
Le parentesi e la virgola dell'esempio mostrano che la tupla sottostante mette 2 prima di 1.
Per ricostruire oggetti dalle registrazioni, usare un'interfaccia di serializzazione dell'evidenza che salvi le informazioni di tipo.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## Contare quanti candidati contiene un elemento focale insiemistico {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

Prima di ripartire la massa in parti uguali tra i candidati, rappresentare i candidati come insieme e poi controllare la lunghezza dell'elemento.
Il 2 dell'esempio indica che rosso e blu occupano una posizione ciascuno.
L'insieme vuoto ha lunghezza zero; prima di ripartire la massa in parti uguali occorre gestire il conflitto.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## Leggere uno per uno le etichette di permutazione nell'ordine originale {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

Quando occorre elaborare in sequenza una classifica di colori, mettere i colori in una tupla e poi iterare sull'elemento.
L'esempio legge red e blue nell'ordine originale, mentre stringhe e interi danno liste vuote.
Per leggere una singola etichetta, accedere direttamente a value per non interpretare erroneamente uno scalare come elemento focale vuoto.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## Contare gli atomi distinti coperti dalle etichette {#usage-dstz.core.atom.atom_set}

[`atom_set` · Vedi principio e parametri](../../../api/core/atom.md#dstz.core.atom.atom_set)

Per sapere quali categorie compaiono complessivamente in più registrazioni, estrarre prima gli atomi di ciascun valore e poi prenderne l'unione.
L'esempio restituisce True, mostrando che red partecipa come etichetta completa.
Se occorre confrontare anche le posizioni, conservare la permutazione originale, perché la conversione perde l'ordine.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
