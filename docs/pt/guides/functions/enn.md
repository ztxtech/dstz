# Calcular massas a partir de distâncias a protótipos

[`dstz.enn` API](../../api/enn.md)

## Ver a massa do conjunto completo quando as opiniões dos protótipos divergem {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · Ver princípio e parâmetros](../../api/enn.md#dstz.enn.prototype_masses)

Alinhe primeiro as escalas das características das amostras e dos protótipos e depois preencha os graus de pertença, a fiabilidade e a precisão pela ordem das linhas dos protótipos.
No exemplo, a amostra coincide com o primeiro protótipo, mas a fiabilidade é apenas 0,5, pelo que fica metade da massa para o conjunto completo.
Depois de acrescentar um protótipo igualmente fiável mas que apoia outra classe, as duas classes e o conjunto completo ficam com cerca de um terço cada, e o último termo representa a massa com que ainda não é possível distinguir as duas classes.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
