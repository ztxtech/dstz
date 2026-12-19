---
title: Aprendizagem Profunda Evidencial (Evidential Deep Learning) e estimação de incerteza
description: Dois classificadores dão as mesmas probabilidades; como decidir qual tem evidência mais forte? Use o DSTZ para construir distribuições de Dirichlet a partir das saídas da rede e comparar funções de perda EDL, fusão multi-vista e regressão evidencial.
image: assets/dirichlet.png
---

# 11　Aprendizagem profunda evidencial

!!! abstract "Pontos-chave do capítulo"
    - **Problema**: a softmax depende apenas das diferenças dois a dois, pelo que o mesmo par `[0.5,0.5]` pode provir de ignorância total ou de muita evidência; o vetor de probabilidades não tem onde guardar a quantidade total de evidência.
    - **Perguntas orientadoras**: para reservar um total a cada classe, que ativação não negativa deve substituir a softmax na última camada? Como obter, a partir de saídas não negativas, um suporte por classe, uma massa indecisa e uma concentração total? Ao treinar com outra perda, a mesma média preditiva favorecerá concentrações maiores ou menores?
    - **Abordagem**: atribuir a cada classe uma evidência não negativa $e_k$, tomar $\alpha_k=e_k+1$ e $S=\sum_k\alpha_k$; então $b_k=e_k/S$ e $u=K/S$, com $K$ o número de classes.
    - **Limites**: tratar saídas não negativas como parâmetros de Dirichlet é uma escolha de modelação; o valor de $e_k$ é determinado pelo objetivo de treino, e outra perda implica outra calibração.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Aprendizagem profunda evidencial e incerteza))
    11.1 Distribuição de Dirichlet
      Saídas não negativas e repartição de massa
    11.2 Perda e calibração
      Erro quadrático
      Ordenação e calibração
    11.3-11.5 Fusão
      Conjunção de dois reconhecedores
      Aumento de evidência com duas vistas
      Mudar a regra muda o destino do conflito
    11.6 Elementos focais representáveis
      Limites para pontos isolados e conjunto completo
      Elementos focais de conjunto
    11.7 Duas variâncias na regressão
      Ruído de observação e variância da média
