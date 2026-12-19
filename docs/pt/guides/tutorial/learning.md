# 10  Vizinhos mais próximos, protótipos e agrupamento

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: a tabela de massas não existe antecipadamente; tem de ser calculada a partir da relação entre o ponto de consulta e as amostras; as etiquetas podem ser completas ou faltar.
    - **Orientação**: quanto mais longe do ponto de consulta está uma amostra, quanto apoio ainda pode fornecer? Como se divide o apoio de um vizinho entre a sua classe e o conjunto completo? Sem etiquetas, em que tipo de conjuntos se podem ainda agrupar as amostras?
    - **Método**: um único vizinho atribui apenas parte do apoio à sua classe e deixa a diferença no conjunto completo; quando os pontos representativos passam a ser protótipos treináveis, os parâmetros podem ser aprendidos a partir das amostras por treino; sem etiquetas, a saída é uma partição credal de valores conjuntos.
    - **Limites**: a forma exponencial gaussiana é uma escolha de conceção; o número de vizinhos e a escala de distância escolhem-se a partir do conjunto de treino e têm de ser reselecionados para outros dados.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Vizinhos, protótipos e agrupamento))
    10.1 Obter evidência a partir dos vizinhos
      Uma única classe recebe apoio
      A diferença fica no conjunto completo
      Protótipos treináveis
    10.1.1 O ponto de consulta escolhe os vizinhos
      Decaimento com a distância
      Mudar de vizinhos muda a leitura
    10.2 ECM e a partição credal
      Ponto representativo por subconjunto
      Termos de custo zero dividem a massa
    10.3 Variantes
      Comparação entre 8 e 4 colunas
    Limites
      Forma funcional e alguns parâmetros fixados previamente
