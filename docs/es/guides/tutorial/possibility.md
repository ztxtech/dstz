# 7　Posibilidad, verosimilitud y conteo

!!! abstract "Puntos clave del capítulo"
    - **Problema**: Dada una columna de verosimilitudes puntuales 1, 0.6, 0.2, ¿se puede recuperar la tabla de masas que las generó?
    - **Guía**: ¿Por qué sumar verosimilitudes puntuales cuenta doble? Para eliminar la duplicación, ¿qué relación deben cumplir los elementos focales? Una vez anidados, ¿cuál de los números determina la verosimilitud de un evento no vacío? ¿Y qué convención se usa para el conjunto vacío?
    - **Método**: Tomar el máximo sobre elementos focales anidados; para una descripción difusa, tomar primero el máximo bajo cada interpretación y después ponderar por las probabilidades de las interpretaciones; también hay construcciones por producto y por recuento (7.1 a 7.4).
    - **Límite**: Cuando el apoyo se reparte entre elementos focales que se cruzan, el contorno solo da un intervalo.

**Estructura del capítulo**

```mermaid
mindmap
  root((Posibilidad, verosimilitud y conteo))
    7.1 Elementos focales anidados
      Funciones de creencia consonantes
      Tomar el máximo
      Recuperar por diferencias descendentes
    7.2 Conjuntos difusos aleatorios
      Tomar el máximo por interpretación y ponderar por su probabilidad
      Conservar los grados de pertenencia
    7.3 Bayes generalizado
      Construcción por producto
      Masa del conjunto vacío
    7.4 Recuento de muestras
      Fuerza previa s
      Intervalo de predicción
```

### Repaso anterior

Las unidades 1 a 6 trabajan principalmente con una tabla de masas ya dada (y sus variantes: mundo abierto, números D y masas complejas), o con elementos focales y masas resumidos a partir de registros mediante una aplicación multivaluada. Al consultar un evento, se suman las masas de los elementos focales contenidos por completo en él para obtener la cota inferior $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$, y se suman las masas de los elementos focales que lo intersecan para obtener la cota superior $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$. El registro de lluvia de la unidad 1 asigna masas 0.42, 0.18 y 0.40 a $\{雨\}$, $\{晴\}$ y $\{雨,晴\}$, así que $\operatorname{Bel}(雨)=0.42$ y $\operatorname{Pl}(雨)=0.82$. La unidad 2 usa la inversión para recuperar toda la tabla de masas a partir de las cotas, la unidad 4 combina dos tablas por intersección y el BetP de la unidad 6 reparte por igual la masa de cada elemento focal no vacío entre los átomos que contiene, y luego divide por el total no vacío.

Todas las operaciones anteriores tienen como entrada una tabla de masas completa. En la práctica, a menudo solo se dispone de la verosimilitud puntual $\pi(x)=\operatorname{Pl}(\{x\})$, que suma las masas de todos los elementos focales que contienen $x$ sin registrar en qué elemento focal cae cada masa; la misma columna de valores puntuales 1, 0.6, 0.2 puede corresponder a infinitas tablas de masas, y las tres tablas posteriores (anidada, cruzada y producto) dan verosimilitudes de 0.6, 0.8 y 0.68 para $\{b,c\}$, de modo que recuperar la tabla a partir del contorno carece de condiciones suficientes. Tampoco se había definido antes cómo obtener los valores puntuales a partir de verosimilitudes estadísticas, descripciones difusas o recuentos de muestras.

### Limitaciones de lo anterior

- **Solo se opera sobre la tabla**: El Bel y el Pl de las unidades 1 a 6 suman sobre una tabla; si solo hay un contorno, no hay entrada, y el contorno no basta para determinar esa tabla.
- **Doble recuento**: El contorno no registra en qué elemento focal cae la masa; sumar 0.6 y 0.2 da 0.8, mientras la tabla anidada solo da 0.6; la suma no puede autocorregirse estructuralmente.
- **Origen indeterminado**: Una verosimilitud estadística puede multiplicarse por cualquier número positivo (7.3); el recuento solo determina un rango (7.4); una descripción difusa da una fila de grados de pertenencia bajo cada interpretación (7.2).

