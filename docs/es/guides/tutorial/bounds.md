# 1　De las aplicaciones multivaluadas a las probabilidades superior e inferior

!!! abstract "Puntos clave del capítulo"
    - **Problema**: un registro solo delimita un conjunto de candidatos; ¿cómo se leen el límite inferior y el límite superior de un evento a partir de las masas sobre conjuntos?
    - **Guía**: que el conjunto de candidatos quede completamente contenido en A o solo intersecte con A, ¿a qué límite de A corresponde en cada caso? Conocer solo estos límites, ¿permite decidir si los límites superiores de distintos eventos pueden alcanzarse simultáneamente?
    - **Método**: la probabilidad se traslada a los conjuntos de candidatos mediante $\Gamma$; el límite inferior toma la masa completamente contenida en el evento y el límite superior toma la masa de la intersección.
    - **Límites**: el conjunto de candidatos debe contener el valor verdadero y el marco debe estar dado de antemano; los dos límites no son el intervalo de confianza del 90 % de la sección 1.5.

**Estructura del capítulo**

```mermaid
mindmap
  root((De las aplicaciones multivaluadas a las probabilidades superior e inferior))
    1.1 Aplicaciones multivaluadas
      El registro apunta a un conjunto de candidatos
      Elementos focales y función de masa
    1.2 Los dos límites
      Bel suma los subconjuntos
      Pl suma las intersecciones
    1.3 Cotas superiores alcanzadas a la vez
      Una misma asignación de masa
    1.4 Región de probabilidades compatibles
      Cuatro vértices
      Funciones lineales
    Límites y coste
      El conjunto de candidatos debe contener el valor verdadero
      Sin muestreo repetido
```

### Revisión previa

La página de la ruta de aprendizaje abre comparando las predicciones de lluvia de dos estaciones meteorológicas; ambas informan 50 %. La probabilidad ordinaria comprime cada registro en un solo número: los registros se escriben por filas, cada fila suma 1 y los tres números son, en orden, apoyo explícito a que llueva, apoyo explícito a que no llueva y la afirmación de que ambas cosas son posibles, donde la última columna se reparte por igual entre lluvia y no lluvia. Los tres números de la estación A son 0.5, 0.5, 0, lo que da $0.5+0/2=0.5$; los de la estación B son 0, 0, 1, lo que da $0+1/2=0.5$. Asignar toda la última columna a «no lluvia» da el límite inferior de la probabilidad de lluvia, y asignarla toda a «lluvia» da el límite superior: los dos extremos coinciden en $[0.5,0.5]$ para la estación A y son $[0,1]$ para la estación B.

Un único número conserva el resultado de aquel reparto uniforme, pero pierde el nivel de detalle que el registro puede distinguir, es decir, la resolución de esta evidencia. Entre dos valores de 50 %, en ese número no hay lugar para saber cuál es más fiable ni si su coincidencia es corroboración mutua o simplemente un reparto uniforme que cae en el mismo número. Este capítulo coloca primero la cantidad de apoyo sobre los conjuntos de candidatos y luego responde por qué una observación puede apoyar a un conjunto entero y cómo leer los límites inferior y superior de un evento a partir de las masas sobre conjuntos.

### Limitaciones anteriores

- **La masa indecisa solo puede repartirse por igual**: con un 42 % de lluvia segura, un 18 % de no lluvia segura y un 40 % restringido a $\{雨,晴\}$, repartir esta masa indecisa por igual a 0.5 da $0.42\times1+0.18\times0+0.40\times0.5=0.62$ (sección 1.2); asignar toda la masa indecisa a la lluvia da 0.82 y toda a despejado da 0.42, mientras que la probabilidad ordinaria conserva solo el número 0.62.
- **El mismo 50 %**: tanto un reparto mitad y mitad entre despejado y lluvia como un reparto uniforme de un conjunto de candidatos dan 0.5, con intervalos compatibles $[0.5,0.5]$ y $[0,1]$ (la comparación de las dos estaciones al comienzo de la ruta de aprendizaje).
- **La resolución no se puede inspeccionar**: cada fuente se comprime en un solo número y la fusión solo puede operar sobre los números; la carencia se hace visible en la unidad 4.
- **No se ve si se alcanzan a la vez**: comparar solo los límites inferior y superior de cada evento sin examinar la estructura de los elementos focales no distingue si esos límites pueden obtenerse con una misma asignación de masa; en la sección 1.3, el límite superior 0.6 de A y el límite superior 1 de B no pueden alcanzarse a la vez, y las cantidades de apoyo de las dos fuentes tampoco pueden sumarse directamente.

