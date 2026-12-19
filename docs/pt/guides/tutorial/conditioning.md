# 3　Depois de saber que um acontecimento ocorreu

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: depois de acrescentar a asserção $E=\{甲,乙\}$, como se atualiza a tabela de massas e que condição exige cada uma das duas leituras.
    - **Orientação**: depois de acrescentar a asserção, como se filtram os conjuntos candidatos e as amostras? Os dois filtros dão a mesma resposta para o suporte de 甲?
    - **Método**: a leitura um intersecta os conjuntos candidatos com $E$ e normaliza, dando a 甲 uma credibilidade de 0.7; a leitura dois só filtra as amostras compatíveis, ficando a probabilidade condicional em $[0.4,0.7]$.
    - **Limites**: a leitura um exige $\operatorname{Pl}(E)>0$; a leitura dois calcula-se em forma fechada a partir da tabela original quando $\operatorname{Bel}(E)>0$ (e portanto o denominador é positivo); a própria mensagem também pode estar errada.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Depois de saber que um acontecimento ocorreu))
    3.1 Apertar o conjunto de candidatos
      Intersetar com a mensagem
      Normalizar por Pl E
    3.2 Filtrar as amostras
      Conservar só as amostras em E
      A probabilidade condicional toma um intervalo
    3.3 Dividir primeiro os postos
      O limite do armário 1 passa de 0 a 0.7 para 0 a 1
      Com repartição igual obtêm-se 0.35 e 0.5
    Limites e condições
      As duas leituras têm condições diferentes
      A massa excluída não entra no resultado
