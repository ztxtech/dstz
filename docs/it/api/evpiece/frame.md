::: dstz.evpiece.frame

## Funzioni locali

Queste funzioni sono disponibili solo all'interno della funzione che le racchiude. Gli esempi le chiamano attraverso quella funzione.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Unisce i blocchi fini selezionati dall'elemento focale grossolano.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[Vedi utilizzo · Verificare quali sottoclassi contiene un elemento focale grossolano dopo l'espansione][usage-dstz.evpiece.frame.refinement.expand]

**Argomenti**

- atoms (set): insieme di atomi grossolani, può essere vuoto. Ogni atomo deve essere una chiave della `mapping` esterna.

**Restituisce**

set: insieme di atomi fini.

**Solleva**

- ValueError: la mappatura non copre l'elemento focale grossolano.

**Riferimenti**

Shafer (1976), DOI 10.1515/9780691214696-008.
`refinement` di `dstz/evpiece/frame.py @ v0.0.8` in questo pacchetto passa `expand` a `_transform`.

**Esempi**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Estrae la componente indicata da `axis` esterno dalla coppia.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[Vedi utilizzo · Verificare se la deduplicazione è corretta dopo la proiezione di più righe][usage-dstz.evpiece.frame.marginalization.project]

**Argomenti**

- atoms (set): insieme di coppie nella cornice prodotto, può essere vuoto.

**Restituisce**

set: insieme di valori di coordinata deduplicati.

**Solleva**

- TypeError: esiste un atomo che non è una coppia.

**Riferimenti**

In questo pacchetto `marginalization` di `dstz/evpiece/frame.py @ v0.0.8` usa `project`
per controllare la larghezza delle righe e poi `_transform` per cumulare le masse proiettate.

**Esempi**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
