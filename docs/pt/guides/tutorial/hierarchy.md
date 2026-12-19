# 17 Hipóteses hierárquicas e combinação esparsa

!!! abstract "Pontos-chave do capítulo"
    - **Problema**: Quando só existem 7 elementos focais permitidos, pode a conjunção evitar acumular par a par?
    - **Motivação**: Que estrutura devem satisfazer os elementos focais permitidos para que a interseção não saia da família? Quantos nós (mais o conjunto vazio) cobrem todas as interseções? Pode a massa das interseções ser acumulada uma única vez ao longo da árvore?
    - **Abordagem**: Escrever a família permitida como nós de uma árvore, em que quaisquer dois nós estão contidos um no outro ou são disjuntos, fechar a família sob interseção e acumular ao longo das cadeias de ancestrais para obter $m_{\cap}(X)$.
    - **Limites**: O próprio relatório tem de ser um nó; um relatório inter-zonas invalida a fórmula dos nós; ao voltar à interseção par a par, o número de pares é o quadrado do número de nós, enquanto a fórmula dos nós na árvore é linear.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Hipóteses hierárquicas e combinação esparsa))
    17.1 Verificação das interseções
      Fecho sob interseção
      16 subconjuntos comprimidos em 7 nós mais o conjunto vazio
    17.2 Acumulação ao longo das cadeias de ancestrais
      Três multiplicações e duas adições ou subtrações
      Os valores acumulados descem pela árvore
    17.3 Relatórios inter-zonas
      Relação de aninhamento em falta
      A contribuição da fórmula é 0
    Limites e custos
      O relatório tem de ser um nó
      Recalcular quando a árvore muda
