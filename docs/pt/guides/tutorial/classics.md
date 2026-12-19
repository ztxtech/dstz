# Guia capítulo a capítulo da antologia clássica

*Classic Works of the Dempster-Shafer Theory of Belief Functions*, publicado pela Springer em 2008, reúne uma introdução e 29 artigos selecionados. O catálogo da editora indica Roland R. Yager e Liping Liu como editores, enquanto o campo de autores dos capítulos 1, 11 e 24 usa Ronald R. Yager. Ao procurar artigos de uma pessoa, pode usar a assinatura indicada nos capítulos. [Catálogo da editora](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Assinatura da introdução](https://doi.org/10.1007/978-3-540-44792-4_1)

Numa primeira leitura, pode seguir a ordem dos capítulos 3, 5, 14, 25, 28 e 29. Tomando como exemplo o [registo da estação meteorológica](bounds.md), anote em cada capítulo o objeto tratado, as hipóteses introduzidas e o resultado calculado. Por exemplo, 40% do registo não permite distinguir chuva de céu limpo. Ao estudar a representação, é preciso indicar a que conjunto pertence essa massa. Ao estudar a decisão, é preciso explicar como ela entra na perda esperada de uma ação. Leia o capítulo 1 por último, para percorrer as ligações históricas entre estas questões.

A tabela seguinte segue a numeração dos capítulos da antologia e as páginas no livro. As ligações apontam para cada capítulo e os títulos curtos indicam o ângulo de leitura. Para localizar as publicações originais e investigação posterior, consulte a [bibliografia temática](papers.md). Os exemplos dos exercícios foram concebidos à parte para este tutorial. Ao estudar a decomposição de funções de crença, pode começar pelo [exercício de conflito interno](decomposition.md#internal) do capítulo 15 para distinguir a massa de conflito do peso de conflito, e regressar depois à [decomposição canónica](decomposition.md) para verificar os fatores antes e depois da normalização.

## Probabilidade, conjuntos aleatórios e funções de crença

| Capítulo e páginas | Autores e título curto | O que perguntar ao ler | Exercício correspondente |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager — Introdução | Porque juntaram os editores a inferência estatística, a inteligência artificial e a decisão no mesmo livro? | [Duas probabilidades pontuais iguais](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster — Inferência posterior a partir de amostras | Que restrições fornecem as amostras e que escolhas ficam por fazer ao autor da inferência? | [Deduzir parâmetros a partir de observações](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster — Aplicações multivalentes | Que dois acontecimentos do espaço de probabilidade original induzem, respetivamente, o limite inferior e o limite superior? | [Três tipos de registo](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster — Generalização da inferência bayesiana | Quando toda a massa está em pontos isolados, porque se recupera uma probabilidade aditiva? | [Priori e duas observações](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen — Conjuntos aleatórios | O que é aleatório: o conjunto ou um ponto dentro do conjunto? | [Probabilidades compatíveis](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer — Bernoulli e Lambert | Porque é que as primeiras questões de apoio chegaram à aditividade? | [Saber uma disjunção e saber separadamente](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer — Atribuição de probabilidade | Como se retira o apoio a um acontecimento até à sua evidência? | [Massa e grau de crença](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett — Métodos de cálculo | Que estrutura da evidência permite enumerar menos conjuntos? | [Acumulação nas cadeias de antepassados](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer — Construção de probabilidades | Para a mesma informação, que juízos exige cada construção de um modelo probabilístico diferente? | [Três construções com a mesma verosimilhança](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer — Modelos paramétricos | Dado um modelo de observação, como se representa o apoio aos parâmetros? | [O modelo paramétrico de uma máquina](inference.md) |

**Discussão em grupo.** Reúna registos de observação com número de instrumento numa tabela de massas. Calcule Bel e Pl separadamente a partir dos registos originais e da tabela de massas, e compare os dois conjuntos de resultados. Se duas observações vierem do mesmo instrumento, que campos ainda permitem identificar a sua origem depois de agregadas? Explique que informação tem de ser conservada antes da fusão.

## Cálculo, conflito e representação do conhecimento

| Capítulo e páginas | Autores e título curto | O que perguntar ao ler | Exercício correspondente |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager — Entropia e especificidade | Quando o apoio se concentra num único conjunto grande, que incerteza permanece? | [Duas ordenações de entropia](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe — Espaços de hipóteses hierárquicos | Se só se admitirem nós da árvore, a interseção continua a cair na árvore? | [Árvore de hipóteses fechada por interseção](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky — Linguagens e conceção de juízos | Mudando a forma de interrogar o especialista, obtêm-se respostas com a mesma granularidade? | [Um questionário que só admite um sítio](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade — Perspetiva conjuntista | Que relações entre conjuntos tornam o contorno de pontos isolados suficiente para descrever um acontecimento conjunto? | [Três contornos iguais](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang — Pesos de evidência e conflito interno | Como se distingue o conflito dentro de uma função de apoio do desacordo entre duas fontes? | [Calcular o peso de conflito interno a partir de dois apoios simples](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat — Sistemas de raciocínio evidencial | Registando separadamente fontes, hipóteses e relações, que erros se localizam mais facilmente? | [Rastrear um recibo de entrega](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini — Lógica epistémica | Qual é a diferença entre “saber A ou B” e “saber A, ou saber B”? | [Âmbito de um operador de conhecimento](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan — Combinação de evidência hierárquica | Como reduzem as restrições em árvore os resultados intermédios que se têm de conservar? | [Conjunção exata em árvores e contraexemplo entre regiões](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray — Inversão de Möbius | Em que condições uma tabela monótona de limites inferiores se pode inverter em massas não negativas? | [Contraexemplo de massa negativa](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer — Axiomas de propagação | Que condições algébricas tornam equivalentes eliminar primeiro localmente e projetar no fim? | [Inferência com três variáveis](networks.md) |

**Discussão em grupo.** Desenhe um pequeno exemplo para as “hipóteses com hierarquia” dos capítulos 12 e 18 e outro para as “variáveis partilhadas por fatores locais” do capítulo 20. Compare depois com os [conjuntos de grafos aleatórios](graphset.md). Os nós do grafo representam hipóteses, variáveis ou entidades observadas?

## Extensões, decisão e aprendizagem a partir de dados

| Capítulo e páginas | Autores e título curto | O que perguntar ao ler | Exercício correspondente |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen — Elementos focais difusos | O grau de pertença de “temperatura elevada” e a massa da fonte de observação descrevem o quê, respetivamente? | [Difuso e aleatório](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray — Atualização bayesiana | Que intervalo se obtém atualizando uma a uma as probabilidades compatíveis? | [Filtrar amostras entregues](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer — Risco de auditoria | Se dois relatórios partilham um registo a montante, onde se deve assinalar? | [Cálculo do risco de dois comprovativos](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager — Decisão em condições de incerteza | Como altera a escolha a atitude do decisor perante o pior caso? | [Custo de levar guarda-chuva](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets — Disjunção e bayesiano generalizado | Dadas as probabilidades de observação em cada hipótese, de que tipo de acontecimento vem o termo do conjunto vazio? | [Disjunção e conjunção](combination.md#_1) · [Seleção e rejeição](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney — Modelos de indícios | Como restringe um mundo de hipóteses com probabilidades as respostas possíveis? | [Estado do dispositivo e respostas compatíveis](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova — Vários classificadores por rede | Em que passo se interpreta a saída da rede como evidência combinável? | [Combinação de reconhecedores de caracteres e leitura comparada com abordagens modernas multivida](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes — Modelo de crença transferível | Em que nível se conserva o conjunto vazio e em que nível se começa a cotar as ações? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux — Classificação por vizinhos mais próximos | A distância entre os vizinhos e a amostra a classificar altera que parte da massa? | [Escolher vizinhos por ponto de consulta](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster — Inferência estatística logicista | Voltando ao capítulo 2, que papel desempenham as amostras, as incógnitas e as restrições lógicas? | [Amostras, números aleatórios auxiliares e restrições lógicas](inference.md) |

**Leitura comparada entre épocas.** Depois dos capítulos 27 e 29, compare o sinal de treino, a forma da saída, o objeto de atribuição de massa e as hipóteses combinadas da [rede de protótipos](learning.md) e da [classificação de Dirichlet](deep.md). Para comparar o desempenho de classificação, use a mesma divisão dos dados, a mesma definição das classes e as mesmas métricas de avaliação. Conserve a representação de saída própria de cada método e explique como se obtém a partir dela a previsão de classe.

## Recursos relacionados {#resources}

A [aula pública da sociedade](papers.md#resources) indica os temas de cada lição e os exercícios correspondentes. Ao chegar aos axiomas de propagação do capítulo 20, pode primeiro desenhar a cadeia de três variáveis com o modelo gráfico da lição 4 e voltar depois ao livro para encontrar as condições de que depende a eliminação.

## Referências (References) {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Bibliografia temática](papers.md) · [Linhas de investigação](traditions.md) · [Percurso de aprendizagem](index.md)
