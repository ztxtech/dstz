---
title: Calcular en Python la función de creencia Bel, la función de plausibilidad Pl y la probabilidad pignística BetP
description: La estación meteorológica da un apoyo de 0.42 a la lluvia; ¿por qué la cota superior puede llegar a 0.82? Calcula y dibuja el intervalo de creencia con DSTZ y compara después el resultado de fusionar dos pronósticos en conflicto.
image: assets/rain-bounds.png
---

# Leer la evidencia a partir de un pronóstico

Supón que mañana solo hay dos posibilidades: llueve o no llueve. La estación meteorológica asigna un apoyo de 0.42 a que llueva, 0.18 a que no llueva, y deja un 0.40 que solo puede afirmarse que pertenece a una de las dos situaciones. ¿Cómo debe usarse esta última parte?

## Conservar primero lo que aún no se distingue

Al conjunto de todas las situaciones posibles se le llama **marco de discernimiento** y se denota Ω. Cada conjunto que recibe masa positiva se llama **elemento focal**. Escribir `m(Ω) = 0.40` conserva aparte la parte que aún no se distingue. Repartirla por igual entre los dos estados del tiempo es un paso opcional que puede darse después, al tomar una decisión.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` solo acumula la masa que apoya por completo a la lluvia, lo que da 0.42. `Pl` añade también el 0.40 que no excluye la lluvia, y da 0.82. La probabilidad pignística `BetP` reparte por igual ese 0.40 y añade 0.20 a la lluvia. Aquí `BetP` cae justo en el punto medio del intervalo; con tres o más átomos no tiene por qué ocurrir así.

[![La lluvia tiene creencia 0.42, plausibilidad 0.82 y probabilidad pignística 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

Instala la extensión de trazado con `python -m pip install -e '.[plot]'` y ejecuta la línea siguiente.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![La figura superior muestra las masas de los tres elementos focales; la inferior muestra segmentos de Bel a Pl, con un rombo para BetP.](evidence.png)

Usa `figure.savefig("forecast.svg")` para exportar un gráfico vectorial; también puedes cambiar la extensión a `.pdf` o `.png`. Cuando se pasa un resultado conjuntivo con conflicto, la figura muestra la masa del conjunto vacío y omite BetP. Los valores de `Evidence` son números de coma flotante; para evidencia cierta escribe `1.0`.

## Adónde va la masa cuando dos pronósticos entran en conflicto {#forecast-conflict}

Toma otras dos fuentes. El radar asigna masa 0.6 a la lluvia, la estación terrestre asigna masa 0.3 a que no llueva y ambas dan el resto al conjunto total. Al intersecar por pares solo hay cuatro términos.

[![El área de cada celda es igual al producto de las dos masas de origen.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| Radar | Estación terrestre | Intersección | Producto de masas |
| --- | --- | --- | ---: |
| Lluvia | No lluvia | Conjunto vacío | 0.18 |
| Lluvia | Ω | Lluvia | 0.42 |
| Ω | No lluvia | No lluvia | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- La regla de Dempster divide las masas no vacías entre 0.82. Con conflicto total no hay masa que normalizar y la función lanza `ValueError`.
- Yager entrega el 0.18 conflictivo al conjunto total. Si el marco incluye también nieve, hay que pasar explícitamente `frame={"rain", "dry", "snow"}`.
- Dubois–Prade asigna cada par conflictivo a la unión de esos dos elementos focales. Aunque el marco incluya nieve, este par conflictivo sigue yendo solo a `{rain, dry}`.
- PCR5 para dos fuentes reparte 0.18 en 0.12 y 0.06 en la proporción 0.6 a 0.3, y los devuelve a cada lado respectivamente.

Si cada informe tiene miles de elementos focales, ¿hay que enumerar todavía todos los pares? [El método matricial y la combinación rápida de Smets](matrix.md) usa el mismo pronóstico para mostrar cómo reescribir la intersección como multiplicación término a término y cómo recuperar de ese resultado el conflicto de 0.18.

## Si los dos pronósticos provienen en realidad del mismo radar

Cuando el mismo mensaje se reenvía dos veces, fusionarlo como evidencia independiente amplía el apoyo a la lluvia de 0.6 a 0.84. La conjunción prudente descompone primero la evidencia en factores de apoyo simple y luego toma el peso menor de cada factor. Fusionar de nuevo la misma entrada deja el resultado sin cambio.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

Aquí el peso 0.4 representa la masa que este factor deja en el conjunto total. En general, los pesos canónicos pueden superar 1. La implementación actual exige que ambos lados compartan el mismo marco y que las masas del conjunto total sean estrictamente positivas. La conjunción prudente conserva el conflicto en el conjunto vacío.

## Cambiar de marco

Si el pronóstico solo conoce el estado del tiempo y no ha observado la fuerza del viento, empareja cada átomo de tiempo con todos los niveles de viento. Esto se llama **extensión vacua**. Al proyectar de nuevo sobre la coordenada del tiempo se recupera la distribución original.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

En el marco producto, `Element({("rain", "calm")})` denota un conjunto formado por un átomo de par. Escribir directamente `Element(("rain", "calm"))` denota una permutación ordenada, que tiene un significado distinto.

## Cuando solo se dispone de verosimilitudes

Supón que la verosimilitud condicional de la misma observación es 0.6 en un día de lluvia y 0.3 en un día despejado. El teorema de Bayes generalizado da al singleton de lluvia una masa sin normalizar `0.6 × (1 − 0.3) = 0.42`, y al conjunto vacío una masa `0.4 × 0.7 = 0.28`. Tras conservar los términos no vacíos y normalizar, la masa del singleton de lluvia es `0.42 / 0.72`.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

El método exacto enumera todas las combinaciones de hipótesis inciertas. Cuando el marco es grande, se puede muestrear directamente. Por defecto solo se muestrean conjuntos no vacíos; al pasar `normalize=False` el conjunto vacío también se cuenta en las frecuencias. Fijar `seed` permite reproducir un muestreo, pero no elimina el error de muestreo.

## Integración y fusión de observaciones por intervalos {#interval-evidence}

Supón que el pronóstico da un intervalo posible de precipitación $[l,r]$, en milímetros. Los extremos izquierdo y derecho también son inciertos. Sea $f(l,r)$ la densidad conjunta de los dos extremos, en unidades por milímetro cuadrado. Sobre el triángulo $0\leq l\leq r\leq 1$, la densidad constante 2 integra exactamente 1.

Para un rango objetivo $[a,b]$, la creencia `bel` acumula los intervalos que caen por completo dentro de él. La fórmula siguiente supone que el objetivo está dentro del soporte.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

La plausibilidad `pl` acumula los intervalos que intersecan el objetivo, y la comunalidad `q` acumula los intervalos que cubren todo el objetivo. Bajo el mismo modelo de pronóstico, dos observaciones independientes pueden verse como un par de extremos tomado del triángulo cada una. Al fusionar se toma la intersección de los dos intervalos.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

Dos observaciones dejan `1/3` de la masa en la intersección vacía. Por defecto solo se normaliza sobre intersecciones no vacías, y `conflict` registra la masa de conflicto antes de esa normalización. Con conflicto total se puede pasar `normalize=False` para ver el resultado original.

Añade ahora una tercera observación independiente. Los tres intervalos tienen intersección común si y solo si los tres extremos izquierdos quedan antes que todos los extremos derechos; la probabilidad de extremos iguales es cero. Al ordenar los seis extremos de menor a mayor, la probabilidad de que los tres primeros provengan de observaciones distintas es $(4/5)(2/4)=2/5$. Para obtener el conflicto total de tres observaciones se conservan las masas originales en cada paso.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

La última línea normaliza primero el resultado no vacío de las dos primeras. Al añadir la tercera, la probabilidad condicional de compatibilidad es $(2/5)/(2/3)=3/5$, y el conflicto de este paso es $2/5$.

Aquí se usa [la función de creencia en la recta real de Smets](https://doi.org/10.1016/j.ijar.2005.04.001). `IntervalEvidence` se aplica a densidades de extremos suaves en un rango finito. La masa concentrada en un punto o en toda la diagonal requiere un modelado aparte. La integración numérica empieza por defecto con dos tramos por dimensión, compara las estimaciones de las fórmulas de Gauss de 7 puntos y de Kronrod de 15 puntos, y subdivide a la mitad cuando la diferencia es grande. Un pico estrecho todavía puede caer entre los puntos de muestreo; aumenta el número inicial de tramos con `panels` para comprobar si el resultado es estable.

Al trabajar con marcas de tiempo, conviene restar primero un instante de inicio común y expresar los extremos en segundos transcurridos. El integrador subdivide en coordenadas locales. Si al sumar de nuevo el inicio el desplazamiento se redondea, interpola linealmente la densidad en coordenadas de coma flotante vecinas. Si un pico es más estrecho que la separación entre números de coma flotante adyacentes, la función de retorno difícilmente puede describir ese pico.

A continuación puedes conocer [la estructura de los elementos focales y los backends numéricos](structure.md), o usar este pronóstico para [inferir el estado de la carretera](network.md).
