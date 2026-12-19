# Calcular suporte e classificações para evidência de permutações

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Somar a massa dos grupos de candidatos ignorando a ordem {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

As duas classificações só trocam as posições de A e B; depois da fusão, toda a massa cai no mesmo conjunto.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Quantificar o efeito de uma inversão numa classificação {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B, A e A, B partilham todos os membros e a verosimilhança de suporte é 1. As ordens relativas das duas classificações entram em conflito,
pelo que a verosimilhança de ordem consistente é 0. Só a massa com membros comuns não vazios e projeções coincidentes nos dois lados entra nesta última.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Comparar a ordem dos dois lados e verificar a massa de conflito {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

Por predefinição combina-se pela ordem da esquerda e normaliza-se nos acontecimentos não vazios. Passando `normalize=False` pode ler-se o conflito pela chave do tuplo vazio.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Estimar uma distribuição de classificações a partir de pontuações repetidas {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Passar as pontuações repetidas que um avaliador dá a cada candidato. No exemplo, A e B têm pontuações fixas e C tem apenas uma pontuação,
pelo que todas as amostras têm a classificação A, B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Fundir fontes de pontuação com cobertura diferente {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Listar por ordem de entrada os resultados de `sample_rankings` de cada fonte. No exemplo, as pontuações dos dois lados são estáveis,
e a fonte que cobre todos os candidatos obtém pontuação mais alta. O único candidato comum é A, pelo que no fim só se conserva A.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Obter probabilidades de candidatos a partir de classificações inversas {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

A massa de A em primeiro lugar é 0.6 e em segundo lugar é 0.4. Repartindo por 0.7 e 0.3 obtém-se 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Confirmar que a distribuição pode ser usada em cálculos de probabilidade {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

Depois de receber o elemento de evidência, a função verifica um a um as permutações, a massa do acontecimento vazio e a massa total.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Verificar a proporção atribuída a cada posição {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · Ver princípio e parâmetros](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

Numa classificação de dois itens, a primeira posição recebe diretamente a proporção de preferência dada. Uma classificação de um item recebe sempre toda a massa.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
