::: dstz.element.permutation

## Lokale Funktionen

Diese Funktionen sind nur innerhalb der umgebenden Funktion verfügbar. Die Beispiele rufen sie über diese Funktion auf.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Kehrt ein Wörterbuch der Form „Element -> Positionscode“ in „Positionscode -> Elementliste“ um.

Entsprechen mehrere Elemente demselben Positionscode, werden sie in der Reihenfolge ihrer Einfügung im ursprünglichen Wörterbuch an die Liste angehängt, damit der Aufrufer sie entsprechend gruppieren kann.

[Verwendung ansehen · Die aus gleichrangigen Positionen entstehenden mehrfachen Ergebnisse verfolgen][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Argumente**

- input_dict (dict): Abbildung gemeinsamer Elemente auf nichtnegative ganzzahlige Positionscodes; darf leer sein.

**Rückgabe**

dict: Neues Wörterbuch, dessen Schlüssel die Werte des ursprünglichen Wörterbuchs sind und dessen Werte Listen der ursprünglichen Schlüssel sind.

**Löst aus**

- TypeError: Ein Positionscode ist nicht hashbar.

**Referenzen**

Der Gruppierungsschritt von `order_code_intersection` in `dstz/element/permutation.py @ v0.0.8`.
Über die äußere Funktion lassen sich die Kandidatenreihenfolgen beobachten, wenn zwei Elemente beide Positionscode 1 haben.

**Beispiele**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
