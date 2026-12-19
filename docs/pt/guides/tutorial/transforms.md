# 2　Massas, função de comunalidade e inversão

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: Dadas cotas ou somas de superconjuntos acumuladas a partir das massas, como recuperar a massa atribuída independentemente a cada conjunto e converter a conjunção de duas evidências numa operação termo a termo?
    - **Orientação**: A soma de subconjuntos não se decompõe termo a termo pela interseção; qual será o sistema de quantidades que converte a conjunção em multiplicação termo a termo? E como se convertem mutuamente estas novas coordenadas e as massas originais?
    - **Método**: A inversão de Möbius regressa das cotas às massas, e a função de comunalidade regressa das massas às somas de superconjuntos; a conjunção multiplica-se termo a termo em $Q$ e depois inverte-se.
    - **Limites**: A expansão padrão assume $m(\varnothing)=0$, e a massa do conjunto vazio trata-se segundo a secção 2.5; a conversão continua a percorrer $2^n$ termos.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Massas, função de comunalidade e inversão))
    2.1 De subconjuntos a superconjuntos
      Comunalidade multiplica termo a termo
      Conjunção reduzida a multiplicação
    2.2 Diferença entre Pl e Q
      Interseção e inclusão
      Diferença máxima de 1
    2.3 Matrizes de combinação
      Comparar as duas matrizes coluna a coluna
    2.4 Verificação por inversão
      Critério de massa negativa
      Monotonicidade não basta
    2.5 Duas convenções com o conjunto vazio
      Massa total e visão dos conjuntos não vazios
    Limites e custos
      Convenção do conjunto vazio
      Dimensão da travessia
