# Pedir a reprodução do algoritmo de um artigo

Abra o [formulário de reprodução de artigos](https://github.com/ztxtech/dstz/issues/new?template=paper.yml) e preencha um título e um DOI. Quanto mais específico for o algoritmo que se pretende reproduzir, mais fácil é encontrar a fórmula correspondente. Por exemplo, para calcular a incerteza a partir do vetor de evidência de um classificador, pode preencher-se assim.

| Campo | Exemplo |
| --- | --- |
| Título do artigo | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| Fórmula ou algoritmo alvo | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

A [fórmula (1)](https://arxiv.org/pdf/1806.01768#page=3) deste artigo divide o número de classes pela intensidade total. Com a entrada `[2, 0]`, as intensidades das duas classes são 3 e 1, e a incerteza é `2 / 4 = 0.5`. Com a entrada `[0, 0]`, a incerteza é 1. Este exemplo pode ser verificado diretamente com a [interface EDL](../api/edl.md) existente.

A coluna do objetivo pode conter apenas o número da fórmula e o nome do método. Para verificar um determinado limite, é aconselhável indicar claramente os parâmetros e o valor de retorno. O `list[float]` do exemplo acima indica que a função recebe um vetor de evidência, com uma componente por classe. Ao procurar fórmulas, os números de exemplo entre parênteses retos são ignorados.

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

Estes dois exemplos são de classificação binária. Passando a `[1, 1, 1]`, de três classes, a intensidade total é `2 + 2 + 2 = 6`, pelo que `u = 3 / 6 = 0.5`. Se o código fixar o número de classes em 2, calculará `2 / (3 + 2) = 0.4`.

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## Ver os resultados

1. Após a submissão, procure o `Issue #número` correspondente na [lista de reprodução de artigos em Actions](https://github.com/ztxtech/dstz/actions/workflows/paper.yml) e abra o resumo da execução.
2. Depois de iniciar sessão no GitHub, descarregue `paper-número-número_de_execução` em **Artifacts**. O arquivo comprimido é conservado durante 14 dias. `report.json` regista o DOI, o sítio de origem, o resumo do ficheiro e o progresso. Depois de gerado com êxito, há ainda `candidate.patch` e `pytest.txt`, que contêm, respetivamente, o patch da função e do teste e a saída medida.
3. Confronte com o artigo a fórmula, a ordem das entradas e o exemplo de cálculo. Por exemplo, no exemplo acima o numerador é o número de classes `K`. Se tanto a função gerada como o exemplo omitirem `K`, os dois testes podem ainda assim passar. Substituir por evidência nula permite descobrir o problema: na classificação binária, `1 / S` dá apenas `0.5`, enquanto a fórmula original `K / S` deve dar `1`. Os mantenedores verificam a interface existente e as condições de aplicação e decidem se a contribuição deve ser integrada.

## Quando não há patch

- **Falta o texto integral**. O sistema consulta o PDF público a partir do DOI. Pode substituir o DOI pelo DOI de um preprint público. Não é necessário carregar o texto integral nem fornecer uma conta; o processo não abre anexos nem ligações de descarregamento arbitrárias no Issue.
- **Não encontra a fórmula**. Digitalizações, fórmulas em imagem e composição em duas colunas podem afetar o reconhecimento. Recomenda-se escrever o nome do algoritmo e o número da fórmula no original; a coluna do objetivo lê no máximo 160 caracteres. Concentre-se de cada vez numa função que possa ser verificada com um escalar ou uma lista unidimensional de números.
- **O exemplo de cálculo falha**. Abra `pytest.txt` para ver o valor esperado e o valor efetivo e acrescente o cálculo manual ao Issue. Os mantenedores podem consultar o [processo de revisão](../development/paper.md) para investigar.

Também é possível acionar o processo com um DOI isolado ou uma ligação `doi.org` no título ou no corpo de um Issue comum. Alterar o DOI ou o objetivo no formulário volta a executar o processo. Alterar apenas outro texto ou publicar um comentário não o volta a executar.