### Ideas de esta unidad

- **El anidamiento evita la duplicación**: Cuando cada elemento focal contiene al anterior, $\operatorname{Pl}(A)$ es igual al mayor valor puntual de $A$ (sección 7.1).
- **Algoritmo de recuperación**: Ordenar los valores puntuales de forma descendente y restar valores consecutivos; cada diferencia es la masa del conjunto formado por los primeros $i$ átomos, y tras el último término se añade un cero.
- **Por qué se toma el máximo**: Con elementos anidados, se elige un átomo $x$ del menor elemento focal que interseca $A$; a partir de él, todo elemento focal que interseca $A$ contiene $x$, por lo tanto $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$.
- **Descripción difusa**: Primero se toma el grado de pertenencia máximo dentro de cada interpretación y después se suma ponderando por la probabilidad de cada interpretación; lo que se suma es el máximo de cada interpretación (sección 7.2).
- **Medida de necesidad**: $N(A)=1-\Pi(A^c)$, calculada a partir del complemento.

!!! important "Fórmula central"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    Se aplica a funciones de creencia anidadas (consonantes) (7.1); el Pl de un conjunto difuso aleatorio pondera el grado de pertenencia máximo de cada interpretación por la probabilidad de la interpretación (7.2).

### Límites y costos

- **La consonancia es un requisito previo**: La misma columna 1, 0.6, 0.2 puede corresponder a infinitas tablas; por ejemplo, las tablas anidada, cruzada y producto posteriores dan verosimilitudes de 0.6, 0.8 y 0.68 para $\{b,c\}$, que solo quedan entre 0.6 y 0.8: la cota inferior la da $\max(0.6,0.2)=0.6$ y la superior la da la subaditividad $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ (7.1, 7.3).
- **Elementos focales difusos**: Bajo cada interpretación se toma primero el grado de pertenencia máximo y luego se pondera por la probabilidad de la interpretación; para la intersección por producto hay que conservar además los grados de pertenencia originales (sección 7.2).
- **Bayes generalizado**: Que cada hipótesis sea seleccionada o no es independiente entre hipótesis, y la entrada debe ser una probabilidad; una densidad continua puede superar 1, así que primero se fija el evento observado y se calculan las probabilidades condicionales (7.3).
- **Construcción por recuento**: Hay que dar la fuerza previa $s$; el intervalo cambia con $s$ (7.4).
- **Continuación**: Este capítulo solo trata evidencia sobre una única variable (marco de discernimiento); cómo organizar la tabla de masas cuando varios atributos tienen peso y la fuente tiene fiabilidad se deja para la unidad 8.

!!! warning "Error frecuente"
    Sumar los valores puntuales de b y c, 0.6 y 0.2, da 0.8, mientras la tabla anidada solo da 0.6; el 0.2 que falta es el conjunto total contado dos veces.

## 7.1　Elementos focales anidados y posibilidad {#_1}

Sumar los valores puntuales cuenta dos veces los elementos focales que contienen varios átomos; para eliminar esa duplicación hay que restringir primero las relaciones de inclusión entre elementos focales. Sean tres elementos focales no vacíos {a}, {a,b} y {a,b,c} en ese orden. Cada conjunto contiene al anterior; una función de creencia así se llama función de creencia consonante (consonant belief function). Escribe $\pi(x)=\operatorname{Pl}(\{x\})$. En este marco finito normalizado, la verosimilitud de cualquier evento no vacío $A$ es igual al mayor valor puntual que contiene, y la creencia se obtiene del complemento. Se fija como convención $\Pi(\varnothing)=0$, de modo que $N(\Omega)=1$.

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

