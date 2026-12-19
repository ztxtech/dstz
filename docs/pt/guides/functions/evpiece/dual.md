# Combinar evidência de conjuntos, permutações e grafos

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Combinar dois relatórios com uma operação personalizada sobre conjuntos {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

Se já existir uma regra que trata dois conjuntos, confirmar primeiro que devolve apenas um resultado de cada vez.
No exemplo, a mesma evidência que só apoia A é combinada consigo própria pela união; o resultado é igual à evidência original, por isso a saída é True.
Se a operação puder devolver o conjunto vazio, há que decidir mais tarde, separadamente, o que fazer com a sua massa.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Tomar decisões na parte compatível de dois relatórios independentes {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

Alinhar primeiro as classes dos dois relatórios e verificar depois quão grande é a massa de exclusão mútua.
No exemplo, o conflito direto entre A e B ocupa 0.4 e os 0.6 restantes servem de denominador,
pelo que o apoio isolado de A passa de 0.4 para cerca de 0.667. Se ainda for preciso analisar o conflito, conservar primeiro o resultado da conjunção não normalizada.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Conservar as classes possíveis apoiadas por pelo menos uma fonte {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

Quando apenas se sabe que pelo menos um dos dois relatórios é fiável, pode tomar-se a união de cada par de conjuntos candidatos.
No exemplo, cada lado tem dois pontos únicos com o mesmo peso, cada um dos quatro emparelhamentos ocupa 0.25, e só se obtém o ponto único B quando ambos os lados escolhem B.
Os outros três termos continuam a ser acontecimentos compostos; não se pode atribuir toda a massa de cada termo a uma das classes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Conservar a parcela da contradição ao combinar relatórios {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

Ao comparar se duas observações são consistentes, conservar todas as interseções e observar primeiro o conjunto vazio na saída.
No exemplo, os dois relatórios dão metade da massa a A e a B; este par contribui com 0.25 de conflito,
e os outros três termos têm 0.25 cada. Quando for necessário excluir o conflito para decidir, normalizar então a parte não vazia.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Extrair a estrutura apoiada em comum por dois grafos de relação {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

Unificar primeiro os identificadores dos nós e a direção das arestas; por predefinição, a interseção de grafos conserva os vértices e arestas comuns aos dois lados.
No exemplo, os dois grafos têm apenas o vértice a, sem arestas, e o resultado da combinação continua igual ao grafo original, por isso devolve True.
Se também se quiser saber que massa de dois relatórios cai nos casos sem vértices comuns, desligar a normalização.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Selecionar, segundo a primeira classificação, as opções comuns aos dois lados {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Colocar a classificação fiável à esquerda; a direita fornece apenas a lista de seleção.
No exemplo, 1 é eliminado, 3 continua antes de 2, e a única permutação conservada recebe 1.0.
Se se usar antes a ordem da direita, a classificação das duas opções inverte-se.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Filtrar opções com uma lista antiga e conservar a nova classificação {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Colocar a lista antiga à esquerda e a classificação mais recente à direita, representando cada classificação como um tuplo ordenado.
No exemplo, as duas listas têm os mesmos membros em ordem inversa e o resultado é igual à classificação da direita, por isso a comparação é True.
Se se pretender conservar a classificação antiga, usar antes a regra da interseção à esquerda.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Tratar opções cuja ordem entra em contradição entre duas classificações {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

Quando as duas classificações têm ambas de participar na ordenação, usar tuplos para conservar as posições originais. O primeiro exemplo ordena apenas para mostrar os membros;
o resultado que contém b e c ocupa cerca de 0.783, e para ver a ordem efetiva deve ler-se diretamente o tuplo.
No segundo exemplo, as duas classificações são exatamente inversas, a e b têm o mesmo código de posição, cada um forma um candidato e a massa é repartida por igual em 0.5.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Deduzir o conflito do resultado da combinação e redistribuir {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · Ver princípio e parâmetros](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

Quando for preciso conservar a quantidade de conflito original para análise, registar primeiro a massa da chave vazia e depois passar a chave vazia com o mesmo tipo dos elementos focais.
No exemplo, depois de remover 0.75 resta apenas A, e o 0.25 original normaliza para 1.0.
Esta operação modifica diretamente a tabela recebida, pelo que depois já não se pode ler dela a quantidade de conflito original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
