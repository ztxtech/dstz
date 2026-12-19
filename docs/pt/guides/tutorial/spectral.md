# 20　Dois tipos de espetro do vetor de massa

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: é possível encontrar um conjunto de coordenadas em que uma combinação como a conjunção ou a diferença simétrica se faça coordenada a coordenada, com transformação invertível e resultado recuperável como vetor de massa.
    - **Orientação**: que conjunto de coordenadas transforma a conjunção não normalizada par a par em multiplicação ponto a ponto? Ao multiplicar ponto a ponto dois espetros e aplicar a transformação inversa, obtém-se a diferença simétrica ou a interseção?
    - **Método**: a conjunção multiplica termo a termo nas coordenadas da função comum; a diferença simétrica usa a matriz de Walsh–Hadamard (que é também um caso particular da transformada de Fourier nos pontos de frequência padrão).
    - **Limites**: as duas construções exigem uma ordem convencionada dos átomos para ordenar os índices; o produto dos espetros de Walsh (e o produto de Fourier nos pontos de frequência padrão) corresponde à diferença simétrica e não à interseção.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Dois tipos de espetro do vetor de massa))
    20.1 Transformação de Walsh–Hadamard
      Índices fixos dos átomos
      Matriz de sinais invertível
    20.2 Pontos de frequência de Fourier
      Um ponto de frequência dá dois constrangimentos reais
      A grelha corresponde às quatro linhas
    20.3 Produto de espetros
      A conjunção usa a função comum
      O produto de espetros de Walsh dá a diferença simétrica
    Limites
      Trocar a ordem dos átomos reordena os índices
      Elementos focais contínuos não são tratados
