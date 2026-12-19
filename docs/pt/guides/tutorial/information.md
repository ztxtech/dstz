---
title: Fórmula e cálculo em Python da entropia de Deng · Incerteza na teoria da evidência
description: Calcular a entropia de Shannon, a não especificidade de Hartley ponderada e a entropia de Deng para o mesmo conjunto de elementos focais, comparar como as três medidas encaram o tamanho do conjunto de candidatos e deduzir a distribuição de entropia máxima.
image: assets/entropy.png
---

# 12 Incerteza e quantidade de informação

!!! abstract "Pontos-chave do capítulo"
    - **Problema**: Quão incerta é uma função de massa, precisando de um número que cubra ao mesmo tempo a dispersão das etiquetas dos elementos focais e o número de candidatos dentro de cada elemento focal.
    - **Orientação**: A dispersão das etiquetas dos elementos focais e o número de candidatos dentro de um elemento focal, em que quantidade se escreve cada um? Para que um termo conte apenas a dispersão das etiquetas e o outro apenas o tamanho interno, o que deve entrar no logaritmo? Quando é que o número de estados internos se conta por subconjuntos e quando por permutações?
    - **Método**: $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$ soma os dois termos na mesma fórmula, com $g(A)$ indicado pelo utilizador.
    - **Fronteiras**: elementos focais não vazios, massas normalizadas, soma sobre elementos focais de massa positiva e logaritmo de base 2; o limite superior depende ainda da família de elementos focais.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Incerteza e quantidade de informação))
    12.1 Dois problemas aleatórios
      Dispersão das etiquetas H
      Tamanho interno N
    12.2 Número de estados internos
      Contagem de subconjuntos não vazios
      Permutações para acontecimentos ordenados
    12.3-12.4 Entropia máxima e limite superior
      Massa proporcional ao número de estados
      Limite varia com a família de elementos focais
    12.5 Variância e temperatura
      Variância da quantidade de informação
      Transformação de temperatura
    Fronteiras e custos
      Unificar a forma de contar