### Perspectivas de esta unidad

- **La masa recae en el conjunto de candidatos**: $\Gamma$ dirige el registro a resultados compatibles y $P$ se traslada con el registro a $\Gamma(s)$, sin introducir un total nuevo.
- **Se comprueba según el conjunto de candidatos**: el registro solo se compromete hasta el conjunto; redistribuir la masa sobre átomos añade información que el registro no tiene.
- **Dos límites en una misma tabla**: el límite inferior suma la masa que cae dentro de $A$ y el límite superior suma la masa que intersecta con $A$.

!!! important "Fórmulas centrales"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### Límites y coste

- **El conjunto de candidatos debe contener el valor verdadero**: las secciones 1.1–1.2 usan esta condición para los dos límites; si se omite, ambos dejan de valer.
- **El marco debe estar dado de antemano**: los átomos ausentes solo pueden aparecer como masa sobre el conjunto vacío (unidad 5).
- **No es un intervalo de confianza**: los dos límites no incluyen un modelo de muestreo repetido; la sección 1.5 los compara con una cobertura del 90 %.
- **Solo responde por un evento individual**: la sección 1.2 lee primero los límites y la sección 1.3 comprueba después si pueden alcanzarse simultáneamente.

!!! warning "Errores frecuentes"
    Tratar 0.62 como la única probabilidad borra el rango $[0.42,0.82]$; si se omite un resultado real fuera del conjunto de candidatos, los dos límites dejan de valer a la vez.

## 1.1　De la probabilidad del registro a la masa del conjunto {#_1}

Un registro con resolución insuficiente da un conjunto de estados del tiempo compatibles, no un resultado único, y esta información necesita primero un objeto que la reciba. El registro solo dice que el valor verdadero cae en ese conjunto, sin indicar preferencia por ningún átomo; repartir la masa entre átomos individuales añade una resolución que el registro no tiene. Sea $S$ el conjunto de tipos de registro y $P$ la probabilidad de sortear cada tipo. Sea $\Omega=\{雨,晴\}$ el **marco de discernimiento** del tiempo, donde «晴» representa en este ejemplo todos los casos sin lluvia. Un átomo representa un resultado mutuamente excluyente. La aplicación $\Gamma$ dirige cada tipo de registro a un conjunto de estados compatibles del tiempo.

| Registro $s$ | Probabilidad $P(s)$ | Conjunto de candidatos $\Gamma(s)$ | Llueve con certeza | Puede llover |
| --- | ---: | --- | --- | --- |
| Gotas de lluvia visibles | 0.42 | {雨} | Sí | Sí |
| Sin lluvia confirmada | 0.18 | {晴} | No | No |
| Resolución insuficiente | 0.40 | {雨, 晴} | No | Sí |

Un tipo de registro puede corresponder a varios resultados del tiempo, por lo que se llama a $\Gamma$ **aplicación multivaluada**. Al sortear aleatoriamente un registro $s$, $\Gamma(s)$ es un conjunto aleatorio. Al sumar las probabilidades de todos los tipos de registro que se aplican al mismo conjunto $B$ se obtiene la **asignación básica de probabilidad** (basic probability assignment, BPA), también llamada función de masa $m$.

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

Un conjunto con masa positiva se llama **elemento focal**. Aquí todos los conjuntos de candidatos son no vacíos, así que $m(\varnothing)=0$ y todas las masas suman 1. Al calcular $m(\Omega)$, solo el conjunto de candidatos de la tercera fila es exactamente el conjunto completo, lo que da 0.40. Al calcular el apoyo total del evento «el tiempo está dentro del conjunto completo», los conjuntos de candidatos de las tres filas están contenidos en el conjunto completo, lo que da 1.

