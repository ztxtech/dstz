# 1　Das aplicações multivaluadas às probabilidades inferior e superior

!!! abstract "Pontos-chave do capítulo"
    - **Problema**: Um registo apenas restringe um conjunto de candidatos. Como ler a partir das massas sobre conjuntos o limite inferior e o limite superior de um acontecimento?
    - **Perguntas orientadoras**: O conjunto de candidatos está inteiramente contido em A ou apenas interseta A — a que limite de A corresponde cada um? Conhecendo apenas estes limites, é possível determinar se os limites superiores de acontecimentos diferentes podem ser atingidos simultaneamente?
    - **Abordagem**: A probabilidade transfere-se para os conjuntos de candidatos através de $\Gamma$; o limite inferior soma as massas inteiramente contidas no acontecimento e o limite superior soma as massas que o intersetam.
    - **Limites**: O conjunto de candidatos tem de conter o valor verdadeiro e o quadro tem de ser dado previamente; os dois limites não são o intervalo de confiança de 90% da secção 1.5.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Das aplicações multivaluadas às probabilidades inferior e superior))
    1.1 Aplicações multivaluadas
      O registo aponta para um conjunto de candidatos
      Elementos focais e funções de massa
    1.2 Os dois limites
      Bel soma os subconjuntos
      Pl soma as interseções
    1.3 Limites superiores atingidos em simultâneo
      Uma única alocação de massa
    1.4 Região de probabilidades compatíveis
      Quatro vértices
      Funções lineares
    Limites e custos
      O conjunto de candidatos tem de conter o valor verdadeiro
      Sem amostragem repetida
