::: dstz.evpiece.network

## Funções locais

Estas funções estão disponíveis apenas dentro da função que as contém. Os exemplos chamam-nas através dessa função.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Conservar os pares de linhas com valores iguais nas colunas comuns.

Seja $S$ o conjunto das colunas comuns, $E$ as colunas exclusivas da direita e $\Vert$ a concatenação. A tabela da direita é indexada pelas colunas comuns.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[Ver utilização · Descobrir porque é que as colunas comuns não têm linhas correspondentes][usage-dstz.evpiece.network._join.connect]

**Argumentos**

- rows (set): Conjunto de tuplos do elemento focal da esquerda; cada linha segue a ordem das colunas da tabela da esquerda.
- candidates (set): Conjunto de tuplos do elemento focal da direita; cada linha segue a ordem das colunas da tabela da direita.

**Retornos**

set: Conjunto de linhas fundidas; vazio se não houver correspondência.

**Exceções**

- IndexError: Falta numa linha uma coluna comum ou uma coluna a acrescentar.

**Referências**

`_join` em `dstz/evpiece/network.py @ v0.0.8` recebe as posições das colunas dos dois lados, e `connect` só acrescenta as colunas exclusivas da direita, evitando duplicar as colunas comuns.

**Exemplos**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
