# Migrar de outras bibliotecas de evidência

Considere primeiro o referencial de discernimento, o significado do conjunto vazio e o modo de normalização, e só depois compare as duas saídas. Se uma biblioteca devolver um vetor, confirme também a ordem em que dispõe os átomos.

## Selecionar a funcionalidade correspondente

| Projeto e versão verificada | O que se pode fazer no DSTZ | O que continua a exigir tratamento separado na migração |
| --- | --- | --- |
| [reineking/pyds 0.7, commit 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q e inversão, conjunção, disjunção, conjunção cautelosa, condicionamento, decomposição canónica, bayesiano generalizado e amostragem direta, amostragem independente e por contagem, amostragem condicional por importância, BetP e BetP inversa, estimação de contagens IDM, [previsão de Markov exata](network.md) | Callbacks de transição aleatória, estimação de histogramas baseada em intervalos de confiança e amostragem de distribuições de probabilidade compatíveis |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | Massas esparsas, vetores de máscara de bits, consultas, conjunção, Dempster, Yager, conflito, desconto, condicionamento, BetP, Pl normalizado, não especificidade e entropia de Deng | Métodos de objeto e limiares de poda. O JSON externo tem de ser convertido para o [formato DSTZ](serialization.md) |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | Conversão entre massas e Bel, Pl, Q, somas de subconjuntos e pesos conjuntivos; PCR6; média aritmética; desconto e seis critérios de decisão | Pesos de decomposição disjuntiva `v`, o mapeamento completo de índices de combinação e a geração aleatória de massas. A escolha de pesos de Florea está na tabela abaixo |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | Extensão vazia e marginalização em referenciais produto binários, refinamento, engrossamento, função comum e inversão de Möbius, [eliminação local multivariada](network.md) | As tabelas de relação e os nomes de coluna têm de ser convertidos em tuplos de nomes de variáveis e elementos focais conjuntos. Atualmente a eliminação segue a ordem da primeira ocorrência |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) e [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | [ECM no conjunto de partes completo](learning.md) com centros iniciais dados, com saída da massa de subconjuntos de cada amostra e do valor objetivo | RECM, agrupamento com restrições, KEVCLUS, BPEC, avaliação do agrupamento e previsão de modelos têm de ser comparados separadamente em cada versão |

## Converter massas em máscaras de bits em elementos focais

Em `["雨", "晴"]`, a máscara de bits 1 representa chuva, 2 representa céu limpo e 3 representa o conjunto completo formado pelos dois. Os índices que não ocorrem são preenchidos com zero. Trocar a ordem dos átomos altera o significado de cada índice.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## Convenções diferentes com o mesmo nome

| Situação | Como alinhar |
| --- | --- |
| Conjunção | `conjunctive_rule` conserva o conflito. `ds_rule` normaliza os termos não vazios pela soma real, o que corresponde ao comportamento padrão de `pyds.combine_conjunctive`. Em conflito total, `ds_rule` lança `ValueError` |
| Conflito | `conflict_mass` devolve a massa do conjunto vazio K de duas fontes em mundo fechado. `pyds.conflict` devolve o peso de conflito `−ln(1−K)`, que é infinito positivo no conflito total |
| Desconto | `shafer_discounting(ev, 0.8)` conserva 80% do apoio, o que corresponde a `discount(0.2)` do `pybelief` |
| Função comum | A consulta esparsa `q(∅)` exclui a massa do conjunto vazio. A soma de superconjuntos rápida inclui o conjunto vazio, e a sua entrada zero é a massa total. Para a decomposição canónica, use esta última |
| Regras de fusão | `florea_rule` usa pesos simétricos e, em conflito total, escolhe a disjunção. A regra 7 do `ibelief` usa pesos logarítmicos |
| Decisão | BetP rejeita por omissão elementos focais vazios. `normalize_conflict=True` remove primeiro o conflito. `decide` conserva todos os resultados empatados, e `bel_reject` pode devolver um conjunto vazio para indicar rejeição |
| Quantidade de informação | `pybelief.specificity()` corresponde a `nonspecificity`. A quantidade de informação é medida em bit, e a perda EDL usa o logaritmo natural |

Os valores numéricos comparados de cada versão, as diferenças conhecidas e as fontes dos artigos estão em [Validação e reprodução de algoritmos](../development/validation.md).
