# Tratar fontes duplicadas

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Extrair fatores de suporte simples de uma única evidência {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · Ver princípio e parâmetros](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

Quando se compara o suporte que duas fontes dão à mesma proposição, escolha primeiro um quadro comum e verifique que a massa no conjunto completo é positiva.
No exemplo, o peso canónico de A é 0.25, correspondendo a um fator que dá a A um suporte de 0.75.
Ao guardar o resultado da decomposição é preciso guardar também o quadro; olhar só para as chaves devolvidas perderia B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Restaurar a atribuição de massa original a partir dos pesos guardados {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · Ver princípio e parâmetros](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

Ao ler um resultado de decomposição, passe também o quadro completo original. No exemplo, um mapa de pesos vazio dá 1.0 inteiramente ao conjunto completo,
o que significa que não há desvio para nenhuma categoria isolada. Acrescentando o peso 0.25 de A, A recebe sozinho 0.75;
este exemplo permite verificar se no armazenamento se confundiu a massa de suporte com o peso.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Combinar relatórios que podem citar mais de uma vez a mesma observação {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · Ver princípio e parâmetros](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

Quando dois relatórios podem reutilizar a mesma observação, verifique primeiro que ambos conservam massa positiva no mesmo conjunto completo.
O exemplo passa duas vezes o mesmo relatório, e o resultado é igual ao relatório original, pelo que a comparação dá True.
Se o resultado for usado para decidir, verifique primeiro se o resultado da conjunção conserva massa no conjunto vazio.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