```

### Revisão dos capítulos anteriores

O capítulo 1 toma o conjunto candidato para que aponta cada registo como o objeto que transporta suporte: somando as massas dos elementos focais completamente contidos num acontecimento obtém-se o limite inferior, e somando as massas dos elementos focais que intersectam o acontecimento obtém-se o limite superior. O capítulo 2 acrescenta a direção inversa: por ordem crescente de tamanho do conjunto, subtraem-se do limite inferior $\operatorname{Bel}$ as massas dos subconjuntos próprios para recuperar $m(A)$; a mesma página define ainda a função de comunalidade $Q(A)=\sum_{B\supseteq A}m(B)$, que soma as massas dos elementos focais que contêm $A$. Estas conversões fazem-se apenas dentro da mesma tabela de massas, e a tabela em si não muda com as mensagens.

Os capítulos 1 e 2 dão ambos leituras internas a uma evidência dada e não explicam como recalcular a tabela depois de se observar que um acontecimento ocorreu. Este capítulo parte de $m(\{甲\})=0.2$, $m(\{乙\})=0.3$ e $m(\{甲,丙\})=0.5$, e precisa de distinguir duas leituras quando chega a mensagem $E=\{甲,乙\}$: uma aperta o conjunto candidato de cada registo, a outra elimina as amostras fora do acontecimento. As duas têm premissas diferentes e dão respostas diferentes para o mesmo acontecimento.

### Limitações anteriores

- **Relações estáticas**: a massa, Bel/Pl e a função de comunalidade do capítulo 2 são mutuamente invertíveis, e nenhuma muda com uma mensagem.
- **Apagar apenas não basta**: com $E=\{甲,乙\}$, os três elementos focais intersectam a mensagem; apagar sem alterar a tabela deixa o suporte de 甲 em 0.2; intersectando um a um, $\{甲,丙\}$ reduz-se a $\{甲\}$, com suporte 0.7.
- **Depois de excluir ainda é preciso intersectar**: quando a mensagem se aperta para 甲, o $\{乙\}$ de massa 0.3 é excluído por inteiro e os 0.7 restantes normalizam a 1; excluir sem intersectar $\{甲,丙\}$ com 甲 dá a 甲 apenas um suporte de $0.2/0.7\approx0.29$, enquanto depois da interseção todo o bloco $\{甲,丙\}$ passa para 甲, com suporte 1.
- **Leituras não distinguidas**: quando a mensagem só filtra os volumes já entregues, a parte dos registos de terceira categoria entregue em 丙 sai do denominador, e a probabilidade de 甲 é $[0.4,0.7]$ e não 0.7.

### A intuição desta unidade

- **Condicionamento de Dempster**: escrever a mensagem como massa unitária sobre $E$, conjuntá-la com o original e normalizar; o denominador é $\operatorname{Pl}(E)$.
- **Reescrita equivalente**: $B\cap E$ está contido em $A$ se e só se o elemento focal original $B$ está contido em $A\cup E^c$; os elementos focais completamente contidos em $E^c$ têm de ser subtraídos.
- **Este exemplo**: os três elementos focais intersectam $E$, o denominador é 1, $\{甲,丙\}$ reduz-se a $\{甲\}$ com massa ainda 0.5, e a massa de 甲 é $0.2+0.5=0.7$.
- **Filtrar apenas as amostras**: seja $x\in[0,0.5]$ a parte dos registos de terceira categoria atribuída a 甲; a probabilidade condicional $(0.2+x)/(0.5+x)$ tem extremos 0.4 e 0.7.
- **Crença condicional**: Fagin e Halpern tomam o ínfimo deste conjunto de probabilidades condicionais; quando $\operatorname{Bel}(E)>0$ (denominador positivo), o limite inferior calcula-se em forma fechada a partir da tabela original; neste exemplo o denominador é $0.2+0.3$.

!!! important "Fórmula central"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### Limites e custos

- **Condições separadas**: a leitura um exige $\operatorname{Pl}(E)>0$; na leitura dois, o limite inferior em forma fechada a partir da tabela original vale quando $\operatorname{Bel}(E)>0$ (e portanto o denominador é positivo); o código desta página trata evidência de mundo fechado e exige $m(\varnothing)=0$ e massa total 1.
- **A mensagem também pode estar errada**: as duas vias herdam as exigências de fiabilidade da regra de combinação; a própria asserção provém de uma observação.
- **Destino da massa excluída**: a massa excluída é $1-\operatorname{Pl}(E)$; na leitura um só deixa efeito pelo denominador, e o resultado sozinho não diz quanto foi excluído.
- **O refinamento acrescenta uma hipótese**: a secção 3.3 divide o posto 甲 em dois armários; o limite do armário 1 passa de $[0,0.7]$ para $[0,1]$, e só com a hipótese adicional de repartição igual se obtêm 0.35 e 0.5.

!!! warning "Armadilhas frequentes"
    A leitura um exige $\operatorname{Pl}(E)>0$ e dá 0.7; a leitura dois filtra as amostras e dá o intervalo de probabilidades condicionais $[0.4,0.7]$, cujo ínfimo (crença condicional) é 0.4, calculado em forma fechada a partir da tabela original quando $\operatorname{Bel}(E)>0$ (denominador positivo). As condições diferem, e uma não pode substituir a outra.

## 3.1　Leitura um　Apertar o conjunto candidato de cada registo {#_1}

A primeira leitura trata a mensagem como uma restrição ao conjunto candidato: o que ela limita é o alcance que cada registo ainda pode prometer. Escreva a nova evidência como $m_E(E)=1$, onde $E=\{甲,乙\}$. Interseque cada conjunto candidato original com $E$. Os registos compatíveis conservam-se, os totalmente incompatíveis são excluídos, e as restantes massas normalizam-se proporcionalmente. A isto chama-se condicionamento de Dempster. Para o acontecimento de consulta $A$, exige-se $\operatorname{Pl}(E)>0$.

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

Aqui $E^c$ é o complemento de $E$ no quadro. Como se obtém o numerador da fórmula? A interseção $B\cap E$ está contida em $A$ se e só se o elemento focal original $B$ está contido em $A\cup E^c$. Os elementos focais completamente contidos em $E^c$ passam a vazio ao intersectar com $E$ e têm de ser subtraídos. O denominador é a massa total de todos os elementos focais que intersectam $E$.

Neste exemplo os três elementos focais originais intersectam todos $E$, pelo que o denominador é 1. O conjunto candidato dos registos de terceira categoria encolhe de {甲, 丙} para {甲}, e a sua massa continua a ser 0.5. Assim, a massa de 甲 é $0.2+0.5=0.7$.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2　Leitura dois　Filtrar os volumes já entregues {#_2}

A primeira leitura regista os 0.5 inteiros em nome de 甲; na leitura que filtra as amostras, a parte desta massa entregue em 丙 sai do denominador, e a probabilidade de 甲 deixa de ser um valor fixo. Se o volume já foi entregue, o sistema logístico só filtra as amostras «realmente em 甲 ou 乙», e a parte dos registos de terceira categoria antes entregue em 丙 é filtrada. Seja $x$ a massa dos registos de terceira categoria atribuída a 甲; pode tomar valores entre 0 e 0.5. A massa total já em 甲 ou 乙 é $0.5+x$.

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

Ao escrever a fração como $1-0.3/(0.5+x)$, vê-se que aumenta com $x$. Se os volumes de terceira categoria forem todos entregues em 丙, depois da filtragem só restam as duas primeiras categorias, e 甲 representa $0.2/0.5=0.4$. Se forem todos entregues em 甲, as três categorias conservam-se e 甲 representa 0.7. Obtém-se assim o intervalo $[0.4,0.7]$. A crença condicional estudada por Fagin e Halpern toma o ínfimo deste conjunto de probabilidades condicionais. Se $\operatorname{Bel}(E)>0$, o denominador é garantidamente positivo, e o limite inferior pode calcular-se diretamente a partir da tabela original.

[![Condicionar cada probabilidade dá uma curva ascendente de 0.4 a 0.7. Intersetar cada registo dá 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

Neste exemplo o denominador é $0.2+0.3$. A primeira leitura faz atuar a nova restrição sobre os conjuntos candidatos e conserva os pesos relativos entre os registos compatíveis. A segunda condiciona cada distribuição compatível por $E$, e a proporção de 甲 nas amostras restantes varia com $x$. A forma como os registos foram produzidos determina qual interpretação usar. [Fagin e Halpern, teorema 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray, capítulo 22 da antologia](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3　Variante　Dividir primeiro os postos {#_3}

A leitura um dá um único número para o posto 甲 no seu conjunto, e como o limite acompanha a descida ao nível do armário tem de ser dito à parte. Divida o posto 甲 em dois armários e deixe o posto 乙 com um só armário. Mantendo o resultado da leitura um, sabe-se apenas que o volume chegou a 甲 ou a 乙. Pode agora atribuir-se 0.35 a cada armário do posto 甲? E se chegar também um SMS a confirmar que o volume chegou ao posto 甲, como muda a resposta?

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**Resposta.** Antes do SMS, os 0.7 de 甲 foram dados à união dos dois armários, e o limite do armário 1 é $[0,0.7]$. Depois do SMS, 乙 é excluído, a união dos dois armários recebe 1, e o limite do armário 1 passa a $[0,1]$. Se se acrescentar a hipótese de repartição igual, os valores atribuídos ao armário 1 nas duas fases são 0.35 e 0.5. A mensagem que determina o posto continua a permitir qualquer um dos dois armários.

Veja primeiro a [utilização da atualização por acontecimento](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning), e depois como [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) constrói a massa unitária e chama `ds_rule`. A segunda leitura enumera diretamente os extremos nesta página. A transformação de quadros está em [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement).

O que fica em aberto é precisamente esta mensagem: aqui é tratada como uma evidência absolutamente verdadeira, mas na prática também vem de uma observação e também pode errar. O capítulo seguinte vai fundir precisamente duas fontes que ambas podem errar.

## 3.4　Recursos relacionados {#resources}

A [BFTA 2025, 6.ª aula · Probabilidades imprecisas](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza notas públicas. Condicione primeiro cada probabilidade compatível e encontre depois o valor mínimo e o valor máximo da probabilidade condicional.

## 3.5　Referências {#references}

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[Próxima unidade　Como fundir duas mensagens](combination.md) · [Percurso de aprendizagem](index.md)
