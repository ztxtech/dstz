::: dstz.evpiece.frame

## Lokale Funktionen

Diese Funktionen sind nur innerhalb der umgebenden Funktion verfügbar. Die Beispiele rufen sie über diese Funktion auf.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Fasst die Feinteilblöcke zusammen, die von einem groben Fokalelement ausgewählt werden.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[Verwendung ansehen · Prüfen, welche Unterklassen ein grobes Fokalelement nach der Ausweitung enthält][usage-dstz.evpiece.frame.refinement.expand]

**Argumente**

- atoms (set): Menge grober Atome, darf leer sein. Jedes Atom muss ein Schlüssel der äußeren `mapping` sein.

**Rückgabe**

set: Menge feiner Atome.

**Löst aus**

- ValueError: Die Abbildung deckt das grobe Fokalelement nicht ab.

**Referenzen**

Shafer (1976), DOI 10.1515/9780691214696-008.
`refinement` aus `dstz/evpiece/frame.py @ v0.0.8` dieses Pakets übergibt `expand` an `_transform`.

**Beispiele**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Extrahiert die Komponente, die durch das äußere `axis` in den Zweiertupeln angegeben ist.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[Verwendung ansehen · Prüfen, ob nach der Projektion mehrerer Zeilen korrekt Duplikate entfernt werden][usage-dstz.evpiece.frame.marginalization.project]

**Argumente**

- atoms (set): Menge von Zweiertupeln des Produktrahmens, darf leer sein.

**Rückgabe**

set: Menge der Koordinatenwerte ohne Duplikate.

**Löst aus**

- TypeError: Es gibt ein Atom, das kein Zweiertupel ist.

**Referenzen**

`marginalization` aus `dstz/evpiece/frame.py @ v0.0.8` dieses Pakets prüft mit `project`
die Zeilenbreite und akkumuliert anschließend mit `_transform` die projizierten Massen.

**Beispiele**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
