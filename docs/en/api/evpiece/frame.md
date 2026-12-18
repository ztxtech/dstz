::: dstz.evpiece.frame

## Local functions

These functions are available only inside the enclosing function. The examples call them through that function.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Merge the refinement blocks selected by a coarse focal element.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[View usage · Check which subclasses are included when a coarse focal element is expanded][usage-dstz.evpiece.frame.refinement.expand]

**Arguments**

- atoms (set): Coarse atom set, which may be empty. Every atom must be a key of the outer `mapping`.

**Returns**

set: Refined atom set.

**Raises**

- ValueError: The mapping does not cover the coarse focal element.

**References**

Shafer (1976), DOI 10.1515/9780691214696-008.
In this package, `refinement` in `dstz/evpiece/frame.py @ v0.0.8` passes `expand` to `_transform`.

**Examples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Extract the component specified by the outer `axis` from a pair.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[View usage · Check whether projecting multiple rows removes duplicates correctly][usage-dstz.evpiece.frame.marginalization.project]

**Arguments**

- atoms (set): Set of pairs in the product frame. An empty set is allowed.

**Returns**

set: Set of deduplicated coordinate values.

**Raises**

- TypeError: An atom is not a pair.

**References**

In this package, `marginalization` in `dstz/evpiece/frame.py @ v0.0.8` uses `project`
to check the row width, then accumulates projected mass with `_transform`.

**Examples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