```

### Revisão dos capítulos anteriores

A unidade 16 registou leituras e estados do equipamento num modelo de indicação: normal 0.8 corresponde ao conjunto de respostas $\{A,B\}$ e estagnado 0.2 corresponde a $\{A,B,C\}$; somando as probabilidades dos estados que correspondem ao mesmo conjunto de respostas obtém-se a massa, pelo que $\operatorname{Bel}(\text{zona norte})=0.8$ e $\operatorname{Bel}(A)=0$. A unidade 4 multiplicou par a par os elementos focais de dois relatórios e agrupou os produtos pela interseção: o radar deu 0.6 à chuva e 0.4 ao conjunto completo, e a estação terrestre deu 0.3 ao tempo limpo e 0.7 ao conjunto completo; os quatro produtos agrupam-se em 0.18 para o conjunto vazio, 0.42 para a chuva, 0.12 para o tempo limpo e 0.28 para o conjunto completo; em condições de compatibilidade, divide-se por $1-K=0.82$. A função comum $Q(S)=\sum_{T\supseteq S}m(T)$ da unidade 2 soma as massas dos elementos focais que contêm $S$, o que transforma a conjunção não normalizada em multiplicação termo a termo em $Q$.

Por definição, estas operações intersectam par a par os elementos focais dos dois lados; embora a representação $Q$ da unidade 2 transforme a conjunção em multiplicação termo a termo, continua a ser necessário listar $2^n$ subconjuntos. O conjunto potência de quatro locais tem $2^4=16$ subconjuntos; mesmo que só sejam permitidos o conjunto completo, a zona norte, a zona sul e quatro conjuntos de um elemento, num total de 7, o emparelhamento direto par a par produz 49 pares entre 7 elementos focais, sem verificar se a interseção continua dentro da família permitida; o problema de escala deixado pela unidade 16 só aumenta com a adição de equipamentos. Que estrutura a família permitida tem de satisfazer para que as interseções não saiam dela, e se nessa estrutura a massa de cada interseção pode evitar a acumulação par a par, ficara sem resposta.

### Limitações anteriores

- **É necessário emparelhar par a par**: A conjunção é definida no conjunto potência e não inclui verificação da família permitida; o conjunto potência de quatro locais tem $2^4=16$ elementos, mas só são permitidos o conjunto completo, a zona norte, a zona sul e quatro conjuntos de um elemento, num total de 7; a aplicação direta emparelha os 7 elementos focais em 49 pares.
- **Mesmo a consulta de tabela exige emparelhamento**: A verificação de fecho sob interseção é apenas uma consulta a uma tabela, mas o custo continua no emparelhamento e cresce com o quadrado do número de elementos focais; com quatro locais, os 49 pares ainda se podem verificar linha a linha; se o número de elementos focais duplicar, o número de pares quadruplica.
- **Condições por determinar**: Não existia critério para determinar a estrutura que a família permitida tem de ter para que as interseções não saiam dela; com quatro locais, os 7 nós só se podiam verificar par a par em 49 interseções, e também não estava definido se nessa estrutura a massa de cada interseção podia evitar a acumulação par a par.

### Ideias-chave desta unidade

- **Nós de árvore**: Represente cada conjunto da família permitida como um nó da árvore e todas as suas folhas; quaisquer dois nós estão um contido no outro ou são disjuntos; no primeiro caso a interseção é o nó menor, no segundo é o conjunto vazio (17.1).
- **Fecho**: O fecho sob interseção mantém-se dentro destes 7 nós e do conjunto vazio, comprimindo 16 subconjuntos em 7 nós mais um conjunto vazio; uma árvore binária completa com $n$ folhas tem $2n-1$ nós (uma árvore geral em que cada nó interno tem pelo menos dois filhos tem no máximo $2n-1$), com crescimento linear no número de locais.
- **Agregação ao longo das cadeias**: Seja $Q_i(X)$ a massa do $i$-ésimo relatório acumulada até à raiz ao longo da cadeia de ancestrais, incluindo o próprio $X$; para que a interseção seja exatamente $X$, pelo menos um dos lados tem de escolher $X$, e subtrai-se a sobreposição em que ambos os lados o escolhem.
- **Custo dos nós**: Um cálculo desce a três multiplicações e duas adições ou subtrações; o valor acumulado do nó pai desce pela árvore, cada aresta percorre-se uma vez e deixam de ser necessários os 49 pares.

!!! important "Fórmula central"
    $$m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$$

### Limites e custos

- **O relatório tem de ser um nó**: Quando o relatório diz que a encomenda está em A ou C, $\{A,C\}$ interseta a zona norte mas nenhum dos conjuntos contém o outro; em $X=\{A\}$, a fórmula de 17.2 dá 0, enquanto no exemplo de 17.3 o valor real é $0.6\times1=0.6$; uma fórmula escrita para a árvore não substitui a interseção par a par.
- **A árvore pode mudar**: Acrescentar uma zona ou uma associação entre zonas altera o conjunto de nós, pelo que o fecho e os valores acumulados têm de ser recalculados.
- **Escala**: Uma árvore binária completa com $n$ folhas tem $2n-1$ nós (uma árvore geral tem no máximo $2n-1$, mais o conjunto vazio); a fórmula dos nós da árvore acumula uma vez ao longo de cada aresta por relatório, com custo linear no número de nós; ao voltar à interseção par a par, o número de pares é o quadrado do número de nós, pelo que só com relatórios inter-zonas ou muitos nós se justifica passar à amostragem. 17.3 usa um relatório inter-zonas para localizar o passo exato em que a fórmula falha, e a unidade 18 passa a estimar interseções e conflito por amostragem.

!!! warning "Armadilhas comuns"
    Relatórios inter-zonas como $\{A,C\}$ não estão aninhados com a zona norte; em $X=\{A\}$, a fórmula de 17.2 dá 0, enquanto no exemplo de 17.3 o valor real é $0.6\times1=0.6$; se a estrutura da árvore mudar, o fecho e os valores acumulados têm de ser recalculados.
## 17.1 Verificar primeiro que interseções podem ocorrer {#_1}

Para usar a árvore, confirme primeiro que a interseção de quaisquer dois elementos focais permitidos continua dentro da família. Represente cada nó da árvore como o conjunto de todas as folhas da subárvore que tem esse nó como raiz. Quaisquer dois nós estão um contido no outro ou são disjuntos. No primeiro caso a interseção é o conjunto menor; no segundo, é o conjunto vazio. Quatro locais têm ao todo $2^4=16$ subconjuntos; na conjunção basta registar sete nós e o conjunto vazio que representa o conflito.

[![A raiz cobre todos os depósitos. O ramo norte contém A e B; o ramo sul, C e D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

Esta propriedade mantém a conjunção exata sempre dentro da tabela original. Ao comparar [o capítulo 12 da antologia](https://doi.org/10.1007/978-3-540-44792-4_12) e [o capítulo 18](https://doi.org/10.1007/978-3-540-44792-4_18), pode começar por identificar a família de hipóteses permitida pelos autores e depois ver como se usa a árvore para acelerar o cálculo. Em seguida, verifica-se o cálculo manual na árvore com a conjunção esparsa geral.

## 17.2 Acumular massa ao longo das cadeias de ancestrais {#_2}

O fecho só garante que a interseção continua na tabela; não diz quanto deve receber. Emparelhar os sete nós continua a dar 49 pares. Suponha que dois scanners fornecem evidência de forma independente. O primeiro dá 0.6 à zona norte e 0.4 ao nó raiz. O segundo dá 0.5 ao local A, 0.2 à zona sul e 0.3 à raiz. Calcule a contribuição de cada par de elementos focais pelo produto das massas dos dois lados.

- A pertence simultaneamente à zona norte e à raiz, pelo que a massa de A é $(0.6+0.4)\times0.5=0.5$.
- A zona sul interseta a raiz, dando a zona sul, com massa $0.4\times0.2=0.08$. A zona sul é disjunta da zona norte, com massa de conflito $0.6\times0.2=0.12$.
- O 0.3 que o segundo dá à raiz interseta a zona norte e a raiz do primeiro, dando $0.6\times0.3=0.18$ à zona norte e $0.4\times0.3=0.12$ à raiz.

Na normalização, a massa total das interseções não vazias é $1-0.12=0.88$, pelo que a massa de A é $0.5/0.88\approx0.5682$.

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

Para qualquer nó não vazio $X$, seja $Q_i(X)$ a massa do $i$-ésimo relatório acumulada ao longo da cadeia de ancestrais até à raiz, incluindo o próprio $X$. Para que a interseção seja exatamente $X$, pelo menos um dos lados tem de registar diretamente a massa em $X$, e o outro em $X$ ou num ancestral de $X$ ($Q$ já inclui este último). Subtraindo o termo repetido em que ambos os lados o escolhem, obtém-se

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

Aqui só se calculam os nós não vazios; a massa de conflito do conjunto vazio tem de ser calculada à parte, e com massa total igual a 1 tem-se $m_{\cap}(\varnothing)=1-\sum_{X \text{é nó}}m_{\cap}(X)$.

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

Ao longo da árvore, o valor acumulado do nó pai desce desde a raiz, e cada aresta só é percorrida uma vez. A consulta item a item com `q` acima é prática para verificar; para tirar partido da velocidade da árvore, podem guardar-se os resultados dos nós pais. [O problema computacional do capítulo 8](https://doi.org/10.1007/978-3-540-44792-4_8) também pode ler-se assim: primeiro encontrar a estrutura da entrada, depois estimar o número de termos que é realmente necessário calcular.

## 17.3 Que passo é quebrado por um relatório inter-zonas {#_3}

A conclusão de 17.1 assenta no aninhamento ou na disjunção entre nós, e a fórmula de 17.2 inscreveu essa condição em cada termo. Um terceiro scanner relata que a encomenda está em A ou C, atribuindo toda a massa a $\{A,C\}$. Este conjunto tem interseção com a zona norte, mas nenhum contém o outro. A interseção é exatamente $\{A\}$, e nenhum dos dois relatórios lhe atribui diretamente massa. Substituindo na fórmula acima, a massa direta de ambos os relatórios em A é zero e a fórmula também dá zero, mas a contribuição real é $0.6\times1=0.6$. Assim, não basta verificar que a interseção continua na família permitida (fecho sob interseção); todos os elementos focais têm de ser nós da mesma árvore, isto é, dois a dois contidos um no outro ou disjuntos. Acrescentar $\{A,C\}$ e o conjunto vazio aos 7 nós originais dá ainda uma família fechada sob interseção com 9 conjuntos, mas não uma estrutura hierárquica, e a fórmula continua a falhar.

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

Neste caso, pode voltar-se à [interseção par a par](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule). Se os nós representarem variáveis diferentes, como o tempo e as estradas, leia [Eliminação local](networks.md), que utiliza os fatores que partilham variáveis.

Ficam por resolver a escala e as condições: o fecho é garantido pela árvore, mas quando aparece um relatório inter-zonas a fórmula dos nós tem de voltar à interseção par a par; o número de nós pode também ser demasiado grande para completar a combinação par a par, e o capítulo seguinte passa a estimar interseções e conflito por amostragem.

## 17.4 Recursos relacionados {#resources}

[BFTA 2025, lição 4 · Modelos gráficos e cálculo local](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza materiais públicos. Confronte a árvore de hipóteses e o grafo de variáveis e escreva, em cada caso, o objeto que um nó representa.

## 17.5 Referências {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[Próxima unidade — Cálculo aproximado e amostragem de alto conflito](sampling.md) · [Percurso de aprendizagem](index.md)
