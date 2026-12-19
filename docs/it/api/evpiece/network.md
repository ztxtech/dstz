::: dstz.evpiece.network

## Funzioni locali

Queste funzioni sono disponibili solo all'interno della funzione che le racchiude. Gli esempi le chiamano attraverso quella funzione.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Conserva le coppie di righe con valori uguali nelle colonne condivise.

Sia $S$ l'insieme delle colonne condivise, $E$ quello delle colonne esclusive di destra e $\Vert$ la concatenazione. La tabella di destra è indicizzata per colonne condivise.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[Vedi utilizzo · Trovare la causa dell'assenza di righe abbinate per una colonna con lo stesso nome][usage-dstz.evpiece.network._join.connect]

**Argomenti**

- rows (set): insieme di tuple dell'elemento focale sinistro; ogni riga segue l'ordine delle colonne di sinistra.
- candidates (set): insieme di tuple dell'elemento focale destro; ogni riga segue l'ordine delle colonne di destra.

**Restituisce**

set: insieme delle righe risultanti; è l'insieme vuoto quando non ci sono abbinamenti.

**Solleva**

- IndexError: alla riga manca una colonna condivisa o una colonna da aggiungere.

**Riferimenti**

`_join` di `dstz/evpiece/network.py @ v0.0.8` in questo pacchetto passa le posizioni delle colonne dei due lati,
e `connect` aggiunge solo le colonne esclusive di destra per non copiare le colonne con lo stesso nome.

**Esempi**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
