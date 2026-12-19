# 6　De la creencia a la acción

!!! abstract "Aspectos clave del capítulo"
    - **Pregunta**: Dada una tabla de masas y acciones candidatas, ¿cómo se comprime un intervalo en una elección y dónde va la masa del conjunto vacío?
    - **Preguntas guía**: ¿Cómo se reparte la masa de un elemento focal entre sus átomos y cuenta la masa del conjunto vacío en el denominador? Un intervalo solo puede eliminar acciones; ¿qué hacer si quedan dos? Si se divide la lluvia en dos candidatas, ¿cómo cambian las cuotas?
    - **Método**: BetP reparte por igual la masa de cada elemento focal no vacío entre los átomos que contiene y luego divide por la masa total no vacía, con lo que lluvia obtiene 0.6829, por encima del umbral 0.6; alternativamente, se conserva el intervalo para un filtrado por dominancia.
    - **Límites**: El reparto equitativo es una convención, y la partición atómica debe fijarse primero; conservar o quitar el conjunto vacío invierte la conclusión, así que el criterio debe enunciarse junto con la probabilidad.

**Estructura del capítulo**

```mermaid
mindmap
  root((De la creencia a la acción))
    6.1 Dos niveles
      El nivel de creencia conserva el conjunto vacío
      El nivel de decisión reparte la masa por igual
    6.2 Criterios de decisión
      Pérdida esperada mínima bajo BetP
      Peor caso y filtrado por dominancia
    6.3 Dividir la lluvia en dos
      El reparto equitativo actúa sobre los átomos
      Refinar primero, luego dividir
    Límites y costos
      La partición atómica se fija primero
      El criterio no lo determinan los datos
```

### Repaso de lo anterior

La unidad 1 sumó las masas de los elementos focales completamente dentro de un evento para obtener la cota inferior, y las masas de los elementos focales que intersecan el evento para obtener la cota superior; el registro de lluvia de una sola estación da $\operatorname{Bel}(雨)=0.42$ y $\operatorname{Pl}(雨)=0.82$, y las probabilidades compatibles de día de lluvia recorren de 0.42 a 0.82. La unidad 4 multiplicó por pares los conjuntos candidatos del radar y de la estación terrestre y agrupó por intersección; el par con intersección vacía retuvo masa 0.18, mientras lluvia, despejado y conjunto completo recibieron 0.42, 0.12 y 0.28, con 0.82 en total en la parte no vacía. La unidad 5 comparó cuatro destinos para la masa del conjunto vacío: la conjunción no normalizada la deja en el conjunto vacío, Yager se la da al conjunto completo, Dubois–Prade a la unión y PCR5 la reparte proporcionalmente entre ambos lados.

Estos resultados dan cotas y una tabla de masas completa, pero no una comparación entre acciones: tomando la pérdida esperada sin paraguas como $10p$ ($p$ es la probabilidad de lluvia) y el costo de llevar paraguas como 6, la probabilidad umbral es $p=0.6$. El intervalo $[0.42,0.82]$ cruza 0.6, así que sus dos extremos no deciden si llevar paraguas; si se deja la masa del conjunto vacío en la tabla de conjunción con denominador 1, lluvia obtiene 0.56, y al dividir por el total no vacío 0.82 se obtiene 0.6829, justo a ambos lados de 0.6. Cómo comprimir una tabla de masas en un número comparable y si la masa del conjunto vacío entra en el denominador al decidir no estaba especificado.

### Limitaciones de lo anterior

- **Las cotas solo eliminan**: En la unidad 1, Bel y Pl son 0.42 y 0.82; el umbral $10p=6$, con pérdida 0 si no llueve, da 0.6. Sin paraguas, $p=0.42$ cuesta 4.2 y $p=0.82$ cuesta 8.2.
- **El conjunto vacío cambia la acción**: Tras la conjunción, el conjunto vacío ocupa 0.18; dejarlo en la tabla con denominador 1 da a lluvia una cuota de 0.56, por debajo del umbral, mientras dividir por el total no vacío 0.82 da 0.6829, por encima.
- **La regla no está definida**: Las unidades 4 y 5 compararon destinos y medidas para la masa del conjunto vacío retenida en la tabla, pero no decidieron cuál usar en la práctica; tampoco se especificó si el reparto equitativo del nivel de decisión debe dividir otra vez por el total no vacío.
- **Los objetos del reparto equitativo no están definidos**: Al dividir la lluvia en lluvia ligera y lluvia fuerte, la cuota de probabilidad de lluvia (BetP) pasa de 0.62 a 0.6867, así que la razón de la misma acción cambia con la partición (6.3).

