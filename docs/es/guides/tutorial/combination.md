---
title: Reglas de combinación de evidencia de Dempster–Shafer y un ejemplo en Python
description: Calcula a mano la masa de conflicto 0.18 con los pronósticos del radar y de la estación terrestre y, después, usa DSTZ para comparar la regla conjuntiva, la normalización de Dempster y la regla disyuntiva, y observar cómo un conflicto alto cambia el resultado de la fusión.
image: assets/intersection.png
---

# 4　Cómo se combinan dos mensajes

!!! abstract "Puntos clave del capítulo"
    - **Problema**: cómo se combinan dos informes en una sola función de masa y qué condiciones hacen falta para que cambiar el orden o fusionar por pasos dé el mismo resultado.
    - **Guía**: si ambos informes se cumplen a la vez, ¿a qué conjunto debe pertenecer el candidato? ¿De dónde sale la probabilidad de que cada par de candidatos aparezca junto? ¿Cómo se trata la parte de intersección vacía bajo la condición de compatibilidad?
    - **Método**: multiplicar los pares → agrupar por intersección → tratar aparte la masa de conflicto $K$; bajo compatibilidad, dividir entre $1-K$.
    - **Límites**: la independencia es un requisito previo; la regla no está definida cuando $K=1$; hay que informar $1-K$ junto con el resultado.

**Estructura del capítulo**

```mermaid
mindmap
  root((Cómo se combinan dos mensajes))
    4.1 Construcción en tres pasos
      Multiplicar por pares
      Agrupar por intersección
      Término de conflicto K
    4.2 Masa compatible mínima
      Informar 1-K junto al resultado
    4.3 Variantes
      Eliminar c y normalizar
      Indefinida cuando K=1
    Límites y coste
      La independencia es requisito
      La normalización exige K menor que 1
```

### Repaso previo

La unidad 1 sumó la probabilidad de cada registro al conjunto candidato al que apunta para obtener masas y, después, sumó las masas de los elementos focales contenidos por completo en un evento para obtener el límite inferior y las masas de los elementos focales que intersectan el evento para obtener el límite superior; el registro de lluvia permite leer así un límite inferior de 0.42 y un límite superior de 0.82. La unidad 2 cambió la condición de suma por «el elemento focal $B$ contiene a $A$» y definió la función de comunalidad $Q(A)=\sum_{B\supseteq A}m(B)$, con lo que la conjunción no normalizada se convierte en una multiplicación término a término en $Q$; al multiplicar dos tablas de masas idénticas e independientes entre sí y luego invertir el resultado, la conjunción no normalizada deja 0.08 en el conjunto vacío y 0.56 en el punto a. La unidad 3 escribió un mensaje nuevo como masa unitaria $m_E(E)=1$ sobre el evento $E$, lo conjuntó con la evidencia original y normalizó dividiendo por $\operatorname{Pl}(E)$.

La conjunción de la unidad 3 solo tenía masa unitaria en una de las partes, de modo que únicamente añadía una afirmación; tras la normalización, la masa del conjunto vacío se dividía sin más explicación. Cuando se encuentran dos informes con varios elementos focales cada uno, no se había definido cómo se emparejan los conjuntos candidatos, cómo se agrupan los productos por intersección ni adónde puede ir la masa de intersección vacía además de salir del denominador; la construcción en tres pasos de este capítulo responde a esa pregunta.

### Limitaciones anteriores

- **Media aritmética**: promediar cada posición del radar (lluvia 0.6, conjunto total 0.4) y de la estación terrestre (despejado 0.3, conjunto total 0.7) da 0.3, 0.15 y 0.55 sin comparar los conjuntos candidatos.
- **Tomar el valor conservador**: tomar el mínimo punto a punto de las verosimilitudes de las dos fuentes da para la lluvia $\min(1,0.7)=0.7$, igual que usar solo la estación terrestre; el 0.6 del radar no deja rastro en el resultado de la fusión.
- **Sumar término a término**: el total pasa a ser 2, que ya no es una función de masa.
- **Intersecar uno por uno**: el condicionamiento de la unidad 3 solo absorbe una restricción; cuando llega un segundo informe no hay operación correspondiente.
- **Requisito ausente**: $m_1(B)m_2(C)$ solo vale cuando las extracciones son independientes; la masa del conjunto vacío, una vez calculada, no tiene destino.

### Ideas de esta unidad

