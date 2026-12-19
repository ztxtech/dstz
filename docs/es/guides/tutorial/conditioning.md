# 3　Cuando se conoce un evento

!!! abstract "Puntos clave del capítulo"
    - **Problema**: tras añadir la afirmación $E=\{甲,乙\}$, ¿cómo se actualiza la tabla de masas y qué condición exige cada una de las dos lecturas?
    - **Guía**: tras añadir la afirmación, ¿cómo hay que filtrar los conjuntos candidatos y las muestras? ¿Dan las dos formas de filtrado la misma respuesta para el apoyo de A?
    - **Método**: la lectura uno intersecta los conjuntos candidatos con $E$ y normaliza, con lo que la creencia de A es 0.7; la lectura dos filtra solo las muestras compatibles y la probabilidad condicional queda en $[0.4,0.7]$.
    - **Límite**: la lectura uno requiere $\operatorname{Pl}(E)>0$; la lectura dos se puede calcular en forma cerrada con la tabla original cuando $\operatorname{Bel}(E)>0$ (de modo que el denominador es positivo); el mensaje mismo también puede ser erróneo.

**Estructura del capítulo**

```mermaid
mindmap
  root((Cuando se conoce un evento))
    3.1 Estrechar los conjuntos candidatos
      Intersección con el mensaje
      Normalizar por Pl E
    3.2 Filtrar muestras
      Conservar solo muestras en E
      Probabilidad condicional como intervalo
    3.3 Desdoblar primero la estación
      Límite del casillero 1 de 0 a 0.7 pasa a 0 a 1
      Añadir partes iguales da 0.35 y 0.5
    Límite y condiciones
      Las dos lecturas tienen condiciones distintas
      La masa eliminada no entra en el resultado
```

### Repaso previo

La unidad 1 trata el conjunto candidato al que apunta cada registro como un objeto que porta apoyo: sumando las masas de los elementos focales que caen por completo dentro de un evento se obtiene el límite inferior, y sumando las masas de los elementos focales que intersectan el evento se obtiene el límite superior. La unidad 2 añade la dirección inversa: ordenando por tamaño creciente del conjunto, resta de $\operatorname{Bel}$ las masas de los subconjuntos propios para recuperar $m(A)$; en la misma página se define también la función de comunalidad $Q(A)=\sum_{B\supseteq A}m(B)$, que suma las masas de los elementos focales que contienen $A$. Estas conversiones ocurren solo dentro de una misma tabla de masas, y la tabla misma no cambia con los mensajes.

Las unidades 1 y 2 dan lecturas dentro de una evidencia dada y no explican cómo se recalcula la tabla cuando se observa que un evento ocurrió. Este capítulo parte de $m(\{甲\})=0.2$, $m(\{乙\})=0.3$ y $m(\{甲,丙\})=0.5$, y al llegar el mensaje $E=\{甲,乙\}$ obliga a distinguir dos lecturas: una estrecha el conjunto candidato de cada registro y la otra descarta las muestras que no están en el evento. Ambas exigen precondiciones distintas y dan respuestas distintas para el mismo evento. En las fórmulas y el código, las estaciones A, B y C aparecen con sus etiquetas literales.

### Limitaciones anteriores

- **Relaciones estáticas**: la masa, Bel/Pl y la función de comunalidad de la unidad 2 son mutuamente invertibles, y ninguno cambia con los mensajes.
- **Eliminar no basta**: con $E=\{甲,乙\}$ los tres elementos focales intersectan el mensaje, así que eliminar sin cambiar la tabla deja el apoyo de A en 0.2; al intersectar uno por uno, $\{甲,丙\}$ se reduce a $\{甲\}$ y el apoyo pasa a 0.7.
- **Tras excluir también hay que intersectar**: cuando el mensaje se estrecha a A, el $\{乙\}$ de masa 0.3 se elimina por completo y el 0.7 restante se normaliza a 1; si solo se excluye sin intersectar $\{甲,丙\}$ con A, el apoyo de A es apenas $0.2/0.7\approx0.29$, mientras que al intersectar todo el bloque $\{甲,丙\}$ pasa a A y el apoyo es 1.
- **Lecturas sin separar**: cuando el mensaje solo filtra los paquetes ya entregados, la parte de los registros de la tercera categoría entregada en C sale del denominador y la probabilidad de A es $[0.4,0.7]$ en lugar de 0.7.

