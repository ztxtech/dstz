# 18　Cálculo aproximado e amostragem com alto conflito

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: Quando cada lado tem dez mil elementos focais, os pares são cerca de cem milhões; pode estimar-se o resultado da conjunção por amostragem dentro de uma precisão dada?
    - **Orientação**: Quando cem milhões de pares não podem ser percorridos um a um, como estimar a massa de cada interseção pela frequência das interseções? Se em cem extrações nenhuma der um par compatível, pode concluir-se conflito total? Quando os pares compatíveis são raros ou só se conhece a probabilidade de inclusão, como mudar a forma de extrair para que as amostras não caiam no conjunto vazio?
    - **Método**: Os dois lados extraem elementos focais independentemente segundo as massas e acumulam a frequência das interseções; quando o conflito é raro, extrai-se primeiro um lado e depois extrai-se do lado compatível.
    - **Limites**: O tamanho da amostra e a semente têm de ser indicados com a conclusão; quando $K$ se aproxima de 1, a interseção não vazia torna-se um acontecimento raro.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Cálculo aproximado e amostragem com alto conflito))
    18.1 Estimativa pela frequência das interseções
      Extração independente dos elementos focais dos dois lados
      Variável indicadora do conjunto vazio
    18.2 Alto conflito e amostragem condicional
      Cem extrações todas em conflito
      Extrair segundo a probabilidade condicional e multiplicar pelo peso de volta
    18.3 Probabilidade de inclusão
      Geração por omissão de conjuntos não vazios
    Limites
      Tamanho da amostra e semente indicados com a conclusão
      Aplicável apenas a elementos focais numeráveis
