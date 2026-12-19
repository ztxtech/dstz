# 6　Da crença à ação

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: Conhecidas a tabela de massas e as ações candidatas, como comprimir o intervalo numa escolha, e onde colocar a massa do conjunto vazio?
    - **Orientação**: Como se reparte a massa de cada elemento focal pelos átomos, e a massa do conjunto vazio conta ou não para o denominador? O intervalo só permite eliminar; quando ficam os dois, que fazer? Ao dividir a chuva em duas candidatas, como variam as frações?
    - **Método**: BetP reparte igualmente cada elemento focal não vazio pelos átomos que contém e divide pela massa total não vazia; a chuva obtém 0.6829, acima do limiar 0.6; ou conserva-se o intervalo para uma triagem por dominância.
    - **Limites**: A repartição igual é uma convenção, e a partição em átomos tem de ser definida primeiro; a presença ou ausência do conjunto vazio inverte a conclusão, e os critérios têm de ser apresentados juntamente com a probabilidade.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Da crença à ação))
    6.1 Dois níveis
      A camada de crença conserva o conjunto vazio
      A camada de decisão reparte a massa
    6.2 Critérios de decisão
      Perda esperada mínima segundo BetP
      Pior caso e triagem por dominância
    6.3 Dividir a chuva em duas
      O objeto da repartição são os átomos
      Refinar primeiro e depois repartir
    Limites e custos
      A partição em átomos define-se primeiro
      O critério não é decidido pelos dados
