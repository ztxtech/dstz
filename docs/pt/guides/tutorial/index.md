---
title: Aprender Teoria da Evidência com a Prática · Teoria de Dempster–Shafer e prática em Python
description: Comece por duas previsões com a mesma probabilidade de chuva, calcule à mão as funções de crença, combine evidência em conflito e implemente depois a fusão de múltiplas vistas em Python. O curso oferece exemplos resolvidos, exercícios e guias de leitura de artigos.
image: assets/two-stations.png
---

# Aprender Teoria da Evidência com a Prática

Duas estações meteorológicas preveem ambas uma probabilidade de chuva de 50% para amanhã. Têm a mesma capacidade de distinguir chuva de ausência de chuva? Comece por comparar os dois registos usados para produzir as previsões. Na tabela, a soma dos valores de cada linha é 1, e cada coluna indica a quantidade de suporte atribuída ao juízo correspondente, chamada **massa**.

| Estação meteorológica | Apoia explicitamente a chuva | Apoia explicitamente a ausência de chuva | Só diz que ambas são possíveis |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

Ambas as estações repartem por igual entre chuva e ausência de chuva a massa da última coluna. A estação A obtém $0.5+0/2=0.5$, e a estação B obtém $0+1/2=0.5$. Se só se puder acrescentar mais uma observação, qual das estações ainda tem massa não atribuída a um estado do tempo concreto?