```

### Revisão do que precede

A unidade 4 combina dois relatórios pela interseção: cada par de elementos focais multiplica-se e agrega-se pela interseção, a parte cuja interseção é vazia regista-se como $K$, e os termos não vazios dividem-se por $1-K$ sob a condição de compatibilidade; o radar dá 0.6 à chuva e 0.4 ao conjunto completo, a estação terrestre dá 0.3 ao sol e 0.7 ao conjunto completo, e os quatro produtos dão conjunto vazio 0.18, chuva 0.42, sol 0.12 e conjunto completo 0.28. A unidade 14 usa uma tabela de quatro células com um relatório que dá 0.6 a A e 0.4 ao conjunto completo e outro que dá 0.5 a B e 0.5 ao conjunto completo, obtendo conjunto vazio 0.3, A 0.3, B 0.2 e conjunto completo 0.2, e extrai de cada um o seu fator de normalização. A unidade 17, quando a família permitida forma uma árvore, usa cadeias de antecessores para converter o emparelhamento em acumulação nó a nó, mas exige que os relatórios caiam em nós e que a estrutura seja fechada; quando a estrutura não se verifica ou há demasiados elementos focais, continua a ser preciso amostrar.

Todos estes cálculos exigem verificar par a par os elementos focais dos dois lados: dez mil elementos focais emparelhados dois a dois dão cerca de cem milhões de pares, e a travessia par a par não tem nada a omitir; $m_{\cap}(S)$ soma a contribuição de cada par cuja interseção é $S$, e a massa de conflito $K$ também vem apenas dos pares de interseção vazia, pelo que saltar um par é omitir um termo. Até agora não estava definido se se podem estimar estas massas por um número finito de extrações dentro de uma precisão dada, como dar um valor numérico quando os pares compatíveis são tão raros que em cem extrações não aparece nenhum, nem como fazer com que as amostras não caiam no conjunto vazio quando só se conhece a probabilidade de inclusão.

### Limitações do que precede

- **O número de pares cresce ao quadrado**: Nos quatro locais, os 7 nós já exigem 49 pares; duplicar o número de elementos focais quadruplica o número de pares, e dez mil elementos focais emparelhados dois a dois dão cerca de cem milhões de pares; a unidade 17 só converte o emparelhamento em acumulação por cadeias de antecessores quando a família permitida forma uma árvore, e quando a estrutura não se verifica continua a ser par a par.
- **O agrupamento por interseção não se pode fundir**: $m_{\cap}(S)$ soma os pares cuja interseção é $S$; saltar um par é omitir um termo.
- **Massa de conflito**: $K$ vem apenas dos pares de interseção vazia, e contar as contribuições continua a exigir verificar todos os pares.
- **A mudança de coordenadas continua com custo exponencial**: O número de pares da multiplicação par a par cresce com o quadrado do número de elementos focais; a unidade 2, ao mudar para as coordenadas da função de comunalidade, converte a conjunção não normalizada em multiplicação termo a termo, com o custo de percorrer $2^n$ termos.
- **Lacuna da aproximação**: O erro tem de ser indicado juntamente com o tamanho da amostra; quando o conflito é tão raro que não há pares compatíveis, continua a ser preciso dar um valor numérico.

### Intuições desta unidade

- **A frequência é a estimativa**: Cada par aparece com probabilidade $m_1(X)m_2(Y)$, e a frequência dos pares cuja interseção é $S$ estima $m_{\cap}(S)$ em esperança.
- **Indicador de conflito**: Marca-se 1 se a interseção é vazia e 0 caso contrário; com a tabela de quatro células de 18.1, em 10000 extrações (`seed=42`) houve 2946 conflitos, $\hat K=0.2946$.
- **Desvio-padrão**: A variância de uma única variável indicadora é $K(1-K)$; com a tabela de quatro células de 18.1 e o valor exato $K=0.3$, o desvio-padrão da média amostral estima-se em $\sqrt{0.3\times0.7/10000}\approx0.00458$ (substituindo $\hat K=0.2946$ obtém-se cerca de 0.00456); o tamanho da amostra tem de quadruplicar para reduzir o desvio-padrão para metade.
- **Extração condicional**: Extrai-se primeiro $X$ segundo $m_1$ e depois extrai-se o lado direito segundo $m_2(Y)/\operatorname{Pl}_2(X)$ (salta-se quando $\operatorname{Pl}_2(X)=0$), acumula-se $\operatorname{Pl}_2(X)$ na interseção e no fim divide-se pelo peso total.
- **Probabilidade de inclusão**: Quando as duas probabilidades de inclusão descem a 0.01, a extração independente dá conjunto vazio com probabilidade $0.99^2=0.9801$; a extração condicional dá sempre um conjunto não vazio (18.3).

!!! important "Conclusão central"
    Extraindo elementos focais independentemente segundo as massas, a esperança da frequência das interseções é $m_{\cap}(S)$; ao indicar a estimativa $\hat K$ é obrigatório indicar também o tamanho da amostra e a semente aleatória, por exemplo 10000 extrações com `seed=42` dão $\hat K=0.2946$.

### Limites e custos

- **Erro aleatório**: Basta mudar a semente para 0.2946 mudar; o tamanho da amostra e a semente têm de ser indicados com a conclusão, e a verificação faz-se com tolerância.
- **Acontecimentos raros**: Com o mesmo tamanho de amostra, os acontecimentos raros são poucos e o erro relativo amplia-se; quando $K$ se aproxima de 1, o acontecimento raro passa a ser a interseção não vazia, e 18.2 ilustra-o com um exemplo de cem extrações.
- **Dependência entre os lados e alto conflito**: No exemplo original, a probabilidade de cem extrações independentes comuns darem todas conjunto vazio é cerca de 0.9048; nesse caso a normalização direta lança `ValueError` por não haver interseção não vazia. Com amostragem condicional, cada extração dá um AB compatível com A, com peso acumulado 0.1. Trocando os lados e fazendo amostragem condicional, a probabilidade de extrair primeiro B é 0.999; nesse caso a probabilidade de o lado direito ser compatível com B é zero, e a probabilidade de cem extrações todas saltadas é também cerca de 0.9048, com peso acumulado zero, lançando igualmente `ValueError`; a massa compatível não normalizada exata continua a ser 0.001.
- **Custo da varredura**: A extração independente comum só precisa de extrair os dois lados segundo as distribuições; a amostragem importante condicional tem de filtrar os elementos focais à direita para cada elemento focal à esquerda diferente, pelo que com muitos elementos focais é preciso organizar previamente os conjuntos compatíveis ou mudar de estratégia.
- **Elementos focais numeráveis**: Dez mil elementos focais podem numerar-se um a um; elementos focais intervalares não têm numeração finita (veja-se o último parágrafo de 18.3 e a unidade 19).

!!! warning "Erros frequentes"
    Se a semente e o tamanho da amostra não forem indicados com a conclusão, leituras como 0.2946 não podem ser recalculadas; quando $K$ se aproxima de 1, cem extrações podem não dar nenhuma interseção compatível.

## 18.1　Estimar o conflito a partir da frequência das interseções {#_1}

Cem milhões de pares não podem ser percorridos um a um; aqui substituem-se por um número finito de extrações independentes, assumindo que as duas evidências são independentes e que cada extração é independente, extraindo em cada uma um elemento focal de cada lado segundo a distribuição de massas. Use-se a tabela de quatro células da [unidade 14](decomposition.md) para verificar este método de amostragem. O vetor regista por ordem as massas do conjunto vazio, A, B e AB. Só há conflito quando o lado esquerdo extrai A e o lado direito extrai B, com probabilidade $0.6\times0.5=0.3$. A intersetada com o conjunto completo dá A, também com probabilidade 0.3. Quando o lado esquerdo extrai o conjunto completo, a interseção é decidida pelo lado direito, e B e AB recebem cada um $0.4\times0.5=0.2$.

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

Marca-se 1 se a interseção é vazia e 0 caso contrário. Em 10000 extrações independentes houve 2946 conflitos, com média amostral $\hat K=0.2946$. A variância de uma única variável indicadora é $K(1-K)$, pelo que o desvio-padrão da média amostral é $\sqrt{K(1-K)/10000}\approx0.00458$. Esta estimativa ficou 0.0054 abaixo do valor exato, cerca de 1.18 desvios-padrão. Para reduzir o desvio-padrão para metade é preciso quadruplicar o tamanho da amostra. O código usa `seed=42`; fixar a semente permite reproduzir esta estimativa. Para qualquer conjunto $S$, a estimativa de $m_{\cap}(S)$ é igualmente uma estimativa de frequência não enviesada, com variância $m_{\cap}(S)(1-m_{\cap}(S))/N$, pelo que se pode indicar o erro por aproximação normal ou inverter para obter o tamanho da amostra; as variâncias dos dois tipos de estimativa têm a forma $p(1-p)/N$, mudando apenas o parâmetro de probabilidade.

## 18.2　Se cem extrações são todas em conflito, pode concluir-se conflito total? {#_2}

Na extração independente comum, ao normalizar o denominador é o número de amostras cuja interseção é não vazia; na extração condicional, o denominador passa a ser o peso acumulado, e se não se obtiver nenhuma, a frequência condicional ou a normalização não podem calcular-se. Aqui calcula-se primeiro a frequência com que isto acontece. O lado esquerdo só sustenta A, e o lado direito dá 0.999 a B e 0.001 ao conjunto completo. Só quando o lado direito extrai o conjunto completo é que a interseção é não vazia. Por isso, mesmo existindo pares de elementos focais compatíveis, a probabilidade de 100 extrações independentes darem todas interseção vazia continua a ser $0.999^{100}\approx0.9048$.

[![Com probabilidade de conflito 0.999 por extração, as 100 extrações entram todas em conflito com probabilidade 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

A normalização exige a condição de a interseção ser não vazia. Neste lote de amostras a contagem de interseções não vazias é zero, pelo que não se pode calcular a frequência condicional. Pode extrair-se primeiro o elemento focal esquerdo $X$ segundo $m_1$ e depois extrair $Y$ entre os elementos focais do lado direito que intersetam $X$. A massa total dos candidatos é $\operatorname{Pl}_2(X)$, pelo que a probabilidade de extração de cada candidato passa a ser $m_2(Y)/\operatorname{Pl}_2(X)$.

Para recuperar os pesos relativos originais de cada par de elementos focais, acumula-se $\operatorname{Pl}_2(X)$ na interseção em cada extração e no fim divide-se pelo peso total acumulado. Se $\operatorname{Pl}_2(X)=0$, salta-se esta extração. Em geral, dado $X$, extrai-se $Y$ segundo $m_2(Y)/\operatorname{Pl}_2(X)$ e usa-se $\operatorname{Pl}_2(X)\mathbf 1\{X\cap Y=C\}$ como contribuição para o $C$ não vazio; tomando a esperança conjunta sobre o $X$ desta extração e o $Y$ extraído condicionalmente, obtém-se $m_\cap(C)$; a soma dos pesos de todas as contribuições de interseção não vazia numa única extração é $\operatorname{Pl}_2(X)$, cuja esperança é $1-K$, e o peso acumulado em $N$ extrações tem esperança $N(1-K)$; a normalização faz-se pelo peso acumulado real. O $H(C)/N$ não normalizado é não enviesado; o rácio normalizado $\hat m(C)=H(C)/\sum_D H(D)$ é uma estimativa de proporção, enviesada em amostras finitas mas convergente à medida que $N$ aumenta. `importance_sampling=True` exige ao mesmo tempo `normalize=True`, caso contrário a interface lança `ValueError`. Neste exemplo $X$ é sempre A, e o lado direito só tem o conjunto completo como escolha. As 100 extrações acumulam $100\times0.001=0.1$ em A, que é todo o peso acumulado, pelo que após normalização A vale 1.0.

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**Porque é que se multiplica de volta pela massa compatível?** Suponha-se que o lado esquerdo atribui 0.5 a cada um dos singletons A e B, e o lado direito atribui 0.9 e 0.1, respetivamente. Dado o singleton esquerdo, o lado direito só pode extrair o mesmo singleton. Se se contassem apenas as ocorrências, as frequências de A e B tenderiam ambas para 0.5. Multiplicando de volta pela massa compatível, as contribuições esperadas de cada extração para os dois são $0.5\times0.9=0.45$ e $0.5\times0.1=0.05$. Após normalização obtêm-se 0.9 e 0.1, em consonância com o cálculo exato: a conjunção não normalizada exata é A 0.45, B 0.05, $K=0.5$, e só depois de normalizar se obtêm 0.9 e 0.1.

**Voltando ao exemplo de alto conflito, o que acontece se trocarmos os lados?** A probabilidade de extrair primeiro B é 0.999; nesse caso o outro lado só tem A, com probabilidade de compatibilidade zero. A probabilidade de as 100 extrações serem todas saltadas continua a ser cerca de 0.9048. Nesse caso o peso acumulado é zero, a normalização não está definida, e a função lança `ValueError`. A massa compatível não normalizada exata deste exemplo continua a ser 0.001. A conjunção exata satisfaz a comutatividade, mas a eficiência da amostragem condicional depende do lado que se extrai primeiro. No [código-fonte da amostragem condicional](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) pode ver-se `_conditional_hits`, chamada por `monte_carlo_conjunctive`, para encontrar o ponto onde se saltam os elementos focais esquerdos incompatíveis.

## 18.3　Quando só se conhece a probabilidade de inclusão de cada hipótese {#_3}

O conjunto vazio também consome amostras de outra forma: quando as probabilidades de inclusão são todas pequenas, a extração independente dá sobretudo conjunto vazio. No modo de normalização por omissão, para estimar a massa dos singletons a partir das probabilidades de inclusão é preciso condicionar as amostras a conjuntos não vazios; caso contrário a extração independente cai sobretudo no conjunto vazio (`normalize=False` também permite conservar o conjunto vazio para estimar a massa não normalizada). A [construção de Bayes generalizada](possibility.md) assume que A e B são incluídos independentemente num mesmo conjunto aleatório com probabilidades 0.6 e 0.3. A probabilidade de pelo menos um ser incluído é $1-0.4\times0.7=0.72$. A probabilidade de apenas A ser incluído é $0.6\times0.7=0.42$, e condicionando a conjunto não vazio, a massa do singleton A é $0.42/0.72\approx0.5833$.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` gera diretamente conjuntos não vazios por omissão. Neste exemplo, começa por incluir A com probabilidade $0.6/0.72$. Se A já foi incluído, B continua a ser incluído com probabilidade 0.3. Se A não foi incluído, B tem de ser incluído. Este é o caso de duas hipóteses; com várias hipóteses, calcula-se a probabilidade condicional de extração de cada item por recursão inversa $q_i=p_i+(1-p_i)q_{i+1}$, usando $p_i/q_i$ até ao primeiro acerto. Quando as duas probabilidades de inclusão descem a 0.01, a extração independente dá conjunto vazio com probabilidade $0.99^2=0.9801$, enquanto a extração condicional direta continua a dar um conjunto não vazio em cada extração. [Teorema de Bayes generalizado de Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [uso da amostragem](../functions/evpiece/sampling.md)

O custo é o erro aleatório: o tamanho da amostra tem de quadruplicar para o desvio-padrão baixar para metade, e tanto a semente como o tamanho da amostra têm de constar da conclusão. O problema do número de elementos focais permanece: dez mil elementos focais podem numerar-se um a um e extrair-se segundo a massa, mas elementos focais intervalares não têm numeração finita, e a própria distribuição de amostragem tem de ser definida primeiro. A unidade seguinte trata da evidência contínua e da sobreposição de intervalos.

## 18.4　Recursos relacionados {#resources}

A [lição 10 da BFTA 2025 · Cálculo aproximado de funções de crença](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza apontamentos públicos. Fixe um orçamento de amostragem e registe quantas amostras válidas restam à medida que o conflito aumenta.

## 18.5　Referências {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Unidade seguinte　Evidência contínua e sobreposição de intervalos](continuous.md) · [Percurso de aprendizagem](index.md)
