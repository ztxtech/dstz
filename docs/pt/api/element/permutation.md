::: dstz.element.permutation

## Funções locais

Estas funções estão disponíveis apenas dentro da função que as contém. Os exemplos chamam-nas através dessa função.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Inverte o dicionário “elemento -> código de posição” em “código de posição -> lista de elementos”.

Quando o mesmo código de posição corresponde a vários elementos, esses elementos são acrescentados à
lista pela ordem de inserção no dicionário original, para o chamador agrupar com base nisso.

[Ver utilização · Rastrear os vários resultados produzidos por posições empatadas][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Argumentos**

- input_dict (dict): Mapa de elementos comuns para códigos de posição inteiros não negativos; pode ser vazio.

**Retornos**

dict: Novo dicionário cujas chaves são os valores do dicionário original e cujos valores são listas formadas pelas chaves do dicionário original.

**Exceções**

- TypeError: O código de posição não é hashable.

**Referências**

Passo de agrupamento de `order_code_intersection` em `dstz/element/permutation.py @ v0.0.8`.
Observe pela função externa as ordens candidatas quando dois elementos partilham o código de posição 1.

**Exemplos**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
