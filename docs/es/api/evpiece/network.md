::: dstz.evpiece.network

## Funciones locales

Estas funciones solo están disponibles dentro de la función que las contiene. Los ejemplos las llaman a través de esa función.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Conserva los pares de filas con valores iguales en las columnas compartidas.

Sea $S$ el conjunto de columnas compartidas, $E$ las columnas exclusivas del lado derecho y $\Vert$ la concatenación. La tabla derecha se indexa por las columnas compartidas.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[Ver uso · Averiguar por qué una columna del mismo nombre no tiene filas coincidentes][usage-dstz.evpiece.network._join.connect]

**Argumentos**

- rows (set): Conjunto de tuplas del elemento focal izquierdo; cada fila sigue el orden de columnas de la tabla izquierda.
- candidates (set): Conjunto de tuplas del elemento focal derecho; cada fila sigue el orden de columnas de la tabla derecha.

**Valores devueltos**

set: Conjunto de filas combinadas; conjunto vacío si no hay coincidencia.

**Excepciones**

- IndexError: A una fila le falta una columna compartida o una columna que se debe añadir.

**Referencias**

`_join` de `dstz/evpiece/network.py @ v0.0.8` pasa las posiciones de columna de ambos lados;
`connect` solo añade las columnas exclusivas de la derecha para evitar duplicar columnas del mismo nombre.

**Ejemplos**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