### Ideas de esta unidad

- **Condicionamiento de Dempster**: el mensaje se escribe como masa unitaria sobre $E$; tras la conjunción con el original y la normalización, el denominador es $\operatorname{Pl}(E)$.
- **Reescritura equivalente**: $B\cap E$ cae en $A$ si y solo si el elemento focal original $B$ cae en $A\cup E^c$; los elementos focales contenidos por completo en $E^c$ deben restarse.
- **Este ejemplo**: los tres elementos focales intersectan $E$, el denominador es 1, $\{甲,丙\}$ se reduce a $\{甲\}$, su masa sigue siendo 0.5 y la masa de A es $0.2+0.5=0.7$.
- **Filtrar solo muestras**: sea $x\in[0,0.5]$ la cantidad de los registros de la tercera categoría asignada a A; la probabilidad condicional $(0.2+x)/(0.5+x)$ tiene extremos 0.4 y 0.7.
- **Creencia condicional**: Fagin y Halpern toman el ínfimo de este conjunto de probabilidades condicionales; cuando $\operatorname{Bel}(E)>0$ (denominador positivo), el límite inferior se puede calcular en forma cerrada con la tabla original, y aquí el denominador es $0.2+0.3$.

!!! important "Fórmula central"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### Límite y coste

- **Condiciones separadas**: la lectura uno requiere $\operatorname{Pl}(E)>0$; en la lectura dos, el límite inferior calculado en forma cerrada con la tabla original vale cuando $\operatorname{Bel}(E)>0$ (de modo que el denominador es positivo); el código de esta página trata evidencia de mundo cerrado y exige $m(\varnothing)=0$ y masa total 1.
- **El mensaje también puede ser erróneo**: ambas rutas heredan los requisitos de fiabilidad de la regla de combinación; la afirmación misma procede de una observación.
- **Destino de la masa eliminada**: la masa eliminada es $1-\operatorname{Pl}(E)$; la lectura uno solo deja su efecto a través del denominador, de modo que el resultado por sí solo no dice cuánto se eliminó.
- **El refinamiento añade un supuesto**: la sección 3.3 desdobla la estación A en dos casilleros; el límite del casillero uno pasa de $[0,0.7]$ a $[0,1]$ y solo añadiendo el supuesto de partes iguales se obtienen 0.35 y 0.5.

!!! warning "Errores frecuentes"
    La lectura uno requiere $\operatorname{Pl}(E)>0$ y da 0.7; la lectura dos filtra muestras y da el rango de probabilidad condicional $[0.4,0.7]$, cuyo ínfimo (creencia condicional) es 0.4, calculado en forma cerrada con la tabla original cuando $\operatorname{Bel}(E)>0$ (denominador positivo). Las condiciones son distintas, así que no se pueden sustituir una por otra.

## 3.1　Método uno　Estrechar el conjunto candidato de cada registro {#_1}

La primera lectura trata el mensaje como una restricción sobre los conjuntos candidatos: limita cuánto alcance puede seguir comprometiendo cada registro. Escribamos la nueva evidencia como $m_E(E)=1$, donde $E=\{甲,乙\}$. Intersecciónese cada conjunto candidato original con $E$. Los registros compatibles se conservan, los totalmente incompatibles se eliminan y la masa restante se normaliza proporcionalmente. Esto se llama condicionamiento de Dempster. Para un evento de consulta $A$ se exige $\operatorname{Pl}(E)>0$.

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

Aquí $E^c$ es el complemento de $E$ en el marco. ¿Cómo se obtiene el numerador de la fórmula? Que la intersección $B\cap E$ caiga dentro de $A$ equivale a que el elemento focal original $B$ caiga dentro de $A\cup E^c$. Los elementos focales contenidos por completo en $E^c$ se convierten en el conjunto vacío tras intersectar con $E$, así que deben restarse. El denominador es la masa total de todos los elementos focales que intersectan $E$.

