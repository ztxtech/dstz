# 10  Vecinos más cercanos, prototipos y agrupamiento

!!! abstract "Puntos clave de este capítulo"
    - **Problema**: La tabla de masas no existe de antemano; hay que calcularla a partir de la relación entre el punto de consulta y las muestras; las etiquetas pueden estar completas o faltar.
    - **Preguntas guía**: Cuanto más lejos está una muestra del punto de consulta, ¿cuánto soporte puede seguir aportando? ¿Cómo se divide el soporte de un vecino entre su clase y el conjunto completo? Sin etiquetas, ¿en qué tipo de conjuntos se pueden agrupar las muestras?
    - **Enfoque**: Un solo vecino asigna solo una parte de su soporte a su propia clase y deja la diferencia en el conjunto completo; cuando los puntos representativos se sustituyen por prototipos entrenables, el entrenamiento aprende sus parámetros a partir de las muestras; sin etiquetas, la salida es una partición credal con valores de conjunto.
    - **Límites**: La exponencial de forma gaussiana es una elección de diseño; el número de vecinos y la escala de distancia se eligen con el conjunto de entrenamiento y deben volver a elegirse si cambia el conjunto de datos.

**Estructura de este capítulo**

```mermaid
mindmap
  root((Vecinos cercanos, prototipos y agrupamiento))
    10.1 Evidencia a partir de los vecinos
      Una sola clase recibe soporte
      La diferencia queda en el conjunto completo
      Los prototipos se pueden entrenar
    10.1.1 El punto de consulta elige los vecinos
      Decaimiento con la distancia
      Cambiar de vecinos cambia la lectura
    10.2 ECM y la partición credal
      Punto representativo por subconjunto
      Los términos de coste cero reparten la masa por igual
    10.3 Variantes
      8 columnas frente a 4 columnas
    Límites y costes
      La forma funcional y parte de los parámetros se fijan de antemano
```

### Repaso de las unidades anteriores

Los cálculos de las ocho unidades anteriores se realizan todos sobre una tabla de masas escrita en un marco fijo, con la masa repartida entre varios conjuntos candidatos (elementos focales). La unidad 1 suma las masas de los elementos focales contenidos por completo en el evento $A$ para obtener la cota inferior $\operatorname{Bel}(A)$, y suma las masas de los elementos focales que se intersecan con $A$ para obtener la cota superior $\operatorname{Pl}(A)$; el registro de una sola estación da 0.42 y 0.82. La unidad 4 interseca por pares las entradas de dos tablas, registra como $K$ la masa cuya intersección es vacía y divide los términos no vacíos entre $1-K$. La unidad 6 reparte por igual la masa de cada elemento focal no vacío entre cada resultado individual (átomo) que contiene y luego normaliza por la masa total no vacía, comprimiendo toda la tabla en la probabilidad de decisión de cada átomo (en este ejemplo, la probabilidad de decisión de la lluvia es $0.42+0.40/2=0.62$). La tabla misma la proporcionan los informes, las reglas o la construcción de la unidad 7; la unidad 9 escribe cada relación como filas permitidas, las une por variables compartidas, elimina variables y calcula $m(\{慢\})=0.8$ y $m(\{快,慢\})=0.2$.

Todos estos métodos requieren primero un registro de qué conjuntos candidatos reciben masa; las distancias entre las muestras y el punto de consulta no intervienen. Si solo se tienen muestras, primero hay que decidir a partir de la distancia cuánto soporte aporta cada vecino y dejar la diferencia en el conjunto completo antes de obtener una tabla; sin etiquetas, ni siquiera puede escribirse la pertenencia $u_{ik}$ de cada clase, y mucho menos tratar «a qué clústeres pertenece este punto» en su conjunto como objeto de asignación de masa.

### Limitaciones anteriores