- **Construcción en tres pasos**: ① emparejar para fijar la probabilidad $m_1(B)m_2(C)$ (mismo tiempo y lugar, independientes entre sí); ② agrupar por intersección para obtener $m_{\cap}(A)$; ③ tratar aparte los términos del conjunto vacío y, bajo compatibilidad, dividir los términos no vacíos entre $1-K$.
- **Por qué dividir entre $1-K$**: bajo compatibilidad la masa total es exactamente $1-K$; los pesos relativos de los términos no vacíos no cambian y lluvia y despejado siguen en la proporción $0.42:0.12$.
- **Intersección o unión**: la intersección corresponde a que los dos informes sean verdaderos; la unión corresponde a que al menos un conjunto candidato de los informes contenga el valor verdadero; la unión de las cuatro casillas es el conjunto total.
- **Tres salidas**: la conjunción responde «qué admiten en común», la normalización responde «qué queda bajo compatibilidad» y la disyuntiva responde «qué puede descartarse cuando al menos un informe es verdadero»; la disyuntiva solo cambia la intersección del segundo paso por una unión.

!!! important "Fórmula central"
    $$m_D(A)=\frac{\sum_{B\cap C=A}m_1(B)m_2(C)}{1-K},\qquad K=\sum_{B\cap C=\varnothing}m_1(B)m_2(C)$$

### Límites y coste

- **Independencia**: no está en la tabla ni se deduce de la definición; dos informes del mismo sensor cuentan dos veces la misma fuente.
- **La normalización exige $K<1$**: en 4.3, tras eliminar la c compartida y normalizar la masa restante, $1-K=0$ y la regla de Dempster no puede normalizar; si a y b pudieran cumplirse a la vez, habría que redefinir el marco.
- **$1-K$ no entra en el resultado**: en 4.2 la masa compatible es $0.01^2=0.0001$ y, tras normalizar, $m_D(\{c\})=1$; al informar el resultado hay que dar también $1-K=0.0001$.
- **Lo que sigue**: adónde va la masa de conflicto y cómo se contabilizan las fuentes repetidas y la fiabilidad queda para la unidad 5.

!!! warning "Trampa frecuente"
    Tratar el $1-K$ de 4.2 como un factor de normalización que se puede mover a voluntad es un error: si en 4.3 se elimina la c compartida, se normaliza y después se empareja, $1-K=0$ y la regla no está definida.

## 4.1　Descomponer una combinación en tres pasos {#_1}

Cada uno de los dos informes distribuye masa entre varios conjuntos candidatos; un emparejamiento se forma con un conjunto candidato de un dispositivo y un conjunto candidato del otro. Para dar un valor numérico a «ambos se cumplen», primero hay que fijar la probabilidad de cada emparejamiento y luego decidir qué emparejamientos entran en el resultado y qué se hace con la masa restante. Un emparejamiento tiene además un requisito previo: los dos informes se refieren al mismo tiempo, lugar y definición del tiempo meteorológico.

**Primer paso: calcular la probabilidad de que aparezca cada par de conjuntos candidatos.** Supongamos que el radar da el conjunto candidato $B$ y la estación terrestre da el conjunto candidato $C$. Bajo el supuesto de independencia, la probabilidad de que aparezca este par de conjuntos candidatos es $m_1(B)m_2(C)$.

**Segundo paso: agrupar la masa por intersección.** El tiempo meteorológico que satisface los dos informes debe pertenecer a $B\cap C$. Varios pares de conjuntos candidatos pueden producir la misma intersección $A$, así que hay que sumar las masas de esos pares.

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

Aquí «despejado» representa todos los casos sin lluvia, y el conjunto total es $\Omega$.

| Radar y estación terrestre | Despejado, 0.3 | Conjunto total, 0.7 |
| --- | --- | --- |
| Lluvia, 0.6 | Conjunto vacío, 0.18 | Lluvia, 0.42 |
| Conjunto total, 0.4 | Despejado, 0.12 | Conjunto total, 0.28 |

