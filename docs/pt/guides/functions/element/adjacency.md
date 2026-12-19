# Codificar e recuperar permutações com matrizes de adjacência

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Registar uma ordenação parcial num quadro fixo {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

Todas as ordenações partilham a mesma ordem de linhas e colunas. No exemplo, B precede A, pelo que a segunda linha, primeira coluna, é 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Restaurar uma ordenação a partir de uma matriz de adjacência {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Passe os rótulos pela ordem de linhas e colunas usada na codificação. Se a matriz tiver um único nó ativo, a descodificação dá uma permutação de um item.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Filtrar codificações de permutação inválidas {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

No exemplo os dois itens aparecem mas não estão ligados, pelo que não se pode determinar a ordem. Quando for preciso o motivo concreto, chame diretamente a função de descodificação.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Eliminar candidatos no meio de uma ordenação {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

Depois de selecionar o primeiro e o terceiro item, a nova matriz liga-os diretamente na primeira linha, terceira coluna.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Distinguir membros iguais de ordem igual {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

No exemplo os dois membros estão na ordenação original, mas por ordem inversa. Para verificar apenas os membros pode passar-se `ordered=False`.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Decidir qual ordenação os candidatos comuns devem seguir {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

O lado esquerdo coloca A antes de C, e o lado direito tem a ordem inversa. A interseção à direita dá C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar os rótulos de uma permutação {#usage-dstz.element.adjacency._labels}

[`_labels` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Passe um elemento focal de permutação a esta função para ler a sua ordem original. O quadro é verificado pelas mesmas regras.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Ler as entradas originais de uma matriz discreta {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · Ver princípio e parâmetros](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Verifique primeiro os valores originais e só depois extraia as arestas, para evitar arredondar frações e classificar mal um caminho como válido.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