```

### Revisão do que precede

A unidade 1 fez cada registo apontar para um conjunto de condições meteorológicas compatíveis e somou as probabilidades dos registos que mapeiam para o mesmo conjunto para obter massas: 0.42 para $\{雨\}$, 0.18 para $\{晴\}$ e 0.40 para $\{雨,晴\}$. Ao consultar um acontecimento, somam-se as massas dos elementos focais inteiramente contidos no acontecimento para obter a crença, e somam-se as massas dos elementos focais que intersetam o acontecimento para obter a plausibilidade; assim, as cotas inferior e superior da chuva leem-se como $\operatorname{Bel}(雨)=0.42$ e $\operatorname{Pl}(雨)=0.82$.

Estas duas cotas são acumuladas termo a termo a partir de toda a tabela de massas, pelo que ler cada cota obriga a percorrer os elementos focais. Nas cotas acumuladas não se vê quanto recebeu cada conjunto por si; para voltar das cotas às massas é preciso inverter outra vez, e ao juntar duas evidências há ainda que intersetar par a par, com o número de pares a crescer com o quadrado do número de elementos focais. O que este capítulo pretende responder é se é possível inverter cada conjunto independentemente a partir destas cotas, e se é possível mudar de sistema de quantidades para transformar a conjunção de duas evidências numa operação termo a termo.

### Limitações do que precede

Tome-se o quadro binário $\Omega=\{a,b\}$; as massas dos quatro conjuntos, as duas cotas e a função de comunalidade formam uma tabela:

| Acontecimento | Massa $m$ | Crença Bel | Plausibilidade Pl | Comunalidade $Q$ |
| --- | ---: | ---: | ---: | ---: |
| Conjunto vazio | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **A massa dos conjuntos não singulares tem de ser invertida**: A coluna Bel da tabela tem apenas 0, 0.4, 0.1 e 1; neste exemplo as massas dos singletons leem-se diretamente de Bel, mas quanto recebeu $\{a,b\}$ por si só ainda exige subtrair os dois singletons a $\operatorname{Bel}(\{a,b\})=1$, o que dá 0.5.
- **Dimensão da acumulação termo a termo**: Com três átomos e 7 subconjuntos não vazios, são necessários $3^3-2^3=19$ grupos de adições e subtrações.
- **Crescimento com o número de átomos**: Quatro átomos dão 65 grupos, oito átomos 6305 grupos, e vinte átomos cerca de $3.5\times10^{9}$ grupos.
- **A monotonicidade não garante massa não negativa**: Na secção 2.4, com cotas inferiores de 0 nos três singletons, 0.6 nos conjuntos binários e 1 no conjunto completo, a massa invertida do conjunto completo é $1-3\times0.6=-0.8$.
- **O emparelhamento mantém-se**: Para juntar duas evidências interseta-se par a par; com $p,q$ elementos focais o número de pares é $pq$, que para tamanhos iguais é quadrático (unidade 4).

### Intuições desta unidade

- **Inversão de Möbius**: A $\operatorname{Bel}(A)$ subtraem-se as massas de todos os subconjuntos próprios não vazios; o resto é $m(A)$, calculado por ordem crescente do tamanho dos conjuntos.
- **Recursão fechada**: Todos os subconjuntos próprios de $A$ são menores que $A$, pelo que cada passo usa apenas termos já calculados, e o resultado da inversão é único.
- **Função de comunalidade**: $Q(A)=\sum_{B\supseteq A}m(B)$ substitui a soma por uma soma de superconjuntos, e a conjunção passa a ser multiplicação termo a termo seguida de inversão.
- **Razão para os superconjuntos**: A interseção conter $A$ equivale a ambos os lados conterem $A$; a soma de subconjuntos não chega à mesma conclusão.

!!! important "Fórmulas centrais"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### Limites e custos

- **Premissa da inversão**: A expansão padrão assume que o termo do conjunto vazio é zero; quando é preciso recuperar $m(\varnothing)$, fornece-se a massa total segundo a secção 2.5, e quando a massa de conflito fica no conjunto vazio tratam-se as duas convenções para $Q(\varnothing)$ em separado.
- **Custo da travessia dos subconjuntos**: A conversão entre as três representações continua a percorrer $2^n$ termos; $n$ átomos exigem $O(n2^n)$ operações, e o número de termos da transformada rápida da secção 2.5 não diminui.
- **A entrada já está dada**: A inversão assume que a tabela de massas não muda com mensagens posteriores; num quadro finito, as cotas superiores e as massas convertem-se mutuamente por inversão, mas para obter uma função de massa legítima é preciso que os extremos estejam corretos e que os coeficientes de Möbius sejam não negativos (secção 2.4).
- **A discriminação tem de ser feita antes**: O exemplo de valores negativos da secção 2.4 mostra que a monotonicidade não é suficiente; é preciso verificar primeiro que os coeficientes de Möbius são não negativos.

!!! warning "Erros frequentes"
    Na secção 2.4, as cotas inferior e superior são monótonas mas a inversão dá $-0.8$; substituir $m(\varnothing)=0$ numa tabela de massas com conflito calcula mal $Q(\varnothing)$.

## 2.1　Trocar subconjuntos por superconjuntos {#_1}

A inversão dá as massas, mas a combinação continua a exigir interseções par a par, e a soma de subconjuntos não se decompõe termo a termo com a interseção: a interseção cai dentro de $A$ sem que nenhum dos lados tenha de cair dentro de $A$. A função de comunalidade (*commonality*) pergunta “quanta massa foi dada a conjuntos candidatos que contêm $A$ por completo”. Use-se $B$ para representar os elementos focais que entram na soma.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

Ao perguntar por um singleton, “intersetar” e “conter” são a mesma coisa. Ao perguntar por dois átomos, Pl exige que apareça pelo menos um, enquanto $Q$ exige que apareçam todos. Para uma conjunção não normalizada de fontes independentes, a interseção de dois conjuntos candidatos conter $A$ equivale exatamente a ambos os lados conterem $A$ cada um por si. Por isso as duas funções de comunalidade podem multiplicar-se termo a termo, e depois inverte-se uma vez.

[![Bel soma sobre os subconjuntos de {a}. Q soma sobre os superconjuntos de {a}. As duas somas são 0.4 e 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

Os índices do vetor estão dispostos em binário. O bit menos significativo representa a, o segundo bit representa b, pelo que o índice 3 representa o conjunto completo. A última linha calcula exatamente a conjunção não normalizada de duas tabelas de massas iguais e evidências independentes. Tomando o singleton a como exemplo, a massa cuja interseção contém a é $0.9^2=0.81$; subtraindo a massa cuja interseção é o conjunto completo, $0.5^2=0.25$, obtém-se $0.56$. Os dois emparelhamentos de singletons mutuamente exclusivos contribuem cada um com $0.4\times0.1$, pelo que a massa do conjunto vazio é 0.08. Se as duas mensagens tiverem a mesma fonte, veja-se [evidência repetida](conflict.md).

## 2.2　Aquecimento: quanto podem divergir o Pl e a comunalidade de um acontecimento {#pl}

Bel, Pl e $Q$ são todos acumulados a partir das massas, e as condições de soma só diferem um pouco: Bel exige que os elementos focais caiam inteiramente dentro de $A$, Pl exige que os elementos focais intersectem $A$, e a diferença entre estas duas cotas vem dos elementos focais que contêm átomos exteriores a $A$; $Q$ exige que os elementos focais contenham $A$, e a sua diferença em relação a Pl vem dos elementos focais que cobrem apenas uma parte de $A$. Para um acontecimento não vazio $A$, qual é a diferença máxima entre Pl e $Q$? Sejam três átomos ordenados por a, b, c, e dois elementos focais {a,b} e {a,c} com massas 0.3 e 0.7, respetivamente. Faça-se $A=\{b,c\}$. Para cada elemento focal $B$, verificam-se sucessivamente $B\subseteq A$, $B\cap A\ne\varnothing$ e $B\supseteq A$, e a partir daí calculam-se Bel, Pl e $Q$.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**Solução.** Os dois elementos focais contêm a, que está fora do acontecimento $A$, pelo que $\operatorname{Bel}(A)=0$. Um interseta $A$ por b e o outro por c, pelo que $\operatorname{Pl}(A)=0.3+0.7=1$. Ambos os elementos focais omitem um membro de $A$, pelo que $Q(A)=0$. Neste exemplo $A=\{b,c\}$ é não vazio, e a diferença entre Pl e $Q$ atinge o valor máximo 1; quando $A=\varnothing$, calcula-se à parte segundo a convenção da secção 2.5.

Junte-se mais uma mensagem com toda a massa atribuída a {b,c}. Experimente fazer a conjunção e a disjunção. A primeira conserva a interseção e a segunda conserva a união. A união de dois conjuntos estar contida num conjunto exige exatamente que ambos os lados estejam contidos nele, pelo que na disjunção se multiplicam as somas de subconjuntos (`implicability`), isto é, $I(A)=\sum_{B\subseteq A}m(B)$. Esta soma inclui o termo do conjunto vazio, sendo igual a Bel apenas quando $m(\varnothing)=0$.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

A primeira linha tem dois termos atribuídos a b e a c. Na segunda linha, seja qual for o elemento focal de partida, a união dá o conjunto completo. Se se mudar a massa de `extra` para o singleton b, quanta massa cai no conjunto vazio após a conjunção? Só {a,c} lhe é disjunto, pelo que o conflito é 0.7.

## 2.3　Recalcular as duas matrizes de combinação de Smets {#smets-table}

Escrever a conjunção como multiplicação termo a termo em $Q$ exige uma verificação externa: abaixo recalculam-se coluna a coluna duas matrizes de combinação, com a diagonal da matriz de conjunção a ser igual termo a termo a $Q$ e a diagonal da matriz de disjunção a ser igual termo a termo à soma de subconjuntos. Os dados originais vêm do [artigo sobre as matrizes de Smets](https://doi.org/10.1016/S0888-613X%2802%2900066-X), comparando com as duas matrizes da [tabela 10 da secção 10 do manuscrito do autor](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18). A última coluna da matriz de conjunção $S$ é igual à primeira coluna da matriz de disjunção $G$. Por ordem crescente do número de linha, guarda-se esta coluna em `published` como o vetor de massas da primeira evidência. As oito posições são, por ordem, o conjunto vazio, a, b, ab, c, ac, bc, abc, onde bc abrevia o conjunto {b,c}.

Porque é que se leem estas duas colunas? A coluna $j$ da matriz dá o resultado da combinação quando a segunda evidência coloca toda a massa no conjunto $j$. Qualquer conjunto intersetado com o conjunto completo, ou unido com o conjunto vazio, dá ele próprio. Usando as oito linhas da matriz identidade, uma a uma, como segunda evidência, calculam-se de uma vez oito grupos de resultados. A interface de arrays devolve um grupo por linha; transposta, permite comparar coluna a coluna com o artigo original.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**Cálculo manual da sétima coluna.** O índice 6 corresponde a bc. A massa que fica em bc depois da conjunção vem de bc e de abc, no total $0.13+0.02=0.15$, igual a $Q(bc)$. A massa que fica em bc depois da disjunção vem do conjunto vazio, b, c e bc, no total $0.10+0.20+0.27+0.13=0.70$. Retirando os 0.10 do conjunto vazio obtém-se $\operatorname{Bel}(bc)=0.60$. À massa que interseta bc há ainda que somar ab, ac e abc, pelo que $\operatorname{Pl}(bc)=0.85$.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

As duas últimas verificações estendem a todas as coleções o raciocínio feito acima para bc. Continue a ler as tabelas 11 e 12 do artigo original, ou compare com [método matricial e combinação rápida](../matrix.md) e o [código-fonte de combine_vectors](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), para encontrar a linha em que a conjunção e a disjunção escolhem direções diferentes de transformação.

## 2.4　Testar uma tabela ao contrário {#_2}

A inversão tem ainda outro uso: dada uma coleção de cotas inferiores, se a massa obtida por inversão for negativa, então essa coleção de números não pode provir de qualquer atribuição não negativa. Suponha-se que as cotas inferiores dos três singletons x, y e z são todas zero, que a cota inferior de quaisquer dois juntos é 0.6 e que a cota inferior do conjunto completo é 1. Esta coleção de cotas inferiores é monótona relativamente ao tamanho dos conjuntos; pode ser gerada por massas não negativas?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**Solução.** Cada um dos três conjuntos binários exige 0.6, e ao conjunto completo resta apenas $1-3\times0.6=-0.8$. A monotonicidade não garante que a tabela possa ser representada por uma função de massa. Num quadro finito, só quando os extremos estão corretos e os coeficientes de Möbius são todos não negativos se obtém uma função de crença normalizada. Pode ainda alterar-se a cota inferior dos singletons para 0.2; nesse caso cada conjunto binário exige mais 0.2, e ao conjunto completo continua a faltar 0.2.

## 2.5　Duas convenções com o conjunto vazio {#_3}

A expansão da inversão assume por omissão $m(\varnothing)=0$, mas nos dados reais o conjunto vazio traz frequentemente massa de conflito; qual convenção usar para o termo do conjunto vazio tem de ser esclarecido primeiro. A `powerset_transform` da interface de vetores conserva todos os termos, pelo que $Q(\varnothing)$ é igual à massa total. A [função esparsa q](../../api/math/func.md#dstz.math.func.q) do DSTZ só acumula elementos focais não vazios. No exemplo abaixo, a diferença entre as duas é exatamente o conflito. `belief_transform` usa a massa total dada para recuperar o termo do conjunto vazio, com massa total por omissão 1; quando a massa total não é 1, tem de se passar `total_mass=`.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

Siga-se de [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) até [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform). Cada passagem trata apenas um bit de cada vez, somando na direção direta e subtraindo na inversa. $n$ átomos exigem $O(n2^n)$ operações e continuam a guardar-se $2^n$ números. Quando há poucos elementos focais, pode percorrer-se diretamente a tabela esparsa. [Chateauneuf e Jaffray, capítulo 19 da coleção](https://doi.org/10.1007/978-3-540-44792-4_19) · [artigo original da transformada rápida](https://arxiv.org/abs/1304.1122)

O que fica por resolver é a escala e as premissas: a conversão entre as três representações continua a fazer-se termo a termo sobre $2^n$ termos, e o termo do conjunto vazio continua a tratar-se à parte segundo a convenção adotada. Estas conclusões assumem todas que a evidência já está dada; como atualizar a massa quando chega uma nova mensagem é o problema que o capítulo seguinte retoma.

## 2.6　Recursos relacionados {#resources}

O [catálogo de software da BFAS](https://www.bfasociety.org/#software) lista várias implementações de funções de crença. Antes de recalcular a tabela 10 com a caixa de ferramentas TBM que aí aparece, alinhe-se primeiro a posição do conjunto vazio, a ordem dos subconjuntos e a orientação das linhas e colunas.

## 2.7　Referências {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[Unidade seguinte　Depois de conhecer um acontecimento](conditioning.md) · [Percurso de aprendizagem](index.md)
