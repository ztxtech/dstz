---
title: Teoria da evidência contínua · Integração, conflito e fusão de intervalos aleatórios
description: Construa intervalos fechados a partir de dois extremos aleatórios, calcule no plano dos extremos as probabilidades de um intervalo ficar dentro, intersectar ou cobrir outro intervalo, e verifique depois em Python porque a massa de conflito de dois instrumentos independentes é um terço.
image: assets/intervals.png
---

# 19　Evidência contínua e sobreposição de intervalos

!!! abstract "Pontos essenciais deste capítulo"
    - **Problema**: um instrumento reporta um intervalo fechado $[l,r]$ com extremos contínuos; como representá-lo e combiná-lo?
    - **Orientação**: com extremos de valor contínuo, ainda é possível listar os elementos focais um a um? As condições de um intervalo ficar dentro de $[a,b]$, intersectar $[a,b]$ ou cobrir $[a,b]$ correspondem a que regiões do plano dos extremos? Como se compara o conflito entre os extremos de dois instrumentos?
    - **Método**: ordenar para construir a densidade $f(l,r)=2$, integrar nas três regiões para obter Bel, Pl e Q, e ordenar os quatro extremos para calcular o conflito.
    - **Limites**: a densidade dos extremos tem de ser dada previamente, e o conflito de $1/3$ exige que os quatro extremos originais sejam variáveis aleatórias contínuas independentes e identicamente distribuídas (probabilidade nula de extremos coincidentes); se os extremos forem comprimidos numa grelha finita, a conclusão varia com a densidade da grelha e só converge para $1/3$ com subdivisão infinita.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Evidência contínua e sobreposição de intervalos))
    19.1 Intervalos e três regiões
      Densidade no plano dos extremos
      Contenção, interseção e cobertura
    19.2 Conflito entre dois instrumentos
      Ordenar os quatro extremos
      Refinamento da grelha e limite
    Limites
      A densidade é uma hipótese adicional
      Elementos focais contínuos não têm índice finito
