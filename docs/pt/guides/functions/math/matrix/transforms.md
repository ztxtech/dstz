# Processar vetores de massa por lotes

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Converter um dicionário de elementos focais num vetor adequado ao cálculo por lotes {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · Ver princípio e parâmetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

Ao preparar a fusão de vários registos, fixe primeiro a mesma lista de átomos para todos os registos. No exemplo, o azul vem antes do vermelho, pelo que a massa que sustenta apenas o vermelho aparece no índice `2`. Mesmo que o registo seguinte contenha apenas azul, tem de usar a mesma lista.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Ler os elementos focais de uma amostra numa operação por lotes {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · Ver princípio e parâmetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Escolha uma linha de um lote e restaure-a usando a ordem dos átomos da codificação. No exemplo, a primeira entrada `0.25` é conservada como massa do conjunto vazio. Se se confirmou que `1e-14` é erro de arredondamento, pode definir-se `atol=1e-12` para o filtrar. Durante o treino, descodifique apenas depois de concluir a diferenciação.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Calcular as cotas inferior e superior de suporte de um candidato {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · Ver princípio e parâmetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Use o mesmo vetor primeiro no `belief` por omissão e depois em `plausibility`. No exemplo, o índice `1` corresponde ao primeiro átomo; o suporte explícito que recebe é `0.5`, e incluindo a massa que ainda o pode sustentar obtém-se `0.75`. Para recuperar as massas, defina `inverse=True` e passe `total_mass` quando a massa total não for 1.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Somar por lotes sem construir uma matriz grande {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · Ver princípio e parâmetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Coloque as massas de cada amostra na última dimensão. Escolha `commonality` para saber que elementos focais contêm um dado conjunto, e `implicability` para contar apenas os elementos focais dentro desse conjunto. O segundo exemplo transforma em ida e volta e recupera `[0.25, 0.75]`; a inversão tem de usar o mesmo `domain` do cálculo direto.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Combinar de uma vez os vetores de massas de dois lotes de modelos {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · Ver princípio e parâmetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

A última dimensão dos dois lados tem de usar a mesma ordem de subconjuntos. No exemplo, os dois modelos selecionam apenas o primeiro e o segundo átomo, respetivamente. A conjunção por omissão coloca a massa no índice `0`, representando conflito total. Com `disjunctive`, a massa passa para a última entrada, indicando que ambos os átomos permanecem candidatos. Com entradas em lote, pode ler-se cada linha da mesma forma.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