```

### Revisão do material anterior

A unidade 2 substitui a massa pela função comum $Q(A)=\sum_{B\supseteq A}m(B)$, ou seja, soma as massas dos elementos focais que contêm $A$; a conjunção não normalizada transforma-se nela em multiplicação termo a termo $Q_{\cap}(S)=Q_1(S)Q_2(S)$. No exemplo da unidade 2, $Q(\varnothing)=1$, $Q(\{a\})=0.9$, $Q(\{b\})=0.6$ e $Q(\{a,b\})=0.5$; duas tabelas de massa iguais e evidências independentes multiplicam termo a termo os valores de $Q$ e invertem depois, dando $\{a\}$ a massa $0.9^2-0.5^2=0.56$ e o conjunto vazio $1-0.9^2-0.6^2+0.5^2=0.08$. A conjunção da unidade 4 emparelha pela interseção; contando todos os $2^n$ subconjuntos (incluindo o conjunto vazio e os termos de massa nula), os 4 termos de dois átomos exigem 16 pares e os 8 termos de três átomos exigem 64 pares; contando apenas elementos focais não vazios são 9 e 49 pares; a unidade 17 usa nós de árvore e a unidade 18 usa amostragem, trocando escala por hipóteses estruturais ou erro aleatório.

Todos estes métodos ficam em coordenadas organizadas por subconjuntos. As transformações direta e inversa da função comum exigem cada uma $O(n2^n)$ operações e continuam sem se colocar lado a lado com outro conjunto de coordenadas invertíveis; atribuir a cada elemento focal um índice fixo, construir com uma matriz de coeficientes positivos e negativos uma transformação e confirmar se a multiplicação termo a termo nestas coordenadas recupera a interseção ou a diferença simétrica não estava definido.

### Limitações anteriores

- **Custo do emparelhamento**: contando todos os subconjuntos (incluindo o conjunto vazio e os termos de massa nula), quatro termos em dois átomos dão 16 pares e oito termos em três átomos dão 64 pares; cada átomo adicional quadruplica o número de pares. Contando apenas elementos focais não vazios são 9 e 49 pares.
- **Soma por subconjuntos**: ler $\operatorname{Bel}(A)$ ainda exige somar uma vez mais pelos subconjuntos de $A$.
- **Conjunção não decomponível**: $m_{\cap}(S)$ é determinada pelas duas tabelas como um todo, e não existe fórmula que dependa apenas de $m_1(S)$ e $m_2(S)$.
- **Contornos existentes**: a unidade 17 usa nós de árvore e a unidade 18 usa amostragem, ao custo de hipóteses estruturais ou erro aleatório.
- **Coordenadas da função comum não comparadas com o espetro**: a unidade 2 já transformou a conjunção em multiplicação termo a termo com a função comum, com transformações direta e inversa de custo $O(n2^n)$ cada, mas sem a colocar lado a lado com a transformação espetral.

### Ideias-chave desta unidade

- **Conjunção por multiplicação de coordenadas**: na conjunção não normalizada, ambos os lados apoiam $S$ se e só se cada um contém $S$, pelo que $Q_{\cap}(S)=Q_1(S)Q_2(S)$.
- **Custo da conjunção**: $Q$ e $m$ estão ligadas por zeta/Möbius, e são necessárias duas transformações diretas, uma inversa (cada uma $O(n2^n)$) e $2^n$ multiplicações.
- **Diferença simétrica por operação de grupo**: os caracteres em $(\mathbb{Z}_2)^n$ são $(-1)^{|S\cap X|}$; ordenados por $(S,X)$ formam a matriz de Walsh–Hadamard, invertível pela ortogonalidade, e a convolução de diferença simétrica torna-se multiplicação ponto a ponto no espetro.
- **Os dois têm operandos diferentes**: o produto de espetros recupera $X\triangle Y$ e não $X\cap Y$; quando ambos apoiam apenas $A$, o produto de espetros dá o conjunto vazio e a conjunção dá $A$ (20.3).

!!! important "Fórmulas centrais"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{conjunção não normalizada})$$

### Limites e custos

- **Ordem dos átomos**: as duas transformações exigem uma ordem convencionada dos átomos para ordenar os índices de entrada; trocar a ordem só reordena os índices e o eixo de frequência, e o resultado transforma-se pela mesma permutação.
- **Crescimento da escala**: cada átomo adicional faz passar os pontos de frequência de $2^n$ a $2^{n+1}$, a mesma origem do problema de escala das unidades 17 e 18.
- **Número de pontos de frequência**: um ponto de frequência geral dá dois constrangimentos, parte real e parte imaginária; contando pontos de frequência mutuamente independentes, para inverter $2^n$ componentes são necessários pelo menos $2^{n-1}$ pontos de frequência (com massa real, as frequências negativas são conjugadas das positivas e não podem contar-se duas vezes). É um limite inferior de contagem; a interface de transformação inversa desta página exige pelo menos dois pontos equidistantes em cada eixo, pelo que a grelha padrão $\{0,\pi\}^n$ usa os $2^n$ pontos completos.
- **Fora do âmbito deste capítulo**: a discretização de elementos focais contínuos não é tratada aqui; a ordem e a estrutura não cabem nas coordenadas de conjuntos e ficam para as unidades 21 e 22.

!!! warning "Erros frequentes"
    A conjunção obtém-se multiplicando termo a termo a função comum; o produto dos espetros de Walsh (e o produto do espetro de Fourier nos pontos de frequência padrão $\{0,\pi\}^n$) dá a convolução de diferença simétrica (ou exclusivo), e o produto de Fourier em pontos de frequência gerais não é a convolução de ou exclusivo. Quando ambos apoiam apenas $A$, o produto de espetros de Walsh coloca a massa $1$ no conjunto vazio e a conjunção coloca a massa $1$ em $A$.

## 20.1　O que conta a transformação de Walsh–Hadamard {#walshhadamard}

Para fazer cada conjunto cair num índice, fixe-se primeiro a ordem dos átomos A, B. A ocupa o bit menos significativo e B o bit seguinte. Pelos índices inteiros 0, 1, 2, 3 guardam-se, pela ordem, o conjunto vazio, A, B e AB. Para cada conjunto consultado $S$, os elementos focais que partilham com ele um número ímpar de átomos recebem sinal negativo, e os de número par recebem sinal positivo.

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| Consulta | Conjunto vazio | A | B | AB | Soma ponderada |
| --- | ---: | ---: | ---: | ---: | ---: |
| Conjunto vazio | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0.6 |
| B | +1 | +1 | −1 | −1 | −0.4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

Ao consultar A, os elementos focais que contêm A recebem sinal negativo e os restantes positivo, pelo que $W(A)=0.2-(0.3+0.5)=-0.6$. Ao consultar AB, a massa total dos dois pontos singulares é igual à massa de AB, pelo que $W(AB)=0$. Os coeficientes representam aqui a diferença entre a massa do grupo de sobreposição par e a do grupo de sobreposição ímpar.

A matriz de sinais $H$ é simétrica, o produto interno de cada linha consigo própria é 4 e o de linhas diferentes é 0, pelo que $H^2=4I$. A transformação inversa repete as mesmas somas e subtrações e divide por 4; para $n$ geral, $H^2=2^n I$, a inversa divide por $2^n$, e a inversão de Fourier depende igualmente da ortogonalidade discreta de uma grelha equidistante de período completo em cada eixo. O cancelamento de vírgula flutuante pode deixar resíduos da ordem de $10^{-17}$, e o código verifica as massas recuperadas pelo erro absoluto antes de arredondar. [Cheng e Deng, Walsh–Hadamard transform](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Even overlap contributes 0.2 and odd overlap contributes −0.8, giving a Walsh coefficient of −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　O que um ponto de frequência da transformada de Fourier consegue recuperar {#fourier}

A tabela de sinais da secção anterior foi calculada à mão consulta a consulta; aqui pergunta-se quantas incógnitas um único ponto de frequência fixa. Use-se $u,v$ para as frequências angulares de A e B, em radianos. Por cada átomo que um elemento focal contém, acrescenta-se o ângulo de fase correspondente ao expoente. AB contém os dois átomos, pelo que o seu ângulo de fase é $u+v$. Substituindo as massas do exemplo obtém-se

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

Um número complexo só dá dois constrangimentos reais, parte real e parte imaginária. Se as quatro massas forem desconhecidas, mesmo com a massa total 1 dada, normalmente não se recuperam de forma única a partir de um só ponto de frequência. Fazendo $u,v$ tomarem 0 ou $\pi$ obtêm-se quatro pontos de frequência. Como $e^{-i\pi}=-1$, cada átomo com frequência $\pi$ contribui com um sinal negativo quando aparece uma vez no elemento focal, pelo que estes quatro pontos de frequência correspondem exatamente às quatro linhas da tabela anterior.

O primeiro eixo da grelha é A e o segundo é B. Ao percorrer por linhas, depois do ponto de frequência zero lê-se primeiro $(0,\pi)$, ou seja, o coeficiente de B, e só depois o coeficiente de A. Só depois de transpor, a ordem de leitura é conjunto vazio, A, B, AB. `inverse_fourier_transform` recebe diretamente a grelha original.

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　Depois de multiplicar espetros, que combinação se obtém {#_1}

O resultado da multiplicação ponto a ponto no espetro não tem de ser necessariamente a conjunção; é preciso confirmar primeiro a que combinação corresponde depois da transformação inversa. Para elementos focais $X,Y$ extraídos de forma independente, para que a interseção contenha um conjunto não vazio $S$, ambos têm de conter $S$. Por isso a função comum da conjunção não normalizada satisfaz $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Ao multiplicar espetros de Walsh, o produto dos dois sinais é

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

Os átomos que pertencem simultaneamente a $X$ e a $Y$ contribuem com 0 ou 2 no expoente e não alteram a paridade. Por isso, a transformação inversa do produto de espetros de Walsh dá a atribuição de massa à diferença simétrica $X\triangle Y$. Se duas evidências apoiarem apenas A, a interseção é A e a diferença simétrica é o conjunto vazio.

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

O primeiro resultado tem massa 1 no conjunto vazio, porque a diferença simétrica de dois conjuntos iguais é vazia. `combine_vectors` calcula por omissão a conjunção não normalizada, e no segundo resultado toda a massa cai em A. Se a segunda evidência apoiar apenas B, a que conjunto atribuem a diferença simétrica e a interseção a massa 1? Consulte ainda [o artigo original da transformada de Fourier](https://doi.org/10.1016/j.ins.2025.122818), o [código dos espetros](../../api/math/matrix/spectral.md) e [o exemplo de grelha mais densa](../matrix.md).

O preço é que o espetro só reconhece conjuntos e não o interior do conjunto. As permutações $(A,B)$ e $(B,A)$ projetam-se ambas no conjunto de suporte $\{A,B\}$ como um único termo de massa, e os caminhos "primeiro B, depois A" e "primeiro A, depois B" produzem o mesmo termo de massa; nem o conflito nem a combinação conseguem ler a ordem. A unidade 21 inscreve a ordem na codificação e a unidade 22 permite que a mesma estrutura de grafo carregue juízos próprios, recuperando exatamente estes componentes aqui perdidos.

## 20.4　Recursos relacionados {#resources}

Use [`hadamard` do SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) para gerar a matriz de sinais de ordem quatro `H = hadamard(4)`. Organize as massas deste capítulo no vetor `m` pela ordem conjunto vazio, A, B, AB, compare `H @ m` com o resultado calculado à mão e recupere depois o vetor original com `H @ (H @ m) / 4`.

## 20.5　Referências (References) {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[Unidade seguinte　Codificação por permutações e decisão por ordenação](ranking.md) · [Percurso de aprendizagem](index.md)