```

### Revisão das unidades anteriores

As primeiras onze unidades escrevem uma peça de evidência como uma função de massa $m$: a massa é repartida por vários conjuntos candidatos (elementos focais), e as massas dos elementos focais somam 1. Ao consultar o acontecimento $A$, somar as massas dos elementos focais totalmente contidos em $A$ dá o limite inferior $\operatorname{Bel}(A)$, e somar as massas dos elementos focais que intersectam $A$ dá o limite superior $\operatorname{Pl}(A)$ (unidade 1); o radar dá 0,6 à chuva e 0,4 ao conjunto completo, de onde se lêem o limite inferior 0,6 e o limite superior 1 para a chuva, enquanto a estação terrestre dá 0,3 ao céu limpo e 0,7 ao conjunto completo. A unidade 4 multiplica par a par os elementos focais dos dois relatórios e agrega por interseção; a massa cuja interseção é vazia regista-se como $K=0.6\times0.3=0.18$, e cada termo não vazio divide-se por $1-K=0.82$; das unidades 7 a 11 constroem-se depois tais tabelas a partir de verosimilhanças, regras, tabelas de relações, vizinhos mais próximos e saídas de rede.

Estas leituras liquídam apenas um acontecimento ou um par de entradas: os limites percorrem a tabela de subconjuntos por acontecimento, e a massa de conflito mede só a parte cuja interseção é vazia após o emparelhamento. Nenhuma delas é um número único para quão incerta é toda a peça de evidência. Quando a massa se dispersa por vários elementos focais, é mais difícil adivinhar qual deles a contém; quando a massa se concentra num elemento focal grande, é mais difícil adivinhar qual candidato lá dentro é o certo. Antes, nenhuma destas duas incertezas tinha definição própria nem havia forma de as escrever na mesma fórmula, e também não estava definido em quantos estados contar dentro de um elemento focal.

### Limitações do tratamento anterior

- **Leituras por acontecimento**: O radar dá 0,6 à chuva e 0,4 ao conjunto completo; com Bel/Pl da unidade 1 lê-se apenas o limite inferior 0,6 e o limite superior 1 para a chuva, e cada acontecimento lido obriga a percorrer a tabela de subconjuntos; depois de fundir com a estação terrestre na unidade 4, a massa do conjunto vazio é 0,18. Nenhuma destas é uma leitura da incerteza de toda a peça de evidência.
- **Dois termos em sentidos opostos**: Quando toda a massa vai para $\{甲,乙\}$, a dispersão das etiquetas é 0 e o tamanho interno é 1; ao dividi-la em $\{甲\}$ e $\{乙\}$ com 0,5 cada, os dois termos são 1 e 0 (12.1). Os dois termos ordenam-se ao contrário, e lê-los lado a lado também não dá um número.
- **Amostragem diferente**: A dispersão das etiquetas extrai etiquetas de elementos focais, e o tamanho interno extrai primeiro um elemento focal e depois vê quantos candidatos restam dentro dele; as duas experiências amostram objetos diferentes, e uma estimativa mais fina de uma não supre a outra. No exemplo de 12.1 as duas medidas ordenam-se ao contrário.
- **Sem contagem interna**: O texto anterior tratava o elemento focal apenas como um conjunto de membros, e não definia quantos estados distinguíveis tem dentro um elemento focal de tamanho $k$; 12.2 inscreve em $g(A)$ a contagem por subconjuntos ($2^k-1$) ou por permutações, e as duas convenções dão números diferentes.

### As ideias desta unidade

- **Número de estados internos**: Um conjunto de tamanho $k$ tem $2^k-1$ subconjuntos não vazios; escrever esse número como $g(A)$ e colocá-lo no termo logarítmico de $H_g$ faz com que a ordem de grandeza do segundo termo dependa de $g(A)$ de cada elemento focal.
- **Os dois termos coexistem**: $H(m)$ conta como se distribuem as etiquetas dos elementos focais, e o termo logarítmico interno $\sum_A m(A)\log_2 g(A)$ conta quantos estados distinguíveis há dentro de cada elemento focal; inscritos em $H_g$, os dois termos somam-se na mesma fórmula, sem necessidade de escolher outra função de combinação. $N(m)$ é apenas o termo interno quando $g(A)=|A|$ e não equivale ao termo interno da entropia de Deng.
- **Entropia de Deng**: Toma-se $g(A)=2^{|A|}-1$; quando toda a massa vai para $\{甲,乙\}$ vale $\log_2 3\approx1.585$ bit, e ao dividi-la em dois conjuntos unitários $H=1$, $N=0$, com os dois termos em ordem inversa.
- **Acontecimentos ordenados**: Usa-se em vez disso o número total de permutações parciais não vazias contidas num acontecimento ordenado de comprimento $k$, $\sum_{j=1}^k k!/(k-j)!$; 甲, 乙, 甲乙, 乙甲 dão 4 estados internos ao todo, e o mesmo par de átomos dá 2 bit.
- **Distribuição ótima**: Escrevendo $Z=\sum_A g(A)$ e $p_g(A)=g(A)/Z$ sobre a família permitida de elementos focais, $H_g$ é igual a $\log_2 Z$ menos a divergência KL entre $m$ e $p_g$, pelo que o máximo é $\log_2 Z$.

!!! important "Fórmula central"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    A entropia de Deng toma $g(A)=2^{|A|}-1$; a entropia RPS toma o número de permutações parciais não vazias.

### Fronteiras e custos

- **Convenção**: Só se soma sobre elementos focais de massa positiva; a entropia de Shannon, a não especificidade e a entropia de conjuntos de permutações saltam automaticamente os termos de massa nula, enquanto `deng_entropy` e `information_var` exigem que se removam antes os elementos focais de massa nula, sob pena de lançarem `ValueError`; o logaritmo é de base 2 e a unidade é o bit; o $g(A)$ é dado pelo utilizador.
- **Forma de contar**: O mesmo elemento focal binário, quando toda a massa está nele concentrada, conta 1,585 bit na contagem de conjuntos e 2 bit na contagem de permutações; duas peças de evidência só se podem comparar na mesma convenção.
- **O limite depende da família de elementos focais**: O conjunto de três átomos soma 19 estados internos pelo lado dos conjuntos e 117 pelo lado das permutações, com limites de 4,2479 bit e 6,8704 bit; usar só o conjunto ternário dá $\log_2 7$, menos 1,4406 bit do que o limite do lado dos conjuntos $\log_2 19$; quando na prática só aparecem alguns elementos focais, recalcule $Z$ com os elementos focais permitidos.
- **As três medidas têm ênfases diferentes**: Não são três aproximações da mesma quantidade; no exemplo de 12.1 a dispersão das etiquetas e o tamanho interno ordenam-se ao contrário, e nos acontecimentos ordenados a contagem por permutações faz a entropia do mesmo elemento focal binário passar de 1,585 bit para 2 bit (12.2); a fusão entre permutações e os elementos focais de grafos ficam para a unidade seguinte.

!!! warning "Erro frequente"
    Contar subconjuntos ou permutações altera a entropia: o mesmo elemento focal binário, com toda a massa concentrada, vale 1,585 bit pela contagem de conjuntos e 2 bit pela contagem de permutações; unifique a forma de contar antes de comparar.

## 12.1 Dois problemas aleatórios diferentes {#_1}

As duas medidas correspondem cada uma a uma experiência aleatória, e esta secção começa por as separar: uma extrai a etiqueta do elemento focal, a outra extrai um elemento focal e vê quantos candidatos restam dentro dele. Suponha-se que os elementos focais são não vazios e que as massas estão normalizadas. O logaritmo é de base 2 e a unidade é o bit. Só se soma sobre elementos focais de massa positiva. Considerando a etiqueta do elemento focal como o resultado de uma extração, a entropia de Shannon mede a dispersão das etiquetas.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

A não especificidade de Hartley ponderada calcula, uma vez obtido um elemento focal, a escala logarítmica necessária para distinguir os candidatos dentro dele.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

A primeira linha tem um único elemento focal, logo $H=0$. Esse elemento focal contém dois átomos, logo $N=\log_2 2=1$. Na segunda linha os dois elementos focais aparecem com igual probabilidade, logo $H=1$. Cada elemento focal contém um único átomo, logo $N=0$. A terceira coluna é a entropia de Deng da secção seguinte. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois e Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![Shannon entropy and nonspecificity rank the pair and the two singletons in opposite orders.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2 Pôr a estrutura interna na fórmula {#_2}

Com os dois termos separados, para avaliar uma peça de evidência ainda é preciso escolher uma experiência; para os juntar na mesma fórmula, tem de se começar por explicar de onde vem o número de estados internos. Um conjunto de tamanho $k$ tem $2^k-1$ subconjuntos não vazios. A entropia de Deng inscreve esse número na definição de quantidade de informação. Escrevendo $g(A)$ para o número escolhido de estados internos e desenvolvendo a fórmula seguinte, vêem-se o termo de Shannon de antes e os logaritmos do número de estados internos ponderados pela massa: aqui o termo interno $\sum_A m(A)\log_2 g(A)$ é igual a $N(m)$ quando $g(A)=|A|$; a entropia de Deng toma $g(A)=2^{|A|}-1$, e o seu termo interno difere de $N(m)$.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

Com $g(A)=2^{|A|}-1$, os três subconjuntos não vazios de um conjunto binário são os dois conjuntos unitários 甲 e 乙 e o próprio conjunto. Quando toda a massa se concentra nesse conjunto, a entropia de Deng vale $\log_2 3\approx1.585$ bit. Para um acontecimento ordenado sem átomos repetidos, contando todas as permutações parciais não vazias, um acontecimento de comprimento $k$ dá $\sum_{j=1}^k k!/(k-j)!$ estados. 甲, 乙, 甲乙, 乙甲 dão quatro ao todo, logo 2 bit. Esta escolha mostra como a medida encara a estrutura interna de um elemento focal. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Entropia de conjuntos de permutações de Chen e Deng](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3 Na entropia máxima, como a massa dos elementos focais varia com o número de estados internos {#_3}

Além de comparar duas peças de evidência, este capítulo deve ainda um problema de otimização: fixada a família de elementos focais, que distribuição de massa é a mais incerta. Fixe-se a família finita de elementos focais permitidos e os números positivos $g(A)$. Escreva-se $Z=\sum_A g(A)$ e defina-se $p_g(A)=g(A)/Z$. Substituindo de volta $g(A)=Zp_g(A)$ obtém-se

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

onde

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

Aqui a divergência KL é de base 2, não negativa e nula apenas quando as duas distribuições coincidem. O máximo é, portanto, $\log_2 Z$, e a massa ótima é proporcional ao número de estados. Com dois átomos, os $g$ dos três elementos focais não vazios são, pela ordem, $1$, $1$, $3$, logo $Z=5$; os pesos das permutações são $1$, $1$, $4$, $4$, logo $Z=10$. O denominador de normalização da distribuição sobre conjuntos é, portanto, 5, e o da distribuição sobre permutações é 10. [Entropia máxima de conjuntos de permutações](https://arxiv.org/abs/2203.11941) · [Estudo de Zhan et al. sobre entropia generalizada da informação e dimensão de informação](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4 A entropia de um elemento focal e o limite de todo o quadro {#maximum}

A distribuição ótima da secção anterior assume que a família de elementos focais está fixa; se se abrir a família, o limite passa a ser função da dimensão do quadro. Três átomos formam um elemento focal, com massa 1. Esse elemento focal tem 7 subconjuntos não vazios, pelo que a entropia de Deng é $\log_2 7$. Se se permitir repartir a massa por qualquer subconjunto não vazio do quadro, quanto pode subir ainda o limite?

| Tamanho do elemento focal | Número de conjuntos × estados por conjunto | Número de permutações × estados por permutação |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| Total | 19 | 117 |

A coluna dos conjuntos também se pode contar de outra forma. Escolha-se um elemento focal $S$ e depois um $T$ não vazio dentro dele. Cada átomo tem três destinos: fora de $S$, dentro de $S$ e fora de $T$, e dentro de $T$. Retirando os casos em que $T$ é vazio obtém-se $3^n-2^n$. Escrevendo fora de $S$ como $-1$ (falso), dentro de $S$ e fora de $T$ como $1$ (verdadeiro) e dentro de $T$ como $0$ (meio verdadeiro), vê-se porque é que [a codificação ternária da entropia de Deng máxima](../structure.md) exige pelo menos um 0 em cada linha. Esta restrição vem do problema de contagem aqui tratado; ao registar observações quotidianas podem ainda conservar-se juízos totalmente verdadeiros ou totalmente falsos.

Comparação de três formas de verificação. Comece por tomar o logaritmo dos totais da tabela, passe depois apenas o número de átomos para obter o limite e, por fim, gere a distribuição que atinge o limite e calcule a entropia termo a termo.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

Usar apenas um conjunto ternário dá cerca de 1,44 bit menos do que o limite do lado dos conjuntos. Confronte [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) e [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) para ver qual usa a diferença de potências e qual recorre pelo comprimento. Se na prática só podem aparecer parte dos elementos focais da tabela, recalcule $Z$ com os elementos focais permitidos.

## 12.5 Variância da quantidade de informação e transformação de temperatura {#temperature}

A entropia de Deng é a média das quantidades de informação dos elementos focais ponderada pela massa, e a mesma média pode vir de valores termo a termo muito diferentes. A e AB têm metade da massa cada um. Repartindo por igual pelo número de subconjuntos não vazios, a massa unitária de A é $1/2$ e a de AB é $1/6$. Tomando o logaritmo negativo das duas, as quantidades de informação diferem de $\log_2 3$ bit. Com pesos iguais, a variância da quantidade de informação é exatamente o quadrado dessa diferença dividido por quatro.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` eleva primeiro a $t$ a massa de cada estado interno, multiplica depois pelo número de estados e normaliza. Neste exemplo, portanto,

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