[![At a rain probability of 0.6 the expected loss is 6 for either choice.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### Ideas clave de esta unidad

- **Una transformación de probabilidad**: BetP reparte por igual la masa de cada elemento focal no vacío entre los átomos que contiene y divide por el total no vacío, con lo que una tabla da un escalar comparable (6.1).
- **Radar y estación terrestre**: Conjunto vacío, lluvia, despejado y conjunto completo tienen, en ese orden, 0.18, 0.42, 0.12 y 0.28; lluvia obtiene 0.6829, por encima del umbral (6.1).
- **Convención y criterio**: El BetP del registro de una sola estación da 0.62, mientras que tomar directamente 0.42 de Bel como probabilidad cae al otro lado del umbral; los tres criterios de la tabla de 6.2 usan la misma evidencia: la pérdida esperada mínima y la pérdida mínima del peor caso eligen llevar paraguas, y la eliminación por dominancia deja ambos candidatos; el último párrafo de 6.2 compara aparte la transformación Pl normalizada de singletons, que da otra conclusión.

!!! important "Fórmula clave"
    $$\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}\sum_{B\ni x}\frac{m(B)}{|B|}.$$

### Límites y costos

- **Tres precondiciones**: BetP exige un marco de decisión fijo, masa total 1 y $0\le m(\varnothing)<1$; si la masa no vacía es cero el denominador es cero y BetP no está definida (6.1).
- **Dónde va el conjunto vacío**: `normalize_conflict=True` solo indica que se adopta el total no vacío; la tabla original aún permite consultar el conflicto.
- **Átomos y criterio**: Dividir y luego refinar y refinar y luego dividir dan números distintos, de ahí la diferencia entre 0.62 y 0.6867 (6.3); si el costo del paraguas pasa a 7, la elección de BetP se invierte mientras que la del peor caso no cambia, y los dos criterios estiman la pérdida sin paraguas en 6.2 y 8.2, una diferencia de 2 (6.2).
- **Rechazo y empates**: La conclusión puede no ser una sola acción: el rechazo devuelve el conjunto vacío y los empates retienen varios candidatos (6.3).
- **Entrada de mundo cerrado**: `decide` solo acepta evidencia de mundo cerrado; si hay masa en el conjunto vacío, primero hay que procesarla a una tabla de mundo cerrado según la convención elegida (por ejemplo, quitar la entrada del conjunto vacío y renormalizar, o usar BetP con `normalize_conflict=True`); la tabla original no puede pasarse directamente.

!!! warning "Error frecuente"
    Cuando el costo del paraguas pasa a 7, la elección de BetP se invierte a no llevar paraguas mientras el criterio del peor caso sigue eligiendo llevarlo; tratar el intervalo o las probabilidades puntuales como valores exactos lleva directamente a la acción equivocada.

## 6.1　Los dos niveles de Smets y Kennes {#smets-kennes}

Las dos dificultades anteriores —los extremos no permiten leer un orden y conservar o quitar el conjunto vacío puede invertir la conclusión— piden una capa de traducción específica. El modelo de creencia transferible (Transferable Belief Model, TBM) separa el juicio en dos niveles. En el **nivel de creencia** se conserva el soporte y su transferencia, lo que permite que el conjunto vacío cargue masa. En el **nivel de decisión** hay que poner precio a opciones concretas, y solo entonces se reparte por igual la masa de cada elemento focal no vacío entre los átomos que contiene. Esto da la probabilidad pignística BetP. Fije el marco de decisión, suponga masa total 1 y masa del conjunto vacío menor que 1. Para un átomo $x$ se tiene

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

Continuando con los datos del radar y la estación terrestre de la unidad 4. Tras la conjunción, el conjunto vacío, lluvia, despejado y conjunto completo tienen masas 0.18, 0.42, 0.12 y 0.28, en ese orden. Lluvia obtiene $0.42+0.28/2=0.56$. La parte no vacía suma 0.82, así que la probabilidad de decisión es aproximadamente 0.6829.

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

Observe que `betp` devuelve átomos escalares como claves, así que la consulta usa `Element("雨")`, mientras que la tabla de evidencia tiene claves de conjunto `Element({"雨"})`; por defecto se produce un error cuando hay masa en el conjunto vacío, por eso aquí se pasa explícitamente `normalize_conflict=True`. Para una función de masa con masa total 1, los eventos complementarios satisfacen $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$; la tabla original todavía permite consultar el conflicto. Si la masa no vacía es cero, BetP no está definida. [Smets y Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　Cómo usan la misma evidencia distintos criterios de decisión {#_1}

El 0.6829 de la sección anterior no es solo un número: ya contiene una convención de transformación; tomarlo directamente como la probabilidad de lluvia equivale a esconder esa convención. Vuelva al registro de una sola estación de la unidad 1. Ahora la probabilidad de lluvia puede tomar valores entre 0.42 y 0.82, y la pérdida esperada sin paraguas está entre 4.2 y 8.2. Quien decide puede elegir criterios distintos.

| Criterio | Cálculo | Acción |
| --- | --- | --- |
| Pérdida esperada mínima bajo BetP | Comparar $10\times0.62=6.2$ con 6 | Llevar paraguas |
| Pérdida esperada mínima del peor caso | Comparar 8.2 con 6 | Llevar paraguas |
| Eliminar solo acciones peores bajo toda probabilidad compatible | El intervalo cruza 6 | Conservar ambas acciones |

Si el costo de llevar paraguas pasa a 7, la primera fila elige no llevarlo y la segunda sigue eligiendo llevarlo. La primera reparte por igual el 0.40 del conjunto completo y evalúa la pérdida con $p=0.62$. La segunda considera el caso más desfavorable al no llevar paraguas y evalúa la pérdida con $p=0.82$. Los dos criterios difieren en 2 unidades de pérdida al estimar la misma acción. [Revisión de Denœux sobre decisiones](https://arxiv.org/abs/1808.05322) · [Yager, capítulo 24 de la colección](https://doi.org/10.1007/978-3-540-44792-4_24)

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

La transformación Pl normalizada de singletons acumula primero, para cada átomo, las masas de todos los elementos focales que lo contienen (Pl de singleton) y luego divide por la suma de los Pl de singleton. Para lluvia da $0.82/(0.82+0.58)\approx0.586$. Con un costo de paraguas de 6, la pérdida esperada de no llevar paraguas según esta probabilidad es de unos 5.86, así que conviene no llevarlo. El 6.2 que da BetP hace que llevar paraguas salga más barato. `decide` selecciona por defecto, con `criterion='betp'`, las clases candidatas con mayor BetP y retiene varias en caso de empate; el costo de llevar paraguas debe calcularlo aparte quien llama, y el filtrado por dominancia de la tabla es una comparación conceptual, no el comportamiento predeterminado de esta función. `decide` devuelve un `set` de candidatos con forma de conjunto; una tabla `raw` con masa en el conjunto vacío debe procesarse antes a una tabla de mundo cerrado. [Cobb y Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　Variante: dividir la lluvia en dos {#_2}

El reparto equitativo ocurre entre átomos, así que las cuotas siguen la partición y aparece una elección no explicada antes. Refine la lluvia en lluvia ligera y lluvia fuerte; en ambos casos la pérdida sin paraguas es 10. ¿Dividir primero en el marco binario y luego leer la probabilidad total de lluvia da lo mismo que refinar primero y dividir después?

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**Respuesta.** Antes la mitad de la masa del conjunto completo iba a lluvia; ahora dos tercios van a las dos lluvias, en total $0.42+0.40\times2/3=0.6867$. Si se divide primero en el marco binario y luego se refina, la probabilidad de lluvia es $0.42+0.40/2=0.62$, distinta de la anterior. Calcular BetP y luego refinar conserva 0.62; refinar y luego calcular BetP da 0.6867, así que primero hay que fijar los átomos de decisión y después hablar del reparto equitativo.

Consulte [uso de BetP](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation), el [código fuente del reparto](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) y el [código fuente de la decisión entre candidatos](../../api/evpiece/decision.md#dstz.evpiece.decision.decide). Observe que `decide(ev, criterion='bel_reject')` devuelve el conjunto vacío para indicar rechazo y conserva varios candidatos en caso de empate.

La conclusión debe darse junto con el criterio y la convención; si no, la misma evidencia puede leerse como acciones opuestas. La unidad siguiente asume un paso anterior: sin una tabla de masas completa, con solo un contorno de plausibilidades de singletons, ¿se puede reconstruir todavía el juicio?

## 6.4　Recursos relacionados {#resources}

La [lección 8 de BFTA 2025 · Decisiones bajo incertidumbre](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece notas públicas. Aplique sus criterios de decisión al problema del paraguas, suba gradualmente el costo de llevar paraguas y observe cuándo cambia la acción.

## 6.5　Referencias {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[Unidad siguiente　Posibilidad, verosimilitud y conteo](possibility.md) · [Ruta de aprendizaje](index.md)
