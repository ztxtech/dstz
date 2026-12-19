# 7　Possibilidade, verosimilhança e contagem

!!! abstract "Pontos essenciais deste capítulo"
    - **Problema**: dada uma coluna de verosimilhanças de pontos isolados 1, 0.6, 0.2, é possível recuperar a tabela de massas que a produziu?
    - **Orientação**: porque é que somar verosimilhanças de pontos isolados conta em dobro? Para eliminar a duplicação, que relação têm de satisfazer os elementos focais? Uma vez aninhados, qual dos números determina a verosimilhança de um acontecimento não vazio? E que convenção se adota para o conjunto vazio?
    - **Método**: tomar o máximo sobre elementos focais aninhados; numa descrição difusa, tomar primeiro o máximo em cada explicação e depois ponderar pela probabilidade da explicação; há ainda construções por produto e por contagem (7.1 a 7.4).
    - **Limites**: quando o suporte se reparte por elementos focais cruzados, o contorno fornece apenas um intervalo.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Possibilidade, verosimilhança e contagem))
    7.1 Elementos focais aninhados
      Funções de crença consoantes
      Tomar o máximo
      Recuperação por diferenças decrescentes
    7.2 Conjuntos difusos aleatórios
      Tomar o máximo em cada explicação e ponderar pela probabilidade
      Conservar os graus de pertença
    7.3 Bayes generalizada
      Construção por produto
      Massa do conjunto vazio
    7.4 Contagem de amostras
      Força do prior s
      Intervalo de previsão
