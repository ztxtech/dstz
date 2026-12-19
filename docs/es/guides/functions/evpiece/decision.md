# Tomar decisiones a partir de la evidencia

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Decidir si se debe rechazar entre candidatos empatados {#usage-dstz.evpiece.decision.decide}

[`decide` · Ver principio y parámetros](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

Cuando solo se puede elegir una clase, mira primero si el criterio por omisión da una respuesta única. En el ejemplo toda la masa está en el conjunto formado por A y B; al repartirla por igual los dos empatan y tomar el primer elemento del conjunto perdería la información del empate.
Para conservar la opción de rechazo se puede usar `bel_reject`; en el segundo ejemplo el 0.4 de A es menor que el 0.6 de su complemento, así que se devuelve un conjunto vacío y esta muestra se puede enviar a revisión.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## Recuperar evidencia de conjuntos anidados a partir de probabilidades de clasificación {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · Ver principio y parámetros](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

Después de obtener las probabilidades de un clasificador, comprueba primero que las clases son mutuamente excluyentes y que suman 1.
En el ejemplo A y B tienen probabilidades 0.75 y 0.25; el conjunto formado por ambos recibe 0.5 y el 0.5 restante va solo a A. Volver a aplicar BetP permite comprobar las probabilidades originales, pero las mismas probabilidades también pueden venir de otras asignaciones de masa.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