En este ejemplo los tres elementos focales originales intersectan $E$, por lo que el denominador es 1. El conjunto candidato de los registros de la tercera categoría se reduce de {A, C} a {A}, y su masa sigue siendo 0.5. Por tanto la masa de A es $0.2+0.5=0.7$.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2　Método dos　Filtrar los paquetes ya entregados {#_2}

La primera lectura asigna todo el bloque de 0.5 a A; según la lectura de filtrado de muestras, la parte de este bloque entregada en C sale del denominador y la probabilidad de A deja de ser un valor fijo. Si el paquete ya llegó y el sistema logístico solo filtra las muestras que «están realmente en A o en B», la parte de los registros de la tercera categoría originalmente entregada en C queda fuera. Sea $x$ la masa asignada a A dentro de los registros de la tercera categoría; puede tomar valores entre 0 y 0.5. La masa total que ya está en A o en B es $0.5+x$.

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

Escrito como $1-0.3/(0.5+x)$, se ve que crece con $x$. Si todos los paquetes de la tercera categoría se entregaron en C, tras filtrar solo quedan las dos primeras categorías y A representa $0.2/0.5=0.4$. Si todos se entregaron en A, se conservan las tres categorías y A representa 0.7. De ahí resulta el intervalo $[0.4,0.7]$. La creencia condicional que estudian Fagin y Halpern toma el ínfimo de este conjunto de probabilidades condicionales. Si $\operatorname{Bel}(E)>0$, el denominador está garantizado positivo y el límite inferior se puede calcular directamente con la tabla original.

[![Conditioning each probability gives a rising curve from 0.4 to 0.7. Intersecting every record gives 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

En este ejemplo el denominador es $0.2+0.3$. El primer método hace actuar la nueva restricción sobre los conjuntos candidatos y conserva los pesos relativos entre los registros compatibles. El segundo condiciona cada distribución compatible por $E$, y la proporción de A entre las muestras restantes varía con $x$. Cómo se generaron los registros decide cuál interpretación usar. [Fagin y Halpern, teorema 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray, capítulo 22 de la antología](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3　Variante　Desdoblar primero la estación {#_3}

El método uno da un número para la estación A en conjunto; cómo siguen los límites al bajar al nivel de los casilleros hay que declararlo aparte. Desdoblemos la estación A en dos casilleros y dejemos que la estación B tenga uno solo. Siguiendo con el resultado del método uno, primero solo se sabe que el paquete llegó a A o a B. ¿Se puede dar ahora 0.35 a cada casillero de la estación A? Si además llega un mensaje que confirma que el paquete llegó a la estación A, ¿cómo cambia la respuesta?

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**Solución.** Antes del mensaje, el 0.7 de A va a la unión de los dos casilleros y el límite del casillero uno es $[0,0.7]$. Después del mensaje, B queda excluida, la unión de los dos casilleros recibe 1 y el límite del casillero uno pasa a $[0,1]$. Si se añade el supuesto de partes iguales, los valores asignados al casillero uno en las dos etapas son 0.35 y 0.5, respectivamente. Un mensaje que determina la estación sigue permitiendo cualquiera de los dos casilleros.

Véase primero [la llamada de actualización por evento](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning), y luego cómo [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) construye la masa unitaria y llama a `ds_rule`. El segundo método enumera directamente los extremos en esta página. Para las transformaciones de marco véase [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement).

El problema que queda abierto es precisamente este mensaje: aquí se trata como una evidencia absolutamente cierta, pero en la práctica también procede de una observación y puede ser errónea. El capítulo siguiente combina precisamente dos fuentes que pueden estar ambas equivocadas.

## 3.4　Recursos relacionados {#resources}

[BFTA 2025 Lección 6 · Probabilidad imprecisa](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Primero se condiciona cada probabilidad compatible y después se buscan el mínimo y el máximo de la probabilidad condicional.

## 3.5　Referencias (References) {#references}

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[Unidad siguiente　Cómo se combinan dos mensajes](combination.md) · [Ruta de aprendizaje](index.md)
