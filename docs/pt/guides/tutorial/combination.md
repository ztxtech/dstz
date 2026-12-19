---
title: Regras de combinação de evidência de Dempster–Shafer e um exemplo em Python
description: Calcular à mão a massa de conflito 0.18 a partir das previsões de um radar e de uma estação terrestre e depois usar o DSTZ para comparar a regra conjuntiva, a normalização de Dempster e a regra disjuntiva, observando como um conflito elevado altera o resultado da fusão.
image: assets/intersection.png
---

# 4　Como combinar duas mensagens

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: como se combinam dois relatórios numa única função de massa, e que condições são necessárias para que trocar a ordem ou combinar por etapas dê o mesmo resultado.
    - **Orientação**: quando os dois relatórios são simultaneamente verdadeiros, em que conjunto tem de cair o candidato? De onde vem a probabilidade de cada par de candidatos aparecer em conjunto? Como se trata a parte com interseção vazia sob a condição de compatibilidade?
    - **Método**: multiplicar aos pares → agregar pela interseção → tratar a massa de conflito $K$ separadamente; sob compatibilidade, dividir por $1-K$.
    - **Limites**: a independência é um pré-requisito; não está definida quando $K=1$; $1-K$ tem de ser apresentado com o resultado.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Como combinar duas mensagens))
    4.1 Construção em três passos
      Multiplicação aos pares
      Agregar pela interseção
      Termo de conflito K
    4.2 Massa compatível mínima
      Reportar 1-K com o resultado
    4.3 Variantes
      Eliminar c e normalizar
      Indefinido para K=1
    Limites
      A independência é um pré-requisito
      A normalização exige K menor que 1
