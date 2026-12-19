::: dstz.evpiece.frame

## Funciones locales

Estas funciones solo están disponibles dentro de la función que las contiene. Los ejemplos las llaman a través de esa función.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Fusiona los bloques de refinamiento seleccionados por un elemento focal grueso.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[Ver uso · Comprobar qué subclases contiene un elemento focal grueso al expandirlo][usage-dstz.evpiece.frame.refinement.expand]

**Argumentos**

- atoms (set): Conjunto de átomos gruesos, que puede estar vacío. Cada átomo debe ser una clave de `mapping` de la función externa.

**Valores devueltos**

set: Conjunto de átomos finos.

**Excepciones**

- ValueError: La aplicación no cubre el elemento focal grueso.

**Referencias**

Shafer (1976), DOI 10.1515/9780691214696-008.
En este paquete, `refinement` de `dstz/evpiece/frame.py @ v0.0.8` pasa `expand` a `_transform`.

**Ejemplos**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Extrae del par la componente indicada por `axis` de la función externa.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[Ver uso · Comprobar si al proyectar varias filas se eliminan bien los duplicados][usage-dstz.evpiece.frame.marginalization.project]

**Argumentos**

- atoms (set): Conjunto de pares del marco producto; se permite el conjunto vacío.

**Valores devueltos**

set: Conjunto de valores de coordenada sin duplicados.

**Excepciones**

- TypeError: Si algún átomo no es un par.

**Referencias**

En este paquete, `marginalization` de `dstz/evpiece/frame.py @ v0.0.8` usa `project`
para comprobar el ancho de las filas y luego `_transform` acumula la masa proyectada.

**Ejemplos**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