- **La tabla debe existir de antemano**: Las ocho primeras unidades escriben primero la masa en una tabla, que proporcionan los informes, las reglas o la construcción de la unidad 7 (7.3, 7.4); la unidad 9 escribe una tabla de relación que solo declara las variables implicadas, pero las operaciones siguen tomando la tabla como entrada.
- **La normalización pierde dos cosas**: La probabilidad puntual normaliza a 1 la similitud de cada vecino, de modo que no se ve ni lo fuerte que es el soporte ni cuánto soporte queda sin determinar.
- **Dos situaciones dan el mismo número**: Con muestras en 0 y 2 con etiquetas 甲 y 乙, y el punto de consulta en 1, cada lado aporta 0.5; tras normalizar cada uno es 0.5, la misma lectura que repartir la mitad a cada una de dos clases sin saber absolutamente nada.
- **Cuánto compromiso se asume lo da la persona**: Si el decaimiento con la distancia, el soporte máximo, la posición de los puntos representativos y las pertenencias los da por completo una persona, la fórmula no es más que una fórmula empírica ajustada a mano.
- **Sin etiquetas falta una capa**: La capa de prototipos debe escribir $u_{ik}$ para cada clase, algo imposible sin etiquetas; la capa «a qué clústeres pertenece este punto» no se había construido antes.

### Ideas clave de esta unidad

- **El soporte queda en el conjunto completo**: La capa de prototipos calcula $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$; una sola clase recibe $s_i u_{ik}$ y el resto $1-s_i$ se registra en el conjunto completo.
- **Intersección en el punto medio**: En el punto medio cada prototipo apoya su clase con la mitad; la intersección por pares da 0.25 al conjunto vacío, a 甲, a 乙 y al conjunto completo; tras excluir el conjunto vacío, los tres términos valen $0.25/0.75=1/3$.
- **La normalización elimina el conjunto vacío**: Lo que esta normalización elimina es ese 0.25 del conjunto vacío; la normalización de la probabilidad puntual es la que reparte el término del conjunto completo entre las clases.
- **Parámetros entrenables**: $\alpha_i$, $\gamma_i$, $v_i$ y $u_{ik}$ pueden servir todos como parámetros del modelo y aprenderse de las muestras mediante entrenamiento; esta página solo muestra el cálculo hacia adelante con parámetros dados; en la posición 12 los soportes de los dos prototipos son $2^{-144}$ y $2^{-100}$, y la masa del conjunto completo es 1 con cuatro decimales.
- **Sin etiquetas**: ECM asigna a cada subconjunto no vacío $A$ un punto representativo $\bar v_A$; en el punto medio el punto representativo del clúster compuesto cae justo en 1, el coste es cero y toda la masa va a $\{甲,乙\}$.

!!! important "Fórmula central"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### Límites y costes

- **La forma es una elección de diseño**: La exponencial gaussiana es una elección de diseño; la escala de distancia y el número de vecinos se eligen con el conjunto de entrenamiento; cuando el punto de consulta se mueve a 4 en 10.1.1, los vecinos pasan a ser 5 y 2, y la masa de la clase 乙 es 0.53125 (0.5312 con cuatro decimales).
- **Otras tres convenciones**: $\alpha$, $\beta$ y $\delta$ de ECM se fijan de antemano; $\beta>1$ controla cuánto se dispersa la masa y $\delta$ determina el orden de magnitud del coste de valores atípicos.
- **El reparto igualitario es una convención**: Repartir la masa por igual entre términos de coste cero es una convención del algoritmo; el número y el orden de las columnas de salida no coinciden entre las dos secciones, así que hay que comprobar el número de clases antes de compararlas.
- **Se necesitan etiquetas conocidas**: La capa de prototipos necesita etiquetas conocidas para escribir $u_{ik}$; sin etiquetas se usa ECM (10.2).

!!! warning "Un error frecuente"
    La probabilidad puntual primero normaliza a 1 la similitud de cada vecino, así que el soporte de 0.5 a cada lado del punto medio da los mismos números que no saber nada; al excluir el conjunto vacío, lo que se elimina es ese 0.25.

## 10.1  Obtener evidencia a partir de los vecinos {#_1}

