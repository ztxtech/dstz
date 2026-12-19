# Construir matrizes de transformação

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Estender a transformação de um único átomo a todo o referencial {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · Ver princípio e parâmetros](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

Quando se tiver a matriz de base que trata um átomo, passar a `n` o número de átomos do referencial. O exemplo estende `QFRM`
a dois átomos, obtendo quatro linhas e quatro colunas; a segunda linha seleciona os subconjuntos 1 e 3.
Quando só se precisa da matriz padrão de função comum, pode usar-se diretamente `get_qfrm`.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## Ver que massas se somam na conjunção {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · Ver princípio e parâmetros](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Começar por inspecionar a matriz para um átomo. Os dois 1 da primeira linha somam as massas do conjunto vazio e do conjunto unitário;
a segunda linha toma apenas o conjunto unitário. Para fazer a conjunção em `matrix_rule`, passar a matriz correspondente ao número de átomos do referencial.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Verificar se a soma de subconjuntos usada na disjunção inclui o conjunto vazio {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · Ver princípio e parâmetros](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

Quando for necessário rever a disjunção termo a termo, gerar a matriz com `get_bfrm`. No exemplo, a primeira linha toma apenas a massa do conjunto vazio
e a segunda linha soma as duas posições. Se se pretender a função de crença que exclui o conjunto vazio, usar `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
