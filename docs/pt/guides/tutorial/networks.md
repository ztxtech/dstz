# 9　Propagação multivariada e previsão de estado

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: cada relação só declara com que variáveis se relaciona, e o quadro não está fixado de antemão; se o tempo, o estado da estrada e a velocidade tomarem três valores cada, há 27 átomos e $2^{27}$, cerca de $1.34\times10^{8}$, posições.
    - **Orientação**: a tabela conjunta dos 27 átomos pode listar-se diretamente? Cada relação só envolve duas ou três dessas variáveis; bastará conservar as linhas que permite? Ao ligar as relações, que variável eliminar primeiro para não perder informação?
    - **Método**: sem construir a tabela conjunta, escrever cada relação como as suas linhas permitidas e usar apenas as duas operações de ligação e eliminação para obter a leitura na variável alvo (9.1).
    - **Limites**: o custo está nas premissas da ordem de eliminação, no tamanho das tabelas intermédias e na convenção sobre a força de suporte entre linhas.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Propagação multivariada e previsão de estado))
    9.1 Ligação e eliminação
      Linhas permitidas
      Valores iguais nas variáveis partilhadas
      Massas somadas depois da projeção
    9.2 Consultar de trás para a frente
      O conflito passa para o conjunto vazio
      Normalizar o resultado condicional
    9.3 O instante seguinte
      A regra disjuntiva toma a união
      A massa de transição pode multiplicar-se
    Limites
      A ordem de eliminação tem premissas
      Mudar a ordem altera a tabela intermédia
