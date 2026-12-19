# Calcular cotas de creencia y plausibilidad

[`dstz.math.func` API](../../../api/math/func.md)

## Estimar la cota superior de apoyo que puede recibir una clase candidata {#usage-dstz.math.func.pl}

[`pl` · Ver principio y parámetros](../../../api/math/func.md#dstz.math.func.pl)

Al filtrar clases candidatas, coloca las clases que quieres conservar en un conjunto y mira cuánta masa es compatible con él.
En el ejemplo, 0.4 de la masa apoya solo a A y el otro 0.6 sigue indeciso entre A y B, así que B puede recibir como máximo 0.6.
Si quieres ver la parte que ya apoya explícitamente a B, consulta la creencia para el mismo conjunto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Buscar evidencia que todavía permite varias clases candidatas a la vez {#usage-dstz.math.func.q}

[`q` · Ver principio y parámetros](../../../api/math/func.md#dstz.math.func.q)

Para saber cuánta evidencia sigue permitiendo a la vez A y B, pon ambos en el mismo conjunto de consulta.
En el primer ejemplo solo cumple el elemento focal que cubre las dos clases, así que se obtiene 0.6.
En el segundo ejemplo se consulta con el conjunto vacío para reunir todos los elementos focales no vacíos y se obtiene 0.75; el 0.25 restante es masa ya asignada al conjunto vacío.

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

## Comprobar el apoyo explícito que ya ha recibido una sola clase {#usage-dstz.math.func.bel}

[`bel` · Ver principio y parámetros](../../../api/math/func.md#dstz.math.func.bel)

Si una decisión exige que al menos la mitad de la masa apoye explícitamente a A, pon solo A en el conjunto de consulta.
En el ejemplo, 0.6 de la masa también permite B, así que solo 0.4 puede atribuirse explícitamente a A, lo que aún no alcanza el requisito de decisión.
En ese momento se pueden conservar las dos clases candidatas a la espera de más evidencia.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