```

### Revisão das unidades anteriores

A página do percurso de aprendizagem começa por comparar as previsões de chuva de duas estações meteorológicas, ambas com 50%. A probabilidade comum comprime cada registo num único número: os registos escrevem-se como linhas, cada linha soma 1, e os três números são, por ordem, o suporte explícito para chuva, o suporte explícito para ausência de chuva e a afirmação de que ambas são possíveis, com a última coluna repartida por igual entre chuva e ausência de chuva. Os três números da estação A são 0,5, 0,5 e 0, dando $0.5+0/2=0.5$; os da estação B são 0, 0 e 1, dando $0+1/2=0.5$. Atribuir toda a última coluna à ausência de chuva dá o limite inferior da probabilidade de chuva, e atribuir-lhe tudo à chuva dá o limite superior: os dois extremos coincidem em $[0.5,0.5]$ para a estação A e são $[0,1]$ para a estação B.

Um número destes conserva o resultado dessa repartição por igual, mas perde o nível de detalhe que o registo consegue distinguir, ou seja, a resolução desta evidência. Entre dois valores de 50%, o número não tem onde registar qual deles é mais fiável, nem se a concordância é confirmação mútua ou apenas uma repartição por igual que chega ao mesmo número. Este capítulo começa por colocar o suporte em conjuntos de candidatos e depois explica porque é que uma observação pode suportar um conjunto inteiro e como ler a partir das massas sobre conjuntos os limites inferior e superior de um acontecimento.

### Limitações até aqui

- **A massa indecisa só pode ser repartida por igual**: com 42% de chuva certa, 18% de ausência de chuva certa e 40% restringidos a $\{雨,晴\}$, repartir esta massa indecisa por igual a 0,5 dá $0.42\times1+0.18\times0+0.40\times0.5=0.62$ (secção 1.2); atribuir toda a massa indecisa à chuva dá 0,82, e toda à ausência de chuva dá 0,42, enquanto a probabilidade comum guarda apenas o número 0,62.
- **O mesmo 50%**: tanto uma divisão 50-50 entre céu limpo e chuva como uma repartição por igual de um conjunto de candidatos dão 0,5, com intervalos compatíveis $[0.5,0.5]$ e $[0,1]$ (a comparação das duas estações no início do percurso de aprendizagem).
- **A resolução não pode ser inspecionada**: cada fonte é comprimida num número e a fusão só pode operar sobre os números; a lacuna torna-se visível na unidade 4.
- **A obtenção simultânea é invisível**: comparar apenas os limites superiores e inferiores individuais de vários acontecimentos sem inspecionar a estrutura dos elementos focais não permite saber se esses limites podem ser obtidos pela mesma alocação de massa; na secção 1.3, o limite superior 0,6 de A e o limite superior 1 de B não podem ser atingidos simultaneamente, e os suportes de duas fontes não podem ser somados diretamente.

### Ideias desta unidade

- **A massa cai nos conjuntos de candidatos**: $\Gamma$ mapeia registos para resultados compatíveis, e $P$ acompanha cada registo até $\Gamma(s)$, sem introduzir massa total nova.
- **Verificar pelos conjuntos de candidatos**: um registo só se compromete com um conjunto; redistribuir a massa por átomos acrescentaria informação que o registo não tem.
- **Os dois limites na mesma tabela**: o limite inferior soma a massa que está dentro de $A$, e o limite superior soma a massa que interseta $A$.

!!! important "Fórmulas centrais"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### Limites e custos

- **O conjunto de candidatos tem de conter o valor verdadeiro**: os dois limites das secções 1.1–1.2 dependem desta condição; se for violada, ambos falham.
- **O quadro tem de ser dado previamente**: um átomo em falta só pode aparecer como massa no conjunto vazio (unidade 5).
- **Não é um intervalo de confiança**: os dois limites não contêm um modelo de amostragem repetida; a secção 1.5 contrasta-os com 90% de cobertura.
- **Só responde por um único acontecimento**: a secção 1.2 lê primeiro os limites, e a secção 1.3 testa se podem ser obtidos simultaneamente.

!!! warning "Erros comuns"
    Tratar 0,62 como a única probabilidade elimina o intervalo $[0.42,0.82]$; se o resultado verdadeiro estiver fora do conjunto de candidatos, os dois limites falham ao mesmo tempo.

## 1.1　Das probabilidades dos registos às massas dos conjuntos {#_1}

Um registo com resolução insuficiente dá um conjunto de estados de tempo compatíveis, em vez de um único resultado, pelo que esta informação precisa primeiro de um objeto que a carregue. O registo só diz que o valor verdadeiro está nesse conjunto e não favorece nenhum átomo; repartir a massa por átomos individuais acrescentaria resolução que o registo não tem. Seja $S$ o conjunto dos tipos de registo e $P$ a probabilidade de sortear cada tipo. Seja $\Omega=\{雨,晴\}$ o **quadro de discernimento** do estado do tempo, onde “晴” representa todos os casos sem chuva neste exemplo. Um átomo representa um resultado mutuamente exclusivo. A aplicação $\Gamma$ envia cada registo para um conjunto de estados de tempo compatíveis.

| Registo $s$ | Probabilidade $P(s)$ | Conjunto de candidatos $\Gamma(s)$ | Chuva certa | Chuva possível |
| --- | ---: | --- | --- | --- |
| Gotas de chuva visíveis | 0.42 | {雨} | Sim | Sim |
| Ausência de chuva confirmada | 0.18 | {晴} | Não | Não |
| Resolução insuficiente | 0.40 | {雨, 晴} | Não | Sim |

Um tipo de registo pode corresponder a vários resultados meteorológicos, pelo que $\Gamma$ se designa por **aplicação multivaluada**. Quando se sorteia um registo $s$ ao acaso, $\Gamma(s)$ é um conjunto aleatório. Somar as probabilidades de todos os tipos de registo que mapeiam para o mesmo conjunto $B$ dá uma **atribuição básica de probabilidade** (basic probability assignment, BPA), também chamada função de massa $m$.

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

Um conjunto com massa positiva chama-se **elemento focal**. Os conjuntos de candidatos aqui são todos não vazios, pelo que $m(\varnothing)=0$ e todas as massas somam 1. Ao calcular $m(\Omega)$, só o conjunto de candidatos da terceira linha é igual ao conjunto completo, dando 0,40. Ao calcular o suporte total do acontecimento “o estado do tempo está dentro do conjunto completo”, os conjuntos de candidatos das três linhas estão contidos no conjunto completo, dando 1.

## 1.2　Ler os dois limites a partir da tabela {#_2}

Depois de a massa assentar em conjuntos de candidatos, ainda falta responder à pergunta “até que ponto é suportado?”. Dado um acontecimento $A\subseteq\Omega$, quais registos podem confirmar que $A$ ocorre? Sempre que um conjunto de candidatos está inteiramente contido em $A$, qualquer resultado dentro dele faz $A$ verificar-se. Somar as massas destes elementos focais dá o grau de **crença** (belief). Se apenas se exigir que $A$ possa ocorrer, o conjunto de candidatos só precisa de intersetar $A$. Somar as massas destes últimos elementos focais dá a **plausibilidade** (plausibility).

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

Se estes 0,40 forem atribuídos inteiramente à ausência de chuva, a probabilidade de chuva é 0,42; atribuídos inteiramente à chuva, é 0,82. Seja $t\in[0,1]$ a fração desta massa indeterminada que corresponde efetivamente a chuva; qualquer probabilidade de chuva compatível pode escrever-se como $0.42+0.40t$. O intervalo descreve a liberdade na escolha do estado do tempo real, que provém da resolução dos registos. Construir um intervalo de confiança para o erro de amostragem exigiria adicionalmente um modelo de amostragem repetida.

[![A massa não resolvida cobre o intervalo de 0,42 a 0,82. Reparti-la por igual dá 0,62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

O BetP da figura corresponde a $t=0.5$, isto é, à repartição por igual de registos com resolução insuficiente entre dias de chuva e dias sem chuva.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

O código reparte os registos com resolução insuficiente em duas entradas, de 0,25 e 0,15. Apontam para o mesmo conjunto e por isso são primeiro acumuladas. Escrever diretamente a mesma chave duas vezes deixaria apenas a última atribuição num dicionário do Python.

## 1.3　Podem diferentes acontecimentos atingir os seus limites superiores ao mesmo tempo? {#_3}

Ler cada limite isoladamente não significa que possam ser atingidos ao mesmo tempo. Considere três locais candidatos, A, B e C. Só se sabe que a massa de o pacote estar em A ou B é 0,6, e a de estar em B ou C é 0,4. O limite superior de A é 0,6, e o limite superior de B é 1. Podem ambos atingir os limites superiores simultaneamente?

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**Solução.** Se a probabilidade de A atingir 0,6, toda a massa do elemento focal {甲, 乙} vai para A. Nesse caso B só pode receber no máximo 0,4 de {乙, 丙}. Os dois limites superiores dependem de alocações diferentes da mesma massa e não podem ser atingidos simultaneamente. Todas as distribuições de probabilidade que satisfazem $P(A)\geq\operatorname{Bel}(A)$ (para todos os acontecimentos $A$) formam o **conjunto credal** (credal set).

## 1.4　Representar as probabilidades compatíveis como uma região {#credal-set}

O facto de os limites superiores não poderem ser atingidos simultaneamente mostra que por trás destes limites há mais de uma distribuição de probabilidade compatível. Seja $x$ a parte da primeira massa atribuída a A, e $z$ a parte da segunda massa atribuída a C. Pela ordem A, B, C, a alocação é

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

Representar apenas $x$ no eixo horizontal e $z$ no vertical dá um retângulo. Escrevendo também a probabilidade de B, os quatro vértices ficam todos no plano onde as três probabilidades somam 1. Experimente atribuir toda a massa de cada elemento focal a um dos locais para listar estas quatro alocações extremas.

[![Os quatro cantos mostram as alocações extremas para A, B e C. No canto superior direito, B recebe zero.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

Porque basta olhar para os quatro vértices? A probabilidade do acontecimento é uma função linear das coordenadas, e qualquer ponto interior pode escrever-se como média ponderada dos quatro vértices. Experimente de novo: sejam 2, 5 e 1 os custos de enviar o pacote para A, B e C, respetivamente. O custo esperado é $5-3x-4z$, com mínimo 1,6 e máximo 5. Se apenas se calcularem os limites individuais de cada local, é fácil substituir por engano os três limites inferiores ao mesmo tempo, obtendo uma alocação cujas probabilidades somam zero. [Cuzzolin, The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　Leitura opcional: quando se pode falar de 90% de cobertura? {#calibration}

Volte aos registos de chuva. 0,42 e 0,82 são dois limites de probabilidade para o mesmo acontecimento. Dão um intervalo de valores compatíveis e não contêm um modelo de amostragem repetida. Para traçar um intervalo para um parâmetro desconhecido, é preciso especificar também como os dados variam sob medição repetida. Leia o exemplo gaussiano de Martin e Liu. Suponha que a medição $X$ segue uma distribuição normal de média $\theta$ e variância 1, e que se observa $x=5$. Seja $\Phi$ a função de distribuição normal padrão.

No parâmetro verdadeiro, $U=\Phi(X-\theta)$ distribui-se uniformemente entre 0 e 1. Sortee-se outro número uniforme independente $V$ e cubra-se o $U$ desconhecido com um intervalo aleatório centrado em 0,5 e de raio $|V-0.5|$. Substituindo um valor candidato $t$, a probabilidade de o intervalo conter $\Phi(x-t)$ é o seu Pl de ponto único. [Equações (2.7), (2.12) e (3.4) do original](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

Conservar os candidatos com Pl superior a 0,1 dá o intervalo aberto entre os dois extremos acima. Porque é que a cobertura é exatamente 90%? No parâmetro verdadeiro, a condição simplifica-se para $0.05<U<0.95$, e a probabilidade de medições repetidas caírem neste intervalo é 0,9. Os dois extremos estão nas unidades da medição, e 90% descreve a frequência com que intervalos construídos repetidamente cobrem o parâmetro fixo.

## 1.6　Fontes primárias e implementação {#_4}

Os dois limites provêm, na verdade, da mesma construção. Dempster deduz as probabilidades superior e inferior a partir de um espaço de probabilidade existente e de uma aplicação multivaluada. Shafer descreve diretamente o suporte evidencial com massas sobre conjuntos e discute como combinar evidência de fontes diferentes. Nguyen estuda por si só a relação entre conjuntos aleatórios e funções de crença. Lendo-os lado a lado, circule primeiro os objetos que carregam probabilidade em cada artigo e depois descubra de onde vêm os conjuntos. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen, Obras escolhidas, capítulo 5](https://doi.org/10.1007/978-3-540-44792-4_5)

Abra a [implementação de bel](../../api/math/func.md#dstz.math.func.bel) e encontre `focal.issubset(hypothesis)`. Depois leia a [implementação de pl](../../api/math/func.md#dstz.math.func.pl) para ver como `isdisjoint` filtra os conjuntos disjuntos. Confirme os dois extremos com o [diagrama do estado do tempo](../evidence.md).

Bel e Pl são ambos somas acumuladas sobre subconjuntos, e a leitura é unidirecional: dadas as massas, podemos calcular os dois limites; para recuperar das massas o quanto um determinado conjunto recebeu, é preciso inverter a acumulação. A próxima unidade inverte esta acumulação, resolvendo a massa de cada elemento focal a partir de Bel e Pl.

## 1.7　Recursos relacionados {#resources}

Calcular os quatro vértices à mão só funciona com duas variáveis; com mais variáveis, o problema passa para um solver. Use o [solver de programação linear do SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) para verificar os limites inferior e superior do custo de envio. Tome as variáveis $(x,z)$, defina `bounds=[(0, 0.6), (0, 0.4)]` e os coeficientes do objetivo `[-3, -4]`, e some de novo a constante 5 ao mínimo. Para o máximo, troque o sinal dos coeficientes do objetivo e subtraia a 5 o mínimo obtido.

## 1.8　Referências {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[Próxima unidade: recuperar as massas a partir da crença](transforms.md) · [Percurso de aprendizagem](index.md)