```

### Revisão das unidades anteriores

Até à unidade 10, a evidência foi escrita como tabelas de massa, com as massas ligadas a conjuntos de candidatos (elementos focais), e as operações fizeram-se sobre essas tabelas. A unidade 10 converteu a distância de um ponto de consulta $x$ a protótipos (pontos representativos) $v_i$ em suporte segundo $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$, onde $\alpha_i$ é o suporte máximo e $\gamma_i$ é a força de decaimento com a distância; a classe $k$ recebe $s_i u_{ik}$ segundo o grau de pertença $u_{ik}$ do protótipo nessa classe, e o restante $1-s_i$ fica no conjunto completo. Quando o ponto de consulta está em 1, o ponto médio entre 0 e 2, os dois protótipos dão 0,5 à sua própria classe e deixam 0,5 ao conjunto completo; intersetando par a par e excluindo o conjunto vazio como na unidade 4, A, B e o conjunto completo recebem cada um $0.25/0.75=1/3$. A unidade 5 coloca a massa das interseções vazias no conjunto vazio, no conjunto completo ou na união, ou reparte-a proporcionalmente pelos dois lados; o BetP da unidade 6 reparte depois por igual a massa de cada elemento focal não vazio pelos seus átomos (resultados únicos) e normaliza pelo total não vazio, por exemplo somando metade de 0,40 a 0,42 para obter 0,62.

Todas estas leituras pressupõem uma tabela de massa já escrita num quadro fixo; o suporte da unidade 10 é dado diretamente por uma função de distância, e cada parâmetro corresponde a uma grandeza identificável. A saída da última camada de uma rede, em contrapartida, é um vetor de probabilidades softmax cujas componentes somam 1; o mesmo par `[0.5,0.5]` pode provir de ignorância total ou de muita evidência, o vetor não tem onde guardar a quantidade total de evidência, e quando duas redes dão cada uma um vetor de probabilidades não existe uma operação conjuntiva pronta a usar.

### Limitações até aqui

- **Apenas respostas relativas entre classes**: a softmax devolve apenas proporções relativas, sem um termo total, pelo que não distingue ignorância total de muita evidência (os dois casos podem corresponder a $u=1$ e $u=0.1$).
- **A leitura da unidade 10 depende de protótipos**: a camada de protótipos obtém suporte da posição e do grau de pertença dos protótipos, pelo que não se aplica diretamente a uma rede que só devolve probabilidades softmax.
- **Sem escala comum para duas redes**: quando cada uma de duas redes fornece um vetor de probabilidades, `[0.5, 0.5]` não revela a força do suporte de cada uma, e não existe operação conjuntiva entre vetores de probabilidades; as secções 11.3 e 11.4 leem cada relatório como massas antes de os fundirem.

### Ideias desta unidade

- **Ponto de partida**: a secção 11.1 retira a softmax da última camada, usa uma ativação não negativa e produz um número não negativo $e_k$ por classe, tomando $\alpha_k=e_k+1$ e $S=\sum_k\alpha_k$ como parâmetros de Dirichlet.
- **Três grandezas a partir do mesmo conjunto de saídas**: $b_k=e_k/S$ regista o suporte relativo, $u=K/S$ regista o que ainda não foi comprometido e $S$ regista o total.
- **Repartir de volta pelas classes**: com taxa de base uniforme e concentração inicial 1, dividir por igual a massa do conjunto completo dá a média de Dirichlet: $b_k+u/K=(e_k+1)/S$.
- **Legível item a item**: $b_k$ e $u$ escrevem-se diretamente em Bel/Pl, as regras de conjunção aplicam-se como habitualmente e a massa de conflito também pode ser calculada.
- **Converter não altera a escala**: a softmax elimina a escala onde reside o total, e uma transformação que só depende das diferenças dois a dois não a pode recuperar.

!!! important "Fórmulas centrais"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### Limites e custos

- **Perda sobre dois conjuntos de evidência**: a secção 11.2 calcula a perda quadrática para as duas saídas de evidência $(0,0)$ e $(9,9)$ (ambas com probabilidades previstas `[0.5,0.5]`), obtendo 0,6667 e 0,5238.
- **Um $u$ menor ainda por determinar**: saber se um $u$ menor é mais fiável tem de ser verificado separadamente num conjunto de validação, por ordenação e calibração (secção 11.2).
- **Preferência do erro quadrático**: com a mesma média, a perda quadrática recompensa concentrações maiores; a regularização durante o treino, a função de ativação da evidência e a deslocação do conjunto de teste afetam todos o $u$ observado (secção 11.2).
- **Âmbito e treino**: quando a cabeça de classificação só aceita pontos isolados e o conjunto completo, não pode atribuir diretamente massa a $\{甲,乙\}$; se se exigirem as mesmas probabilidades previstas, a massa só pode ser repartida de volta pelos pontos isolados, o que aperta os limites inferior e superior dos pontos isolados (secção 11.6); com um extrator de características partilhado, o aumento precisa de suporte nos dados (secção 11.4).

!!! warning "Erros comuns"
    O mesmo par `[0.5,0.5]` pode provir de $u=1$ ou de $u=0.1$; antes de ordenar por $u$ para pedir revisão, confirme primeiro que a taxa de erro num conjunto de validação varia de facto com $u$.

## 11.1　Das saídas não negativas à distribuição de Dirichlet {#dirichlet}

Como um vetor de probabilidades não tem total, a última camada dispensa a softmax e usa uma ativação não negativa, como ReLU ou Softplus, devolvendo um número não negativo por classe. No modelo de classificação de Sensoy et al., a rede devolve um número não negativo $e_k$ para cada uma das $K$ classes. Aqui $K$ representa o número de classes. Com taxa de base uniforme e concentração inicial unitária, o parâmetro de Dirichlet de cada classe é $\alpha_k=e_k+1$, e a concentração total é $S=\sum_k\alpha_k$. A distribuição de Dirichlet descreve uma distribuição sobre todo o vetor de probabilidades das classes. A sua média é

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

Escrevendo a massa da classe isolada como $b_k=e_k/S$ e a massa do conjunto completo como $u=K/S$, dividir a massa do conjunto completo por igual dá exatamente a mesma média.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

As duas linhas de evidência de entrada são $(0,0)$ e $(9,9)$; somando uma concentração inicial unitária obtém-se $(1,1)$ e $(10,10)$. As concentrações totais das duas linhas são 2 e 20, pelo que as massas do conjunto completo são $2/2=1$ e $2/20=0.1$. O vetor de probabilidades da primeira linha está uniformemente distribuído ao longo do segmento de classificação binária, enquanto o da segunda se concentra perto do ponto médio. Ambos atribuem à classe A uma probabilidade prevista de 50%. Se só se dispuser de uma etiqueta de classe, pontuar estas duas previsões pela verosimilhança marginal $p(y\mid\alpha)=\alpha_y/S$ dá $1/2$ nas duas, pelo que as pontuações são iguais. Interpretar um $u$ menor como mais fiável ainda exige validação independente. [Sensoy, Kaplan e Kandemir 2018, equações (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) é uniforme. Beta(10, 10) concentra-se em torno da mesma média de 0,5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

O eixo horizontal mostra a probabilidade atribuída pelo modelo à classe A, e o eixo vertical mostra a densidade de probabilidade. Na classificação binária, a distribuição marginal da probabilidade da classe A é a distribuição Beta mostrada na figura.

### 11.1.1　Taxas de base na lógica subjetiva {#opinion}

Uma opinião binária escreve o suporte, a oposição e a massa indecisa como $(b,d,u)$, que somam 1. Se a parte indecisa for atribuída a A segundo a taxa de base $a$, a probabilidade projetada é $b+au$. Compare duas opiniões que, divididas por igual, atribuem ambas 0,5 a A. Se a taxa de base de A passar de 0,5 para 0,8, qual é a mais afetada? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

A variação da probabilidade projetada é $(0.8-0.5)u$. As massas indecisas das duas opiniões são 1 e 0,1, pelo que as variações são 0,3 e 0,03. Aqui fixam-se as opiniões e altera-se apenas a convenção de projeção. A chamada `edl.dirichlet` acima usa uma concentração inicial uniforme que soma 1 a cada classe ($\alpha_k=e_k+1$).

## 11.2　O que acontece se mudarmos a perda? {#loss}

A secção 11.1 interpreta $u$ como o grau de evidência insuficiente, mas o valor de $e_k$ é determinado pelo objetivo de treino, e outra perda dá outra calibração; por isso comparamos com outra função objetivo. Suponha que a classe verdadeira é A, com vetor de etiquetas $y=(1,0)$. Ao tomar o erro quadrático esperado da probabilidade prevista, a contribuição de cada classe inclui o quadrado do desvio da média e a variância de Dirichlet. Escreva $\mu_k=\alpha_k/S$.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

Os primeiros termos das duas previsões são ambos 0,5, e os segundos termos são $0.5/3$ e $0.5/21$. Aqui usa-se `mse`, com a regularização KL desativada.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

Com a mesma média, este objetivo recompensa concentrações maiores. A regularização adicionada durante o treino, a escolha da função de ativação da evidência e a deslocação do conjunto de teste podem todos afetar o $u$ observado. Para verificar se consegue identificar erros, fixe o conjunto de treino e o modelo, ordene por $u$ do mais baixo para o mais alto, represente a proporção de amostras retidas face à taxa de erro num conjunto de validação e compare com a ordenação pela probabilidade prevista máxima, do mais alto para o mais baixo. A calibração de probabilidades exige uma verificação separada da exatidão dentro do mesmo intervalo de probabilidade. [Análise de Shen et al. sobre EDL](https://arxiv.org/abs/2402.06160) · [Análise de Juergens et al. sobre perdas de segunda ordem](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　Como dois reconhecedores produzem um único juízo {#classifiers}

Com a evidência de um único modelo em mãos, os dois relatórios ainda têm de ser fundidos num só, e não existe operação conjuntiva entre vetores de probabilidades. [O capítulo 27 das obras escolhidas](https://doi.org/10.1007/978-3-540-44792-4_27) discute a combinação de classificadores no reconhecimento de caracteres. Suponha que ambos os reconhecedores leem o caractere A, e que os dois relatórios são representados por funções de suporte simples com suporte 0,8 e 0,6. Se as fontes forem independentes, ambos os relatórios deixam uma massa de conjunto completo de $0.2\times0.4=0.08$. As outras três interseções são todas A, pelo que a massa de A é $1-0.08=0.92$.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

Se os dois reconhecedores partilharem o mesmo resultado de pré-processamento, uma única mancha pode fazê-los falhar ao mesmo tempo. Primeiro compare a frequência de erro conjunta com o produto das duas frequências de erro individuais em amostras com manchas, e depois julgue se a hipótese de independência é razoável. A secção seguinte usa um modelo multi-vista moderno que constrói as massas diretamente a partir das quantidades de evidência de cada vista.

## 11.4　Como fundir duas vistas {#tmc}

A interseção par a par também as pode combinar, mas o custo é um número de emparelhamentos que multiplica as contagens de elementos focais dos dois lados, pelo que, com muitas classes, tudo tem de ser enumerado. Se se conservarem apenas pontos isolados e o conjunto completo, a evidência fundida pode ser calculada diretamente em tensores. Sejam $e_k$ e $f_k$ as evidências da classe $k$ das duas vistas. A massa da classe isolada após a conjunção provém de três termos: “classe isolada com a mesma classe isolada”, “classe isolada com o conjunto completo” e “conjunto completo com classe isolada”. De $b_k=e_k/S$ e $u=K/S$ conclui-se que a quantidade de evidência se pode recuperar da razão de massas $K b_k/u$. Dividir a soma destes três termos pelo produto das massas dos dois conjuntos completos cancela o fator de normalização. Multiplicando pelo número de classes obtém-se

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

Quando as duas vistas suportam A e B, respetivamente, o termo cruzado $e_k f_k/K$ é nulo para as duas classes, e a evidência fundida é $(2,2)$. A última linha repete a mesma vista como entrada, e a evidência de A sobe para $2+2+2\times2/2=6$. Se as duas vistas partilharem um extrator de características, é preciso verificar se este aumento tem base nos dados. Uma vista duplicada pode servir de controlo para comparar o ganho trazido por uma segunda vista genuína. [TMC de Han et al.](https://arxiv.org/abs/2102.02051) · [Dados e implementação do treino de seis vistas](../learning.md)

### 11.4.1　O que se perde se durante o treino se olhar apenas para o resultado da fusão? {#joint-loss}

As duas opiniões acima suportam A e B, respetivamente. Somando 1 a cada um dos vetores de evidência $[2,0]$ e $[0,2]$ da secção anterior, obtêm-se os vetores de concentração $\alpha=[3,1]$ e $[1,3]$ para as duas vistas; somando 1 à evidência fundida $[2,2]$ obtém-se $\alpha=[3,3]$. Suponha que o valor verdadeiro é A e, seguindo [Han et al., equações (8)–(11)](https://arxiv.org/abs/2102.02051v1), desative temporariamente a regularização KL. A perda de cada opinião é $\psi(S)-\psi(\alpha_{\text{A}})$. Para parâmetros inteiros positivos, usando $\psi(i+1)-\psi(i)=1/i$, basta somar os recíprocos de $\alpha_{\text{A}}$ até $S-1$.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

Olhando apenas para a perda de fusão 0,7833, não se consegue dizer qual vista atribuiu evidência à classe errada. O treino conjunto inclui as três perdas, e a segunda vista é a que mais contribui. Em [exemplo de treino multi-vista](../learning.md), `multiview_loss` volta a adicionar a regularização KL.

## 11.5　Mudar a regra de fusão altera a probabilidade de classificação? {#view-conflict}

Mudar a regra de fusão altera o destino da massa de conflito, mas a probabilidade de decisão após dividir por igual o conjunto completo pode não reagir a isso. Volte às duas vistas com opiniões opostas. Cada vista atribui metade da sua massa à classe que suporta e deixa a outra metade no conjunto completo. Dos quatro pares de interseções, um é vazio, pelo que a massa de conflito é 0,25. Se usarmos a regra de Yager e transferirmos esta parte para o conjunto completo, observemos as saídas dos dois modelos.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

A regra de Dempster divide cada uma das três massas não vazias por 0,75, dando massa do conjunto completo $0.25/0.75=1/3$. A regra de Yager adiciona o conflito ao conjunto completo, dando massa $0.25+0.25=0.5$. Em ambos os resultados as massas de A e B são simétricas e, depois de dividir por igual a massa do conjunto completo, a probabilidade de decisão de A é 0,5 nos dois casos. Se o sistema pedir revisão humana quando a massa do conjunto completo excede 0,4, só o segundo resultado vai para revisão. Este limiar é uma hipótese do exercício. Volte às [regras de combinação da unidade 5](conflict.md) e descubra para onde foi o conflito de 0,25 em cada caso.

## 11.6　Na classificação em três classes, pode a rede expressar sozinha “A ou B”? {#power-set}

Com uma evidência por classe mais o conjunto completo, os únicos lugares onde colocar massa são pontos isolados e o conjunto completo; atribuir massa a “A ou B” exige permitir elementos focais que não sejam pontos isolados. Com C como terceira classe, suponha que se quer dar 0,6 de massa a “A ou B” e deixar os restantes 0,4 no conjunto completo. Se passarmos a uma cabeça de classificação que só permite classes isoladas e o conjunto completo, conseguimos preservar os limites superior e inferior originais mantendo as probabilidades previstas?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

A segunda atribuição divide 0,6 por igual entre A e B, mantendo a massa do conjunto completo em 0,4. Invertendo $e_k=K b_k/u$ obtém-se uma quantidade de evidência de $3\times0.3/0.4=2.25$ para cada classe. A probabilidade de decisão de A continua a ser $0.3+0.4/3\approx0.4333$, mas o limite inferior de A sobe para 0,3 e o limite superior desce para $0.3+0.4=0.7$. Se conservarmos os três limites inferiores dos pontos isolados da primeira atribuição, as três massas dos pontos isolados da segunda têm de ser todas nulas, forçando toda a massa 1 para o conjunto completo, o que por sua vez empurra a probabilidade prevista de C para um terço. Esta contradição vem dos elementos focais permitidos na saída. Com este exemplo em mente, leia a Power-Set Network proposta por Zhou et al. na BELIEF 2026, verifique como o canal de classificação corresponde a elementos focais que podem intersetar-se e veja como os autores avaliam a triagem de incerteza. [Resumo e texto integral do artigo](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　Variante de regressão: pode uma única distribuição preditiva dividir-se em duas variâncias? {#regression}

Saídas contínuas não têm classes a que atribuir evidência, e a variância preditiva mistura o ruído de observação com a incerteza da média. No modelo gama-inversa normal, os parâmetros são, por ordem, a localização $\gamma$, o peso de precisão da média $\nu$, a forma $\alpha$ e a escala $\beta$. A distribuição preditiva é uma distribuição t de Student com $2\alpha$ graus de liberdade, localização $\gamma$ e escala ao quadrado $\beta(1+\nu)/(\nu\alpha)$. Tome-se $\gamma=0,\alpha=2$ e experimente-se dois pares diferentes de $\nu,\beta$.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**Solução.** Ambos os conjuntos de parâmetros têm 4 graus de liberdade e escala ao quadrado 1. Para $d>2$ graus de liberdade, a variância da distribuição t de Student é igual à escala ao quadrado multiplicada por $d/(d-2)$, pelo que a variância total é 2 nos dois casos. A decomposição na variância do ruído dos dados $\beta/(\alpha-1)$ e na variância da média $\beta/[\nu(\alpha-1)]$, no entanto, é diferente. Os dois conjuntos de parâmetros dão exatamente a mesma distribuição preditiva mas decomposições diferentes, mostrando que nem a distribuição preditiva isolada nem a verosimilhança da mesma observação determinam de forma única a decomposição da variância; são necessárias medições repetidas, alterações do tamanho da amostra de treino ou hipóteses adicionais. Para testar a divisão, podem fazer-se medições repetidas com uma entrada fixa e depois variar o número de amostras de treino para observar a resposta dos dois termos. [Amini et al. 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　Mesma distribuição preditiva, mesma perda de regressão? {#der-loss}

Use os mesmos dois conjuntos de parâmetros. As densidades preditivas são idênticas, pelo que as suas verosimilhanças logarítmicas negativas para a mesma observação também são iguais. [Amini et al., equações (8)–(10)](https://arxiv.org/abs/1910.02600v2) acrescentam ainda $\lambda |y-\gamma|(2\nu+\alpha)$. Tomando $\lambda=1$, veja se o termo de regularização os consegue distinguir.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

Quando a previsão acerta exatamente, as perdas dos dois conjuntos de parâmetros são iguais. Quando o desvio absoluto é 1, os termos de regularização são 4 e 8, e a perda total do segundo conjunto é superior em 4. Em [exemplo de treino de regressão](../learning.md), `regression_loss` compara as perdas totais com coeficiente de regularização 0 e 1.

A partir da [utilização das saídas de classificação](../functions/edl.md#usage-dstz.edl.dirichlet), aceda a [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss) e [fuse_views](../../api/edl.md#dstz.edl.fuse_views). Durante o treino, conserve os tensores do backend. `to_evidence` converte uma única amostra em números de vírgula flutuante do Python e é adequado para consultas após a inferência. Os dois termos de variância correspondentes aos parâmetros de regressão podem ser verificados em [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction).

Restam dois custos: a escala da evidência é definida pela perda e $u$ tem de ser verificado por ordenação e calibração num conjunto de validação; quando a cabeça de classificação só aceita pontos isolados e o conjunto completo, não pode representar diretamente “A ou B” e os limites superior e inferior dos pontos isolados apertam-se com as mesmas probabilidades previstas. O capítulo seguinte trata de medidas: como a dispersão da massa pelos rótulos dos elementos focais e o número de candidatos dentro de cada elemento focal se combinam num único número de incerteza.

## 11.8　Recursos relacionados {#resources}

Faça uma comparação com a [distribuição de Dirichlet do PyTorch](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet). Passe a `Dirichlet` um vetor de concentração e dez vezes esse vetor, e compare a `mean` e a `variance` dos dois objetos. Com a mesma média, qual dos conjuntos de amostras está mais concentrado?

## 11.9　Referências {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Próxima unidade: incerteza e quantidade de informação](information.md) · [Percurso de aprendizagem](index.md)