```

### Retomada das unidades anteriores

A unidade 1 soma as massas dos elementos focais inteiramente contidos no acontecimento para obter o limite inferior $\operatorname{Bel}$ e soma as massas dos elementos focais que intersectam o acontecimento para obter o limite superior $\operatorname{Pl}$; a função de comunalidade da unidade 2, $Q(S)=\sum_{T\supseteq S}m(T)$, soma as massas dos elementos focais que contêm $S$. A unidade 4 multiplica par a par os elementos focais de dois relatórios e agrega pela interseção: o radar dá 0.6 à chuva e 0.4 ao conjunto completo, a estação terrestre dá 0.3 a céu limpo e 0.7 ao conjunto completo, e os quatro produtos agregam-se em 0.18 para o conjunto vazio, 0.42 para chuva, 0.12 para céu limpo e 0.28 para o conjunto completo, dividindo depois por $1-K=0.82$ sob a condição de compatibilidade. A unidade 18 usa a tabela de quatro células da unidade 14 (esquerda A 0.6, AB 0.4; direita B 0.5, AB 0.5; $K=0.3$ exato) para mostrar a substituição do percurso pela amostragem: retira-se um elemento focal de cada lado segundo a massa e contam-se as interseções; em dez mil amostras, 2946 entraram em conflito, dando $\hat K=0.2946$.

Todos estes cálculos exigem que os elementos focais possam ser listados e numerados um a um: o Bel, o Pl e o Q são somas de um número finito de massas de elementos focais, a conjunção emparelha elementos focais dos dois lados, e a amostragem também retira elementos focais um a um segundo a distribuição de massas. Quando um instrumento reporta intervalos fechados com extremos de valor contínuo, há infinitos elementos focais, sem número de linha para os ordenar e sem forma de esgotar os emparelhamentos, pelo que o limite inferior, o limite superior e a massa de conflito não podem ser lidos por um número finito de somas; como definir no plano dos extremos as probabilidades de um intervalo ficar dentro, intersectar e cobrir, e qual deve ser a massa de conflito de dois instrumentos independentes, não tinha sido tratado antes.

### Limitações até este ponto

- **Lista finita de elementos focais**: os elementos focais das dezoito unidades anteriores são todos finitos; com dez mil de cada lado, os emparelhamentos são cerca de cem milhões, e a amostragem da [unidade 18](sampling.md) também se limita a elementos focais finitos.
- **Intervalos incontáveis**: os intervalos não têm número de linha e não podem ser listados termo a termo, os emparelhamentos são infinitos e o Bel não pode ser lido por um número finito de somas; também não havia antes uma regra para escrever leituras contínuas como densidade dos extremos.
- **Regiões contínuas por definir**: a que região do plano dos extremos corresponde um intervalo ficar dentro de $[a,b]$, intersectar $[a,b]$ ou cobrir $[a,b]$, e como integrar sobre ela, não estava definido antes.

### Intuições desta unidade

- **Intervalo aleatório**: retiram-se dois números independentemente e uniformemente de $[0,1]$; o menor é $L$ e o maior é $R$, e o intervalo fechado $[L,R]$ é o elemento focal.
- **Densidade dos extremos**: para $l<r$, os pares originais $(l,r)$ e $(r,l)$ dão após ordenação o mesmo par de extremos, logo $f(l,r)=2$, com domínio de suporte $0\le l\le r\le1$ e área $1/2$.
- **Três regiões** ($0\le a\le b\le1$): integrando em $a\le l\le r\le b$ obtém-se $(b-a)^2$; em $l\le b,\ r\ge a$ obtém-se $1-a^2-(1-b)^2$; em $l\le a,\ r\ge b$ obtém-se $2a(1-b)$.
- **Massa de conflito**: depois de ordenar os quatro valores amostrados, as posições do primeiro instrumento formam $\binom{4}{2}=6$ combinações igualmente prováveis; só as duas primeiras ou as duas últimas ficam separadas, pelo que o conflito é $2/6=1/3$.
- **A grelha altera o resultado**: quando os extremos são comprimidos numa grelha finita, os extremos podem coincidir e o contacto conta como interseção, pelo que a massa de conflito se desloca com a densidade da grelha (19.2).
- **Condições de validade**: cada instrumento forma o seu intervalo ordenando duas leituras originais contínuas i.i.d.; as duas fontes são mutuamente independentes e usam a mesma distribuição contínua (o que torna as quatro leituras originais i.i.d.); nestas condições o conflito depende apenas da estrutura de ordem e vale $1/3$. Se for dada uma densidade contínua arbitrária de intervalos (como $f(l,r)=6(1-r)$), mesmo com as duas fontes i.i.d. o conflito pode não ser $1/3$.

!!! important "Fórmula central"
    $$f(l,r)=2,\quad 0\le l\le r\le1;\qquad \operatorname{Bel}=(b-a)^2,\ \operatorname{Pl}=1-a^2-(1-b)^2,\ Q=2a(1-b),\quad 0\le a\le b\le1$$

### Limites e custos

- **A densidade é uma escolha**: a uniforme é apenas a escolha desta página; se a distribuição dos extremos do instrumento tiver outra origem, é preciso obter primeiro a densidade a partir do modelo de leitura. Ao trocar a densidade no mesmo domínio de suporte, as condições de pertença das regiões de 19.1 não mudam, apenas se altera o integrando; se a nova densidade não se puder decompor como $2g(l)g(r)$ (ou seja, se não for o par ordenado de duas leituras independentes da mesma distribuição contínua), a probabilidade de conflito de 19.2 geralmente altera-se.
- **Massa pontual exata**: quando o instrumento reporta pontos exatos com probabilidade positiva, a massa na diagonal tem de ser contada à parte.
- **Leitura pontual**: num modelo sem massa pontual exata, para $a=b=0.5$ tem-se $\operatorname{Pl}=Q=0.5$, e a probabilidade de cair inteiramente dentro é nula.
- **Não é distribuição de tamanhos**: a densidade descreve que intervalos o instrumento reporta, não a distribuição de tamanhos dentro de um intervalo; confundir as duas leva a interpretar mal o Bel e o Pl.
- **Emparelhamento sem índice finito**: a secção 19.2 desta página deriva apenas o conflito e o Pl de ponto isolado de duas observações independentes do mesmo modelo; a densidade fundida de uma conjunção contínua geral é dada pelo produto das comunalidades e por derivadas parciais mistas, como descrito na implementação e na documentação da API, e não é derivada nesta página; para aplicar métodos matriciais ou espetrais do quadro finito é preciso discretizar primeiro os extremos.

!!! warning "Armadilhas frequentes"
    Mesmo com uma grelha tão fina como 101 pontos, o conflito ainda é cerca de 0.327 e não $1/3$; contar o contacto como interseção baixa o conflito, e só o refinamento infinito converge.

## 19.1　Contenção, interseção e cobertura de intervalos {#_1}

Esta página toma como elementos focais intervalos fechados reportados por dois instrumentos sobre a mesma grandeza. De cada vez, um instrumento retira dois números independentemente e uniformemente de $[0,1]$; o menor é $L$ e o maior é $R$, e o intervalo $[L,R]$ é uma leitura. A densidade conjunta dos extremos é $f(l,r)=2$ ($0\le l\le r\le1$), o triângulo de suporte tem área $1/2$, e a integração dá massa total 1.

Os intervalos não podem ser enumerados termo a termo, mas as regiões do plano dos extremos podem: para determinar se o intervalo reportado fica inteiramente dentro de $[a,b]$, se intersecta $[a,b]$ ou se cobre $[a,b]$, delineiam-se primeiro três regiões. Tome-se $0\le a\le b\le1$, com variáveis de integração o extremo esquerdo $l$ e o extremo direito $r$.

| Pergunta | Condição | Resultado |
| --- | --- | --- |
| Todo dentro, Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| Pelo menos um ponto em comum, Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| Cobre todo o alvo, Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

O Bel exige que ambas as extrações caiam dentro de $[a,b]$, com probabilidade $(b-a)^2$. Para o Pl, os intervalos só são disjuntos quando ambos os números são menores que $a$ ou ambos são maiores que $b$, pelo que se subtraem $a^2$ e $(1-b)^2$ a 1. A função de comunalidade $Q$ exige que o extremo esquerdo não exceda $a$ e que o extremo direito seja pelo menos $b$; integrando no retângulo obtém-se $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$. Com outras densidades dos extremos, integra-se na região correspondente da tabela do mesmo modo. [Smets 2005, Eqs. (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![For the interval from 0.25 to 0.75 the three shaded regions yield Bel 0.25, Pl 0.875 and Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

A figura toma $a=0.25$ e $b=0.75$. O eixo horizontal é o extremo esquerdo e o eixo vertical é o extremo direito. Dentro do triângulo de suporte a densidade é uniformemente 2, pelo que multiplicar por 2 a área de cada região escura dá os valores mostrados.

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

Quando $a=b=0.5$, tanto a interseção como a cobertura exigem que o intervalo contenha o ponto médio, pelo que $\operatorname{Pl}=Q=0.5$. Cair inteiramente dentro de um único ponto exige $L=R=0.5$, que tem probabilidade nula. Quando o alvo se alarga a $[0,1]$, todos os intervalos caem dentro dele; no suporte $[0,1]$, só $L=0,R=1$ o cobre, acontecimento de probabilidade nula, pelo que $Q=0$. Se o instrumento reportar pontos exatos com probabilidade positiva, há massa de probabilidade na diagonal do plano dos extremos, que tem de ser contada separadamente do integral bidimensional da densidade.

## 19.2　Quando dois instrumentos independentes entram em conflito {#_2}

As três regiões acima só respondem onde caem as leituras de um instrumento; ao combinar duas leituras, o conflito vem de os dois intervalos serem disjuntos, pelo que é preciso retirar dois pares de extremos ao mesmo tempo. Assuma-se que cada instrumento produz independentemente leituras segundo o modelo de 19.1 (as duas fontes têm a mesma distribuição e são mutuamente independentes). Seja $L_{\ast}=\max(L_1,L_2)$ e $R_{\ast}=\min(R_1,R_2)$. Se $L_{\ast}\le R_{\ast}$, a interseção é o intervalo fechado $[L_{\ast},R_{\ast}]$; caso contrário ocorre conflito. O contacto exato também conta como interseção e tem probabilidade nula neste modelo.

Os quatro valores originais amostrados são i.i.d.; depois de ordenados, as posições ocupadas pelo primeiro instrumento formam $\binom{4}{2}=6$ combinações igualmente prováveis. Os dois intervalos só ficam separados quando o primeiro instrumento ocupa as duas primeiras ou as duas últimas posições, pelo que a massa de conflito é $2/6=1/3$. Comprimam-se os extremos em $n$ pontos de grelha equidistantes (indexados $0,\ldots,n-1$); cada instrumento retira independentemente dois extremos destes $n$ pontos, com reposição (permitindo que os dois extremos de um instrumento coincidam), e ordena-os, continuando o contacto a contar como interseção. Entre as extrações ordenadas, as de índice máximo $k$ são $(k+1)^2-k^2=2k+1$; as duas extrações ordenadas do outro intervalo, ambas estritamente maiores que $k$, são $(n-1-k)^2$; o fator 2 representa a troca de posição acima e abaixo das duas fontes, pelo que, depois de ordenar os quatro extremos, a probabilidade de conflito é $\frac{2}{n^4}\sum_{k=0}^{n-1}(2k+1)(n-1-k)^2$. Para $n=11$ é $370/1331\approx0.278$, para $n=101$ cerca de 0.327, para $n=1001$ cerca de 0.333, e só no limite de subdivisão infinita se obtém $1/3$. `raw.bel(0, 1)` soma as massas de todas as interseções não vazias, obtendo $1-1/3=2/3$. Passar o mesmo objeto `sensor` duas vezes aqui significa apenas que dois instrumentos independentes têm a mesma densidade, não que uma leitura foi reencaminhada duas vezes; a implementação multiplica-os como duas fontes independentes.

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

A interseção contém o ponto médio se e só se os dois intervalos contiverem o ponto médio. Pela independência, o Pl de ponto isolado antes da normalização é $0.5^2=0.25$. Conter o ponto médio já garante interseção não vazia, pelo que, condicionando a interseção ser não vazia, basta dividir pela probabilidade de compatibilidade $2/3$, o que dá 0.375.

**Variante.** Substitua-se o ponto médio por $x\in[0,1]$; a probabilidade de um só instrumento o cobrir é $2x(1-x)$. O Pl de ponto isolado normalizado é $[2x(1-x)]^2/(2/3)$; nos extremos $x=0,1$ é 0, e no ponto médio $x=0.5$ é $0.375$. Tome-se $x=0.25$ para testar este resultado.

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

Se uma das leituras for apenas um registo reencaminhado da primeira, os dois registos são completamente dependentes e não constituem uma segunda fonte independente; nesse caso a interseção é o intervalo original, e um só instrumento tem $\operatorname{Pl}(0.5)=0.5$, pelo que não se pode aplicar a fórmula de `combine` independente (daria 0.375); veja as fontes duplicadas na unidade 5. Continue com o [conflito condicional de um terceiro instrumento](../evidence.md#interval-evidence) e o [código-fonte da fusão de intervalos](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine).

O que fica por resolver é a estrutura da combinação: a interseção de elementos focais contínuos continua a ser um intervalo, e a secção 19.2 desta página deriva apenas o conflito e o Pl de ponto isolado de duas observações independentes do mesmo modelo; a densidade fundida de uma conjunção contínua geral é dada pelo produto das comunalidades e por derivadas parciais mistas, sem índice finito disponível, e não é derivada nesta página; para aplicar métodos matriciais ou espetrais do quadro finito é preciso discretizar primeiro os extremos.

## 19.3　Recursos relacionados {#resources}

Use o [integral duplo do SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html) para verificar a função de comunalidade. O integral exterior é sobre o extremo esquerdo e o interior sobre o extremo direito. `dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` dá 0.125. Note que o integrando recebe primeiro a variável interior `r`.

## 19.4　Referências {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[Próxima unidade　Dois tipos de espetro do vetor de massa](spectral.md) · [Percurso de aprendizagem](index.md)