La probabilidad puntual primero reduce la distancia a un solo número y luego lo normaliza a 1; en este paso se pierden tanto la fuerza del soporte como la ignorancia restante. Para conservarlas, cada vecino debe aportar solo una parte de su soporte y el resto debe registrarse en el conjunto completo. Denœux propuso en 1995 un método de clasificación por vecinos más cercanos. Cada vecino etiquetado seleccionado aporta un soporte limitado a su propia clase, y el soporte suele ser más débil cuanto más lejos está del punto de consulta. La masa restante queda en el conjunto completo. Al combinar varios de estos soportes se ve cuánta evidencia de clase y cuánta ignorancia se conservan; aquí cada vecino (o prototipo) se trata como una fuente independiente y se combina con la regla de conjunción de la unidad 4; si se comparten registros de entrenamiento o extractores de características, hay que tratar la dependencia por separado. Si se sustituyen los vecinos por puntos representativos entrenables, la posición de los prototipos, su fiabilidad y su pertenencia a cada clase pueden convertirse en parámetros del modelo. [Artículo original de vecinos más cercanos](https://doi.org/10.1109/21.376493) · [Red de prototipos](https://doi.org/10.1109/3468.833094)

Sea $x$ las características de entrada, $v_i$ la posición del prototipo, $\alpha_i\in[0,1]$ el soporte máximo y $\gamma_i\ge0$ la intensidad del decaimiento con la distancia. La capa de prototipos de DSTZ calcula

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

Sea $u_{ik}$ la pertenencia del prototipo $i$ a la clase $k$, con la suma sobre todas las clases igual a 1. Una sola clase recibe $s_i u_{ik}$ y el conjunto completo recibe $1-s_i$. Fija el soporte máximo de ambos lados en 1 y la intensidad de decaimiento en $\ln 2$. El punto medio está a distancia 1 de ambos lados, así que cada prototipo entrega la mitad de su masa a su propia clase.

[![The two prototype support curves meet at position 1 with support 0.5 each.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

Las tres columnas de salida son, en orden, 甲, 乙 y el conjunto completo. En el punto medio, cada evidencia tiene dos elementos focales con masa 0.5. La intersección por pares da el conjunto vacío, 甲, 乙 y el conjunto completo, con masa 0.25 cada uno. Tras excluir el conjunto vacío, cada término tiene masa $0.25/0.75=1/3$. En la posición 12, los soportes de los dos prototipos son $2^{-144}$ y $2^{-100}$, y la masa del conjunto completo es 1 con cuatro decimales. Aquí los prototipos están dados; para reproducir un experimento de clasificación por vecinos más cercanos todavía hay que elegir los vecinos del conjunto de entrenamiento, estimar la escala de distancia y seleccionar el número de vecinos.

### 10.1.1  Que el punto de consulta elija sus vecinos {#knn}

Coloca un tercer punto de entrenamiento en 5 con etiqueta 乙. Con el punto de consulta en 1, los dos puntos de entrenamiento más cercanos siguen siendo 0 y 2. Si se mueve a la derecha hasta 4, los vecinos pasan a ser 5 y 2. Usa el mismo decaimiento con la distancia que antes y combina cada vez solo los dos soportes simples seleccionados.

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

Con el punto de consulta en 4, los dos vecinos de la clase 乙 están a distancias 1 y 2, con soportes $2^{-1}=0.5$ y $2^{-4}=1/16$, respectivamente. Los dos no entran en conflicto, y la masa del conjunto completo es $(1-0.5)(1-1/16)=0.46875$, por lo que la masa de 乙 es 0.53125. La votación por mayoría solo registra que ambos votos pertenecen a 乙; el decaimiento con la distancia refleja también cuán lejos está cada vecino del punto de consulta. [Capítulo 29 de la colección](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2  Tratar los conjuntos de clústeres como candidatos {#_2}

El prototipo de la sección anterior necesita una etiqueta conocida para poder escribir $u_{ik}$; sin etiquetas este paso no tiene punto de partida y solo cabe tratar «a qué clústeres pertenece este punto» como un único conjunto por determinar. El agrupamiento evidencial c-means (ECM) de Masson y Denœux asigna a cada muestra una masa sobre subconjuntos de clústeres, en conjunto llamada **partición credal** (credal partition). El punto representativo $\bar v_A$ de cada subconjunto no vacío $A$ es el promedio de los centros de los clústeres que contiene. Aquí $\alpha$ penaliza los conjuntos demasiado grandes, $\beta>1$ controla cuánto se dispersa la masa y $\delta$ es la distancia correspondiente al coste de valor atípico. Para una muestra, su contribución a la función objetivo es

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

ECM actualiza alternativamente las masas de las muestras y los centros de los clústeres. Con los centros fijos, la masa de cada muestra sobre todos los subconjuntos del conjunto potencia completo (incluido el conjunto vacío) es no negativa y suma 1; la masa del conjunto vacío representa el grado de valor atípico. Si todos los coeficientes de coste $c_A$ son positivos, minimizar $\sum_A c_A m_x(A)^\beta$ exige que $c_A m_x(A)^{\beta-1}$ sea igual para todo $A$, de modo que la masa es proporcional a $c_A^{-1/(\beta-1)}$. Si existen términos de coste cero, el procedimiento reparte la masa por igual entre ellos.

Toma las muestras 0, 1 y 2, con centros iniciales 0 y 2. Los parámetros predeterminados son $\alpha=1,\beta=2,\delta=10$. Para el punto medio 1, en el orden conjunto vacío, 甲, 乙, 甲乙, los cuatro coeficientes de coste son 100, 1, 1, 0; el centro del clúster compuesto es $(0+2)/2=1$, su coeficiente de coste es $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$, y es el único término con coste cero.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

Para el mismo punto medio, la capa de prototipos deja un tercio de la masa en el conjunto completo, mientras que ECM asigna masa 1 a $\{甲,乙\}$; con dos clústeres ese conjunto es también el conjunto completo del marco de clústeres. La capa de prototipos combina los soportes dados por dos representantes etiquetados; ECM compara las distancias de cada representante de subconjunto a la muestra. El conjunto vacío de ECM también soporta el coste de valor atípico, lo que difiere de la causa de una intersección vacía entre dos sensores. [Artículo original de ECM](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3  Variante: añadir un clúster lejano {#_3}

Las dos secciones anteriores ordenan cada una las columnas de salida según su propio marco de discernimiento: la capa de prototipos solo enumera clases individuales y el conjunto completo, mientras que ECM enumera el conjunto vacío y todos los subconjuntos no vacíos; al comparar los mismos datos entre las dos salidas, el número y el orden de las columnas no coinciden. Si un tercer clúster 丙 está lejos del punto medio, ¿puede el modelo asignar masa solo al conjunto formado por 甲 y 乙?

**Respuesta.** Con tres clústeres, el ECM sobre el conjunto potencia completo tiene 8 columnas y aun así puede asignar masa específicamente a {甲,乙}, excluyendo 丙. En ese caso la capa de prototipos tiene solo 4 columnas de salida, cuya última columna contiene a la vez 甲, 乙 y 丙. Estas 4 columnas representan, en orden, 甲, 乙, 丙 y el conjunto completo. El vector del conjunto potencia de un marco binario también tiene 4 columnas, pero su primera columna es el conjunto vacío. Antes de leer la salida hay que comprobar el número de clases y el orden de las columnas.

Sigue el [uso de la capa de prototipos](../functions/enn.md#usage-dstz.enn.prototype_masses) hasta el código fuente de la API de [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) para ver las dos variables internas `single` y `whole`. Después, en el código fuente de la API de [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans), revisa el coste de subconjunto y la rama de distancia cero. Si solo se dispone de distancias por pares, se puede conocer otra construcción a partir de [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) y [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011).

El entrenamiento puede determinar parámetros como el soporte máximo, el decaimiento, la posición de los prototipos y las pertenencias; la exponencial gaussiana y la función de coste de ECM son elecciones de diseño, mientras que la escala de distancia, el número de vecinos y $\alpha$, $\beta$ y $\delta$ de ECM deben volver a elegirse según los datos. Cada parámetro de la capa de prototipos corresponde a una cantidad identificable, pero la entrada del capítulo siguiente proviene de una red; si los valores que produce pueden tratarse como evidencia y hasta qué punto pueden apoyar algo exige otro método de comprobación.

## 10.4  Recursos relacionados {#resources}

La [lección 11 de BFTA 2025 · Aprendizaje automático evidencial](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Compara los métodos de vecinos más cercanos y de prototipos, e identifica la masa que se transfiere al conjunto completo al aumentar la distancia.

## 10.5  Referencias (References) {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man, and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[Unidad siguiente: aprendizaje profundo evidencial](deep.md) · [Ruta de aprendizaje](index.md)
