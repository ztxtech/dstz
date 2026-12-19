# Calcular limites de crença e plausibilidade

[`dstz.math.func` API](../../../api/math/func.md)

## Estimar o limite superior de suporte que uma classe candidata pode receber {#usage-dstz.math.func.pl}

[`pl` · Ver princípio e parâmetros](../../../api/math/func.md#dstz.math.func.pl)

Ao filtrar classes candidatas, reúna as classes a reter num conjunto e veja quanta massa é compatível com ele. No exemplo, 0.4 da massa apoia apenas A, enquanto os outros 0.6 continuam por decidir entre A e B, pelo que B pode receber no máximo 0.6. Para ver a parte que já apoia explicitamente B, consulte a crença para o mesmo conjunto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Encontrar evidência que ainda permite várias classes candidatas em simultâneo {#usage-dstz.math.func.q}

[`q` · Ver princípio e parâmetros](../../../api/math/func.md#dstz.math.func.q)

Para saber quanta evidência ainda permite A e B ao mesmo tempo, coloque as duas no mesmo conjunto de consulta. No primeiro exemplo, só o elemento focal que cobre as duas classes satisfaz a condição, dando 0.6. No segundo exemplo, consultar o conjunto vazio acumula todos os elementos focais não vazios, dando 0.75; os 0.25 restantes são massa já atribuída ao conjunto vazio.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## Verificar o apoio explícito já recebido por uma única classe {#usage-dstz.math.func.bel}

[`bel` · Ver princípio e parâmetros](../../../api/math/func.md#dstz.math.func.bel)

Se a decisão exigir que pelo menos metade da massa apoie explicitamente A, coloque apenas A no conjunto de consulta. No exemplo, há 0.6 de massa que também permite B, pelo que só 0.4 podem ser atribuídos explicitamente a A, ainda abaixo do exigido para decidir. Nesse caso podem conservar-se as duas classes candidatas, à espera de mais evidência.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
