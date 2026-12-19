# Agrupamento evidencial

[`dstz.clustering` API](../../api/clustering.md)

## Encontrar as amostras situadas exatamente a meio dos dois centros dos clusters {#usage-dstz.clustering.ECMResult}

[`ECMResult` · Ver princípio e parâmetros](../../api/clustering.md#dstz.clustering.ECMResult)

Confirme primeiro que o agrupamento convergiu e depois veja a massa de cada linha por subconjunto de clusters.
No exemplo abaixo, a amostra intermédia cai exatamente na posição média dos dois centros; a última coluna vale 1, o que significa que toda a massa foi atribuída ao conjunto formado por esses dois clusters.
Quando for necessário conservar esta pertença difusa, guarde também a coluna das combinações em vez de tomar apenas o máximo das duas primeiras colunas de cluster único.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## Verificar os resultados de atribuição do agrupamento com dois centros conhecidos {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · Ver princípio e parâmetros](../../api/clustering.md#dstz.clustering.evidential_cmeans)

Organize primeiro as amostras e os centros iniciais numa matriz com um ponto por linha e uma característica por coluna e escolha a distância de outlier consoante a escala das características.
No exemplo, cada uma das duas amostras coincide com um centro, pelo que cada linha tem massa 1 apenas no cluster único correspondente.
A primeira atualização não tem deslocamento, o valor objetivo é zero e o indicador de convergência é verdadeiro. Se os dados reais tiverem uma massa elevada no conjunto vazio, verifique se a distância de outlier foi definida demasiado pequena.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