```

### Revisão dos capítulos anteriores

Os cálculos dos oito primeiros capítulos desenrolam-se todos numa tabela de massas sobre um quadro fixado, com a massa repartida por vários conjuntos candidatos (elementos focais). O capítulo 4 intersecta duas tabelas par a par, regista a massa de interseção vazia como $K$ e divide cada termo não vazio por $1-K$; a regra disjuntiva substitui a interseção pela união. O capítulo 8 acrescenta a cada atributo um peso $w_i$ e uma fiabilidade $r_i$: o desconto por fiabilidade multiplica a massa dos subconjuntos próprios por $r_i$ e transfere a parte reduzida para o conjunto completo; a regra ER (raciocínio evidencial) calcula primeiro o suporte ponderado de cada nível $v_{ji}=w_i p_{ji}$ ($p_{ji}$ é o suporte que o relatório $i$ dá ao nível $j$) e agrega depois por $t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}$. Tomando como exemplo a pontualidade (bom 0.8, razoável 0.2, $w=0.6$, $r=0.8$) e o serviço (bom 0.3, razoável 0.7, $w=0.4$, $r=0.5$) do capítulo 8, «bom» obtém 0.3216; somando-o a 0.1496 de «razoável» e normalizando, obtém-se 0.6825.

Estas fórmulas supõem todas que as variáveis já estão listadas como elementos focais no mesmo quadro. Quando os atributos estão lado a lado, ainda se pode enumerar item a item; mas assim que a saída de um atributo se torna a entrada do seguinte, as variáveis envolvidas nos atributos não são as mesmas: se o tempo, o estado da estrada e a velocidade tomarem três valores cada, há 27 resultados mutuamente exclusivos (átomos) e $2^{27}$, cerca de $1.34\times10^{8}$, posições possíveis de elementos focais; emparelhando duas dessas tabelas por todas as posições chega-se ao quadrado de $2^{27}$ no pior caso. O capítulo 8 parou aqui; o texto anterior não registava que variáveis eram partilhadas nem definia ligação e eliminação.

### Limitações anteriores

- **Quadro fixado de antemão**: Os oito primeiros capítulos usam como entrada um quadro fixado, com as massas listadas como elementos focais sobre esse quadro; a escala depende do número de variáveis.
- **O emparelhamento é quadrático**: Ao fundir duas dessas tabelas emparelha-se sobre todas as posições possíveis de elementos focais ($2^{27}$), chegando a $1.8\times10^{16}$ no pior caso.
- **As fontes só cobrem relações locais**: A estação meteorológica só dá chuva 0.8 e indeciso 0.2; a relação entre estrada e velocidade só lista molhada-lenta, seca-lenta e seca-rápida. São relações locais, sem tabela conjunta das três variáveis.
- **Estender é fazer a tabela conjunta**: Estender as restrições locais uma a uma a todas as variáveis e intersectar depois exige calcular item a item numa tabela conjunta que lista todos os átomos.
- **A continuação não tem notação**: No fim do capítulo 8, ligar a saída de um atributo à entrada do atributo seguinte não tinha notação para as variáveis partilhadas; 9.1 escreve-as nos nomes das variáveis.

### A intuição desta unidade

- **Duas operações bastam**: A ligação só conserva as linhas com valores iguais nas variáveis partilhadas, e a eliminação de uma variável apaga a sua coluna e funde as linhas repetidas no mesmo elemento focal.
- **A projeção soma**: Quando elementos focais diferentes se projetam no mesmo conjunto, as massas somam-se; a ligação tem a mesma origem que a conjunção do capítulo 4, e a eliminação corresponde à marginalização.
- **A tabela conjunta não se constrói**: Em 9.1 a previsão tem 2 elementos focais, a tabela da estrada tem 1 elemento focal com 2 linhas e a tabela da velocidade tem 1 elemento focal com 3 linhas; a leitura continua a ser $m(\{慢\})=0.8$, $m(\{快,慢\})=0.2$.
- **As tabelas de relação usam massa 1**: Dar massa 1 à tabela inteira significa que a restrição se verifica; atribuir massa a cada linha separadamente teria de estipular à parte o suporte relativo entre linhas, o que o fim de 9.3 deixa em aberto.
- **Condição de compatibilidade**: Shenoy e Shafer reduzem o cálculo local a combinação, marginalização e às suas condições de compatibilidade, garantindo que a ordem de eliminação não altera a leitura final.

!!! important "Conclusão essencial"
    Escrevendo cada relação como linhas permitidas e usando apenas as operações de ligação e eliminação, obtém-se a leitura sem construir a tabela conjunta.

### Limites e custos

- **A eliminação tem premissas**: Antes de eliminar uma variável é preciso ligar todos os fatores que a mencionam; se as relações seguintes não a mencionarem, pode projetar-se antes sem alterar o resultado. Em 9.1 a eliminação do tempo só é possível porque a relação da velocidade só precisa da estrada; se houvesse outra restrição a mencionar tempo e velocidade ao mesmo tempo, seria preciso esperar por todas.
- **Mudar a ordem altera a tabela intermédia**: A ordem de eliminação não altera a leitura final, mas altera o tamanho das tabelas intermédias; a diferença ao trocar a ordem pode calcular-se no exercício de 9.4, e no pior caso ainda pode aparecer uma tabela conjunta muito grande.
- **Restrição rígida**: Em 9.2, quando se observa velocidade alta, os 0.8 que antes apoiavam o dia chuvoso passam todos para o conjunto vazio; dos 0.2 antes indecisos só resta a parte compatível com o dia claro, e depois de normalizar $0.2/(1-0.8)=1$; a conclusão depende da linha «estrada molhada só permite andar devagar».
- **Dependência entre fontes não tratada**: Quando duas relações vêm do mesmo lote de registos, fundi-las como fontes independentes conta duas vezes.
- **Massa de transição**: A passagem ao instante seguinte tem de ser especificada à parte; é assim que se obtêm as três massas de amanhã 0.4, 0.5, 0.1 em 9.3; de onde vem a massa fica para o capítulo 10.

!!! warning "Armadilhas frequentes"
    Se houver outra restrição que mencione tempo e velocidade ao mesmo tempo, projetar depois de ligar apenas localmente tempo e estrada iria omiti-la; é preciso ligar primeiro todos os fatores que envolvem o tempo e só depois eliminar.

## 9.1　Ligar as tabelas de relação pelas variáveis partilhadas {#_1}

Para evitar criar a tabela conjunta das três variáveis, é preciso mudar primeiro a representação: escrever cada relação como um conjunto de linhas permitidas, declarando apenas com que variáveis se relaciona. A primeira permite (chuva, molhada) e (claro, seca); a segunda permite (molhada, lenta), (seca, lenta) e (seca, rápida). Dar massa 1 à tabela de relação inteira significa saber que a restrição se verifica. Atribuir massa a cada linha separadamente estipula além disso o suporte relativo entre linhas.

[![Uma estrada molhada só permite trânsito lento. Uma estrada seca permite trânsito lento e rápido.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

Ao ligar duas tabelas, fundem-se apenas as linhas com valores iguais nas variáveis partilhadas. Ao eliminar uma variável, apaga-se a coluna correspondente e fundem-se as linhas repetidas no mesmo elemento focal. Se elementos focais diferentes se projetarem no mesmo conjunto, somam-se as massas.

Ligue primeiro a previsão à primeira tabela de relação pelo tempo e elimine o tempo. A massa 0.8 corresponde a estrada molhada, e a massa 0.2 corresponde às duas estradas, seca e molhada. Ligue depois pela estrada a segunda tabela e elimine a estrada. A estrada molhada só permite andar devagar, logo $m(\{慢\})=0.8$. As estradas seca e molhada em conjunto permitem rápido e lento, logo $m(\{快,慢\})=0.2$. A eliminação antecipada do tempo é válida porque todos os fatores que mencionam o tempo já foram ligados em conjunto, e a relação seguinte da velocidade só precisa de conhecer a estrada; se houvesse outra restrição a mencionar tempo e velocidade simultaneamente, seria preciso esperar por todos os termos que envolvem o tempo.

Shenoy e Shafer reduzem este tipo de cálculo local a combinação, marginalização e às suas condições de compatibilidade. A ordem de eliminação altera o tamanho das tabelas intermédias. No pior caso ainda pode aparecer uma tabela conjunta muito grande. [Axiomas de propagação, capítulo 20 da antologia](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　Consultar a evidência de trás para a frente {#_2}

9.1 só propagou as tabelas de relação para o lado da velocidade. A pergunta inversa é se é possível inferir o tempo a partir da observação. Se no mesmo instante também se observar velocidade alta, na tabela de relação só a estrada seca permite andar rápido, logo o tempo só pode estar claro. Esta mensagem exclui ao mesmo tempo os 0.8 que antes apoiavam a chuva. Veja primeiro o conflito e depois o resultado condicional.

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

O elemento focal que antes apoiava o dia chuvoso não tem linha compatível, e a massa 0.8 passa toda para o conjunto vazio. Os 0.2 restantes só são compatíveis com o dia claro, e depois de normalizar a massa do dia claro é $0.2/(1-0.8)=1$. Esta conclusão depende da restrição rígida «estrada molhada só permite andar devagar». Quando um veículo real também puder andar rápido numa estrada molhada, deve permitir-se a existência dessa linha. Se as duas relações vierem do mesmo lote de registos de treino, é ainda preciso considerar à parte a dependência entre fontes.

## 9.3　Conjuntos de candidatos no instante seguinte {#_3}

9.1 e 9.2, nas duas direções, param no mesmo instante. Para passar ao instante seguinte, a pergunta muda de «que linhas são compatíveis» para «que permite cada um destes estados candidatos de hoje para amanhã», e o conjunto de candidatos pode não ter um único estado. Suponha-se que hoje chove; amanhã pode chover ou estar claro, metade para cada lado. Se hoje estiver claro, amanhã obrigatoriamente estará claro. Se o conjunto de candidatos de hoje for $\{雨,晴\}$, os dois estados iniciais podem verificar-se, e a previsão tem de conservar os sucessores permitidos por qualquer um dos estados. `markov_predict` usa a regra disjuntiva para tomar a união dos conjuntos sucessores dos vários estados, ponderando pelos produtos das massas de transição. Neste exemplo, o estado de dia claro no elemento focal $\{雨,晴\}$ passa obrigatoriamente a claro; quando o estado chuvoso passa a chuva com probabilidade 0.5, a união com o sucessor do estado claro dá $\{雨,晴\}$; quando passa a claro com probabilidade 0.5, a união é $\{晴\}$.

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

Os 0.8 que hoje só apoiam chuva contribuem com 0.4 para a chuva e 0.4 para o dia claro de amanhã. Os 0.2 indecisos de hoje contribuem com 0.1 para o dia claro de amanhã e 0.1 para o conjunto completo. As três massas são, portanto, 0.4, 0.5 e 0.1, por esta ordem.

**Porque se podem multiplicar as massas de transição?** `markov_predict` assume que, dado o elemento focal atual, se retira independentemente um conjunto sucessor para cada um dos seus possíveis estados. Suponha que o elemento focal atual contém dois estados, cada um com a mesma probabilidade de ir para x ou y. Na extração independente, duas das quatro combinações igualmente prováveis produzem sucessores diferentes, e a probabilidade de a união ser {x, y} é $2/4=0.5$. Se os dois estados partilharem uma única extração, ao sair x ambos vão para x e ao sair y ambos vão para y, e essa probabilidade passa a 0. Os dois modelos têm as mesmas probabilidades de transição por linha, mas mecanismos de transição conjunta diferentes.

**Variante.** O que se obtém se primeiro se calcular BetP para a previsão de hoje e depois se aplicar a transição probabilística comum? Hoje a probabilidade de chuva é 0.9 e amanhã a probabilidade de chuva é 0.45. Neste exemplo, prever primeiro e calcular BetP depois também dá 0.45. Troque-se para três estados atuais possíveis, todos no mesmo elemento focal, com dois a ir obrigatoriamente para x e um para y. Repartir primeiro dá dois terços a x; tomar primeiro a união dos sucessores e repartir depois dá apenas metade a x. Ao tomar a união, o sucessor x idêntico produzido por dois estados só se conserva uma vez.

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

Entre em [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) pelo [exemplo multivariado](../network.md) e veja que linhas `_join` conserva e como `_project` funde os resultados iguais. Leia depois como [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) chama `disjunctive_rule`. O grafo aqui representa como as variáveis se ligam entre si. [A unidade dos conjuntos de grafos](graphset.md) coloca um grafo inteiro num elemento focal; que objeto trata cada um dos dois?

Ficam três questões: a ordem de eliminação só indicou as premissas, e quanto difere o tamanho das tabelas intermédias depois de mudar a ordem tem de ser calculado no exercício de 9.4; as tabelas de relação tratam cada restrição como uma restrição rígida, e a confiança entre linhas e se duas relações vêm do mesmo lote de registos não são aqui tratadas; de onde vem a própria massa é sempre tomado como conhecido. A última é o problema que o capítulo 10 retoma: só há amostras, sem tabela dada por um especialista.

## 9.4　Recursos relacionados {#resources}

A [BFTA 2025, 4.ª aula · Modelos gráficos e cálculo local](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza notas públicas. Mude a ordem de eliminação da cadeia de três variáveis e registe a maior tabela intermédia dos dois cálculos (em número total de entradas, isto é, linhas vezes colunas): eliminando primeiro o tempo o máximo é 8 entradas, e eliminando primeiro a estrada o máximo é 9; contando apenas linhas ou elementos focais, o pico é 4 linhas e 2 elementos focais nas duas ordens. As tabelas intermédias podem calcular-se à mão em cada passo de ligação e projeção, ou consultar-se chamando `_join` e `_project` no código-fonte; basta alterar a ordem de `factors` para mudar a ordem de eliminação.

## 9.5　Referências {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Próxima unidade　Vizinhos próximos, protótipos e agrupamento](learning.md) · [Percurso de aprendizagem](index.md)
