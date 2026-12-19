::: dstz.evpiece.frame

## Funções locais

Estas funções estão disponíveis apenas dentro da função que as contém. Os exemplos chamam-nas através dessa função.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Agrega os blocos de refinamento selecionados pelo elemento focal grosseiro.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[Ver utilização · Verificar que subcategorias contém o elemento focal grosseiro depois de expandido][usage-dstz.evpiece.frame.refinement.expand]

**Argumentos**

- atoms (set): Conjunto de átomos grosseiros, que pode ser vazio. Cada átomo tem de ser uma chave do `mapping` exterior.

**Retornos**

set: Conjunto de átomos finos.

**Exceções**

- ValueError: Se a aplicação não cobrir o elemento focal grosseiro.

**Referências**

Shafer (1976), DOI 10.1515/9780691214696-008.
`refinement` em `dstz/evpiece/frame.py @ v0.0.8` passa `expand` a `_transform`.

**Exemplos**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Extrai o componente indicado por `axis` de cada par.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[Ver utilização · Verificar se a projeção de várias linhas elimina corretamente os duplicados][usage-dstz.evpiece.frame.marginalization.project]

**Argumentos**

- atoms (set): Conjunto de pares do referencial produto, que pode ser vazio.

**Retornos**

set: Conjunto de valores de coordenada sem duplicados.

**Exceções**

- TypeError: Se existir um átomo que não seja um par.

**Referências**

`marginalization` em `dstz/evpiece/frame.py @ v0.0.8` usa `project`
para verificar a largura das linhas e depois `_transform` para acumular a massa projetada.

**Exemplos**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