```

### Revisão das unidades anteriores

Os cálculos das oito primeiras unidades fazem-se todos sobre uma tabela de massas definida sobre um referencial fixo, com massa atribuída a vários conjuntos candidatos (elementos focais). A unidade 1 soma as massas dos elementos focais inteiramente contidos no acontecimento $A$ para obter o limite inferior $\operatorname{Bel}(A)$ e soma as massas dos elementos focais que intersectam $A$ para obter o limite superior $\operatorname{Pl}(A)$; o registo de uma única estação dá 0,42 e 0,82. A unidade 4 intersecta par a par as entradas de duas tabelas, registando como $K$ a massa cuja interseção é vazia e dividindo os termos não vazios por $1-K$. A unidade 6 reparte igualmente a massa de cada elemento focal não vazio por cada resultado singular (átomo) que contém, normaliza depois pelo total não vazio e comprime toda a tabela numa probabilidade de decisão para cada átomo (neste exemplo, a probabilidade de decisão da chuva é $0.42+0.40/2=0.62$). A própria tabela é dada por relatórios, regras ou pela construção da unidade 7; a unidade 9 escreve depois cada relação como linhas permitidas, liga-as pelas variáveis partilhadas, elimina variáveis e obtém $m(\{慢\})=0.8$ e $m(\{快,慢\})=0.2$.

Todos estes métodos exigem primeiro um registo de quais conjuntos candidatos recebem massa; a distância entre as amostras e o ponto de consulta não entra no cálculo. Quando só há amostras, é preciso decidir primeiro pela distância quanto apoio dá cada vizinho e deixar a diferença no conjunto completo para obter uma tabela; sem etiquetas, nem sequer o grau de pertença $u_{ik}$ de cada classe se consegue escrever, muito menos tratar «a que agregados pertence este ponto» como um todo enquanto objeto de atribuição de massa.

### Limitações anteriores

- **A tabela tem de existir previamente**: as oito primeiras unidades escrevem primeiro a massa numa tabela, dada por relatórios, regras ou pela construção da unidade 7 (7.3, 7.4); a unidade 9 escreve uma tabela de relações que apenas declara as variáveis envolvidas, mas as operações continuam a ter a tabela como entrada.
- **A normalização perde duas coisas**: a probabilidade pontual normaliza as semelhanças dos vizinhos para 1, escondendo tanto a força do apoio como a quantidade de apoio indeterminado.
- **Dois casos com os mesmos números**: com amostras em 0 e 2, etiquetadas 甲 e 乙, o ponto de consulta 1 recebe 0,5 de cada lado; depois de normalizar, obtém 0,5 de cada lado, o mesmo resultado que dividir metade por cada uma de duas classes sem saber nada.
- **O compromisso depende de valores dados à mão**: se o decaimento com a distância, o apoio máximo, a posição dos pontos representativos e os graus de pertença forem todos dados por pessoas, a fórmula não passa de uma fórmula empírica ajustada à mão.
- **Sem etiquetas falta uma camada**: a camada de protótipos tem de escrever $u_{ik}$ para cada classe e sem etiquetas não se consegue; a camada «a que agregados pertence este ponto» não tinha sido construída antes.

### Ideias desta unidade

- **O apoio fica no conjunto completo**: a camada de protótipos calcula $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$, uma única classe recebe $s_i u_{ik}$ e o restante $1-s_i$ é registado no conjunto completo.
- **Interseção no ponto médio**: no ponto médio cada protótipo apoia a sua classe com metade; a interseção par a par dá 0,25 ao conjunto vazio, a 甲, a 乙 e ao conjunto completo; depois de excluir o conjunto vazio, os três termos valem cada um $0.25/0.75=1/3$.
- **A normalização retira o conjunto vazio**: o que esta normalização retira é o 0,25 do conjunto vazio; é a normalização da probabilidade pontual que reparte o termo do conjunto completo pelas classes.
- **Parâmetros treináveis**: $\alpha_i$, $\gamma_i$, $v_i$ e $u_{ik}$ podem todos servir de parâmetros do modelo, aprendidos a partir das amostras por treino; esta página demonstra apenas o cálculo direto com parâmetros dados; na posição 12 os apoios dos dois protótipos são $2^{-144}$ e $2^{-100}$, e a massa do conjunto completo com quatro casas decimais é 1.
- **Sem etiquetas**: o ECM dá a cada subconjunto não vazio $A$ um ponto representativo $\bar v_A$; no ponto médio o ponto representativo do agregado composto cai exatamente em 1, o custo é zero e toda a massa vai para $\{甲,乙\}$.

!!! important "Fórmula central"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### Limites e custos

- **A forma é uma escolha de conceção**: a forma exponencial gaussiana é uma escolha de conceção; a escala de distância e o número de vizinhos escolhem-se a partir do conjunto de treino; em 10.1.1, quando o ponto de consulta passa para 4, os vizinhos passam a 5 e 2, e a massa da classe 乙 é 0,53125 (0,5312 com quatro casas).
- **Outras três convenções**: $\alpha$, $\beta$ e $\delta$ do ECM são fixados previamente; $\beta>1$ controla o grau de dispersão da massa e $\delta$ determina a ordem de grandeza do custo de valores atípicos.
- **A divisão igual é uma convenção**: repartir igualmente a massa pelos termos de custo zero é uma convenção do algoritmo; o número e a ordem das colunas de saída não coincidem entre as duas secções, pelo que é preciso verificar o número de classes antes de comparar.
- **São necessárias etiquetas conhecidas**: a camada de protótipos precisa primeiro de etiquetas conhecidas para escrever $u_{ik}$; sem etiquetas, usa-se o ECM (10.2).

!!! warning "Erros comuns"
    A probabilidade pontual normaliza primeiro para 1 as semelhanças dos vizinhos, pelo que o apoio de 0,5 de cada lado do ponto médio dá o mesmo conjunto de números que não saber nada; ao excluir o conjunto vazio, o que se retira é aquele 0,25.

## 10.1  Obter evidência a partir dos vizinhos {#_1}

A probabilidade pontual reduz primeiro a distância a um número e depois normaliza-a para 1, perdendo neste passo tanto a força do apoio como a ignorância restante; para as conservar, cada vizinho tem de fornecer apenas parte do apoio e o resto é registado no conjunto completo. Denœux apresentou em 1995 um método de classificação por vizinhos mais próximos. Cada vizinho etiquetado escolhido fornece apoio finito à sua própria classe, e o apoio é em geral mais fraco quanto mais longe está o vizinho do ponto de consulta. A massa restante fica no conjunto completo. Combinando vários desses apoios, vê-se quanto há de evidência a favor das classes e de ignorância conservada; aqui trata-se cada vizinho (ou protótipo) como fonte independente e combina-se pela regra de conjunção da unidade 4; se partilharem registos de treino ou um extrator de características, a dependência tem de ser tratada à parte. Substituindo os vizinhos por pontos representativos treináveis, a posição dos protótipos, a fiabilidade e os graus de pertença às classes podem tornar-se parâmetros do modelo. [Artigo original dos vizinhos mais próximos](https://doi.org/10.1109/21.376493) · [Rede de protótipos](https://doi.org/10.1109/3468.833094)

Seja $x$ a entrada das características, $v_i$ a posição do protótipo, $\alpha_i\in[0,1]$ o apoio máximo e $\gamma_i\ge0$ a intensidade do decaimento com a distância. A camada de protótipos do DSTZ calcula

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

Seja $u_{ik}$ o grau de pertença do protótipo $i$ à classe $k$, com soma 1 sobre as classes. Uma única classe recebe $s_i u_{ik}$ e o conjunto completo recebe $1-s_i$. Tome-se 1 como apoio máximo dos dois lados e $\ln 2$ como intensidade de decaimento. No ponto médio a distância aos dois lados é 1, por isso cada protótipo dá metade da massa à sua classe.

[![The two prototype support curves meet at position 1 with support 0.5 each.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

As três colunas de saída são, por ordem, 甲, 乙 e o conjunto completo. No ponto médio, cada uma das duas evidências tem dois elementos focais de massa 0,5. A interseção par a par dá o conjunto vazio, 甲, 乙 e o conjunto completo, com massa 0,25 cada um. Depois de excluir o conjunto vazio, cada termo tem massa $0.25/0.75=1/3$. Na posição 12, os apoios dos dois protótipos são $2^{-144}$ e $2^{-100}$, e a massa do conjunto completo com quatro casas decimais é 1. Aqui os protótipos são dados; para reproduzir uma experiência de classificação por vizinhos mais próximos, ainda é preciso escolher os vizinhos a partir do conjunto de treino, estimar a escala de distância e escolher o número de vizinhos.

### 10.1.1  O ponto de consulta escolhe os vizinhos {#knn}

Coloque-se um terceiro ponto de treino em 5, com etiqueta 乙. Com o ponto de consulta em 1, os dois pontos de treino mais próximos continuam a ser 0 e 2. Ao deslocá-lo para a direita até 4, os vizinhos passam a ser 5 e 2. Mantendo o decaimento com a distância anterior, combine-se em cada caso apenas os dois apoios simples selecionados.

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

Com o ponto de consulta em 4, as distâncias aos dois vizinhos da classe 乙 são 1 e 2, e os apoios são $2^{-1}=0.5$ e $2^{-4}=1/16$. Entre ambos não há conflito, a massa do conjunto completo é $(1-0.5)(1-1/16)=0.46875$ e por isso a massa de 乙 é 0,53125. A votação por maioria registra apenas que os dois votos pertencem a 乙, enquanto o decaimento com a distância reflete também a maior ou menor proximidade dos dois vizinhos ao ponto de consulta. [Capítulo 29 da antologia](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2  Tomar também os conjuntos de agregados como candidatos {#_2}

A camada de protótipos da secção anterior precisa primeiro de uma etiqueta conhecida para escrever $u_{ik}$; sem etiquetas, este passo não tem por onde começar e só resta tratar «a que agregados pertence este ponto» como um conjunto por determinar. O evidential c-means (ECM) de Masson e Denœux atribui a cada amostra uma massa sobre subconjuntos de agregados, designada em conjunto por **partição credal** (credal partition). Para cada subconjunto não vazio $A$, o ponto representativo $\bar v_A$ é a média dos centros dos agregados que o compõem. Usa-se $\alpha$ para penalizar conjuntos demasiado grandes, $\beta>1$ para controlar o grau de dispersão da massa e $\delta$ como a distância correspondente ao custo de valor atípico. Para uma amostra, a contribuição na função objetivo é

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

O ECM atualiza alternadamente as massas das amostras e os centros dos agregados. Com os centros fixos, a massa de cada amostra sobre cada subconjunto do conjunto de partes completo (incluindo o conjunto vazio) é não negativa e soma 1; a massa do conjunto vazio representa o grau de valor atípico. Se todos os coeficientes de custo $c_A$ forem positivos, minimizar $\sum_A c_A m_x(A)^\beta$ exige que $c_A m_x(A)^{\beta-1}$ seja igual para todos os $A$, e portanto a massa é proporcional a $c_A^{-1/(\beta-1)}$. Se existirem termos de custo zero, o programa reparte a massa igualmente entre esses termos.

Tomem-se as amostras 0, 1 e 2, com centros iniciais em 0 e 2. Os parâmetros por omissão são $\alpha=1,\beta=2,\delta=10$. Para o ponto médio 1, pela ordem conjunto vazio, 甲, 乙, 甲乙, os quatro coeficientes de custo são 100, 1, 1 e 0; o centro do agregado composto é $(0+2)/2=1$, o seu coeficiente de custo é $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$ e só ele tem custo zero.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

No mesmo ponto médio, a camada de protótipos deixa um terço da massa no conjunto completo, enquanto o ECM atribui massa 1 a $\{甲,乙\}$; com dois agregados, este conjunto é ao mesmo tempo o conjunto completo do referencial dos agregados. A camada de protótipos combina o apoio dado por dois pontos representativos etiquetados, enquanto o ECM compara as distâncias entre os pontos representativos de cada subconjunto e a amostra. O conjunto vazio do ECM suporta ainda o custo de valor atípico, cuja origem é diferente da interseção vazia de dois sensores. [Artigo original do ECM](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3  Variante  Aumentar com um agregado distante {#_3}

As duas secções anteriores dispõem cada uma as colunas de saída segundo o referencial de discernimento: a camada de protótipos lista apenas as classes singulares e o conjunto completo, enquanto o ECM lista o conjunto vazio e todos os subconjuntos não vazios; ao comparar as duas saídas sobre os mesmos dados, o número e a ordem das colunas não coincidem. Se um terceiro agregado 丙 estiver muito longe do ponto médio, consegue o modelo atribuir massa apenas ao conjunto formado por 甲 e 乙?

**Resposta.** Com três agregados, o ECM sobre o conjunto de partes completo tem 8 colunas, mas ainda pode atribuir massa especificamente a {甲,乙}, excluindo 丙. Nesse caso a camada de protótipos tem apenas 4 colunas, e a última inclui simultaneamente 甲, 乙 e 丙. Essas 4 colunas representam, por ordem, 甲, 乙, 丙 e o conjunto completo. O vetor do conjunto de partes de um referencial binário também tem 4 colunas, mas a primeira é o conjunto vazio. É preciso verificar o número de classes e a ordem das colunas antes de ler.

Siga a [utilização da camada de protótipos](../functions/enn.md#usage-dstz.enn.prototype_masses) até ao código-fonte da API de [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) e observe as duas variáveis internas `single` e `whole`. Veja depois, no código-fonte da API de [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans), o custo dos subconjuntos e o ramo de distância nula. Se só tiver distâncias aos pares, pode conhecer outra construção em [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) e [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011).

O treino consegue fixar parâmetros como o apoio máximo, o decaimento, a posição dos protótipos e os graus de pertença; a forma exponencial gaussiana e a função de custo do ECM são escolhas de conceção, e a escala de distância, o número de vizinhos e os parâmetros $\alpha$, $\beta$ e $\delta$ do ECM têm de ser reselecionados segundo os dados. Na camada de protótipos cada parâmetro corresponde a uma quantidade identificável; a entrada do capítulo seguinte, no entanto, vem da rede, e para saber se os valores que ela produz podem servir de evidência e até que ponto a sustentam é preciso outro meio de verificação.

## 10.4  Recursos relacionados {#resources}

A [lição 11 da BFTA 2025 · Aprendizagem automática evidencial](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza notas públicas. Compare os métodos dos vizinhos e dos protótipos e encontre a massa que passa para o conjunto completo quando a distância aumenta.

## 10.5  Referências (References) {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, T. Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[Unidade seguinte  Aprendizagem profunda evidencial](deep.md) · [Percurso de aprendizagem](index.md)
