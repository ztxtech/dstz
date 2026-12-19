# Encontrar funções por tarefa

[`dstz` API](../../api/index.md)

Encontre a tarefa pretendida na coluna da esquerda e abra-a para ver como preparar os dados, escolher opções e interpretar o resultado. Se já conhece o nome de uma função, siga a ligação da API na coluna da direita.

Cada exemplo é executado de forma independente. `>>>` e `...` são os pedidos de entrada do Python, e as linhas sem pedido são a saída esperada. Para executar um exemplo num script, copie apenas o código a seguir aos pedidos e mantenha a indentação nas linhas de continuação.

Na API, comece pela assinatura e pela tabela `Parameters`. `required` assinala os argumentos obrigatórios; os restantes podem ser omitidos e assumem então o valor da coluna `Default`. `Returns` descreve cada item devolvido, `Raises` enumera as condições de erro e `References` indica o artigo ou a fonte. Use «Ver utilização» para voltar ao exemplo.

- [Agrupamento evidencial](clustering.md) · `dstz.clustering`
- [Representar evidência](core/index.md) · `dstz.core`
- [Treinar modelos de classificação e regressão](edl.md) · `dstz.edl`
- [Construir elementos focais](element/index.md) · `dstz.element`
- [Calcular massas a partir de distâncias a protótipos](enn.md) · `dstz.enn`
- [Combinar evidência e realizar inferência](evpiece/index.md) · `dstz.evpiece`
- [Cálculo numérico](math/index.md) · `dstz.math`
- [Guardar e carregar evidência](serialization.md) · `dstz.serialization`
- [Representar distribuições de evidência](visualization.md) · `dstz.visualization`

## Agrupamento evidencial

