# Escolher artigos por pergunta

Comece por escolher uma questão de investigação e compare depois as entradas, hipóteses e saídas de duas referências. A segunda coluna enumera as perguntas a responder na leitura atenta; a terceira coluna apresenta o exercício correspondente ou o acesso ao texto original. Os títulos de livros e de artigos aparecem abreviados; os títulos completos e os dados de publicação estão nas [Referências](#references) no final da página. Os números de capítulo e de página da antologia podem consultar-se no [guia capítulo a capítulo](classics.md). Para encontrar apontamentos, atas de conferências ou outras implementações, salte para [Cursos e software](#resources).

## Estação 1: probabilidades inferiores e inferência estatística

| Referência | Pergunta de leitura atenta | Comparação prática |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | Como é que as imagens inversas interna e externa de uma aplicação multivaluada dão origem a limites de probabilidade? | [Construir massa a partir de quatro registos](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | Que partes da informação amostral na inferência estatística podem ser combinadas? | [Comparar duas condicionações](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | Que dependências existem entre apoio simples, pesos, soma ortogonal e refinamento do referencial? | [Conjunção](combination.md) e [decomposição canónica](decomposition.md) |
| [Fagin e Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | Porque é que atualizar uma a uma as probabilidades compatíveis preserva um intervalo mais largo? | [Calcular 0,4 e 0,7](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | Como é que a dimensão da amostra e a força do prior afetam, cada uma, o intervalo de previsão? | [Deixar espaço para candidatos com contagem zero](possibility.md) |
| [Martin e Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | Como é que a validade do conjunto aleatório preditivo restringe o apoio a asserções falsas? | [Deduzir a cobertura de 90% a partir de um Pl de ponto único](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | Como é que os requisitos de fiabilidade da inferência podem ser levados para a avaliação de ações? | Calcular primeiro a [perda esperada no pior caso de levar guarda-chuva](decisions.md) e verificar depois, no texto original, em relação a que referência o integral de Choquet avalia as ações |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | Qual é a diferença entre a posição de uma função de crença no espaço de crenças e o conjunto de distribuições que ela admite no espaço de probabilidade? | [Listar os quatro vértices do conjunto credal](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | Que regiões do plano dos extremos correspondem a contenção, interseção e cobertura? | [Integração em intervalos](continuous.md) |

**Exemplo.** Sejam $0\le l\le r\le1$ os extremos de um intervalo aleatório, com densidade conjunta 2. Para que o intervalo caiba inteiramente na metade esquerda exige-se $0\le l\le r\le1/2$; a região de integração é um triângulo de área $1/8$, com probabilidade $2\times1/8=1/4$. Para que o intervalo cubra o ponto médio exige-se $0\le l\le1/2\le r\le1$; a região de integração é um retângulo de área $1/4$, com probabilidade $2\times1/4=1/2$.

## Estação 2: crença, possibilidade e ação

| Referência | Pergunta de leitura atenta | Comparação prática |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | Porque é que a distribuição de possibilidade avalia a união com o máximo? | [Conjuntos aninhados](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | Como é que o apoio condicional de uma observação sob cada hipótese se transforma em elementos focais? | [Construção multiplicativa das verosimilhanças](possibility.md) |
| [Smets e Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | Quando se deve conservar a massa no conjunto vazio e quando reparti-la pelos átomos de decisão? | [Dois níveis de julgamento](decisions.md) |
| [Cobb e Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | Como é que normalizar o Pl de ponto único altera as probabilidades relativas? | [Comparar duas transformações](decisions.md) |
| [Dubois, Prade e Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | Quando uma probabilidade pontual corresponde a várias massas, como se escolhe uma representação aninhada? | [BetP inversa](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | Como é que crença, massa não atribuída e taxa base determinam conjuntamente a probabilidade esperada? | [Alterar a taxa base](deep.md#opinion); para os operadores de opinião gerais, consultar o texto original |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | Que critérios dão uma ação única e quais apenas eliminam ações dominadas? | [Alterar o custo do guarda-chuva](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | Como distinguir aleatoriedade e fronteiras conceptuais dentro do mesmo modelo? | [Maximizar primeiro e calcular a média primeiro](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | Como é que a altura da interseção do produto altera a probabilidade de um par de elementos focais ser amostrado? | [Calcular a altura da interseção](possibility.md#random-fuzzy); para os três esquemas de amostragem, consultar o texto original |

## Estação 3: conflito, dependência e computação

| Referência | Pergunta de leitura atenta | Comparação prática |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, reimpressão](https://doi.org/10.1142/9789814261302_0033) | Porque é que um candidato que ambos os lados quase não apoiam pode receber toda a massa condicional? | [Um termo compatível em dez mil](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | Quando o conflito passa para o conjunto completo, como é que a dimensão do referencial afeta a resposta? | [Introduzir um terceiro candidato](conflict.md) |
| [Dubois e Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | Como fazer com que pares compatíveis tomem a interseção e pares em conflito conservem uma união local? | [Comparar o destino do conflito](conflict.md) |
| [Kennes e Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | Como é que acumular ao longo de um bit binário evita uma matriz de transformação explícita? | [Multiplicação e inversão](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | Porque é que a conjunção multiplica somas de superconjuntos e a disjunção multiplica somas de subconjuntos? | [Recalcular a sétima coluna das duas matrizes da Tabela 10 do manuscrito dos autores](transforms.md#smets-table), depois ver a [diagonalização de matrizes](../matrix.md) |
| [Jousselme, Grenier e Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | Como é que elementos focais distintos que se intersectam podem ficar mais próximos do que elementos disjuntos? | [Comparar a razão interseção-união com a distância](conflict.md#redistribution) |
| [Smarandache e Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | Para devolver o conflito de um par a ambos os lados, que produtos é necessário conservar no cálculo? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin e Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | No conflito entre várias fontes, quanto cabe a cada fonte? | [PCR6 com várias fontes passadas de uma vez](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | Que situações se confundem quando se observa apenas a massa do conjunto vazio? | [Dois relatórios idênticos](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | Depois de observar conflito, que hipóteses de modelação vale a pena reexaminar? | [Reexaminar as fontes](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | Que tipo de decomposição permite que a informação sobreposta conte apenas uma vez? | [Decomposição multifatorial e conjunção cautelosa](decomposition.md) |
| [Cheng e Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | Quantas contribuições de fase de átomos contém um ponto de frequência? | [Pontos de frequência complexos e inversão](spectral.md#fourier) |
| [Cheng e Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | Porque é que valores espectrais negativos podem provir de massas não negativas? | [Preencher à mão uma tabela de sinais com quatro linhas](spectral.md) |
| [Landes e Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | Quando é que aumentar o apoio a uma hipótese e estreitar o intervalo de probabilidade dão avaliações diferentes? | [Comparar um radar independente com um registo reencaminhado](lab.md); para os contraexemplos das duas proposições, consultar o texto original |
| [Pichon, Landes e Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | Com um modelo evidencial, como se representa uma fonte parcialmente fiável? Que hipótese altera a conclusão? | Ler em conjunto com a entrada anterior; calcular primeiro o [desconto de fiabilidade](conflict.md) |
| [Dezert e Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | Se as proposições originais permitirem sobreposição, que interseções ainda podem ser não vazias? Quais são excluídas pelas restrições? | [Enumerar os estados de empacotamento para comparação](conflict.md#overlap); para a construção do hiperconjunto de potências, consultar o texto original |
| [Shenoy e Shafer · Axioms for Probability and Belief-Function Propagation, edição da antologia](https://doi.org/10.1007/978-3-540-44792-4_20) | Que propriedades de distributividade é que o cálculo local tem de satisfazer? | [Eliminação de variáveis](networks.md) |
| [Sangalli, Krak e de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | Quanto mais largo é o intervalo conservador obtido por propagação de Bel e Pl do que as probabilidades compatíveis da enumeração direta da rede? | [Cadeia de três variáveis](networks.md); para algoritmos de aproximação em redes credais, consultar o texto original |

## Estação 4: julgamento multiattribute e representações estendidas {#rule-papers}

| Referência | Pergunta de leitura atenta | Comparação prática |
| --- | --- | --- |
| [Yang et al. 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | O que determina o grau de ativação de uma regra e o que determina o seu consequente? | [Correspondência, ativação e síntese numa base de regras de crença](reasoning.md#brb) |
| [Yang et al. 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | Como estimar pesos das regras, pesos dos atributos e crenças dos consequentes a partir de amostras de treino? | [Inferir o consequente a partir de pontuações de encomendas](reasoning.md#training) |
| [Zhou et al. 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | Quando chega uma nova amostra, deve acrescentar-se uma regra ou ajustar uma regra existente? | [O efeito de acrescentar uma regra duas vezes](reasoning.md#online) |
| [Chang et al. 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | Que antecedentes e regras devem ser conservados? | [Ajustar o peso de um atributo para zero](reasoning.md#activation); para a busca de estrutura, consultar o texto original |
| [Liu et al. 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | Como é que uma única regra pode conservar a incerteza da própria entrada? | [Antecedentes do BRB tradicional e do EBRB](reasoning.md#extended) |
| [Yang e Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | Em que termo entram, respetivamente, a importância e a fiabilidade? | [Calcular à mão um caso especial de duas fontes](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | Como exprimir que uma resposta fora do referencial ainda pode ser possível? | [Duas origens da mesma tabela](conflict.md#open-world); para a combinação generalizada, consultar o texto original |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | Com massas complexas, como se definem o módulo, a fase e o conflito? | [Comparar a ordem da soma e do módulo](conflict.md#complex); para a combinação complexa, consultar o texto original |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | Quando só 80% do apoio está atribuído, que informação apaga a normalização? | [Reproduzir a representação integral da Eq. (17)](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | Qual dos lados determina a ordem conservada pela interseção? | [Trocar as entradas da esquerda e da direita](graphset.md) |
| [Wang, Li e Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | Como é que o conflito de ordem produz vários resultados candidatos? | [Duas classificações invertidas](ranking.md) |
| [Cheng et al. 2026 · Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569) | Como obter uma classificação a partir de pontuações repetidas e, depois, atribuir massa aos candidatos? | [Codificação por adjacência e classificação](ranking.md) |
| [Zhan, Li e Deng 2024 · Random Graph Set, preprint v2](https://arxiv.org/abs/2402.13058v2) | Que propriedades pertencem às operações genéricas de padrões e quais dependem do operador de grafo escolhido? | [Arestas de alcance direto e projeção](graphset.md) e [arestas não observadas](graphset.md#partial-graphs) |

## Estação 5: conteúdo de informação e contagem estrutural

| Referência | Pergunta de leitura atenta | Comparação prática |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | Os valores de uma variável aleatória são átomos, elementos focais ou estados internos? | [Comparar os dois problemas de amostragem](information.md) |
| [Dubois e Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | Porque é que a cardinalidade logarítmica média quantifica a não especificidade? | [Medida de Hartley ponderada](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | Porque é que um elemento focal de tamanho dois corresponde a três estados internos não vazios? | [Calcular o máximo de dois átomos](information.md) |
| [Chen e Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | Como é que os estados internos crescem quando se contam acontecimentos ordenados? | [Entropia de permutações](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng e Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | Porque é que acontecimentos de comprimentos diferentes recebem massas diferentes na distribuição ótima? | Comparar a [Eq. (19) do preprint](https://arxiv.org/abs/2203.11941v1) com a [distribuição de entropia máxima](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) e tentar [remover a ordem](information.md#forget-order) |
| [Zhan et al. 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | Ao alterar a regra de geração de acontecimentos internos, que grandeza muda? | [Deduzir o número de estados e o limite superior da entropia](information.md#maximum); para a dimensão de informação, consultar o texto original |
| [Zhan, He e Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | Como é que os dois níveis de seleção de subconjuntos correspondem aos três estados de codificação? | [Duas tabelas de verdade](patterns.md#truth) |

## Estação 6: dos vizinhos mais próximos às redes neuronais

| Referência | Pergunta de leitura atenta | Comparação prática |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | À medida que um vizinho com etiqueta conhecida se afasta, que parte da massa aumenta? | [Mover o ponto de consulta](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | O que controlam, respetivamente, a posição do protótipo, a fiabilidade e o grau de pertença? | [Camada de massas dos protótipos](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux e Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | Dispondo apenas de distâncias entre objetos, como aprender uma partição em conjuntos? | Ler o texto original e comparar com os requisitos de entrada do ECM |
| [Masson e Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | Como competem os custos dos clusters compostos e dos valores atípicos? | [Amostra no ponto médio](learning.md) |
| [Sensoy et al. 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | Pode a mesma média preditiva resultar de concentrações totais diferentes? | [Perda de classificação](deep.md) |
| [Amini et al. 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | A densidade preditiva determina univocamente as duas variâncias? | [Fixar a distribuição t de Student](deep.md) |
| [Tong, Xu e Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | Como se passam as características neuronais à camada de protótipos e o que aceita a camada de decisão? | [Dimensões da saída dos protótipos](learning.md) |
| [Han et al. 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | Como é que a razão entre a massa das classes únicas e a massa do conjunto completo simplifica a combinação? | [Treino com seis vistas](../learning.md) e [divisão dos dados](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | Como é que se aprende uma aplicação para novos objetos a partir das relações par a par entre os objetos de treino? | Ler o texto original e comparar com [clustering](learning.md) |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | Como é que um número difuso aleatório descreve simultaneamente a posição central e a difusidade? | Ler o texto original e comparar com o [modelo normal-inversa-gama](deep.md) |
| [Shen et al. 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | Quando aumentam os dados, a quantidade usada como incerteza de segunda ordem varia como esperado? | [Mesma média, concentração diferente](deep.md) |
| [Juergens et al. 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | As soluções de diferentes perdas de segunda ordem são determinadas univocamente? | Ler o texto original e comparar com a [decomposição da variância preditiva](deep.md) |
| [Zhou et al., BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | Se os canais de classificação forem mutuamente exclusivos, como produz a rede elementos focais que se podem sobrepor? | [Elementos focais compostos na classificação em três classes](deep.md#power-set); para o treino da Power-Set Network, consultar o texto original |

## Cursos, atas de conferências e software {#resources}

A Belief Functions and Applications Society (BFAS) disponibilizou os diapositivos das 11 lições da escola BFTA 2025 realizada em Granada. Escolha uma lição abaixo e descarregue o respetivo PDF do [programa](https://www.bfasociety.org/BFTA2025/index.html#programme). Os exercícios da tabela usam o DSTZ; pode resolvê-los primeiro e comparar depois com as definições dos diapositivos.

| O que quer aprofundar | Lição correspondente | Exercício a trazer de volta |
| --- | --- | --- |
| De uma evidência a várias evidências | Lição 1: fundamentos; lição 2: inconsistência; lição 3: combinação | Porque é que a distância entre [relatórios idênticos](conflict.md) é zero, enquanto o conflito conjuntivo é 0,5? |
| Como evitar a enumeração exaustiva | Lição 4: modelos gráficos; lição 10: aproximação | Na [cadeia de três variáveis](networks.md), que passo pode ser eliminado exatamente? Porque pode a [amostragem de alto conflito](sampling.md) falhar todos os pares compatíveis? |
| O significado estatístico dos limites inferior e superior | Lição 5: inferência estatística; lição 6: probabilidades imprecisas | Usar as [duas condicionações](conditioning.md) para mostrar como uma nova mensagem altera as proporções da amostra |
| Quando a própria descrição é difusa | Lição 7: conjuntos aleatórios e conjuntos difusos aleatórios; lição 9: teoria generalizada da evidência | [Trocar o máximo e a média](possibility.md#random-fuzzy) e escrever a informação conjunta perdida |
| Treino e escolha de ações | Lição 8: decisão; lição 11: aprendizagem automática evidencial | [Fixar as probabilidades das classes](deep.md#view-conflict), alterar a regra de fusão e o limiar de revisão manual |

**Seguir novos artigos.** As atas encontram-se a partir das [conferências anteriores da BFAS](https://www.bfasociety.org/#conferences). As [atas do BELIEF 2026](https://doi.org/10.1007/978-3-032-41960-6), em Nanquim, reúnem 39 artigos. Três entradas da tabela acima estão identificadas pela edição da conferência; os capítulos ficaram disponíveis em outubro de 2026 e o ano de copyright do volume é 2027. Ao ler em conjunto com a [conferência de probabilidades imprecisas ISIPTA 2025](https://proceedings.mlr.press/v290/), verifique primeiro como cada lado define «independência das fontes» e «fiabilidade».

**Calcular o mesmo número duas vezes.** O [diretório de software da sociedade](https://www.bfasociety.org/#software) reúne ferramentas como TBM, iBelief, pyds e evclust. Pegue nas duas mensagens originais do [experimento integrado](lab.md): obtenha primeiro a massa do conjunto vazio $K=0.18$ no DSTZ e depois procure `conflict` no [código-fonte do pyds](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py). Essa função devolve o peso de conflito $w=-\ln(1-K)$, que aqui é cerca de 0,19845. Pode recuperar a massa do conjunto vazio com $1-\exp(-w)$. Para fazer as suas próprias experiências, escolha um problema nos [conjuntos de dados da sociedade](https://www.bfasociety.org/#datasets) ou reutilize as divisões de dados do [experimento de seis vistas](../learning.md).

## Estender o tutorial com um artigo {#extend}

Ao ler um novo artigo, compare primeiro a sua questão de investigação com os [experimentos de ramificação](index.md#branches) existentes. Por exemplo, escrever tanto AB como BA como conjuntos torna os dois registos idênticos. Para estudar como a ordem altera o apoio, parta deste par de registos e calcule separadamente o [apoio para membros idênticos e para compatibilidade de ordem](ranking.md). Se a diferença entre os dois apoios provier da ordem, conserve as permutações originais no experimento.

Comece por uma entrada que se possa calcular à mão. Indique claramente o referencial, as métricas, a localização das fórmulas, a versão e a saída a verificar no texto original. Apresente um método de comparação com a mesma entrada e altere depois uma condição para que os dois métodos deem respostas diferentes. Por exemplo, com apenas dois átomos mutuamente exclusivos, a união local pode calhar a ser exatamente o conjunto completo. Só ao acrescentar um terceiro átomo se verifica facilmente a diferença entre Yager e Dubois–Prade.

Quanto às implementações existentes, pode seguir o [guia de utilização das funções](../functions/index.md) até à [API e código-fonte](../../api/index.md). Antes da validação entre bibliotecas, consulte as [diferenças de entrada e normalização](../coverage.md). Para métodos ainda por implementar, use a [entrada de reprodução de artigos](../paper.md) para indicar o trabalho original e os resultados esperados; as propostas de alteração continuam a ter de passar pela [revisão contra o texto original e verificação numérica](../../development/paper.md).

## Referências {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Percurso de aprendizagem](index.md) · [Linhas de investigação](traditions.md) · [Guia capítulo a capítulo da antologia clássica](classics.md)