[![Las cuatro intersecciones tienen masas 0.18, 0.42, 0.12 y 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

La altura de las filas representa la masa que da el radar y la anchura de las columnas la masa que da la estación terrestre. El área de la esquina superior izquierda es la masa de conflicto $0.6\times0.3=0.18$.

**Tercer paso: decidir cómo tratar el conflicto.** Sea $K=m_{\cap}(\varnothing)$. Si se condiciona a que ambas partes sean compatibles, se conserva la masa total $1-K$ y se escala a 1. Esta es la regla de Dempster normalizada, que exige $K<1$.

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

Las cuatro columnas de la salida corresponden, en orden, al conjunto vacío, lluvia, despejado y conjunto total. La primera fila conserva el conflicto 0.18. La segunda fila divide los términos no vacíos entre $0.82$; la masa de lluvia pasa de $0.42$ a $0.42/0.82\approx0.5122$. La proporción entre las masas de lluvia y despejado sigue siendo $0.42:0.12$, así que la normalización conserva los pesos relativos entre los términos no vacíos.

Intercambiar los dos informes solo cambia el orden de la suma de los pares; la conjunción y la normalización no cambian. Fusionar tres o más informes paso a paso da la misma tabla que emparejarlos todos y normalizar después, siempre que en cada paso $1-K>0$.

La tercera fila usa la regla disyuntiva. Cuando solo se sabe que al menos un conjunto candidato contiene el valor verdadero, la unión de los dos cubre el valor verdadero. La unión de las cuatro casillas resulta ser en todos los casos el conjunto total. Las tres preguntas que responden la conjunción, la normalización y la disyuntiva son, respectivamente, qué admiten en común ambas partes, qué queda bajo compatibilidad y qué puede descartarse cuando al menos un informe es verdadero. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　Cómo interpretar el resultado normalizado cuando la masa compatible es mínima {#_2}

El tercer paso divide todos los términos no vacíos entre $1-K$; tanto si la masa compatible es 0.82 como 0.0001, el resultado vuelve a ser una función de masa y el tamaño de $1-K$ no se puede ver en el resultado. Esta sección examina el caso en que $1-K$ es muy pequeño, con la estructura del contraejemplo de Zadeh. El primer informe da 0.99 a a y 0.01 a c; el segundo da 0.99 a b y 0.01 a c. Solo c y c son compatibles. Prediga primero el resultado normalizado, ejecute después el código de abajo y, por último, las dos consultas finales muestran en orden el resultado no normalizado y el resultado normalizado.

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

La masa con la que ambos informes apoyan c es $0.01^2=0.0001$. Tras normalizar, $m_D(\{c\})=1$, porque c es el único candidato bajo compatibilidad. Al informar este resultado hay que dar también $1-K=0.0001$. Así el lector puede juzgar qué tan pequeña es la masa compatible de la que depende la conclusión y comprobar en consecuencia si el marco de discernimiento está completo y si las dos fuentes describen el mismo objeto. [La discusión de Zadeh](https://doi.org/10.1142/9789814261302_0033) · [El análisis de Smets sobre el conflicto](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　Variante　Si ambas partes eliminan c y normalizan {#c}

La normalización de 4.2 se realiza después del emparejamiento, de modo que la masa de conflicto se calcula primero y luego se divide. Si antes de fusionar se elimina la masa pequeña c compartida por los dos informes tratándola como ruido, y se renormaliza a 1 la masa restante de cada parte, los dos informes quedan como $m_1'(\{a\})=1$ y $m_2'(\{b\})=1$. Entonces solo queda el par de a con b, de intersección vacía, el conflicto pasa a ser toda la masa, $K=1$, $1-K=0$, y la regla de Dempster no puede normalizar. Esta variante muestra que conservar o eliminar la masa pequeña, y el punto en que se normaliza, afectan ambos a la conclusión.

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**Respuesta.** En conflicto completo el denominador es cero. Si solo se agrega un número positivo al denominador, los numeradores de todos los términos no vacíos siguen siendo cero, así que la masa total tras normalizar también es cero. Si a y b pueden cumplirse a la vez en el problema real, hay que redefinir el marco para que incluya el estado en que ambos se cumplen a la vez.

Desde [el uso de la conjunción](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) se entra en [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), se identifican los dos pasos de multiplicación por pares y de acumulación bajo la misma clave y se examina después [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule). DSTZ suma directamente la masa no vacía, lo que puede reducir la pérdida de precisión por resta cuando el conflicto está cerca de 1.

Adónde fue a parar $K$, qué hacer cuando un mismo sensor cuenta dos veces la misma fuente y cómo tratar fuentes cuya fiabilidad no está garantizada absolutamente queda para la unidad siguiente.

## 4.4　Recursos relacionados {#resources}

La [lección 3 del BFTA 2025 · Combinación de funciones de creencia](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece notas públicas. Con la misma tabla de emparejamiento, compare la conjunción y la disyuntiva y localice las casillas en las que las dos reglas empiezan a divergir.

## 4.5　Referencias (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[Unidad siguiente　Conflictos, fiabilidad y fuentes duplicadas](conflict.md) · [Ruta de aprendizaje](index.md)