| Tarefa | API |
| --- | --- |
| [Encontrar as amostras situadas exatamente a meio dos dois centros dos clusters][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [Verificar os resultados de atribuição do agrupamento com dois centros conhecidos][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## Definir e comparar elementos focais

| Tarefa | API |
| --- | --- |
| [Escolher os campos de identidade para um elemento focal personalizado][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [Verificar se a subclasse concluiu a inicialização da classe base][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [Confirmar que campos de identidade uma subclasse declara][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [Determinar se dois registos podem partilhar um elemento focal][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [Verificar as chaves de dicionário com diferentes ordens de entrada][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [Distinguir um conjunto de candidatos de uma lista ordenada de candidatos][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [Guardar uma classificação existente como elemento focal de permutação][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [Diagnosticar por que informação adicional não afeta a deduplicação][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [Mostrar um único rótulo meteorológico na legenda][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [Identificar a ordem de uma permutação na saída de depuração][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [Contar quantos candidatos tem um elemento focal de conjunto][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [Ler os rótulos de uma permutação item a item na ordem original][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [Contar os diferentes átomos cobertos por rótulos][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## Construir e atualizar funções de massa

| Tarefa | API |
| --- | --- |
| [Registar a massa de uma única categoria e de um grupo candidato][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [Construir uma distribuição de evidência a partir de uma tabela existente][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [Escrever ou atualizar pesos existentes um a um][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [Procurar o peso de um registo existente pelo rótulo][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## Treinar modelos de classificação e regressão

| Tarefa | API |
| --- | --- |
| [Distinguir as probabilidades de classificação da evidência que suporta diretamente cada classe][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [Calcular o desvio-padrão da previsão para uma única observação][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [Converter a evidência da cabeça de classificação em probabilidades previstas][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [Entregar o resultado de classificação do estado do tempo às regras de fusão de evidência][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [Combinar a evidência da mesma amostra em vistas diferentes][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [Verificar a perda de classificação com uma amostra de evidência nula][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [Verificar a soma das perdas de um treino multi-vista][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [Transformar as pontuações brutas da cabeça de regressão em parâmetros válidos][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [Diagnosticar erros na ordem das colunas e nos valores dos parâmetros de regressão][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [Ver separadamente a incerteza do ruído observado e do valor médio][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [Verificar a perda de uma previsão de regressão que acerta no alvo][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## Codificar e recuperar permutações com matrizes de adjacência

| Tarefa | API |
| --- | --- |
| [Verificar os rótulos de uma permutação][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [Registar uma ordenação parcial num quadro fixo][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [Ler as entradas originais de uma matriz discreta][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [Restaurar uma ordenação a partir de uma matriz de adjacência][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [Filtrar codificações de permutação inválidas][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [Eliminar candidatos no meio de uma ordenação][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [Distinguir membros iguais de ordem igual][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [Decidir qual ordenação os candidatos comuns devem seguir][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## Gerar conjuntos e subconjuntos

| Tarefa | API |
| --- | --- |
| [Agregar registos que usam escalares e conjuntos unitários][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [Diagnosticar membros de subconjuntos envolvidos mais do que uma vez][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [Distinguir candidatos ainda por resolver de acontecimentos que se verificam em simultâneo][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [Construir uma tabela de verdade ternária completa][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [Verificar quantos estados contém cada elemento focal na distribuição de entropia máxima][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [Preparar etiquetas alfabéticas para cálculos manuais de pequena escala][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [Listar os acontecimentos candidatos, incluindo o conjunto vazio][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## Construir e fundir grafos dirigidos

| Tarefa | API |
| --- | --- |
| [Registar relações entre candidatos com arestas dirigidas][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [Verificar se se conservam os vértices sem arestas][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [Converter passos de uma operação em dependências entre passos adjacentes][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [Verificar julgamentos diferentes de dois grafos sobre o mesmo vértice][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [Encontrar as direções concordantes em dois fluxos de trabalho][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [Reunir os passos que aparecem em vários registos][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## Preservar a ordem dos candidatos

| Tarefa | API |
| --- | --- |
| [Verificar a ordem das etiquetas antes da expansão em permutações][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [Listar todas as classificações não vazias de dois candidatos][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [Filtrar candidatos comuns pela ordem da lista principal][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [Combinar duas classificações e identificar itens empatados][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [Rastrear os vários resultados produzidos por posições empatadas][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## Calcular massas a partir de distâncias a protótipos

| Tarefa | API |
| --- | --- |
| [Ver a massa do conjunto completo quando as opiniões dos protótipos divergem][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## Inferir distribuições de graus com uma base de regras de crença

| Tarefa | API |
| --- | --- |
| [Converter um valor medido em graus de correspondência para cada nível][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [Verificar quais regras são ativadas pela entrada atual][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [Inferir uma distribuição de graus a partir de várias regras de crença][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## Representar e combinar evidência contínua com intervalos

| Tarefa | API |
| --- | --- |
| [Verificar os tipos dos dados de intervalo][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [Descrever o intervalo de medição com uma distribuição dos extremos][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [Ajustar a precisão da integração de uma densidade suave][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [Integrar um único extremo][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [Distinguir densidade de massa de intervalo][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [Verificar a densidade nos nós de integração][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [Tratar intervalos pequenos afastados de zero][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [Calcular a massa inteiramente contida no intervalo alvo][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [Calcular a massa que coincide com a consulta em pelo menos um ponto][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [Consultar a massa que contém todo o intervalo alvo][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [Integrar o extremo esquerdo da interseção][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [Verificar a massa de um intervalo de consulta estreito][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [Verificar a densidade local de fusões sucessivas][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [Verificar a proporção de conflito após a fusão][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [Verificar uma consulta pontual][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## Tomar decisões a partir da evidência

| Tarefa | API |
| --- | --- |
| [Decidir se se deve rejeitar entre candidatos empatados][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [Recuperar evidência de conjuntos aninhados a partir de probabilidades de classificação][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## Tratar fontes duplicadas

| Tarefa | API |
| --- | --- |
| [Extrair fatores de suporte simples de uma única evidência][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [Restaurar a atribuição de massa original a partir dos pesos guardados][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [Combinar relatórios que podem citar mais de uma vez a mesma observação][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## Combinar evidência de conjuntos, permutações e grafos

| Tarefa | API |
| --- | --- |
| [Combinar dois relatórios com uma operação personalizada sobre conjuntos][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [Deduzir o conflito do resultado da combinação e redistribuir][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [Tomar decisões na parte compatível de dois relatórios independentes][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [Conservar as classes possíveis apoiadas por pelo menos uma fonte][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [Conservar a parcela da contradição ao combinar relatórios][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [Extrair a estrutura apoiada em comum por dois grafos de relação][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [Selecionar, segundo a primeira classificação, as opções comuns aos dois lados][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [Filtrar opções com uma lista antiga e conservar a nova classificação][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [Tratar opções cuja ordem entra em contradição entre duas classificações][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## Usar operadores de padrões para fundir evidência e inferir classificações

| Tarefa | API |
| --- | --- |
| [Distinguir um grafo sem arestas de um grafo vazio][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [Excluir acontecimentos de massa nula antes da fusão ou da decisão][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [Fundir um grupo de relatórios pela ordem das fontes][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [Escolher uma regra de decisão para o mesmo resultado de fusão][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [Descobrir quais candidatos um valor observado consegue distinguir][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [Converter vários conjuntos de pontuações numa ordem parcial com massas][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [Encontrar o último passo dos caminhos mais longos empatados][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [Remover atalhos que atravessam itens intermédios][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [Fundir ordenações com divergências de direção][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [Extrair ordenações locais suportadas pela evidência][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## Converter entre quadros

| Tarefa | API |
| --- | --- |
| [Unificar a notação dos elementos focais pontuais antes da transformação][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [Verificar se cada categoria fina tem uma única pertença][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [Aplicar um relatório de categorias grosseiras a um catálogo de categorias finas][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [Verificar que subcategorias contém o elemento focal grosseiro depois de expandido][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [Agregar previsões de categorias finas em evidência de categorias gerais][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [Acrescentar a dimensão desconhecida a um relatório univariado][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [Extrair uma coluna de evidência de um registo conjunto de duas colunas][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [Verificar se a projeção de várias linhas elimina corretamente os duplicados][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## Comparar e tratar conflitos

| Tarefa | API |
| --- | --- |
| [Verificar o formato da evidência de mundo fechado antes da fusão][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [Verificar se duas fontes são completamente mutuamente exclusivas][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [Devolver ao conjunto de todos os candidatos os julgamentos que não se podem reconciliar][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [Limitar a divergência aos candidatos que entram em conflito][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [Repartir o conflito de dois relatórios de volta pelos apoios originais][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Tratar de uma só vez vários relatórios de classificação em conflito][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [Ajustar os pesos da interseção e da união segundo o grau de conflito][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [Criar uma linha de base de média com pesos iguais para vários relatórios de classificação][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [Medir a diferença entre dois relatórios com classes compostas][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [Reduzir o conjunto de candidatos com uma condição já confirmada][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## Prever o passo temporal seguinte

| Tarefa | API |
| --- | --- |
| [Prever o passo seguinte quando o estado atual é incerto][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## Inferir distribuições marginais a partir de relações multivariadas

| Tarefa | API |
| --- | --- |
| [Confirmar os nomes das colunas de variáveis antes de juntar tabelas][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [Combinar vários caminhos que chegam à mesma relação][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [Alinhar as colunas comuns de dois relatórios de sensores][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [Descobrir porque é que as colunas comuns não têm linhas correspondentes][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [Verificar a massa compatível depois de eliminar a última coluna][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [Inferir o estado da estrada a partir das relações do tempo e do piso][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## Calcular suporte e classificações para evidência de permutações

| Tarefa | API |
| --- | --- |
| [Confirmar que a distribuição pode ser usada em cálculos de probabilidade][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [Somar a massa dos grupos de candidatos ignorando a ordem][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [Quantificar o efeito de uma inversão numa classificação][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [Comparar a ordem dos dois lados e verificar a massa de conflito][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [Estimar uma distribuição de classificações a partir de pontuações repetidas][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [Fundir fontes de pontuação com cobertura diferente][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [Verificar a proporção atribuída a cada posição][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [Obter probabilidades de candidatos a partir de classificações inversas][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## Gerar ou amostrar evidência a partir de observações

| Tarefa | API |
| --- | --- |
| [Verificar valores de verosimilhança numa tabela externa][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [Descobrir quais hipóteses têm de ser sorteadas aleatoriamente][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [Deduzir as massas dos conjuntos a partir das verosimilhanças condicionais de uma observação][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [Verificar se os candidatos à amostragem correspondem aos pesos][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [Preparar uma fonte aleatória independente para um experimento de amostragem][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [Retirar amostras válidas diretamente quando os acontecimentos não vazios são raros][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [Gerar um lote de amostras de elementos focais nas proporções pretendidas][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [Verificar a contribuição de cada acerto na amostragem condicional][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [Estimar a interseção de dois relatórios a partir de um número finito de amostras][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [Conservar massa indeterminada a partir de poucas observações][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## Desconto e conversão em probabilidade

| Tarefa | API |
| --- | --- |
| [Distribuir o apoio de acontecimentos compostos por classes individuais][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [Organizar as classes que aparecem nos relatórios existentes][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [Reduzir o apoio a pontos únicos conforme o grau de fiabilidade da fonte][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [Ver quanto apoio compatível recebe cada classe][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [Distribuir probabilidade pela proporção de apoio compatível de cada classe][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [Comparar o peso dos elementos focais de tamanhos diferentes após a transformação][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [Calcular a verosimilhança de uma proposição a partir de registos ternários][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## Alternar entre backends de arrays

| Tarefa | API |
| --- | --- |
| [Confirmar que biblioteca vão usar os cálculos seguintes][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [Mudar de backend apenas para um cálculo][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [Escrever as mesmas operações de arrays para vários backends][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [Colocar os dados de entrada no dispositivo onde está o modelo][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [Preparar matrizes de base fixas para as regras de transformação][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [Calcular a função log-gama nas perdas evidenciais][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [Verificar números não positivos antes de tomar o logaritmo][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## Calcular limites de crença e plausibilidade

| Tarefa | API |
| --- | --- |
| [Estimar o limite superior de suporte que uma classe candidata pode receber][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [Encontrar evidência que ainda permite várias classes candidatas em simultâneo][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [Verificar o apoio explícito já recebido por uma única classe][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## Construir matrizes de transformação

| Tarefa | API |
| --- | --- |
| [Estender a transformação de um único átomo a todo o referencial][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [Ver que massas se somam na conjunção][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [Verificar se a soma de subconjuntos usada na disjunção inclui o conjunto vazio][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## Combinar e retrair evidência com matrizes

| Tarefa | API |
| --- | --- |
| [Diagnosticar componentes nulas na combinação inversa][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [Decidir se um resultado de inversão serve como atribuição de massa][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [Confirmar qual transformação uma regra de combinação usa][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [Verificar uma regra de combinação com uma matriz à escolha][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [Conservar a divergência entre dois dispositivos][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [Retirar um dispositivo de um resultado conjuntivo][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [Reunir candidatos apoiados por pelo menos um dispositivo][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [Recuperar a outra peça de evidência a partir de uma união de candidatos][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## Encontrar átomos por índice

| Tarefa | API |
| --- | --- |
| [Descodificar um índice de vetor em itens candidatos][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## Calcular e inverter espetros de Fourier e Walsh–Hadamard

| Tarefa | API |
| --- | --- |
| [Observar a resposta de uma evidência em vários pontos de frequência][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [Recuperar a massa de cada elemento focal a partir de amostras complexas][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [Calcular de uma vez todos os pontos de frequência formados por zero e π][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## Processar vetores de massa por lotes

| Tarefa | API |
| --- | --- |
| [Converter um dicionário de elementos focais num vetor adequado ao cálculo por lotes][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [Ler os elementos focais de uma amostra numa operação por lotes][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [Calcular as cotas inferior e superior de suporte de um candidato][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [Somar por lotes sem construir uma matriz grande][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [Combinar de uma vez os vetores de massas de dois lotes de modelos][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## Construir distribuições de entropia máxima

| Tarefa | API |
| --- | --- |
| [Construir uma referência de entropia máxima com regras de acontecimentos personalizadas][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [Calcular o limite da entropia de Deng para referenciais de pequena dimensão][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [Estabelecer uma referência de entropia máxima para acontecimentos com ordem][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## Calcular entropia, conteúdo de informação e momentos

| Tarefa | API |
| --- | --- |
| [Calcular a média ponderada do quadrado do conteúdo de informação][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [Medir a incerteza quando as classes candidatas ainda não estão distinguidas][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [Verificar o intervalo de entrada da entropia máxima][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [Calcular diretamente a entropia de Deng máxima pelo número de átomos][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [Diagnosticar as entradas de massa zero ignoradas no cálculo de entropia][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [Comparar a dispersão da massa entre elementos focais][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [Quantificar quanta escolha cada evidência ainda deixa][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Verificar o número de estados internos de um elemento focal de permutação][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [Avaliar a incerteza em evidência de ordenação][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Calcular o limite superior de entropia quando se preserva a ordem das permutações][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [Verificar quão diferentes são os conteúdos de informação dos elementos focais][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [Comparar o conteúdo de informação de acontecimentos de uma classe e de acontecimentos ordenados][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [Encontrar elementos focais com conteúdo de informação acima da média da distribuição][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## Guardar e carregar evidência

| Tarefa | API |
| --- | --- |
| [Restaurar etiquetas compostas utilizáveis como chaves de dicionário][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [Inspecionar a representação dos elementos focais sem ordem antes de escrever][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [Guardar uma distribuição vazia como texto legível][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [Detetar nomes de campos repetidos durante a análise][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [Restaurar matrizes aninhadas como membros de conjuntos][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [Ler evidência externa e verificar um peso individual][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## Representar distribuições de evidência

| Tarefa | API |
| --- | --- |
| [Verificar a direção da ordenação e as ligações do grafo][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [Comparar o intervalo e a probabilidade de decisão de um juízo sobre o tempo][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
