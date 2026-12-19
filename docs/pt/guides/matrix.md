# O método matricial de Smets e a combinação rápida

O radar diz que vai chover e a estação terrestre diz que estará limpo. Na [tabela de interseção dos dois relatórios](evidence.md#forecast-conflict) calculámos um conflito de 0,18. Com apenas quatro células, preencher a tabela célula a célula é cómodo. Se cada relatório tivesse 1 024 elementos focais, seria preciso preencher mais de um milhão de células. Pode-se calcular diretamente cada termo do resultado?

A ideia de Smets é mudar de pergunta. Para cada conjunto $A$, pergunta-se primeiro se a interseção **contém** $A$, e depois recupera-se a massa da interseção **exatamente igual** a $A$. A primeira pergunta permite que cada fonte seja calculada de forma independente, multiplicando no fim os números na mesma posição.

## Deixar primeiro uma resposta que se possa verificar

Suponha-se que as duas fontes são independentes e falam do tempo no mesmo instante e no mesmo local. O radar atribui 0,6 à chuva, a estação terrestre atribui 0,3 ao céu limpo, e cada uma reserva a restante massa para o conjunto completo. Use-se $R$ para chuva, $D$ para céu limpo e $\Omega=\{R,D\}$. Execute os blocos de código pela ordem indicada com o backend NumPy por defeito.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

As quatro posições são, pela ordem, o conjunto vazio, chuva, céu limpo e conjunto completo. `conjunctive_rule` interseta dois a dois e soma os produtos com a mesma interseção. Só o par "chuva encontrou céu limpo" não tem interseção, pelo que o primeiro termo é $0.6\times0.3=0.18$. Os dois vetores de massa têm de usar o mesmo `frame`, caso contrário as posições de chuva e céu limpo ficam desalinhadas.

## Porque é que passar a uma função comum permite multiplicar diretamente

[![Multiplying the commonalities row by row and inverting yields masses 0.18, 0.42, 0.12 and 0.28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

Use-se $B,C$ para os conjuntos candidatos dados pelos dois relatórios. Para que a interseção contenha um conjunto dado $A$, ambos os lados têm de conter $A$.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

Somando as massas de todos os elementos focais de um relatório que contêm $A$ obtém-se a função comum $q(A)$. A independência faz com que a massa conjunta de cada par de elementos focais seja igual ao produto dos dois termos. Assim se pode separar a soma sobre todos os pares.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

Por exemplo, os dois elementos focais do radar permitem chuva, e na estação terrestre só o conjunto completo permite chuva. Após a conjunção, a massa que permite chuva é $1\times0.7=0.7$, que inclui os 0,28 que permitem ambos os estados de tempo.

| Conjunto a conter | Radar $q_1$ | Estação terrestre $q_2$ | Ambos contêm $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| Conjunto vazio | 1 | 1 | 1 |
| Chuva | 1 | 0.7 | 0.7 |
| Céu limpo | 0.4 | 1 | 0.4 |
| Conjunto completo | 0.4 | 0.7 | 0.28 |

## Escrever esta tabela como matriz

Considere-se a massa $m$ como vetor coluna. As linhas da matriz $M_q$ representam os conjuntos sobre os quais se pergunta, e as colunas os elementos focais que fornecem massa. Escreve-se 1 quando o conjunto da coluna contém o conjunto da linha e 0 nas restantes posições. A segunda linha seleciona chuva e conjunto completo e calcula exatamente o "permite chuva" anterior.

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` faz o produto interno de cada linha da matriz com o vetor de massa. Na combinação usa-se `q1 * q2` com **multiplicação elemento a elemento** (produto de Hadamard, escrito $\odot$), conservando uma resposta para cada conjunto. O produto interno `q1 @ q2` de dois vetores unidimensionais soma os quatro termos e dá 2,38, valor com que já não se distingue chuva de céu limpo.

### Recuperar a massa a partir da função comum

Calcula-se de baixo para cima na tabela. O conjunto completo não tem superconjuntos maiores, pelo que a sua massa é 0,28. A massa que apoia apenas chuva é $0.7-0.28=0.42$, e a que apoia apenas céu limpo é $0.4-0.28=0.12$. Subtraindo estes três termos ao total 1, sobram 0,18 no conjunto vazio. Este passo chama-se inversão de Möbius.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

No código resolve-se diretamente a equação $M_qm_{\cap}=q_{\cap}$. `matrix_rule` reúne a transformação, a multiplicação e a resolução numa única chamada.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

A conjunção conserva primeiro o conflito. Para normalizar pela regra de Dempster, divide-se a massa não vazia pelo total não vazio 0,82 e coloca-se o conjunto vazio a zero. Em conflito total, o total não vazio é zero e `ds_rule` lança `ValueError`.

Repare na primeira linha da tabela. Todos os conjuntos contêm o conjunto vazio, pelo que $q(\varnothing)$ da transformação vetorial é a **massa total**, igual a 1 mesmo depois da conjunção. O conflito lê-se em `raw[0]`. A consulta escalar [`q`](../api/math/func.md#dstz.math.func.q) do DSTZ soma apenas elementos focais não vazios; neste exemplo, consultar o conjunto vazio dá 0,82.

### Como a matriz de combinação de Smets se torna diagonal

Fixando o relatório do radar, denote-se por $S_1$ a matriz "conjunção com o radar". Smets chama-lhe matriz de especialização de Dempster (specialization matrix). Suponha-se que a estação terrestre atribui toda a massa ao $j$-ésimo conjunto: para onde vai essa massa depois da conjunção? A coluna $j$ dá a resposta. O símbolo $\operatorname{diag}(q_1)$ na fórmula coloca os termos de $q_1$ na diagonal e zeros nas restantes posições.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

O índice 2 corresponde a céu limpo. Os 0,6 com que o radar apoia apenas chuva caem no conjunto vazio ao intersetar com céu limpo, e os restantes 0,4 ficam em céu limpo. A estação terrestre atribui de facto 0,3 a céu limpo, pelo que esta coluna contribui com $0.3\times0.6=0.18$ de conflito.

Nas coordenadas de massa, uma coluna pode distribuir massa por várias posições. Nas coordenadas da função comum, $M_q S_1 M_q^{-1}$ só tem valores na diagonal: a $j$-ésima componente multiplica apenas o seu próprio coeficiente $q_1[j]$. É esta a interpretação matricial da multiplicação elemento a elemento.

## Que matriz usar ao tomar a união

A regra disjuntiva entrega a união à massa de cada par de elementos focais. Para que a união caia dentro de $A$, ambos os lados têm de cair dentro de $A$. Usa-se então a soma por subconjuntos $b$ (implicability), que inclui também a massa do conjunto vazio. Na mesma ordem de subconjuntos, a matriz de soma por subconjuntos $M_b$ é exatamente a transposta de $M_q$.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

Desta vez as uniões dos quatro pares dão todas o conjunto completo. Com uma entrada que contenha conflito, é preciso distinguir $b(A)$ de $\operatorname{Bel}(A)$; a diferença entre as duas é $m(\varnothing)$. O uso de `powerset_transform(..., domain="implicability")` permite conservar este termo.

## Onde é que a aceleração poupa trabalho

A matriz explícita facilita a verificação de cada coeficiente. No cálculo em lote propriamente dito, `powerset_transform` aproveita a estrutura repetida da matriz e soma e subtrai por bits binários. Tomando o vetor do radar, trata-se primeiro o bit da chuva e depois o do céu limpo. Em cada ronda emparelham-se apenas as duas posições que diferem nesse bit.

| Passo | Conjunto vazio | Chuva | Céu limpo | Conjunto completo |
| --- | ---: | ---: | ---: | ---: |
| Massa inicial | 0 | 0.6 | 0 | 0.4 |
| Somar a componente com chuva à componente correspondente sem chuva | 0.6 | 0.6 | 0.4 | 0.4 |
| Somar a componente com céu limpo à componente correspondente sem céu limpo | 1 | 1 | 0.4 | 0.4 |

No fim da segunda ronda, as quatro posições são exatamente o resultado de `Mq @ left`. A inversão substitui a soma de cada par por uma subtração. Para tratar vários relatórios ao mesmo tempo, coloque os subconjuntos na última dimensão. Abaixo cada relatório ocupa uma linha, pelo que a verificação da multiplicação matricial à direita usa a transposta `Mq.T`.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Com $n$ átomos, uma transformação rápida executa $n$ rondas e atualiza $2^{n-1}$ posições em cada uma. Duas transformações diretas, uma inversa e as $2^n$ multiplicações intermédias dão no total um tempo de $O(n2^n)$ e um espaço de $O(2^n)$ por vetor.

Com 10 átomos, enumerar dois a dois as duas tabelas completas de massa obrigaria a verificar $4^{10}=1\,048\,576$ pares. Pelos passos matemáticos, as três transformações fazem 15 360 somas e subtrações, e entre as duas funções comuns bastam 1 024 multiplicações de componentes correspondentes. O tempo real depende ainda do backend, da leitura e escrita dos arrays e do tamanho do lote. Por exemplo, a implementação NumPy multiplica em cada ronda por um fator de sinal. Nos dois relatórios iniciais, com dois elementos focais cada, calcular diretamente as quatro interseções é muito prático.

### Exercício: quando chega um terceiro relatório independente

Uma terceira fonte atribui 0,5 à chuva e 0,5 ao conjunto completo. Preveja primeiro o conflito. Os 0,18 originais continuam no conjunto vazio, e metade dos 0,12 que antes apoiavam apenas céu limpo encontra chuva, pelo que o conflito deve subir para 0,24. Se interessar apenas o resultado final, pode-se multiplicar sempre no espaço das funções comuns e inverter uma única vez no fim.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

Aqui `axis=0` multiplica ao longo das fontes e conserva todos os subconjuntos. Reenviar o mesmo relatório calcula duas vezes o apoio da mesma fonte, pelo que é preciso verificar a origem das mensagens antes de usar esta abordagem.

## O que se pode ler quando a frequência é zero ou π

Mantém-se a ordem de subconjuntos `∅, A, B, AB`. Na origem, todas as massas têm o mesmo sinal, pelo que o valor espectral é 1.
Colocando a frequência de A em π, os dois termos que contêm A mudam de sinal. No exemplo seguinte, a massa que contém A é
`0.3 + 0.5 = 0.8`, e o valor nesse ponto de frequência é `0.2 - 0.8 = -0.6`.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

Basta estes vértices para recuperar todas as massas. Se se quiser ver também a fase das frequências intermédias, distribua-se uma grelha pela ordem dos átomos, com cada eixo a começar em 0 e a ocupar em intervalos iguais um período completo, omitindo o 2π repetido. `indexing="ij"` garante que o primeiro eixo corresponde a A e o segundo a B.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

A derivada parcial mista da transformada de Fourier na origem, multiplicada por $i^{|S|}$, dá exatamente a soma das massas dos elementos focais que contêm $S$ e $q(S)$.
Assim se podem calcular todas as derivadas mistas na origem com `powerset_transform(m)` de uma só vez. Multiplicando os espectros Walsh–Hadamard de duas evidências e invertendo obtém-se a diferença simétrica. Se ambos os lados apoiarem apenas A, o ou exclusivo coloca a massa no conjunto vazio e o ou inclusivo no conjunto completo.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

Ver [Fourier transform of basic probability assignment, equações (22)–(24), (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) e [Walsh-Hadamard Transform of Basic Probability Assignment, exemplo 2, proposição 8](https://doi.org/10.1007/978-3-032-41960-6_30).

## Escolher a interface e ler o texto original

| Dados disponíveis | Por onde começar |
| --- | --- |
| Dicionários com poucos elementos focais | Usar a [interseção dois a dois](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) para conservar o conflito |
| Verificação linha a linha da matriz | Usar a [construção das matrizes de transformação](functions/math/matrix/const.md) e [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) |
| Dois lotes de vetores já codificados | Usar [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) para conjunção ou disjunção |
| Vários relatórios independentes, apenas a massa final | Usar [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform) para transformar, multiplicar ao longo das fontes e inverter uma vez |

- P. Smets (2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). A [cópia pública do autor](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18) trata da transformação rápida na secção 3, e as tabelas 11 e 12 da secção 10.1 apresentam respetivamente a diagonalização das matrizes de conjunção e de disjunção. No texto, `QfrM` e `BfrM` correspondem aqui a $M_q$ e $M_b$.
- R. Kennes e P. Smets (UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). Compare a transformação rápida com a [implementação de `powerset_transform`](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) e observe como cada ronda emparelha os subconjuntos.
