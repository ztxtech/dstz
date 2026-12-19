# Construir distribuições de entropia máxima

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Construir uma referência de entropia máxima com regras de acontecimentos personalizadas {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · Ver princípio e parâmetros](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

Escolher primeiro o espaço de átomos e depois decidir se os acontecimentos distinguem a ordem. O exemplo usa o conjunto de potências para gerar duas classes únicas e uma combinação, num total de três acontecimentos candidatos.
Cada classe única tem um estado interno e a combinação tem três, pelo que as massas são, por ordem, 0.2, 0.2 e 0.6.
Se só se quiser restringir o intervalo de contagem dos estados internos, pode passar-se uma função de filtragem; os acontecimentos candidatos mantêm-se.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Calcular o limite da entropia de Deng para referenciais de pequena dimensão {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · Ver princípio e parâmetros](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

Para avaliar quão longe uma distribuição está do limite da entropia de Deng, construir primeiro a referência com o mesmo número de átomos e calcular depois a entropia da referência com deng_entropy.
Com dois átomos, o conjunto completo contém três subconjuntos não vazios e recebe por isso massa 0.6, enquanto as duas classes únicas repartem por igual os 0.4 restantes.
Com zero átomos devolve um mapeamento vazio; antes de comparar é preciso confirmar que o referencial tem classes disponíveis.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Estabelecer uma referência de entropia máxima para acontecimentos com ordem {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · Ver princípio e parâmetros](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

Ao comparar a entropia de permutações de resultados de ordenação, gerar a distribuição de referência com o número de átomos que podem participar da ordenação.
No exemplo abaixo, A antes de B e B antes de A ocupam 0.4 cada, e as duas permutações de um elemento ocupam 0.1 cada.
Conservar a ordem nos tuplos antes de calcular a entropia de permutações; converter para conjunto fundiria as ordens inversas.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