Aquí $\Pi$ se llama medida de posibilidad y $N$, medida de necesidad. Si $A\ne\varnothing$ pero todos los valores puntuales de $A$ son cero, entonces $\Pi(A)=0$; para $A=\varnothing$, $\Pi(\varnothing)=0$ por convención. ¿Por qué se puede tomar el máximo? Ordena los elementos focales anidados de menor a mayor según la inclusión, encuentra el primer elemento focal que interseca $A$ y elige cualquier átomo $x$ de esa intersección. Todo elemento focal desde ese (incluido él) contiene $x$, así que los elementos focales que intersecan $A$ son exactamente los que contienen $x$; por un lado, sus masas suman $\operatorname{Pl}(A)$ y, por otro, las masas de los elementos focales que contienen $x$ suman $\pi(x)$, por lo tanto $\Pi(A)=\pi(x)$. Además $x\in A$, y para cualquier $y\in A$ se tiene $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$, así que $\pi(x)=\max_{y\in A}\pi(y)$.

En este ejemplo se toma la columna de valores puntuales del inicio del capítulo: $\pi(a)=1$, $\pi(b)=0.6$, $\pi(c)=0.2$. Solo el conjunto total contiene c, así que el conjunto total tiene masa 0.2. Los elementos focales que contienen b incluyen también $\{a,b\}$, cuya masa es $0.6-0.2=0.4$. Los elementos focales que contienen a incluyen además $\{a,b\}$ y el conjunto total, así que $\{a\}$ tiene masa $1-0.6=0.4$. En general, ordena los valores puntuales de forma descendente y resta el siguiente al $i$-ésimo: la diferencia es la masa del conjunto formado por los primeros $i$ átomos. Tras el último término se añade un cero; si dos valores adyacentes son iguales, la diferencia es cero. [Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois y Prade, capítulo 14 de la antología](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Las alturas de las columnas dan las plausibilidades 1, 0.6 y 0.2. Las tres capas tienen masas 0.4, 0.4 y 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

Leída en horizontal, cada color representa un elemento focal y el grosor de la banda representa su masa. Leída en vertical, sumar los grosores de las bandas que pasan por una misma columna da el Pl de ese átomo.

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

Sumar las verosimilitudes puntuales de b y c cuenta dos veces los elementos focales que contienen ambos. En la primera evidencia el conjunto total se cuenta dos veces, así que la verosimilitud de la unión es $0.6+0.2-0.2=0.6$. En la segunda evidencia ningún elemento focal contiene a la vez b y c, y la verosimilitud de la unión es $0.6+0.2=0.8$. El contorno puntual no puede indicar cuánta masa se contó dos veces.

## 7.2　Una descripción difusa tiene dos lecturas {#random-fuzzy}

La regla del máximo exige elementos focales anidados, mientras que una descripción difusa da una fila completa de grados de pertenencia bajo cada interpretación, sin elementos focales ya preparados. Un registro antiguo solo conserva las palabras «cerca del punto de partida». La ruta puede partir de a o de c, y las dos interpretaciones tienen la misma probabilidad. En el orden a, b, c, los grados de «cerca» bajo las dos interpretaciones son $(1,0.6,0.2)$ y $(0.2,0.6,1)$. Aquí 0.5 describe cuál de las interpretaciones se elige al azar, y 0.6 describe el grado de pertenencia de b a «cerca».

El modelo de conjuntos difusos aleatorios de Denœux asigna una masa $m_i$ a cada elemento focal difuso $F_i$. Para un evento ordinario no vacío $A$, primero se toma el grado de pertenencia máximo dentro de cada interpretación y después se pondera por la probabilidad de la interpretación. [Original v2, ecuación (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

Toma $A=\{a,c\}$. Bajo cualquiera de las dos interpretaciones, uno de los extremos cumple por completo la descripción. Si se promedian primero los grados de pertenencia punto a punto y luego se toma el máximo sobre los extremos, ¿cuánto se aleja el resultado?

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

Las dos interpretaciones alcanzan el máximo 1 en a y en c, respectivamente. Promediar primero punto a punto reduce ambos extremos a 0.6, una diferencia de 0.4 respecto del 1.0 que se obtiene tomando directamente el máximo. Ordena las dos filas por separado de forma descendente según la pertenencia (la segunda fila es c:1.0, b:0.6, a:0.2), construye masas anidadas con las diferencias de alturas adyacentes, multiplica cada una por 0.5 y agrupa los conjuntos iguales para obtener `mixture`. Entre ellos, solo los dos singletons $\{a\}$ y $\{c\}$ están contenidos en el evento $A$, así que $\operatorname{Bel}(A)=0.2+0.2=0.4$. Los cinco elementos focales intersecan $A$, así que $\operatorname{Pl}(A)=1$. Esta transformación conserva el Bel y el Pl de los eventos ordinarios: en general, $\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$; en este ejemplo $1-\max_{x\notin A}F_i(x)$ vale $0.4$ bajo las dos interpretaciones, y al multiplicarlo por 0.5 y sumar se obtiene $0.4$. Si después se quiere combinar los dos elementos focales difusos por intersección de producto, hay que conservar todavía los grados de pertenencia originales. Prueba a multiplicar las dos filas punto a punto: se obtiene $(0.2,0.36,0.2)$. La ecuación (48) del original usa el máximo 0.36 para ajustar el peso de este par de elementos focales. Compáralo con la [combinación de Monte Carlo](https://doi.org/10.1007/978-3-032-41960-6_3) y piensa por qué comprobar solo que la intersección sea no vacía pierde información.

## 7.3　Cómo generar conjuntos cuando hay verosimilitudes {#_2}

Las diferencias permiten recuperar masas de un contorno anidado, pero el contorno mismo puede ser solo el apoyo relativo de cada hipótesis; en ese caso ni siquiera hay todavía conjuntos. La verosimilitud estadística $L(x)$ expresa el apoyo relativo a observar estos datos bajo cada hipótesis y normalmente puede multiplicarse por un número positivo común. Cuando la verosimilitud máxima es positiva, dividirla entre el máximo permite construir elementos focales anidados con las diferencias de altura anteriores. Otro modelo parte de la probabilidad de observación condicional $p_x$ de cada hipótesis y usa la construcción de Bayes generalizado de Smets. En este modelo, las decisiones de que cada hipótesis entre o no en el conjunto aleatorio son mutuamente independientes. Para que el resultado sea exactamente $B$, todas las hipótesis de $B$ deben ser seleccionadas y todas las que están fuera del conjunto deben quedar excluidas.

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

Por ejemplo, la masa de seleccionar exactamente a y b es $1\times0.6\times(1-0.2)=0.48$. La probabilidad de que al menos uno de b o c sea seleccionado es $1-(1-0.6)(1-0.2)=0.68$. Las construcciones anidada, cruzada y producto tienen exactamente el mismo contorno puntual, pero dan a {b,c} un Pl de 0.6, 0.8 y 0.68. Bajo la interpretación de verosimilitud, si se reducen a la mitad las tres entradas y luego se normaliza por el máximo, el contorno sigue siendo $(1,0.6,0.2)$; en el modelo de producto, en cambio, $p_x$ es en sí la probabilidad de selección. Con $(0.5,0.3,0.1)$, la probabilidad de que las tres hipótesis queden excluidas es $0.5\times0.7\times0.9=0.315$, que es la masa del conjunto vacío conservada. Si se pasa $(1,0.6,0.2)$ directamente al modelo de producto, la masa del conjunto vacío es 0. La entrada debe tener una escala numérica definida: integra primero una densidad continua sobre el evento observado elegido para obtener probabilidades condicionales, en lugar de tratar los valores de densidad directamente como $p_x$. [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Conjuntos difusos aleatorios e inferencia estadística de Denœux](https://arxiv.org/abs/2004.11638)

## 7.4　Cuando solo hay recuentos de muestras {#_3}

Las construcciones anteriores exigen que los valores puntuales estén dados; si solo hay recuentos de muestras, esos números solo quedan determinados hasta un rango. De una bolsa se extraen dos veces con reemplazo y en ambas se obtiene una bola roja. Se sabe que la bolsa puede contener bolas rojas y azules. El modelo de Dirichlet impreciso de Walley hace variar las proporciones previas de las clases en el símplex con una fuerza previa $s$ fija. Sea $n$ el número de observaciones, de las cuales $n_r$ son rojas; reparte la fuerza $s$ como $st$ para las rojas y $s(1-t)$ para las azules, donde $t\in[0,1]$ es la proporción previa de rojas. La media predictiva posterior es entonces $(n_r+st)/(n+s)$. Al variar $t$ de 0 a 1, el intervalo de probabilidad predicha de obtener una bola roja la próxima vez es

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

Aquí la fuerza $s$ se reparte entre las fuerzas previas de las dos clases, roja y azul (roja $st$, azul $s(1-t)$), así que la media predictiva posterior es $(n_r+st)/(n+s)$; al hacer que $t$ varíe de 0 a 1 se obtienen las cotas inferior y superior anteriores. En este ejemplo, $2/(2+2)=0.5$ se asigna al singleton de rojo y el 0.5 restante queda en el conjunto total. Al calcular BetP, el rojo recibe además la mitad de la masa del conjunto total, lo que da 0.75.

**Variante.** ¿Qué ocurre si se elimina la bola azul con recuento cero? Eliminar el azul equivale a cambiar el marco: solo queda un átomo, la proporción previa solo puede ser 1 y el intervalo se reduce a $[1,1]$; conservar la categoría con recuento cero es lo que mantiene la incertidumbre $[0.5,1]$. El BetP inverso de `inverse_pignistic` ordena primero las probabilidades de forma descendente y luego multiplica la diferencia entre capas adyacentes en la capa $k$ por $k$ para obtener la masa $m(A_k)=k(p_k-p_{k+1})$ del conjunto de esa capa, donde $A_k$ es el conjunto de los $k$ átomos con mayores probabilidades y $p_{n+1}=0$; en este ejemplo $m(\{红\})=1\times(0.75-0.25)=0.5$ y $m(\{红,蓝\})=2\times(0.25-0)=0.5$. También se podría asignar directamente 0.75 y 0.25 a los dos singletons para obtener el mismo BetP, pero el Bel/Pl cambiaría y el intervalo IDM ya no se conservaría. En este ejemplo se sabe que la bolsa puede contener bolas azules, así que debe conservarse ese candidato aunque ninguna de las dos extracciones haya mostrado azul. [Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois, Prade y Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

Compara el [ejemplo de entrada de verosimilitud condicional](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes) con el [código fuente de generalized_bayes](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) para ver cómo cada hipótesis divide la tabla de candidatos en dos ramas. Después compara cómo [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) e [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) determinan la masa del conjunto total.

Sin imponer la restricción de anidamiento (consonancia), la misma columna 1, 0.6, 0.2 puede corresponder a infinitas tablas de masas; por ejemplo, las tablas anidada, cruzada y producto hacen que las verosimilitudes de $\{b,c\}$ sean 0.6, 0.8 y 0.68 respectivamente, así que el contorno solo conserva el segmento de 0.6 a 0.8 y no determina de forma única la tabla.

## 7.5　Recursos relacionados {#resources}

La [Lección 7 del BFTA 2025 · Conjuntos aleatorios y conjuntos difusos aleatorios](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece notas públicas. Con las dos filas de grados de pertenencia de este capítulo, calcula por separado el resultado de tomar primero el máximo y el de promediar primero.

## 7.6　Referencias (References) {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[Unidad siguiente　Evaluación multi-atributo y bases de reglas](reasoning.md) · [Ruta de aprendizaje](index.md)