```

### Revisão do que precede

A unidade 1 somou as massas dos elementos focais inteiramente contidos no acontecimento para obter a cota inferior, e somou as massas dos elementos focais que intersetam o acontecimento para obter a cota superior; o registo de precipitação de uma única estação dá $\operatorname{Bel}(雨)=0.42$ e $\operatorname{Pl}(雨)=0.82$, e a probabilidade compatível de dia de chuva percorre 0.42 a 0.82. A unidade 4 multiplicou par a par os conjuntos candidatos do radar e da estação terrestre e agregou-os pela interseção; o par de interseção vazia deixa uma massa de 0.18, e a chuva, o sol e o conjunto completo recebem 0.42, 0.12 e 0.28, respetivamente, com a parte não vazia a somar 0.82. A unidade 5 comparou quatro destinos para a massa do conjunto vazio: a conjunção não normalizada deixa-a no conjunto vazio, Yager entrega-a ao conjunto completo, Dubois–Prade entrega-a à união, e PCR5 reparte-a proporcionalmente pelos dois lados.

Estes resultados dão as cotas e toda a tabela de massas, mas não dão uma comparação entre ações: calculando com a perda por não levar guarda-chuva $10p$ ($p$ é a probabilidade de chuva) e o custo de levar guarda-chuva 6, a probabilidade crítica é $p=0.6$, e o intervalo $[0.42,0.82]$ atravessa 0.6, pelo que os dois extremos não decidem se se deve levar guarda-chuva; mantendo a massa do conjunto vazio dentro da tabela de resultado da conjunção e tomando o denominador como a massa total 1, a chuva obtém 0.56, e dividindo pela massa total não vazia 0.82 obtém-se 0.6829, precisamente dos dois lados de 0.6. Comprimir uma tabela de massas num único número comparável e decidir se a massa do conjunto vazio entra no denominador ao decidir não estavam definidos até agora.

### Limitações do que precede

- **As cotas só permitem eliminar**: Na unidade 1 Bel e Pl são 0.42 e 0.82, e o limiar vem de $10p=6$, com perda 0 quando não chove, o que dá 0.6; sem guarda-chuva, $p=0.42$ custa 4.2 e $p=0.82$ custa 8.2.
- **O conjunto vazio muda a ação**: Após a conjunção o conjunto vazio ocupa 0.18; mantendo a massa do conjunto vazio na tabela e tomando o denominador como a massa total 1, a fração da chuva é 0.56, abaixo do limiar; dividindo pela massa total não vazia 0.82 obtém-se 0.6829, acima do limiar.
- **A regra não está definida**: As unidades 4 e 5 compararam destinos e medidas para manter a massa do conjunto vazio na tabela, mas não decidiram qual adotar na prática; não está definido se a camada de decisão volta a dividir pela massa total não vazia ao repartir igualmente.
- **O objeto da repartição não está definido**: Depois de dividir a chuva em chuva fraca e chuva forte, a fração de probabilidade da chuva (BetP) passa de 0.62 para 0.6867, e o mesmo motivo para agir muda com a partição (6.3).

[![A uma probabilidade de chuva de 0.6, a perda esperada é 6 em qualquer das escolhas.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### Intuições desta unidade

- **Uma transformação de probabilidade**: BetP reparte igualmente a massa de cada elemento focal não vazio pelos átomos que contém e divide pela massa total não vazia, obtendo a partir de uma tabela um valor único comparável (6.1).
- **Radar e estação terrestre**: conjunto vazio, chuva, sol e conjunto completo são, por ordem, 0.18, 0.42, 0.12 e 0.28; a chuva obtém 0.6829, acima do limiar (6.1).
- **Convenção e critério**: O registo de uma única estação dá 0.62 em BetP, e tomar 0.42 de Bel diretamente como probabilidade cairia do outro lado do limiar; a tabela de 6.2 usa os três critérios com a mesma evidência, a perda esperada e a perda mínima no pior caso escolhem ambas o guarda-chuva, e a eliminação por dominância deixa dois candidatos; o último parágrafo de 6.2 compara ainda a transformação de Pl de singletons normalizada, que dá outra conclusão.

!!! important "Fórmulas centrais"
    $$\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}\sum_{B\ni x}\frac{m(B)}{|B|}.$$

### Limites e custos

- **Três premissas**: BetP exige quadro de decisão fixo, massa total 1 e $0\le m(\varnothing)<1$; quando a massa não vazia é zero, o denominador é zero e BetP não se define (6.1).
- **Destino do conjunto vazio**: `normalize_conflict=True` indica apenas que se usa a massa total não vazia; a tabela original continua a permitir consultar o conflito.
- **Átomos e critério**: Repartir primeiro e depois refinar difere numericamente de refinar primeiro e depois repartir, e é daí que vem a diferença entre 0.62 e 0.6867 (6.3); quando o custo do guarda-chuva passa a 7, a escolha por BetP inverte-se e o pior caso não muda, e as estimativas dos dois critérios para não levar guarda-chuva, 6.2 e 8.2, diferem em 2 (6.2).
- **Rejeição e empate**: A conclusão pode não ser uma única ação: a rejeição devolve o conjunto vazio, e o empate conserva vários candidatos (6.3).
- **Entrada de mundo fechado**: `decide` só aceita evidência de mundo fechado; quando há massa no conjunto vazio é preciso primeiro tratá-la segundo a convenção escolhida para obter uma tabela de mundo fechado (por exemplo, remover o termo do conjunto vazio e renormalizar, ou usar BetP com `normalize_conflict=True`); a tabela original não pode ser passada diretamente.

!!! warning "Erros frequentes"
    Quando o custo do guarda-chuva passa a 7, a escolha por BetP passa a não levar guarda-chuva, enquanto o critério do pior caso continua a levar; tratar o intervalo ou a probabilidade pontual como valor exato leva diretamente à ação errada.

## 6.1　Os dois níveis de Smets e Kennes {#smets-kennes}

As duas dificuldades anteriores — as cotas não permitirem ler uma ordenação e a presença ou ausência do conjunto vazio poder inverter a conclusão — exigem uma camada de tradução própria. O modelo de crença transferível (*Transferable Belief Model*, TBM) divide o juízo em dois níveis. Na **camada de crença** conservam-se os suportes e a sua transferência, permitindo que o conjunto vazio carregue massa. Na **camada de decisão**, só quando é preciso atribuir um valor a opções concretas é que a massa de cada elemento focal não vazio se reparte igualmente pelos átomos que contém. Isto dá a probabilidade pignística BetP. Fixe-se o quadro de decisão, assuma-se que a massa total é 1 e que a massa do conjunto vazio é menor que 1. Para o átomo $x$,

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

Retomem-se os dados de radar e estação terrestre da unidade 4. Após a conjunção, as massas do conjunto vazio, chuva, sol e conjunto completo são, por ordem, 0.18, 0.42, 0.12 e 0.28. A chuva obtém $0.42+0.28/2=0.56$. A parte não vazia soma 0.82, pelo que a probabilidade de decisão é cerca de 0.6829.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> raw = Evidence({Element(set()): 0.18, rain: 0.42, dry: 0.12, sky: 0.28})
>>> round(bel(rain, raw) + pl(dry, raw), 2)
0.82
>>> p = betp(raw, normalize_conflict=True)[Element("雨")]
>>> round(p, 4), round(10 * p, 2), 6 < 10 * p
(0.6829, 6.83, True)

```

