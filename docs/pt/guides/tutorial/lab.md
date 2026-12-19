# Experiência integrada  Uma previsão reencaminhada

Amanhã há uma entrega ao ar livre. Passar a um veículo com cobertura custa mais 7,5 unidades de custo. Um veículo descapotável perde 10 se chover e 0 se não chover. O decisor usa BetP para calcular o custo esperado. O radar e a estação terrestre fornecem cada um uma observação, e a plataforma reencaminha ainda o registo bruto do radar. Se as três mensagens forem tratadas como observações independentes, como isso afeta a escolha do veículo?

[![Radar report R7 arrives twice, directly and through the platform. Station report S3 arrives once.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

Esta experiência divide-se em três verificações do efeito de observações repetidas na decisão.

1. Calcular o conflito, os limites inferior e superior para a chuva e o custo esperado a partir de dois registos independentes.
2. Se o reencaminhamento contar como uma terceira fonte independente, a escolha do veículo muda?
3. Olhando apenas para o vetor de massas final, é possível detetar qual mensagem é uma cópia?

## Primeiro passo  Fixar primeiro as fontes e o referencial

Aqui consideram-se independentes os processos que geram as duas observações originais, e o referencial é chuva e céu limpo. Cada mensagem regista, por ordem, o canal, o número da observação original e a tabela de massas. Ao eliminar duplicados pelo número da observação original, verifique primeiro se as tabelas de massas com o mesmo número coincidem.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## Segundo passo  Verificar o resultado por outro caminho de cálculo

O caminho esparso intersecta por elementos focais. O caminho vetorial dispõe os valores por índices binários e realiza a conjunção pela multiplicação das funções comuns. Aqui as três funções de combinação recebem duas entradas de cada vez. `reduce` combina primeiro as duas primeiras e depois incorpora sucessivamente as observações restantes. Na comparação termo a termo, é preciso comparar os quatro componentes, incluindo o conjunto vazio.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

Os dois vetores têm o mesmo comprimento, mas ainda é preciso verificar que tempo representa cada posição. Mantendo a ordem do radar como chuva e céu limpo, troque apenas a ordem da estação terrestre para céu limpo e chuva e recalcule a conjunção.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

Depois de trocar a ordem, os 0,3 que a estação terrestre atribuía a céu limpo passam a ser interpretados como apoio à chuva. Os dois termos antes mutuamente exclusivos apontam agora para o mesmo resultado, e o conflito desce de 0,18 para 0. Nesse caso a massa da chuva é $1-0.4\times0.7=0.72$. Isto mostra que as operações vectoriais exigem que todas as fontes adotem a mesma ordem de átomos.

## Terceiro passo  Rastrear a mensagem que altera a decisão

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

Ao combinar o mesmo registo do radar como duas evidências independentes, a massa da chuva aumenta de 0,6 para $1-0.4^2=0.84$. Combinando depois com a observação da estação terrestre, o conflito passa de 0,18 para 0,252. A massa não normalizada da chuva é $0.84\times0.7=0.588$ e a do conjunto completo é $0.16\times0.7=0.112$. O BetP é $(0.588+0.112/2)/0.748$. Basta contar duas vezes o mesmo registo para que o custo esperado ultrapasse 7,5.

## Quarto passo  Ler a evidência em conjunto com os registos de origem

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

As arestas do grafo registam aqui «que registo original produziu que mensagem». Dois instrumentos verdadeiramente independentes podem também, por coincidência, dar exatamente os mesmos números, e o vetor final não distingue os dois casos. A eliminação de duplicados baseia-se no identificador da observação. Se nem as relações de origem forem certas, pode atribuir massa a grafos de origem candidatos como na [experiência do conjunto de grafos](graphset.md); é preciso explicar além disso como tratar a dependência em cada grafo.

## Variante  Outro radar dá exatamente os mesmos valores

Agora a plataforma transmite uma observação independente de outro radar, R8, com a mesma massa que R7. Usando as variáveis dos quatro passos anteriores, preveja as quatro componentes e a escolha do veículo.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

Desta vez o custo é exatamente 8,61, o mesmo obtido no terceiro passo ao contar duas vezes a cópia. A diferença tem de ser procurada nos registos de recolha. R8 tem o seu próprio processo de medição, enquanto o reencaminhamento de R7 pela plataforma acrescenta apenas um canal de transmissão. Na realidade, mesmo com números diferentes, é preciso verificar se dois dispositivos partilham dados a montante.

## Avançado  Quando também o grafo de origem é incerto, quando trocar de veículo {#uncertain-source}

A plataforma perdeu o número da observação. O registo admite apenas duas interpretações: reencaminhar R7 ou uma observação independente de R8. Para decidir, é preciso estimar a probabilidade de a mensagem da plataforma vir de R8 e encontrar a probabilidade crítica que faz mudar a escolha do veículo.

Estimar a probabilidade da origem exige registos de recolha adicionais ou um modelo. A seguir calcula-se primeiro a probabilidade crítica. Use o `provenance` anterior para representar o caso de reencaminhamento e construa outro grafo para representar R8. Convencione-se que os dois grafos são casos completos mutualmente exclusivos e exaustivos, e que a massa de cada um é a probabilidade atribuída a esse caso depois de ler os registos. Em cada grafo mantêm-se os custos condicionais esperados já calculados acima.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

Seja $p$ a probabilidade do caso R8. O custo esperado do veículo descapotável é $(1-p)C_2+pC_3$, onde $C_2$ e $C_3$ se obtêm respetivamente com duas e três observações independentes. Igualando-o a 7,5 e usando os custos sem arredondamento obtém-se o ponto crítico.

[![The expected costs cross at a probability of 0.3767 that the platform has an independent observation.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

Quando $p$ é exatamente igual ao valor crítico sem arredondamento, os custos esperados dos dois veículos são iguais. O código acima mantém o veículo descapotável no caso de igualdade.

**Decisão por intervalos.** Se o registo só permitir restringir $p$ a $[0.3,0.4]$, este intervalo atravessa o ponto crítico. Cada um dos veículos é mais barato para uma parte das probabilidades compatíveis. Adotando o critério de [minimizar a perda esperada no pior caso](decisions.md), o custo mais desfavorável do veículo descapotável é cerca de 7,54 e o do veículo com cobertura é sempre 7,5, pelo que se escolhe o veículo com cobertura. Se a seguir se conseguir confirmar que $p$ é no máximo 0,3, o veículo descapotável é mais barato em todo o intervalo.

Aqui calcula-se a média ponderada dos custos nos dois grafos. Se se calcular diretamente a [interseção dos dois grafos](graphset.md#partial-graphs), as duas arestas que apontam para a plataforma desaparecem e ficam apenas os registos comuns, dos quais não se consegue ler qual dos custos usar.

**Três coisas a verificar ao ler o código-fonte.** [Como a conjunção se acumula](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [como os vetores se multiplicam e se invertem](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), [como o BetP trata o conjunto vazio](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). Para rever implementações de outros estudos, pode continuar em [Artigos originais e experiências de reprodução](../../development/validation.md).

## Recursos relacionados {#resources}

A [lição 2 da BFTA 2025 · Medida de discordância](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza notas públicas. Calcule o relatório reencaminhado pela plataforma uma vez e depois duas vezes. Compare a massa do conjunto vazio e a alteração da ação final.

## Referências (References) {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[Ler as linhas de investigação através das controvérsias](traditions.md) · [Guia capítulo a capítulo da antologia clássica](classics.md) · [Percurso de aprendizagem](index.md)