```

### Retomada das unidades anteriores

As unidades 1 a 6 trabalham sobretudo com uma tabela de massas já dada (e respetivas variantes: mundo aberto, números D e massas complexas), ou com elementos focais e massas resumidos a partir de registos através de uma aplicação multivaluada. Para consultar um acontecimento, somam-se as massas dos elementos focais inteiramente contidos no acontecimento para obter o limite inferior $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$, e somam-se as massas dos elementos focais que intersectam o acontecimento para obter o limite superior $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$. O registo de precipitação da unidade 1 atribui massas 0.42, 0.18 e 0.40 a $\{雨\}$, $\{晴\}$ e $\{雨,晴\}$, pelo que $\operatorname{Bel}(雨)=0.42$ e $\operatorname{Pl}(雨)=0.82$. A unidade 2 usa a inversão para recuperar toda a tabela de massas a partir dos limites, a unidade 4 combina duas tabelas pela interseção, e o BetP da unidade 6 reparte por igual a massa de cada elemento focal não vazio pelos átomos que contém e divide depois pelo total não vazio.

Todas as operações anteriores recebem como entrada uma tabela de massas completa. Na prática, a entrada é muitas vezes apenas a verosimilhança de ponto isolado $\pi(x)=\operatorname{Pl}(\{x\})$, que soma as massas de todos os elementos focais que contêm $x$ sem registar em que elemento focal cada massa cai; a mesma coluna de valores de pontos isolados 1, 0.6, 0.2 pode combinar-se com infinitas tabelas de massas. As tabelas aninhada, cruzada e de produto seguintes atribuem a $\{b,c\}$ verosimilhanças 0.6, 0.8 e 0.68, pelo que recuperar a tabela de massas a partir do contorno carece de condições suficientes. Também não estava definido como obter valores de pontos isolados a partir de verosimilhanças estatísticas, descrições difusas ou contagens de amostras.

### Limitações até este ponto

- **Operações apenas sobre tabelas**: o Bel e o Pl das unidades 1 a 6 somam sobre uma tabela; com apenas o contorno não há entrada, e o contorno não basta para determinar essa tabela.
- **Contagem dupla**: o contorno não registra em que elemento focal cai a massa; somar 0.6 e 0.2 dá 0.8, enquanto a tabela aninhada dá apenas 0.6; a soma não tem autocorreção estrutural.
- **Origem indeterminada**: uma verosimilhança estatística pode ser multiplicada por qualquer número positivo (7.3); a contagem determina apenas um intervalo (7.4); uma descrição difusa dá uma linha de graus de pertença em cada explicação (7.2).

### Intuições desta unidade

- **O aninhamento elimina a duplicação**: quando cada elemento focal contém o anterior, $\operatorname{Pl}(A)$ é igual ao maior valor de ponto isolado em $A$ (secção 7.1).
- **Algoritmo de recuperação**: ordenar os valores de pontos isolados por ordem decrescente e subtrair consecutivamente; cada diferença é a massa do conjunto formado pelos primeiros $i$ átomos, acrescentando um zero após o último termo.
- **Porque se toma o máximo**: no caso aninhado, escolha-se um átomo $x$ no menor elemento focal que intersecta $A$; a partir daí todos os elementos focais que intersectam $A$ contêm $x$, logo $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$.
- **Descrições difusas**: primeiro tomar o grau de pertença máximo dentro de cada explicação, depois somar ponderando pela probabilidade de cada explicação; o que se soma é o máximo em cada explicação (secção 7.2).
- **Medida de necessidade**: $N(A)=1-\Pi(A^c)$, calculada a partir do complemento.

!!! important "Fórmula central"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    Aplica-se a funções de crença aninhadas (consoantes) (7.1); o Pl de um conjunto difuso aleatório pondera o grau de pertença máximo em cada explicação pela probabilidade da explicação (7.2).

### Limites e custos

- **A consonância é um pré-requisito**: a mesma coluna 1, 0.6, 0.2 pode combinar-se com infinitas tabelas; por exemplo, as tabelas aninhada, cruzada e de produto seguintes dão a $\{b,c\}$ verosimilhanças 0.6, 0.8 e 0.68, que ficam apenas entre 0.6 e 0.8: o limite inferior vem de $\max(0.6,0.2)=0.6$, e o limite superior da subaditividade $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ (7.1, 7.3).
- **Elementos focais difusos**: em cada explicação, tomar primeiro o grau de pertença máximo e depois ponderar pela probabilidade da explicação; na interseção por produto conservam-se ainda os graus de pertença originais (secção 7.2).
- **Bayes generalizada**: a seleção de cada hipótese é mutuamente independente, e a entrada tem de ser probabilidades; uma densidade contínua pode exceder 1, pelo que se fixa primeiro o acontecimento observado e se calculam probabilidades condicionais (7.3).
- **Construção por contagem**: é preciso dar a força do prior $s$; o intervalo varia com $s$ (7.4).
- **O que vem a seguir**: este capítulo trata apenas evidência sobre uma única variável (quadro de discernimento); a forma de organizar tabelas de massas quando vários atributos têm pesos e fiabilidade de fontes diferentes fica para a unidade 8.

!!! warning "Armadilhas frequentes"
    Somar os valores de pontos isolados 0.6 e 0.2 de b e c dá 0.8, enquanto a tabela aninhada dá apenas 0.6; os 0.2 que faltam são o conjunto completo contado duas vezes.

## 7.1　Elementos focais aninhados e possibilidade {#_1}

Somar valores de pontos isolados conta em dobro os elementos focais que contêm vários átomos; para eliminar essa duplicação, é preciso limitar primeiro as relações de inclusão entre elementos focais. Sejam os três elementos focais não vazios {a}, {a,b} e {a,b,c} por esta ordem. Cada conjunto contém o anterior; tal função de crença chama-se função de crença consoante (consonant belief function). Escreva-se $\pi(x)=\operatorname{Pl}(\{x\})$. Neste quadro finito normalizado, a verosimilhança de qualquer acontecimento não vazio $A$ é igual ao maior valor de ponto isolado em $A$, e a crença obtém-se pelo complemento. Adote-se $\Pi(\varnothing)=0$ por convenção, pelo que $N(\Omega)=1$.

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

Aqui $\Pi$ chama-se medida de possibilidade e $N$ medida de necessidade. Se $A\ne\varnothing$ mas todos os valores de pontos isolados em $A$ forem nulos, então $\Pi(A)=0$; para $A=\varnothing$, $\Pi(\varnothing)=0$ por convenção. Porque é que se pode tomar o máximo? Ordene-se os elementos focais aninhados por ordem crescente de inclusão, encontre-se o primeiro elemento focal que intersecta $A$ e escolha-se qualquer átomo $x$ na interseção. Todos os elementos focais a partir desse (incluindo-o) contêm $x$, pelo que os elementos focais que intersectam $A$ são exatamente os que contêm $x$; por um lado, a soma das suas massas é $\operatorname{Pl}(A)$, por outro, a soma das massas dos elementos focais que contêm $x$ é $\pi(x)$, logo $\Pi(A)=\pi(x)$. Como $x\in A$ e, para qualquer $y\in A$, $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$, tem-se $\pi(x)=\max_{y\in A}\pi(y)$.

Este exemplo usa a coluna de valores de pontos isolados do início do capítulo: $\pi(a)=1$, $\pi(b)=0.6$, $\pi(c)=0.2$. Só o conjunto completo contém c, pelo que o conjunto completo tem massa 0.2. Os elementos focais que contêm b incluem também $\{a,b\}$, cuja massa é $0.6-0.2=0.4$. Os elementos focais que contêm a incluem ainda $\{a,b\}$ e o conjunto completo, pelo que $\{a\}$ tem massa $1-0.6=0.4$. Em geral, ordene-se os valores de pontos isolados por ordem decrescente e subtraia-se o valor seguinte ao $i$-ésimo valor; a diferença é a massa do conjunto formado pelos primeiros $i$ átomos. Acrescenta-se zero após o último termo; quando valores adjacentes são iguais, a diferença é zero. [Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois e Prade, capítulo 14 da coletânea](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Column heights give plausibilities 1, 0.6 and 0.2. The three layers have masses 0.4, 0.4 and 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

Na horizontal, cada cor representa um elemento focal e a espessura da faixa representa a massa. Na vertical, somam-se as espessuras das faixas que passam pela mesma coluna para obter o Pl desse átomo.

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

Somar as verosimilhanças de pontos isolados de b e c conta em dobro os elementos focais que contêm ambos. Na primeira evidência, o conjunto completo é contado duas vezes, pelo que a verosimilhança da união é $0.6+0.2-0.2=0.6$. Na segunda evidência, nenhum elemento focal contém b e c ao mesmo tempo, pelo que a verosimilhança da união é $0.6+0.2=0.8$. O contorno de pontos isolados não permite dizer quanta massa foi contada em dobro.

## 7.2　Uma descrição difusa tem duas leituras {#random-fuzzy}

A regra do máximo exige elementos focais aninhados, mas uma descrição difusa dá uma linha inteira de graus de pertença em cada explicação, sem elementos focais já prontos. Um registo antigo conserva apenas as palavras «perto do ponto de partida». O percurso pode começar em a ou em c, e cada uma das duas explicações tem probabilidade um meio. Pela ordem a, b, c, os graus de «perto» nas duas explicações são $(1,0.6,0.2)$ e $(0.2,0.6,1)$. Aqui 0.5 descreve qual explicação é escolhida ao acaso, e 0.6 descreve o grau de pertença de b em «perto».

O modelo de conjuntos difusos aleatórios de Denœux atribui uma massa $m_i$ a cada elemento focal difuso $F_i$. Para um acontecimento ordinário não vazio $A$, toma-se primeiro o grau de pertença máximo dentro de cada explicação e depois pondera-se pela probabilidade da explicação. [Original v2, Eq. (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

Tome-se $A=\{a,c\}$. Em qualquer das duas explicações há um extremo que corresponde inteiramente à descrição. Se primeiro se calcular a média ponto a ponto dos graus de pertença e só depois o máximo nos extremos, quanto é que o resultado se afasta?

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

As duas explicações atingem o máximo 1 em a e em c, respetivamente. Calcular primeiro a média ponto a ponto faz descer ambos os extremos para 0.6, uma diferença de 0.4 em relação ao 1.0 obtido tomando o máximo diretamente. Ordene-se cada linha por ordem decrescente de pertença (a segunda linha é c:1.0, b:0.6, a:0.2), construam-se massas aninhadas a partir das diferenças de altura adjacentes, multiplique-se cada uma por 0.5 e juntem-se os conjuntos iguais para obter `mixture`. Destes, só os dois pontos isolados $\{a\}$ e $\{c\}$ estão contidos no acontecimento $A$, pelo que $\operatorname{Bel}(A)=0.2+0.2=0.4$. Os cinco elementos focais intersectam $A$, pelo que $\operatorname{Pl}(A)=1$. Esta transformação conserva o Bel e o Pl para acontecimentos ordinários: em geral, $\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$; neste exemplo $1-\max_{x\notin A}F_i(x)$ vale $0.4$ nas duas explicações, e multiplicando cada um por 0.5 e somando obtém-se $0.4$. Se a seguir se combinar os dois elementos focais difusos por interseção de produto, é preciso conservar ainda os graus de pertença originais. Experimente multiplicar ponto a ponto as duas linhas: o resultado é $(0.2,0.36,0.2)$. A Eq. (48) do original usa o máximo 0.36 para ajustar o peso deste par de elementos focais. Compare com a [combinação de Monte Carlo](https://doi.org/10.1007/978-3-032-41960-6_3) e pense porque é que verificar apenas se a interseção é não vazia perde informação.

## 7.3　Como gerar conjuntos a partir de verosimilhanças {#_2}

As diferenças permitem recuperar massas a partir de um contorno aninhado, mas o contorno em si pode ser apenas o suporte relativo de cada hipótese, caso em que nem sequer existem conjuntos. Uma verosimilhança estatística $L(x)$ exprime o suporte relativo para observar estes dados em cada hipótese e admite habitualmente multiplicação por um fator positivo comum. Quando a verosimilhança máxima é positiva, dividir pelo máximo permite construir elementos focais aninhados com as diferenças de altura anteriores. Um outro modelo parte da probabilidade de observação condicional $p_x$ de cada hipótese e usa a construção de Bayes generalizada de Smets. Neste modelo, a entrada de cada hipótese no conjunto aleatório é mutuamente independente. Para que o resultado seja exatamente $B$, todas as hipóteses dentro do conjunto têm de ser selecionadas e todas as hipóteses fora dele têm de ser rejeitadas.

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

Por exemplo, a massa de selecionar exatamente a e b é $1\times0.6\times(1-0.2)=0.48$. A probabilidade de pelo menos um de b ou c ser selecionado é $1-(1-0.6)(1-0.2)=0.68$. As construções aninhada, cruzada e de produto têm exatamente o mesmo contorno de pontos isolados, mas atribuem a {b,c} um Pl de 0.6, 0.8 e 0.68. Na interpretação de verosimilhança, dividir ao meio os três valores de entrada e normalizar depois pelo máximo mantém o contorno $(1,0.6,0.2)$; no modelo de produto, porém, $p_x$ é já a probabilidade de seleção. Com $(0.5,0.3,0.1)$, a probabilidade de todas as três hipóteses serem excluídas é $0.5\times0.7\times0.9=0.315$, que é a massa que fica no conjunto vazio. Introduzir $(1,0.6,0.2)$ diretamente no modelo de produto dá massa 0 no conjunto vazio. A entrada tem de ter uma escala numérica definida: integre primeiro a densidade contínua no acontecimento de observação escolhido para obter probabilidades condicionais, em vez de tratar os valores de densidade diretamente como $p_x$. [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Conjuntos difusos aleatórios e inferência estatística de Denœux](https://arxiv.org/abs/2004.11638)

## 7.4　Quando só há contagens de amostras {#_3}

As construções anteriores exigem que os valores de pontos isolados já sejam dados; com apenas contagens de amostras, esses valores só podem ser determinados até um intervalo. Tiraram-se duas bolas com reposição de um saco, e ambas são vermelhas. Sabe-se que o saco admite bolas vermelhas e azuis. O modelo de Dirichlet impreciso de Walley deixa variar as proporções das classes no prior sobre o simplex, com uma força de prior fixa $s$. Seja $n$ o número de observações, das quais $n_r$ são vermelhas; distribua-se a força $s$ como $st$ para as vermelhas e $s(1-t)$ para as azuis, onde $t\in[0,1]$ é a proporção de vermelhas no prior. A média preditiva a posteriori é então $(n_r+st)/(n+s)$. Ao variar $t$ de 0 a 1, a probabilidade preditiva de tirar uma bola vermelha à vez seguinte varia em

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

Aqui a força $s$ reparte-se pelas forças de prior das classes vermelha e azul (vermelhas $st$, azuis $s(1-t)$), pelo que a média preditiva a posteriori é $(n_r+st)/(n+s)$; ao variar $t$ de 0 a 1 obtêm-se os limites inferior e superior acima. Neste exemplo, $2/(2+2)=0.5$ vai para o ponto isolado vermelho e os 0.5 restantes ficam no conjunto completo. Ao calcular o BetP, a bola vermelha recebe ainda metade da massa do conjunto completo, o que dá 0.75.

**Variante.** Que acontece se se retirar a bola azul de contagem zero? Retirar a azul equivale a alterar o quadro: só resta um átomo, a proporção do prior só pode ser 1, e o intervalo encolhe para $[1,1]$; é manter a classe de contagem zero que preserva a incerteza $[0.5,1]$. O BetP inverso de `inverse_pignistic` ordena primeiro as probabilidades por ordem decrescente e multiplica depois, na camada $k$, a diferença entre camadas adjacentes por $k$ para obter a massa $m(A_k)=k(p_k-p_{k+1})$ do conjunto dessa camada, onde $A_k$ é o conjunto dos $k$ átomos com maiores probabilidades e $p_{n+1}=0$; neste exemplo $m(\{红\})=1\times(0.75-0.25)=0.5$ e $m(\{红,蓝\})=2\times(0.25-0)=0.5$. Também se poderia atribuir 0.75 e 0.25 diretamente aos dois pontos isolados para obter o mesmo BetP, mas o Bel/Pl mudaria e o intervalo IDM já não se conservaria. Neste exemplo sabe-se que o saco pode conter bolas azuis, pelo que esse candidato deve continuar a ser conservado mesmo que nenhuma das duas extrações tenha mostrado azul. [Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois, Prade e Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

Compare o [exemplo de entrada com verosimilhança condicional](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes) com o [código-fonte de generalized_bayes](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) para ver como cada hipótese divide a tabela de candidatos em dois ramos. Compare depois como [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) e [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) determinam a massa do conjunto completo.

Sem impor a restrição de aninhamento (consonância), a mesma coluna 1, 0.6, 0.2 pode combinar-se com infinitas tabelas de massas; por exemplo, as tabelas aninhada, cruzada e de produto fazem com que as verosimilhanças de $\{b,c\}$ sejam 0.6, 0.8 e 0.68, respetivamente, pelo que o contorno conserva apenas o segmento de 0.6 a 0.8 e não determina unicamente a tabela.

## 7.5　Recursos relacionados {#resources}

A [lição 7 da BFTA 2025 · Conjuntos aleatórios e conjuntos difusos aleatórios](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza apontamentos públicos. Com as duas linhas de graus de pertença deste capítulo, calcule respetivamente o resultado de tomar primeiro o máximo e de calcular primeiro a média.

## 7.6　Referências {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[Próxima unidade　Avaliação com múltiplos atributos e base de regras](reasoning.md) · [Percurso de aprendizagem](index.md)