Note-se que `betp` devolve átomos escalares como chaves, pelo que na consulta se usa `Element("雨")`, enquanto as chaves da tabela de evidência são `Element({"雨"})`, do tipo conjunto; por omissão, o encontro de massa no conjunto vazio dá erro, por isso aqui se passa explicitamente `normalize_conflict=True`. Para uma função de massa com massa total 1, os acontecimentos complementares satisfazem $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$; a tabela original continua a permitir consultar o conflito. Se a massa não vazia for zero, BetP não se define. [Smets e Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　Como critérios de decisão diferentes usam a mesma evidência {#_1}

O valor 0.6829 da secção anterior não é apenas um número: já traz dentro uma convenção de transformação; tomá-lo diretamente como probabilidade de dia de chuva equivale a esconder essa convenção. Volte-se ao registo de uma única estação da unidade 1. Agora a probabilidade de dia de chuva pode tomar valores entre 0.42 e 0.82. A perda esperada por não levar guarda-chuva situa-se entre 4.2 e 8.2. O decisor pode escolher critérios diferentes.

| Critério | Cálculo | Ação |
| --- | --- | --- |
| Perda esperada mínima segundo BetP | comparar $10\times0.62=6.2$ com 6 | levar guarda-chuva |
| Perda esperada mínima no pior caso | comparar 8.2 com 6 | levar guarda-chuva |
| Eliminar apenas as ações piores em todas as probabilidades compatíveis | o intervalo atravessa 6 | manter as duas ações |

Se o custo de levar guarda-chuva passar a 7, a primeira linha escolhe não levar guarda-chuva e a segunda continua a escolher levar. A primeira reparte igualmente os 0.40 do conjunto completo e calcula a perda com $p=0.62$. A segunda considera o caso mais desfavorável ao não levar guarda-chuva e calcula a perda com $p=0.82$. Os dois critérios estimam a mesma ação com uma diferença de 2 unidades de perda. [Revisão de decisão de Denœux](https://arxiv.org/abs/1808.05322) · [Yager, capítulo 24 da coleção](https://doi.org/10.1007/978-3-540-44792-4_24)

```pycon
>>> from dstz.evpiece import decide, plausibility_transformation
>>> station = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(betp(station)[Element("雨")], 3)
0.62
>>> round(plausibility_transformation(station)[Element("雨")], 3)
0.586
>>> decide(station) == {rain}
True
>>> uniform = Evidence({sky: 1.0})
>>> decide(uniform) == {rain, dry}
True

```

O Pl de singletons normalizado acumula primeiro, para cada átomo, a massa de todos os elementos focais que o contêm (Pl do singleton), e divide depois pela soma dos Pl de todos os singletons. Para a chuva obtém-se $0.82/(0.82+0.58)\approx0.586$. Com o custo do guarda-chuva em 6, a perda esperada por não levar guarda-chuva calculada com esta probabilidade é cerca de 5.86, pelo que se deve escolher não levar guarda-chuva. Já o 6.2 dado por BetP torna levar guarda-chuva mais vantajoso. `decide` seleciona por omissão, com `criterion='betp'`, a classe candidata com maior BetP, conservando vários candidatos em caso de empate; o custo de levar guarda-chuva tem de ser calculado à parte pelo chamador, e a triagem por dominância da tabela é uma comparação conceptual, não o comportamento por omissão desta função. `decide` devolve um `set` de candidatos do tipo conjunto; a tabela `raw` com massa no conjunto vazio tem de ser primeiro tratada como tabela de mundo fechado antes de ser passada. [Cobb e Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　Variante: dividir a chuva em duas {#_2}

A repartição igual ocorre entre átomos, e as frações dependem de como os átomos são definidos; surge assim uma escolha que antes não estava esclarecida. Divida-se a chuva em chuva fraca e chuva forte, com perda por não levar guarda-chuva igual a 10 nos dois casos. Será que repartir primeiro no quadro binário e depois ver a probabilidade total de chuva é o mesmo que refinar primeiro e depois repartir?

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**Solução.** Antes, metade da massa do conjunto completo ia para a chuva; agora, dois terços vão para os dois tipos de chuva, somando $0.42+0.40\times2/3=0.6867$; se primeiro se repartir no quadro binário e depois se refinar, a probabilidade da chuva é $0.42+0.40/2=0.62$, diferente da anterior. Calcular BetP primeiro e depois refinar conserva 0.62; refinar primeiro e depois calcular BetP dá 0.6867, pelo que é preciso fixar primeiro os átomos de decisão antes de falar em repartir igualmente.

Compare com o [uso de BetP](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation), o [código-fonte da repartição](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) e o [código-fonte da decisão entre candidatos](../../api/evpiece/decision.md#dstz.evpiece.decision.decide). Note-se que `decide(ev, criterion='bel_reject')` devolve o conjunto vazio para indicar rejeição, e que o empate conserva vários candidatos.

A conclusão tem de ser dada juntamente com o critério e a convenção, caso contrário a mesma evidência pode ler-se como ações opostas. A unidade seguinte retoma um passo anterior: quando não há tabela de massas completa e só existe um perfil de verosimilhanças de singletons, se ainda é possível reconstruir o juízo.

## 6.4　Recursos relacionados {#resources}

A [lição 8 da BFTA 2025 · Decisão sob incerteza](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza apontamentos públicos. Aplique os critérios de decisão dos apontamentos ao problema do guarda-chuva, aumente gradualmente o custo de levar guarda-chuva e observe quando a ação muda.

## 6.5　Referências {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[Unidade seguinte　Possibilidade, verosimilhança e contagem](possibility.md) · [Percurso de aprendizagem](index.md)
