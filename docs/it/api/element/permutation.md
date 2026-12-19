::: dstz.element.permutation

## Funzioni locali

Queste funzioni sono disponibili solo all'interno della funzione che le racchiude. Gli esempi le chiamano attraverso quella funzione.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Inverte il dizionario «elemento -> codice di posizione» in «codice di posizione -> lista di elementi».

Quando uno stesso codice di posizione corrisponde a più elementi, questi si aggiungono alla lista
nell'ordine di inserimento nel dizionario originale, perché chi chiama possa raggrupparli.

[Vedi utilizzo · Rintracciare i più risultati prodotti da posizioni in parità][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Argomenti**

- input_dict (dict): Mappa da elementi comuni a codici di posizione interi non negativi; può essere vuota.

**Restituisce**

dict: Nuovo dizionario le cui chiavi sono i valori del dizionario originale e i cui valori sono liste di chiavi del dizionario originale.

**Solleva**

- TypeError: Il codice di posizione non è hashable.

**Riferimenti**

Passo di raggruppamento di `order_code_intersection` in `dstz/element/permutation.py @ v0.0.8`.
Si osservano gli ordini candidati quando due elementi condividono il codice di posizione 1 tramite la funzione esterna.

**Esempi**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
