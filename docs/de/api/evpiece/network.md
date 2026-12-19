::: dstz.evpiece.network

## Lokale Funktionen

Diese Funktionen sind nur innerhalb der umgebenden Funktion verfügbar. Die Beispiele rufen sie über diese Funktion auf.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Behält die Zeilenpaare, deren Werte in den gemeinsamen Spalten übereinstimmen.

Sei $S$ die Menge der gemeinsamen Spalten, $E$ die der nur rechts vorhandenen Spalten, und $\Vert$ bezeichne die Verkettung. Die rechte Tabelle wird nach den gemeinsamen Spalten indiziert.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[Verwendung ansehen · Herausfinden, warum gleichnamige Spalten keine passende Zeile haben][usage-dstz.evpiece.network._join.connect]

**Argumente**

- rows (set): Mengen von Tupeln des linken Fokalelements; jede Zeile folgt der Spaltenordnung der linken Tabelle.
- candidates (set): Mengen von Tupeln des rechten Fokalelements; jede Zeile folgt der Spaltenordnung der rechten Tabelle.

**Rückgabe**

set: Menge der zusammengeführten Zeilen; ohne Übereinstimmung die leere Menge.

**Löst aus**

- IndexError: Einer Zeile fehlen eine gemeinsame Spalte oder eine anzuhängende Spalte.

**Referenzen**

`_join` aus `dstz/evpiece/network.py @ v0.0.8` dieses Pakets übergibt die Spaltenpositionen beider Seiten;
`connect` hängt nur die rechts eigenen Spalten an und vermeidet so das Kopieren gleichnamiger Spalten.

**Beispiele**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