Quando $t=2$, as massas dos dois elementos focais são 0,75 e 0,25, e a razão das massas unitárias é $0.75/(0.25/3)=9$. A variância da quantidade de informação é $0.75\times0.25\times(\log_2 9)^2\approx1.8841$. Para $t=0$, as quatro escolhas internas ficam com igual peso e a variância da quantidade de informação desce a zero. Para recuperar a distribuição de entropia máxima de todo o quadro binário anterior, falta ainda acrescentar o elemento focal unitário $\{B\}$. Experimente acrescentá-lo à entrada com massa positiva e aplicar depois a potência zero. [Artigo sobre a transformação de temperatura](https://doi.org/10.1016/j.physa.2026.131662) · [Código-fonte da variância da quantidade de informação](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6 Exercício: o que se obtém ao maximizar primeiro a entropia e esquecer depois a ordem {#forget-order}

A forma de contar os estados internos determina $g(A)$ e também o limite calculado acima; projetar a distribuição ordenada de volta para conjuntos verifica se as duas contagens dão o mesmo número. Volte aos dois átomos. Converta em conjuntos cada permutação de `ordered_max` de antes. Quando duas ordens se convertem no mesmo conjunto, some primeiro as suas massas e calcule depois a entropia de Deng. Prevê que o resultado seja igual à entropia de `unordered_max`?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**Resposta.** Cada uma das duas ordens tem quatro estados internos, e depois da fusão o conjunto de dois elementos fica com $8/10$. Na contagem direta por conjuntos, fica com apenas $3/5$. A diferença de 0,1320 bit é exatamente a divergência KL da distribuição projetada em relação à distribuição ótima sobre conjuntos. Para levar esta via até aos grafos, é preciso começar por fixar se as etiquetas dos vértices se distinguem, se as arestas têm direção e se grafos isomorfos se fundem. Convenções diferentes alteram $g(A)$.

Da [utilização das quantidades de informação](../functions/math/stat/moment.md) para [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) e [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy), compare a contagem dos estados internos. Leia depois [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) para descobrir como o gerador de acontecimentos determina os pesos.

A entropia de Shannon, a não especificidade, a entropia de Deng e a entropia RPS podem comparar-se aqui, mas não substituem umas às outras. Os problemas que restam estão no próprio elemento focal: a contagem por conjuntos continua a tratar o elemento focal como um conjunto, sem ordem entre os membros nem relações de ligação; a contagem por permutações só se usa nos estados internos e na entropia, e a fusão entre permutações e os elementos focais de grafos fica para a unidade seguinte.

## 12.7 Recursos relacionados {#resources}

- **Curso público**　[Apontamentos de teoria da informação do MIT 6.441](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) O capítulo 1 vai da entropia à divergência. Depois de ler a desigualdade da secção 2.1, volte à dedução da entropia máxima e encontre a condição para que a igualdade se verifique.
- **Livro gratuito**　O livro de MacKay [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) começa no capítulo 2 pelas probabilidades. Considere as duas peças de evidência do início como duas fontes e pense em quantos bits são precisos para registar a etiqueta de um elemento focal obtida numa extração.
- **Manual**　Leia o capítulo 2, «Entropy, Relative Entropy, and Mutual Information», do [manual de teoria da informação de Cover e Thomas](https://doi.org/10.1002/047174882X.ch2). Extraia primeiro um elemento focal segundo a massa e depois um dos seus estados internos com igual probabilidade. Aplique a regra da cadeia da entropia para ver a que termo de $H_g$ corresponde cada uma das duas extrações.
- **Recálculo em Python**　Use a [`entropy` do SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) para verificar o último exercício. Ordene as duas distribuições na ordem 甲, 乙, 甲乙, passando primeiro a distribuição projetada e depois a distribuição de entropia máxima. Especificando `base=2`, a unidade do resultado é o bit.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8 Referências (References) {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[Próxima unidade: dos conjuntos às permutações e aos conjuntos de grafos](graphset.md) · [Percurso de aprendizagem](index.md)
