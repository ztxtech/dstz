# Desconto e conversão em probabilidade

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Distribuir o apoio de acontecimentos compostos por classes individuais {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

Quando for necessário calcular o ganho esperado de cada classe, pode primeiro repartir igualmente pelos membros a massa dos elementos focais compostos.
No primeiro exemplo, A já tem 0.4 e recebe mais 0.3, pelo que A e B ficam com 0.7 e 0.3, respetivamente.
No segundo exemplo, exclui-se primeiro o conflito de 0.8; A fica com 1.0 do que resta, pelo que, ao relatar o resultado, se deve indicar simultaneamente quanto conflito foi excluído.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Organizar as classes que aparecem nos relatórios existentes {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

Ao importar dados, verifique primeiro se as classes compostas estão representadas por conjuntos. No exemplo, o conjunto dá duas classes, A e B,
enquanto a cadeia AB dá apenas uma classe. Se o catálogo de negócio tiver classes que nunca aparecem,
os cálculos que exijam o referencial completo devem usar diretamente esse catálogo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Reduzir o apoio a pontos únicos conforme o grau de fiabilidade da fonte {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

Se se decidir conservar 80% do apoio de uma fonte, fixa-se a fiabilidade em 0.8 e verifica-se se o conjunto completo contém todas as classes possíveis.
No exemplo, A desce de 0.6 para 0.48 e a massa já existente no conjunto completo, depois de escalada, recebe mais 0.2, ficando no total 0.52.
A parte acrescentada significa que ainda não é possível determinar a classe e não pode ser atribuída toda a B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## Ver quanto apoio compatível recebe cada classe {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

Para descartar classes já excluídas pelo relatório, pode consultar-se a verosimilhança ponto a ponto.
No exemplo, o relatório apoia apenas o vermelho e a consulta com o conjunto unitário que contém red dá 1.0.
Se várias classes aparecerem ao mesmo tempo no mesmo elemento focal, as leituras podem ser elevadas em simultâneo e não podem ser somadas diretamente como probabilidade total.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Distribuir probabilidade pela proporção de apoio compatível de cada classe {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

Quando se quiser que um elemento focal composto contribua primeiro com apoio completo para cada membro, pode calcular-se a verosimilhança de pontos individuais e normalizar tudo de uma vez.
No exemplo, a verosimilhança de A é 1 e a de B é 0.5, pelo que a probabilidade de A é cerca de 0.667.
Ao consultar um valor, usa-se a chave que envolve o escalar A, diferente da chave de conjunto usada para consultar a função de contorno.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Comparar o peso dos elementos focais de tamanhos diferentes após a transformação {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

Quando um elemento focal simples e um composto têm a mesma massa e se quiser destacar o elemento focal cujo apoio fica mais concentrado depois de repartido pelo número de subconjuntos, pode escolher-se um expoente maior do que 1.
No exemplo, os dois elementos focais tinham originalmente metade cada; com expoente 2, o ponto isolado A fica com 0.75 e o elemento focal composto com 0.25.
Aqui 0.75 continua a ser massa de elementos focais; para obter probabilidades de classificação ainda é preciso fazer a transformação de probabilidade.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Calcular a verosimilhança de uma proposição a partir de registos ternários {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · Ver princípio e parâmetros](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Cada registo usa o mesmo conjunto de vértices e indica, um a um, verdadeiro, falso ou semicerdadeiro. Projetam-se primeiro estes registos em conjuntos
e depois usa-se `pl` para somar a massa que intersecta o objetivo. As duas linhas seguintes não excluem A.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
