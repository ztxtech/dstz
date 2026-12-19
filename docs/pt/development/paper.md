# Rever os patches gerados a partir de artigos

O método de submissão está em [Pedir a reprodução de um algoritmo de artigo](../guides/paper.md). Cada execução trata de um DOI e o código candidato é guardado apenas nos artefactos do Actions. O fluxo de trabalho não tem permissão para escrever no repositório, comentar, fundir ou publicar.

Ao ler o artigo original, confronte-o com o [índice de ramos de investigação](../guides/tutorial/index.md#branches). Se o artigo propuser uma direção de investigação ainda não coberta pelo curso, acrescente um exercício segundo [Expandir ramos de investigação a partir de artigos](index.md#research-branches). Mesmo que a geração do patch candidato falhe ou já exista uma implementação equivalente, este passo pode ser feito a partir do texto original.

## Verificar valores numéricos a partir do original

1. Em `report.json`, confirme o `run_id` e o ID no fim do endereço da página de execução do Actions. `run_attempt` indica a tentativa desta execução. Confirme também `base`, `doi`, `host`, `pdf_sha256` e as páginas do PDF. A contagem de páginas começa na primeira página do ficheiro. Quando aparecer `layout_fractions`, abra o PDF original e verifique item a item o numerador e o denominador. Depois de uma revisão do preprint, compare primeiro o resumo do ficheiro e só depois verifique se as fórmulas mudaram.
2. Leia a função e os dois exemplos de cálculo de `candidate.patch`. Confirme as convenções de conjunto vazio, conjunto completo, conflito, normalização e base do logaritmo. Quando um vetor numérico representa o conjunto potência, o índice é a máscara de bits do subconjunto e o índice 0 corresponde ao conjunto vazio. Recalcule os valores esperados com um exemplo do original ou com uma dedução independente. A função e os exemplos de cálculo vêm do mesmo modelo e podem partilhar o mesmo erro.
3. Verifique o âmbito do patch numa cópia de trabalho isolada e confirme que só acrescenta `dstz/paper_*.py` e `tests/test_paper_*.py`. Não execute o patch nesta máquina antes de concluir a revisão.
4. Compare com a API existente. Quando já existir uma implementação equivalente, complemente-a primeiro com um exemplo de cálculo independente. Quando for necessária uma função nova, escolha o módulo de destino segundo [Arquitetura e extensões](architecture.md), faça os cálculos em lote através de `dstz.math.backend` e acrescente testes de fronteira, exceções e consistência entre backends. Escreva os exemplos de utilização na documentação de utilização e siga [Manter a documentação e publicar](documentation.md) para gerar as páginas da API e verificar a navegação.

O passo 3 pode ser feito com estes dois comandos, para ver o âmbito das alterações e se o patch se pode aplicar. Nenhum dos comandos escreve na árvore de trabalho.

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## Fases do fluxo de trabalho

| Fase | Processamento e limites | Como diagnosticar |
| --- | --- | --- |
| Pedido | `scripts/paper_request.py` lê o DOI e o objetivo do ficheiro do evento. No formulário, prevalece o campo DOI. As edições não relacionadas são ignoradas | Compare com as etiquetas do formulário e verifique se há vários DOI diferentes |
| `download` | `scripts/paper_source.py` identifica os DOI arXiv e, para os restantes DOI, consulta as localizações abertas do [OpenAlex](https://developers.openalex.org/). Só acede a sítios HTTPS permitidos, verifica salto a salto os endereços públicos e limita o PDF a 32 MiB | Confirme a versão aberta, os limites do serviço e o domínio. Não acrescente endereços arbitrários ao descarregador |
| `extract` | `pdftotext` extrai as primeiras 100 páginas. `scripts/paper_text.py` seleciona no máximo 9500 caracteres seguindo pistas como o alvo, o método, os exemplos ou a indicação. Quando um único número de fórmula permite localização unívoca, usa apenas o excerto da página correspondente e escreve o número da página e o número da fórmula nas restrições de geração | Verifique `pages` e `equation`. Se o número da página for ambíguo, confirme com um excerto de várias páginas. Se não for possível identificar o número indicado, pode usar o nome do método no original |
| `model` | Usa o [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) e o [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3), com inferência na CPU. O fluxo de trabalho valida o SHA-256 do programa e do GGUF | Verifique a transferência, os valores de controlo, o código de saída e o tempo limite. Ao atualizar dependências, revalide a origem e o resumo |
| `validate` | `scripts/paper_draft.py` verifica o número da página, o número da fórmula ou uma frase do original, restringe a sintaxe do corpo da função e constrói duas asserções com constantes numéricas. Suporta escalares e listas numéricas unidimensionais; os testes excluem valores booleanos. Os dois valores esperados devem poder distinguir-se dentro da tolerância do teste | `validation_errors` regista o campo específico ou a posição do corte. Quando o modelo indica claramente que não encontra suporte, o processo para |
| `pytest`, `failed`, `review` | `scripts/paper_workflow.py` executa os dois testes numa cópia temporária. A execução não concluída, a falha e a espera de revisão humana correspondem a estes três estados | Quando um teste falha, veja `pytest.txt`. Não substitua os valores esperados calculados à mão pela saída da função |

Quando o PDF é convertido em texto, a linha de fração pode desaparecer. `fraction_hints` exige que o número apareça uma única vez no excerto da página, que o lado direito do sinal de igual fique em branco e que o numerador e o denominador estejam na mesma coluna. Duas frações simples podem aparecer lado a lado. Se uma linha contiver outras operações ou texto corrido, o fluxo de trabalho guarda apenas o original, para não cortar `K / S + 1` em `K / S`. Se o excerto terminar a meio da linha do denominador, as reticências finais indicam que a linha está incompleta e o fluxo de trabalho omite a indicação de fração. O modelo e o revisor veem a mesma indicação de fração.

`attempt` indica o número de gerações do modelo nesta execução, com um máximo de 660 segundos por inferência. Quando a primeira saída é cortada, o fluxo de trabalho descarta o conteúdo incompleto e pede ao modelo que encurte a resposta. Quando o primeiro esboço tem formato inválido, o modelo corrige-o segundo o campo com erro. As duas situações somam no máximo uma nova tentativa, e a saída dos testes não é devolvida ao modelo.

Ao verificar um exemplo de cálculo, leia primeiro `inputs` pela ordem dos parâmetros. Se a função receber apenas um `list[float]`, tanto `[2, 0]` como `[[2, 0]]` indicam a passagem de um vetor. Com dois parâmetros escalares usa-se `[2, 0]`. Se o corpo da função não se puder analisar devido a escapes repetidos de quebras de linha, as quebras são primeiro restauradas e depois aplica-se o mesmo conjunto de verificações de sintaxe e parâmetros. O diagnóstico distingue erros de sintaxe, variáveis não definidas, reescrita de parâmetros e falta de valor de retorno.

A conversão de PDF, a inferência e os testes usam cada um um contentor sem rede, sem privilégios e apenas de leitura. Em cada vez só é montado o diretório de entrada dessa fase, com limites de memória, número de processos e tempo de execução. O contentor de testes recebe apenas o código-fonte do pacote e os ficheiros candidatos. PDFs temporários, excertos, modelos e credenciais do repositório não entram no pacote de revisão.

## Verificação e nova execução

Os testes offline cobrem eventos, fontes abertas, excertos, patches e parâmetros dos contentores, usando fixtures escritas à mão para simular processos externos. A inferência real exige executar o fluxo de trabalho no ramo predefinido do GitHub. Os mantenedores podem acioná-lo manualmente, sem abrir um novo Issue público.

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

Abra a execução correspondente e confirme o estado e os artefactos. Nas execuções manuais, o nome dos artefactos usa o número da execução em vez do número do Issue. Ao repetir a mesma tarefa, distinga os artefactos pelo número de execução.
