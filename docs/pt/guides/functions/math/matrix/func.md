# Encontrar átomos por índice

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## Descodificar um índice de vetor em itens candidatos {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · Ver princípio e parâmetros](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

Ao depurar um vetor de massa, extraia primeiro os índices das entradas não nulas. No exemplo, `5` corresponde às posições `0` e `2`; se o quadro for `['A', 'B', 'C']`, essa entrada pertence ao conjunto `{'A', 'C'}`. Para descodificar toda a distribuição, passe diretamente o vetor e o quadro original a `from_mass_vector`.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
