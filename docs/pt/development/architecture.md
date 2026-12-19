# Arquitetura e extensão

## Por que módulos passa uma evidência

Tomem-se duas previsões meteorológicas como exemplo: `Element({"雨"})` determina o significado de um acontecimento, e `Evidence` regista a massa que lhe foi atribuída. `ds_rule` interseta elementos focais, acumula os produtos das massas e normaliza pela soma das massas não vazias. Se em vez disso se usarem permutações, a interseção das permutações determina qual dos lados conserva a ordem. Os passos de combinação das massas continuam a poder reutilizar-se.

| Responsabilidade | Módulo | Convenção a manter ao estender |
| --- | --- | --- |
| Acontecimentos e distribuições | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | O valor da chave determina a igualdade. Não modifique a chave depois de a inserir no dicionário. Os pesos usam números de vírgula flutuante, e cada algoritmo verifica à parte os requisitos de normalização |
| Estruturas de elementos focais | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | Conjuntos, permutações e grafos têm valores vazios e operações de interseção diferentes. Os átomos em tupla de um quadro produto ficam dentro de um conjunto |
| Operações de evidência | [evpiece](../api/evpiece/index.md) | As operações unárias e binárias reutilizam `combine_focals`. A regra determina se o conflito é conservado, normalizado ou redistribuído |
| Representação numérica | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | O último eixo do array codifica subconjuntos numa mesma ordem de átomos, e as dimensões iniciais servem de lotes. As diferenças entre bibliotecas numéricas ficam concentradas no backend |
| Aprendizagem | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | Distinguir três saídas: evidência por classes, massa de uma única classe mais o conjunto completo e massa completa do conjunto de partes |
| Gravação e visualização | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | O JSON regista o tipo e o peso dos elementos focais. A visualização carrega Matplotlib a pedido |

## Como adicionar um backend numérico

Os algoritmos de arrays obtêm o espaço de nomes de arrays, a conversão para dupla precisão e as funções especiais através de `dstz.math.backend`. O backend atual está guardado num `ContextVar`, e `use_backend` restaura a escolha anterior ao sair. Mesmo que seja lançada uma exceção dentro do bloco de código, a configuração exterior continua válida.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

Ao adicionar um backend, registre o nome em `dstz/math/backend.py` e trate no mesmo módulo as diferenças de dispositivo, precisão, broadcasting e funções especiais. Os algoritmos de nível superior que usam os operadores comuns não precisam de alterações. `tests/test_backend.py` verifica os locais de importação das bibliotecas numéricas dentro do pacote, a restauração do contexto e a consistência entre resultados esparsos e em array. Um novo backend tem ainda de acrescentar os testes correspondentes de gradiente e de lotes.

A `Evidence` esparsa guarda números de vírgula flutuante do Python. `mass_vector` codifica-a num array, e `from_mass_vector` e `edl.to_evidence` convertem um único resultado de volta em objeto. As perdas de treino devem usar diretamente tensores; depois de converter de volta em objetos, deixa de ser possível propagar gradientes por esse caminho.

## Como a eliminação local preserva o conflito

A [inferência em rede](../api/evpiece/network.md) representa um elemento focal multivariado como um conjunto de atribuições permitidas. Ao eliminar uma variável, ligam-se primeiro os fatores que contêm essa variável, exige-se que todas as colunas com o mesmo nome sejam iguais, e depois elimina-se essa coluna e fundem-se os elementos focais com a mesma projeção. As variáveis são processadas por ordem de primeira aparição, e os valores devolvidos são ordenados pela consulta.

Uma componente independente que fica sem colunas tem ainda dois resultados. `{()}` indica que existe uma atribuição compatível, e o conjunto vazio indica que não existe. Descartar a componente subestima o conflito. Quando se querem as massas originais, a junção usa o produto das massas. Quando se quer normalização, o conjunto vazio não pode voltar a tornar-se não vazio, pelo que se pode descartar antecipadamente. Os caminhos não vazios acumulam-se no domínio logarítmico, e no fim subtrai-se o maior logaritmo de massa antes de exponenciar, evitando classificar como zero massas compatíveis extremamente pequenas.