[![Both stations report a probability of 0.5. The compatible rain probabilities are 0.5 at A and 0 to 1 at B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

Atribuir toda a última coluna à ausência de chuva dá o limite inferior da probabilidade de chuva. Atribuir-lhe tudo à chuva dá o limite superior. O segmento abaixo da faixa colorida na figura representa o intervalo entre estes dois limites. Na estação A os dois extremos coincidem; na estação B o intervalo cobre todos os valores de 0 a 1.

A diferença entre os dois 50% não está no último número, mas no registo que o produziu. O registo da estação A escreve «chuva» e «céu limpo» em separado, enquanto o da estação B escreve apenas «uma das duas». A probabilidade pontual conserva o resultado dessa repartição igual, mas perde até que nível o registo consegue distinguir — ou seja, a resolução da evidência. Uma vez comprimida a resolução num único número, várias perguntas deixam de ter resposta: sendo ambos 50%, qual é mais fiável (unidades 5 e 8); se os dois registos parecem iguais, corroboram-se de facto um ao outro ou calharam apenas a repartir para o mesmo número (unidades 7 e 12); quanto da conclusão conjunta vem de observações e quanto é apenas «algumas possibilidades foram excluídas» (unidade 4); e se o último número chega para ordenar as ações ou se é preciso conservar os dois extremos (unidade 6). Todas estas respostas estão escritas na estrutura do registo e já não se conservam depois da repartição igual.

Passar a massa para conjuntos de candidatos equivale a voltar a guardar a resolução no registo: cada conjunto de candidatos anota a sua própria quantidade de suporte, e o último número passa a ser o total dessas quantidades repartido igualmente pelos membros de cada conjunto. O custo é que o registo deixa de ser uma linha de números e passa a ser uma tabela de subconjuntos, as quantidades de suporte de duas fontes já não podem somar-se diretamente, e o mesmo elemento focal entra ao mesmo tempo nos limites de várias consultas (por exemplo, $\{雨,晴\}$ conta tanto em $\operatorname{Bel}(\Omega)$ como em $\operatorname{Pl}(\{雨\})$), pelo que o Bel não é aditivo e tem de ser lido em par com o Pl. As unidades seguintes tratam um a um os problemas trazidos por este custo.

Assim que existe uma tabela de subconjuntos, a primeira tarefa é ler dela quanto suporte recebe um conjunto: a soma das massas dos conjuntos nele contidos dá o limite inferior, e a soma dos conjuntos com interseção não vazia com ele dá o limite superior, com o custo de que cada leitura de um limite obriga a percorrer a tabela de subconjuntos: o Bel percorre os subconjuntos de A, e o Pl percorre os elementos focais que intersectam A (unidade 1). Uma vez lidos os acumulados, já não se distingue cada termo; para recuperar as massas a partir dos limites é ainda preciso uma inversão (unidade 2). Os limites só valem para este registo atual; depois de um acontecimento conhecido ocorrer, a condicionação volta a combinar esta mensagem com a evidência original e recalcula toda a tabela (unidade 3).

Uma única evidência só dá limites; duas fontes têm de ser usadas em conjunto: a combinação agrega pela interseção as massas dos dois lados, e a parte que não coincide é comprimida no denominador pela normalização (unidade 4). A parte comprimida no denominador não pode simplesmente perder-se, e fontes repetidas também não podem contar duas vezes; o destino da massa de conflito, a fiabilidade das fontes e a massa do conjunto vazio em mundo aberto têm de ser explicitados à parte (unidade 5). Os limites também não permitem ordenar as ações; é preciso comprimi-los mais uma camada numa probabilidade comparável, e os critérios de decisão fazem esse passo (unidade 6).

Até aqui as massas foram dadas por pessoas ou por regras. Quando só há verosimilhanças, regras de especialistas, amostras ou saídas de redes, a própria construção das massas passa a ser um problema: consonância e possibilidade, bases de regras com vários atributos, tabelas de relações multivariadas, vizinhos e protótipos e aprendizagem profunda evidencial dão cada um uma forma de as construir (unidades 7 a 11), e depois de construídas é preciso medir separadamente o conflito e a não especificidade (unidade 12).

O conjunto como suporte não contém ordem nem estrutura, pelo que os elementos focais têm de se alargar a conjuntos de permutações e conjuntos de grafos (unidade 13); depois da combinação não se recuperam os fatores individuais, os próprios parâmetros são incertos, e as leituras estão acopladas aos estados por relações de pista (unidades 14 a 16). O número de elementos focais cresce exponencialmente com o número de átomos, pelo que a combinação exata não chega ao fim e assumem o lugar as hipóteses hierárquicas e a amostragem (unidades 17 e 18). Quando os elementos focais são intervalos, o emparelhamento passa de finito a incontável (unidade 19); no caso finito, o emparelhamento por interseção já cresce com o quadrado do número de elementos focais, e passar a conjunção para o lado da função de comunalidade permite trocá-lo por uma multiplicação termo a termo (unidades 2 e 20). Por fim regressa-se à própria estrutura: os percursos têm de poder ser guardados e recuperados termo a termo, e juízos diferentes no mesmo grafo têm de poder ser guardados em separado (unidades 21 e 22).

Para ler as unidades seguintes bastam duas coisas: conceitos básicos de probabilidade como probabilidade condicional, independência e esperança, e saber fatiar e somar arrays NumPy. Não é preciso ter estudado antes análise funcional ou teoria da medida; onde há integrais, indicam-se as variáveis de integração e o domínio de suporte, e o resultado pode ser recalculado pela definição.

## Verificar limites de probabilidade com Python

Execute `python -m pip install -e .` na raiz do repositório e abra o Python. Introduza por ordem o código a seguir a `>>>`; o prefixo de continuação `...` também pode ser omitido. Comece cada página numa sessão nova e execute o código da página segmento a segmento, em sequência. Os exercícios básicos usam apenas NumPy e DSTZ. As [instruções de instalação](../index.md) listam as extensões necessárias para gráficos, treino e outros backends.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

Cada par de números dá, por esta ordem, o limite inferior e o limite superior da probabilidade de chuva. O intervalo da estação A tem largura 0, e o da estação B tem largura 1. Se o objetivo for distinguir melhor os dois estados do tempo, deve começar por dar observações adicionais à estação B. A regra da repartição igual fornece um número utilizável para decidir, mas também faz desaparecer desse número a diferença de capacidade de distinção entre os dois registos.

Para explicar a partir do código os dois extremos da estação B, leia primeiro [como consultar o suporte](../functions/math/func.md) e abra depois o código-fonte de [bel](../../api/math/func.md#dstz.math.func.bel) e [pl](../../api/math/func.md#dstz.math.func.pl). No exemplo, «céu limpo» representa todos os casos sem chuva. O único conjunto de candidatos da estação B, `{雨, 晴}`, contém os dois estados do tempo e não permite determinar chuva, pelo que `bel` conta 0. Este conjunto intersecta `{雨}`, pelo que ainda há chuva possível, e `pl` conta toda a massa 1.

Ao ler diretamente o Markdown do repositório, também pode introduzir `import inspect` na sessão Python anterior e executar depois `print(inspect.getsource(bel))` para ver a função efetivamente chamada na sua máquina. Para verificar um a um todas as entradas e saídas esperadas de uma página, execute o comando seguinte na raiz do repositório, substituindo `lab.md` por qualquer ficheiro de unidade que contenha exemplos em Python.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

A sequência de unidades ordenada por dependências no início é uma linha reta; as três tabelas seguintes não alteram esta linha, apenas mudam o ponto de entrada: escolher um percurso por objetivo dá um ponto de partida para obter rapidamente um resultado verificável, encontrar experiências por linha de investigação reorganiza as unidades por direção, e estudar por ordem recupera a linha na forma de números de unidade e lista a pergunta que cada unidade responde e a implementação correspondente. Exceto a linha «Escrever uma revisão ou preparar uma reunião de grupo», que aponta para três páginas de orientação fora da sequência de unidades, todas as setas começam nesta linha.

## Escolher um percurso por objetivo

| Por onde começar | Ordem sugerida | Resultado que pode verificar por si depois de estudar |
| --- | --- | --- |
| Primeiro contacto com a teoria da evidência | [Probabilidades inferior e superior](bounds.md) → [Fusão de duas fontes](combination.md) → [Decisão](decisions.md) → [Experiência integrada](lab.md) | Calcular à mão o conflito e os dois resultados de decisão, e explicar porque diferem |
| Já estudou teoria das probabilidades | [Probabilidades inferior e superior](bounds.md) → [Inversão](transforms.md) → [Condicionação](conditioning.md) → [Possibilidade e verosimilhança](possibility.md) | Construir respostas diferentes para a mesma evidência sob duas semânticas de atualização |
| Trabalha em fusão de informação e raciocínio | [Fusão de duas fontes](combination.md) → [Conflito e dependência](conflict.md) → [Avaliação com múltiplos atributos](reasoning.md) → [Propagação local](networks.md) | Identificar fontes duplicadas, distinguir fiabilidade de importância e seguir distribuições marginais |
| Trabalha em aprendizagem automática | [Decisão](decisions.md) → [Vizinhos, protótipos e agrupamento](learning.md) → [Aprendizagem profunda](deep.md) → [Treino prático](../learning.md) | Recalcular massas a partir de saídas de redes e conceber testes de calibração independentes |
| Investiga novas representações de acontecimentos | [Conteúdo de informação](information.md) → [Permutações e conjuntos de grafos](graphset.md) → [Experiência integrada](lab.md) | Explicar como retirar a ordem altera a distribuição de entropia máxima, e calcular como as probabilidades do grafo de origem afetam a decisão |
| Escrever uma revisão ou preparar uma reunião de grupo | [Linhas de investigação](traditions.md) → [Guia capítulo a capítulo da antologia clássica](classics.md) → [Escolher artigos por pergunta](papers.md) | Comparar duas obras originais e indicar em que hipótese divergem |

## Encontrar experiências por linha de investigação {#branches}

| Direção | Duas perguntas que pode comparar na prática |
| --- | --- |
| Conjuntos aleatórios, atribuições básicas de crença e probabilidades imprecisas | [Probabilidades inferior e superior a partir de observações](bounds.md) · [Atualizar uma a uma as probabilidades compatíveis](conditioning.md) |
| Inferência estatística e modelos paramétricos | [Deduzir máquinas a partir de amostras](inference.md) · [Prever a próxima observação a partir de contagens](possibility.md) |
| Representação do conhecimento e auditoria | [Modelos de pistas e lógica epistémica](hints.md#knowledge) · [Rastrear credenciais partilhadas](hints.md#audit) |
| Representação e decomposição de funções de crença | [Inverter massas a partir da comunalidade](transforms.md) · [Decomposição canónica e retração](decomposition.md) |
| Distância entre evidências, conflito e fusão de várias fontes | [Conflito quando a distância é zero](conflict.md) · [Regras mistas e PCR5](conflict.md#_1) · [Redistribuição do conflito de várias fontes](conflict.md#redistribution) |
| Teoria generalizada da evidência e atribuições de crença complexas | [Massa fora do quadro](conflict.md#open-world) · [Fase e amplitude](conflict.md#complex) |
| Números D e atribuições incompletas | [Comparar valores integrados com a repartição igual da parte atribuída](conflict.md#d-numbers) |
| Dependência e fiabilidade das fontes | [Conjunção cautelosa e desconto](conflict.md) · [Pesos de conflito interno](decomposition.md#internal) |
| Modelo de crença transferível e decisão | [BetP e perda no pior caso](decisions.md) · [Taxas de base na lógica subjetiva](deep.md#opinion) |
| Possibilidade, conjuntos difusos e evidência contínua | [Graus de pertença de conjuntos difusos aleatórios](possibility.md#random-fuzzy) · [Densidades de intervalos na reta real](continuous.md) |
| Raciocínio evidencial e base de regras de crença (BRB) | [Dos antecedentes à agregação dos consequentes](reasoning.md#brb) · [Base de regras de crença estendida](reasoning.md#extended) |
| Aprendizagem de bases de regras de crença | [Ajustar consequentes a partir de amostras](reasoning.md#training) · [Saídas distributivas e mistas](reasoning.md#distribution-training) · [Propagação em regras hierárquicas](reasoning.md#hierarchical) · [Acrescentar regras em linha](reasoning.md#online) |
| Hipóteses hierárquicas, redes evidenciais e modelos dinâmicos | [Fusão em árvores](hierarchy.md) · [Eliminação de variáveis e previsão de Markov](networks.md) |
| Cálculo numérico e raciocínio aproximado | [Matrizes de combinação](transforms.md#smets-table) · [Amostragem de importância condicional](sampling.md) |
| Análise espetral | [Tabela de sinais de Walsh–Hadamard](spectral.md) · [Amostragem e inversão de Fourier](spectral.md#fourier) |
| Medidas de informação e entropia | [Entropia de Shannon, não especificidade e entropia de Deng](information.md) · [Transformação de temperatura e variância do conteúdo de informação](information.md#temperature) |
| Classificação evidencial, redes neuronais e agrupamento | [Escolher vizinhos e protótipos](learning.md#knn) · [Aglomerados compostos e valores atípicos](learning.md) |
| Aprendizagem profunda evidencial | [Classificação de Dirichlet e regressão evidencial](deep.md) · [Fusão de múltiplas vistas](deep.md#view-conflict) |
| Conjuntos de permutações aleatórias | [Matrizes de adjacência e decisão de ordenação](ranking.md) · [Entropia depois de esquecer a ordem](information.md#forget-order) |
| Conjuntos de grafos aleatórios e raciocínio por padrões evidenciais | [Interseção de grafos e arestas não observadas](graphset.md#partial-graphs) · [Características ternárias e grafos de pontuação](patterns.md) |

## Estudo autónomo por ordem

| Unidade | Pergunta a responder | Implementação correspondente |
| --- | --- | --- |
| [1　Das aplicações multivaluadas às probabilidades inferior e superior](bounds.md) | Porque é que uma observação pode apoiar um conjunto inteiro? | `bel`, `pl` |
| [2　Massas, função de comunalidade e inversão](transforms.md) | É possível recuperar as massas originais a partir de uma tabela de limites inferior e superior? | `q`, `belief_transform` |
| [3　Depois de saber que um acontecimento ocorreu](conditioning.md) | Filtrar primeiro os mundos impossíveis ou atualizar as probabilidades uma a uma? | `conditioning`, `refinement` |
| [4　Como combinar duas mensagens](combination.md) | Que hipótese introduz cada um do produto, da interseção e da normalização? | `conjunctive_rule`, `ds_rule` |
| [5　Conflito, fiabilidade e fontes duplicadas](conflict.md) | Duas opiniões iguais também podem gerar conflito? | `conflict_mass`, `cautious_rule` |
| [6　Da crença à ação](decisions.md) | Depois de conservar a massa do conjunto vazio, como decidir se se leva guarda-chuva? | `pignistic_probability_transformation`, `decide` |
| [7　Possibilidade, verosimilhança e contagem](possibility.md) | Quantas evidências diferentes podem corresponder ao mesmo suporte de pontos isolados? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8　Avaliação com múltiplos atributos e base de regras de crença (BRB)](reasoning.md) | O que representam números com pesos e fiabilidade iguais? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9　Propagação multivariada e previsão de estado](networks.md) | Para ir da chuva ao pavimento da estrada, quando se elimina o estado do tempo? | `infer_marginal`, `markov_predict` |
| [10　Vizinhos, protótipos e agrupamento](learning.md) | Quando uma amostra cai entre dois agrupamentos, como se exprime a hesitação? | `prototype_masses`, `evidential_cmeans` |
| [11　Aprendizagem profunda evidencial](deep.md) | Com as mesmas probabilidades de classificação, quanta informação pode o modelo ainda emitir? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12　Incerteza e conteúdo de informação](information.md) | Quanto contribuem o número, o tamanho e a estrutura interna dos elementos focais? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13　Dos conjuntos às permutações e aos conjuntos de grafos](graphset.md) | Retirar um nó intermédio cria uma nova aresta? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14　Decomposição canónica, conflito interno e retração de evidência](decomposition.md) | Depois de combinar dois suportes simples, é possível recuperar os fatores originais? | `canonical_weights`, `from_canonical_weights` |
| [15　Inferir parâmetros a partir de amostras](inference.md) | Conhecidas as verosimilhanças de duas máquinas, porque é que ainda se podem construir três tabelas de massas diferentes? | `generalized_bayes`, `ds_rule` |
| [16　Modelos de pistas, lógica epistémica e auditoria](hints.md) | Sabendo que o volume está no distrito norte, pode dizer-se que se sabe em que estação está? | `Evidence`, `bel`, `pl` |
| [17　Hipóteses hierárquicas e combinação esparsa](hierarchy.md) | Que operação em árvore falha quando um relatório atravessa distritos? | `conjunctive_rule`, `q` |
| [18　Cálculo aproximado e amostragem com alto conflito](sampling.md) | Se 100 amostras de conflito forem retiradas, pode concluir-se que os dois relatórios se contradizem completamente? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19　Evidência contínua e sobreposição de intervalos](continuous.md) | Qual é a diferença de probabilidade entre um intervalo aleatório ser exatamente um ponto e cobrir esse ponto? | `IntervalEvidence` |
| [20　Dois tipos de espetro do vetor de massa](spectral.md) | De onde vêm os valores espectrais negativos e que pontos de frequência bastam para recuperar as massas? | `walsh_hadamard_transform`, `fourier_transform` |
| [21　Codificação de permutações e decisão de ordenação](ranking.md) | Como se combinam duas ordenações com os mesmos membros e ordem contrária? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22　Características de grafos e raciocínio por padrões](patterns.md) | Dois grafos com a mesma estrutura podem exprimir juízos diferentes? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [Experiência integrada　Uma previsão reencaminhada](lab.md) | É possível rastrear o resultado da decisão até à fonte inicial? | Comparar as representações esparsa, vetorial e em grafo |

Ao estudar cada unidade, calcule primeiro à mão uma grandeza intermédia a partir do enunciado e execute depois o código para o verificar. Ao resolver uma variante, altere apenas uma condição e indique qual dos termos da fórmula afeta. Por exemplo, na unidade 4, retire o único candidato comum aos dois relatórios e observe como varia o denominador da normalização.

As [referências](#references) no fim de cada página listam as obras originais; basta clicar no título para as consultar. Para mais material de acompanhamento, veja [cursos públicos, coleções de artigos e software](papers.md#resources). Ao chegar a uma linha de investigação ainda não tratada pelo curso, pode começar a estender o tutorial a partir de [um artigo e um exemplo resolvido](papers.md#extend). Para acrescentar um método ao DSTZ, submeta-o segundo o [fluxo de reprodução de artigos](../paper.md). As comparações numéricas com código existente estão em [validação e reprodução de algoritmos](../../development/validation.md).

## Recursos relacionados {#resources}

A 1.ª lição do [curso público BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) apresenta as funções de crença, e as 2.ª e 3.ª lições discutem conflito e combinação. Ao chegar à unidade 12, pode acompanhar os [apontamentos de teoria da informação e exemplos em Python](information.md#resources) para recalcular a entropia e a divergência de KL.

## Referências {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