```

### Revisão dos capítulos anteriores

A unidade 1 somou a probabilidade de cada registo ao conjunto de candidatos para o qual aponta, obtendo a massa, e depois somou as massas dos elementos focais totalmente contidos num acontecimento para obter o limite inferior, e as massas dos elementos focais que intersectam o acontecimento para obter o limite superior; o registo de precipitação permite assim ler o limite inferior 0.42 e o limite superior 0.82. A unidade 2 substituiu a condição de soma por «o elemento focal $B$ contém $A$», definiu a função de comunalidade $Q(A)=\sum_{B\supseteq A}m(B)$ e transformou a conjunção não normalizada em multiplicação termo a termo em $Q$; multiplicando e invertendo duas tabelas de massa idênticas e mutuamente independentes, a conjunção não normalizada dá 0.08 para o conjunto vazio e 0.56 para o ponto único a. A unidade 3 escreveu uma nova mensagem como massa unitária $m_E(E)=1$ sobre o acontecimento $E$, combinou-a por conjunção com a evidência original e normalizou dividindo por $\operatorname{Pl}(E)$.

A conjunção da unidade 3 tinha massa unitária apenas de um lado e limitava-se a acrescentar uma asserção; depois da normalização, a massa do conjunto vazio era eliminada sem mais explicações. Quando se encontram dois relatórios que ambos transportam vários elementos focais, não estava definido como se emparelham os conjuntos de candidatos, como se agregam os produtos pela interseção, nem para onde pode ir a massa com interseção vazia além de sair do denominador; a construção em três passos deste capítulo existe para esse efeito.

### Limitações anteriores

- **Média aritmética**: o radar (chuva 0.6, conjunto completo 0.4) e a estação terrestre (sem chuva 0.3, conjunto completo 0.7), tomando a média de cada posição, dão 0.3, 0.15 e 0.55, sem comparar os conjuntos de candidatos.
- **Tomar o valor conservador**: tomar ponto a ponto o mínimo das verosimilhanças das duas fontes; a verosimilhança de chuva é $\min(1,0.7)=0.7$, igual a usar apenas a estação terrestre, e o 0.6 do radar não deixa vestígio no resultado da combinação.
- **Somar termo a termo**: a soma passa a 2 e deixa de ser uma função de massa.
- **Intersecionar um a um**: o condicionamento da unidade 3 absorve apenas uma restrição; quando entra o segundo relatório não há operação correspondente.
- **Premissas em falta**: $m_1(B)m_2(C)$ só é válido para extrações independentes; a massa do conjunto vazio, depois de calculada, não tem destino.

### A intuição desta unidade

- **Construção em três passos**: ① o emparelhamento fixa a probabilidade $m_1(B)m_2(C)$ (mesmo espaço e tempo, cada um independente); ② agregar pela interseção para obter $m_{\cap}(A)$; ③ tratar o termo do conjunto vazio separadamente e, sob compatibilidade, dividir os termos não vazios por $1-K$.
- **Porquê dividir por $1-K$**: sob compatibilidade, a massa total é exatamente $1-K$; os pesos relativos dos termos não vazios não mudam e chuva e céu limpo continuam na razão $0.42:0.12$.
- **Interseção ou união**: a interseção corresponde a ambos serem verdadeiros; a união corresponde a pelo menos um relatório ter um conjunto de candidatos que contém o valor verdadeiro; a união das quatro células é o conjunto completo.
- **Três saídas**: a conjunção responde «o que é permitido em comum», a normalização responde «o que resta sob compatibilidade» e a disjunção responde «o que se pode excluir quando pelo menos um relatório é verdadeiro»; a disjunção apenas substitui a interseção do segundo passo pela união.

!!! important "Fórmula central"
    $$m_D(A)=\frac{\sum_{B\cap C=A}m_1(B)m_2(C)}{1-K},\qquad K=\sum_{B\cap C=\varnothing}m_1(B)m_2(C)$$

### Limites e custos

- **Independência**: não está na tabela nem se deduz da definição; dois relatórios do mesmo sensor contam a mesma fonte duas vezes.
- **A normalização exige $K<1$**: em 4.3, depois de eliminar o c comum e normalizar a massa restante, $1-K=0$ e a regra de Dempster não pode normalizar; se a e b puderem ser simultaneamente verdadeiros, o referencial deve ser redefinido.
- **$1-K$ não entra no resultado**: em 4.2, a massa compatível é $0.01^2=0.0001$; depois da normalização, $m_D(\{c\})=1$, e ao relatar o resultado tem de se indicar também $1-K=0.0001$.
- **A seguir**: para onde vai a massa de conflito e como se contabilizam fontes repetidas e fiabilidade fica para a unidade 5.

!!! warning "Armadilhas frequentes"
    Tratar o $1-K$ de 4.2 como um fator de normalização que se pode deslocar à vontade leva a erro: em 4.3, depois de eliminar o c comum e normalizar antes de emparelhar, $1-K=0$ e a regra não está definida.

## 4.1　Dividir uma combinação em três passos {#_1}

Cada relatório distribui massa por vários conjuntos de candidatos, e cada emparelhamento é formado pelo conjunto de candidatos de um dispositivo com o conjunto de candidatos do outro. Para atribuir um valor a «ambos se verificam», é preciso primeiro fixar a probabilidade de cada emparelhamento, depois decidir quais os emparelhamentos que contam para o resultado e como se trata a massa restante. O emparelhamento pressupõe ainda outra condição: os dois relatórios referem-se à mesma definição de tempo, lugar e estado do tempo.

**Primeiro passo, calcular a probabilidade de cada par de conjuntos de candidatos.** Seja o radar a dar o conjunto de candidatos $B$ e a estação terrestre o conjunto de candidatos $C$. Sob a hipótese de independência, a probabilidade deste par de conjuntos de candidatos é $m_1(B)m_2(C)$.

**Segundo passo, agregar a massa pela interseção.** O estado do tempo que satisfaz simultaneamente os dois relatórios tem de pertencer a $B\cap C$. Vários pares de conjuntos de candidatos podem produzir a mesma interseção $A$, por isso as massas desses emparelhamentos têm de ser somadas.

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

Aqui, «céu limpo» representa todos os casos sem chuva, e o conjunto completo é $\Omega$.

| Radar e estação terrestre | Céu limpo, 0.3 | Conjunto completo, 0.7 |
| --- | --- | --- |
| Chuva, 0.6 | Conjunto vazio, 0.18 | Chuva, 0.42 |
| Conjunto completo, 0.4 | Céu limpo, 0.12 | Conjunto completo, 0.28 |

[![Quatro interseções têm massas 0.18, 0.42, 0.12 e 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

A altura das linhas representa a massa dada pelo radar e a largura das colunas a massa dada pela estação terrestre. A área do canto superior esquerdo é a massa de conflito $0.6\times0.3=0.18$.

**Terceiro passo, determinar como tratar o conflito.** Designa-se por $K=m_{\cap}(\varnothing)$ a massa de conflito. Se se condicionar à compatibilidade das duas partes, conserva-se a massa total $1-K$ e reescala-se para 1. Esta é a regra de Dempster normalizada, que exige $K<1$.

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

As quatro colunas de saída correspondem, por esta ordem, ao conjunto vazio, chuva, céu limpo e conjunto completo. A primeira linha conserva o conflito 0.18. A segunda linha divide os termos não vazios por $0.82$, e a massa de chuva passa de $0.42$ para $0.42/0.82\approx0.5122$. A razão entre as massas de chuva e de céu limpo continua a ser $0.42:0.12$, pelo que a normalização conserva os pesos relativos entre os termos não vazios.

Trocar os dois relatórios altera apenas a ordem das somas dos emparelhamentos; a conjunção e a normalização não mudam. Numa combinação de três ou mais relatórios, desde que $1-K>0$ em cada passo, normalizar passo a passo ou normalizar depois de emparelhar todos dá a mesma tabela.

A terceira linha usa a regra disjuntiva. Quando apenas se sabe que pelo menos um conjunto de candidatos contém o valor verdadeiro, tomar a união dos dois cobre o valor verdadeiro. A união das quatro células resulta exatamente no conjunto completo. As três perguntas a que respondem a conjunção, a normalização e a disjunção são, respetivamente, o que as duas partes permitem em comum, o que resta sob compatibilidade e o que se pode excluir quando pelo menos um relatório é verdadeiro. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　Quando a massa compatível é muito pequena, como interpretar o resultado da normalização {#_2}

O terceiro passo divide todos os termos não vazios por $1-K$; quer a massa compatível seja 0.82 quer 0.0001, o resultado volta a ser uma função de massa, e o tamanho de $1-K$ não se vê no resultado. Esta secção estuda o caso em que $1-K$ é muito pequeno, aproveitando a estrutura do contraexemplo de Zadeh. O primeiro relatório dá 0.99 a a e 0.01 a c, e o segundo dá 0.99 a b e 0.01 a c. Só c é compatível com c. Preveja primeiro o resultado da normalização, execute depois o código abaixo e, por fim, as duas instruções de consulta mostram, pela ordem, o resultado não normalizado e o resultado normalizado.

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

A massa dos dois relatórios que apoiam simultaneamente c é $0.01^2=0.0001$. Depois da normalização, $m_D(\{c\})=1$, porque c é o único candidato sob a condição de compatibilidade. Ao relatar este resultado deve indicar-se também $1-K=0.0001$. Assim o leitor pode avaliar quão pequena é a massa compatível de que depende a conclusão e, com base nisso, verificar se o referencial de discernimento está completo e se as duas fontes descrevem o mesmo objeto. [A discussão de Zadeh](https://doi.org/10.1142/9789814261302_0033) · [A análise de Smets ao caso de conflito](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　Variante: se ambos os lados eliminarem c e normalizarem {#c}

A normalização de 4.2 é feita depois do emparelhamento: a massa de conflito é calculada primeiro e só depois eliminada. Se, antes da combinação, se apagar como ruído a pequena massa c comum aos dois relatórios e se renormar a massa restante de cada um para 1, os dois relatórios passam a ser $m_1'(\{a\})=1$ e $m_2'(\{b\})=1$. Nesse caso, o único par que resta é a com b, com interseção vazia; o conflito passa a ser toda a massa, $K=1$ e $1-K=0$, e a regra de Dempster não pode normalizar. Esta variante mostra que conservar ou eliminar uma pequena massa, e em que passo se normaliza, alteram a conclusão.

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**Solução.** Ocorre conflito total quando o denominador é zero. Se se somar apenas um número positivo ao denominador, todos os numeradores dos termos não vazios continuam a ser zero e a massa total após normalização também é zero. Se a e b podem coexistir no problema real, o referencial deve ser redefinido de forma a incluir o estado em que ambos são verdadeiros.

A partir do [uso da conjunção](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule), entrar em [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), identificar os dois passos de multiplicação aos pares e acumulação na mesma chave. Ver depois [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule). O DSTZ soma diretamente as massas não vazias, o que reduz a perda de precisão devida à subtração quando o conflito se aproxima de 1.

Para onde foi $K$, o que fazer quando dois relatórios partilham o mesmo sensor e a mesma fonte é contada duas vezes, e como proceder quando a fiabilidade das fontes não tem garantia absoluta fica para a unidade seguinte.

## 4.4　Recursos relacionados {#resources}

[BFTA 2025 Aula 3 · Combinação de funções de crença](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza notas de aula públicas. Use a mesma tabela de emparelhamento para comparar a conjunção e a disjunção e encontrar as células em que as duas regras começam a divergir.

## 4.5　Referências (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[Próxima unidade: conflito, fiabilidade e fontes repetidas](conflict.md) · [Percurso de aprendizagem](index.md)