## 1.2　De la tabla a los dos límites {#_2}

Una vez que la masa recae sobre los conjuntos de candidatos, queda responder a la pregunta «¿hasta qué punto hay apoyo?». Dado un evento $A\subseteq\Omega$, ¿qué registros pueden confirmar que $A$ ocurre? Basta con que el conjunto de candidatos esté completamente contenido en $A$, pues cualquiera de sus resultados hará cierto $A$. Al sumar las masas de esos elementos focales se obtiene la creencia (belief). Si solo se exige que $A$ pueda ocurrir, basta con que el conjunto de candidatos tenga intersección con $A$. Al sumar las masas de estos últimos elementos focales se obtiene la plausibilidad (plausibility, también llamada posibilidad).

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

Si se asigna todo este 0.40 a despejado, la probabilidad de lluvia es 0.42; si se asigna todo a lluvia, es 0.82. Sea $t\in[0,1]$ la proporción de esta masa indecisa que corresponde realmente a lluvia; toda probabilidad de lluvia compatible puede escribirse como $0.42+0.40t$. El intervalo describe la libertad para elegir el estado verdadero del tiempo, proveniente de la resolución del registro. Para dar un intervalo de confianza al error de muestreo se necesitaría además un modelo de muestreo repetido.

[![La masa sin resolver abarca el intervalo de 0.42 a 0.82. Repartirla por igual da 0.62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

En la figura, BetP corresponde a $t=0.5$, es decir, repartir por igual entre lluvia y no lluvia el registro de resolución insuficiente.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

El código divide el registro de resolución insuficiente en dos partes, que ocupan 0.25 y 0.15. Apuntan al mismo conjunto, así que primero se suman. Si se escribiera directamente dos veces la misma clave, el diccionario de Python solo conservaría la última asignación.

## 1.3　¿Pueden las probabilidades de distintos eventos alcanzar su cota superior a la vez? {#_3}

Que los dos límites se puedan leer por separado no significa que se puedan obtener a la vez. Pasemos a tres lugares candidatos. Solo se sabe que la masa de probabilidad de que el paquete esté en A o en B es 0.6, y de que esté en B o en C es 0.4. El límite superior de A es 0.6 y el de B es 1. ¿Pueden alcanzar ambos su cota superior al mismo tiempo?

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**Solución.** Si la probabilidad de A alcanza 0.6, toda la masa del elemento focal {甲, 乙} se reparte a A. En ese caso B solo puede recibir como máximo 0.4 de {乙, 丙}. Los dos límites superiores dependen de distintas asignaciones de la misma masa y no pueden alcanzarse simultáneamente. Todas las distribuciones de probabilidad que satisfacen $P(A)\geq\operatorname{Bel}(A)$ (para cada evento $A$) forman el **conjunto credal** (credal set).

## 1.4　Dibujar las probabilidades compatibles como una región {#credal-set}

Que los límites superiores no puedan alcanzarse a la vez indica que hay más de una probabilidad compatible detrás de esos límites. Sea $x$ la parte de la primera masa que se asigna a A y $z$ la parte de la segunda que se asigna a C. En el orden A, B, C, el resultado de la asignación es

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

Al dibujar solo el eje horizontal $x$ y el eje vertical $z$, se obtiene un rectángulo. Si se escribe también la probabilidad de B, los cuatro vértices caen en el plano donde las tres probabilidades suman 1. Intente entregar toda la masa de cada elemento focal a uno de los lugares y enumere esas cuatro asignaciones extremas.

[![Las cuatro esquinas muestran las asignaciones extremas a A, B y C. En la esquina superior derecha, B recibe cero.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

¿Por qué basta con mirar los cuatro vértices? La probabilidad de un evento es una función lineal de las coordenadas y cada punto interior se puede escribir como media ponderada de los cuatro vértices. Inténtelo otra vez: fije los costes de envío a A, B y C en 2, 5 y 1 respectivamente. El coste esperado es $5-3x-4z$, con mínimo 1.6 y máximo 5. Si solo se calculan los límites de cada lugar, es fácil sustituir a la vez los tres límites inferiores y obtener una asignación con probabilidad total cero. [Cuzzolin, representación geométrica de las funciones de creencia](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　Lectura opcional: ¿cuándo se puede hablar de una cobertura del 90 %? {#calibration}

Volvamos a los registros de lluvia. 0.42 y 0.82 son dos límites de probabilidad del mismo evento. Lo que dan es el rango de valores compatibles, sin un modelo de muestreo repetido. Para trazar un intervalo de un parámetro desconocido hay que explicar además cómo cambian los datos al repetir las mediciones. Léase el ejemplo gaussiano de Martin y Liu. Supongamos que la medición $X$ sigue una distribución normal con media $\theta$ y varianza 1, y se observa $x=5$. Sea $\Phi$ la función de distribución normal estándar.

En el parámetro verdadero, $U=\Phi(X-\theta)$ se distribuye uniformemente en 0 a 1. Se sortea además un número uniforme independiente $V$ y se usa un intervalo aleatorio centrado en 0.5 con radio $|V-0.5|$ para cubrir el $U$ desconocido. Al sustituir un valor candidato $t$, la probabilidad de que el intervalo contenga $\Phi(x-t)$ es su Pl puntual. [Ecuaciones (2.7), (2.12) y (3.4) del original](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

Si se conservan los candidatos con Pl mayor que 0.1, se obtiene el intervalo abierto entre los dos extremos anteriores. ¿Por qué la cobertura es exactamente del 90 %? En el parámetro verdadero, la condición se simplifica a $0.05<U<0.95$, y la probabilidad de que las mediciones repetidas caigan en ese tramo es 0.9. Aquí los dos extremos usan las unidades del valor medido; el 90 % describe la frecuencia con que los intervalos construidos repetidamente cubren un parámetro fijo.

## 1.6　Fuentes originales e implementación {#_4}

Los dos límites provienen en realidad de la misma construcción. Dempster deduce las probabilidades superior e inferior a partir de un espacio de probabilidad existente y una aplicación multivaluada. Shafer describe directamente con masas sobre conjuntos el apoyo de la evidencia y discute cómo combinar evidencia de fuentes distintas. Nguyen estudia por separado la relación entre conjuntos aleatorios y funciones de creencia. Léase en paralelo: primero señalice en cada artículo el objeto que lleva la probabilidad y luego busque de dónde proviene el conjunto. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen, capítulo 5 de la antología](https://doi.org/10.1007/978-3-540-44792-4_5)

Abra la [implementación de bel](../../api/math/func.md#dstz.math.func.bel) y busque `focal.issubset(hypothesis)`. Lea después la [implementación de pl](../../api/math/func.md#dstz.math.func.pl) y observe cómo `isdisjoint` filtra los conjuntos disjuntos. Use el [diagrama del tiempo](../evidence.md) para comprobar los dos extremos.

Bel y Pl son sendas sumas acumulativas sobre subconjuntos, en una sola dirección: dadas las masas se obtienen los dos límites, pero para extraer de los límites cuánto recibió un conjunto hay que invertir la acumulación. La siguiente unidad invierte esta acumulación para resolver la masa de cada elemento focal a partir de Bel y Pl.

## 1.7　Recursos relacionados {#resources}

El cálculo a mano de los cuatro vértices solo es factible con dos variables; con más variables hay que recurrir a un solucionador. Use el [solucionador de programación lineal de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) para comprobar los límites del coste de envío. Tome las variables $(x,z)$, fije `bounds=[(0, 0.6), (0, 0.4)]` y los coeficientes del objetivo `[-3, -4]`, y sume la constante 5 al valor mínimo. Para el máximo, cambie el signo de los coeficientes del objetivo y reste de 5 el mínimo obtenido.

## 1.8　Referencias {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[Siguiente unidad　De la creencia a la masa](transforms.md) · [Ruta de aprendizaje](index.md)
