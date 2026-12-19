# 15 Inferir parámetros a partir de muestras

!!! abstract "Puntos clave del capítulo"
    - **Problema**: Cuando los parámetros son desconocidos y solo hay una observación, ¿cómo se puede expresar el grado de apoyo sin introducir una distribución previa adicional?
    - **Motivación**: ¿Con qué resultados aleatorios produce una máquina la observación vista? ¿Qué máquinas son compatibles con la misma observación? Sin distribución previa, ¿cómo se reparten los pesos entre esas posibilidades compatibles?
    - **Enfoque**: Escribir el mecanismo como una aplicación del número aleatorio latente $U$ a las observaciones, conservar solo los valores de $U$ compatibles con la observación, normalizarlos por igual y agregarlos en conjuntos de parámetros.
    - **Límites**: La equiprobabilidad sigue siendo una entrada del modelo; la salida es una masa sobre conjuntos de parámetros y, leída para un solo parámetro, se convierte en un intervalo; entre la lectura y el estado aún hay una capa intermedia.

**Estructura del capítulo**

```mermaid
mindmap
  root((Inferir parámetros a partir de muestras))
    15.1 Conjuntos de parámetros compatibles
      Filtrar fila por fila las compatibles
      Diferencia entre Bel y Pl
    15.2 Cambiar el mecanismo generador
      Números aleatorios mutuamente excluyentes e independientes
      Tres conjuntos distintos de masas
    15.3 Añadir una distribución previa
      La previa determina la posterior
    Límites y costos
      La uniformidad es una hipótesis
      El mecanismo también es una entrada
      La lectura está idealizada
```

### Repaso de capítulos anteriores

La unidad 1 suma las masas de los elementos focales contenidos por completo en un evento para obtener la cota inferior $\operatorname{Bel}(A)$, y suma las masas de los elementos focales que se intersecan con el evento para obtener la cota superior $\operatorname{Pl}(A)$; por eso el registro de lluvia se lee como 0.42 y 0.82. La unidad 4 combina dos tablas de masas por intersección, donde $K$ es la masa cuya intersección es vacía y los términos no vacíos se dividen por $1-K$. La unidad 7 construye una tabla a partir de solo probabilidades de observación condicionales $p_x$ con el producto $m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x)$; las entradas 1, 0.6 y 0.2 dan una verosimilitud de 0.68 para $\{b,c\}$. La unidad 10, a partir de las posiciones de los prototipos $v_i$, el apoyo máximo $\alpha_i$ y la fuerza de decaimiento $\gamma_i$, calcula por distancia el apoyo $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ y deja al conjunto completo la diferencia; la unidad 14 invierte la tabla combinada para obtener el peso que cada factor de apoyo simple deja en el conjunto completo, y lo que obtiene es solo un valor puntual.

Todos estos pasos parten de una tabla de masas ya determinada: la tabla se escribe de antemano o se calcula a partir de un mecanismo, una regla o unos parámetros dados, y la muestra solo decide los números de la tabla. Cuando solo queda la verosimilitud, esta da la probabilidad de observar los datos bajo cada parámetro candidato, pero no indica qué parámetros pueden producir esa observación en el mismo sorteo aleatorio ni da una regla para repartir pesos sobre conjuntos de parámetros después de la observación; el modelo del producto de la unidad 7 es solo una de esas convenciones generadoras. Este capítulo responde a cómo construir, sin una distribución previa adicional, una masa sobre conjuntos de parámetros a partir de una observación y leer de ella las cotas inferior y superior.

### Limitaciones anteriores

- **Solo se opera dentro de una tabla**: Las operaciones de las unidades 1 a 14 parten todas de una tabla de masas ya determinada; la tabla se calcula a partir de informes, reglas, muestras o parámetros dados (la unidad 7 la construye con verosimilitudes y recuentos, y la unidad 10 con distancias). Que los parámetros mismos sean desconocidos es el problema nuevo de este capítulo.
- **Parámetros desconocidos**: En la inferencia de parámetros, ni siquiera se sabe si la máquina que hoy funciona es vieja o nueva; la máquina vieja envía el paquete a A con probabilidad 0.25 y la nueva con probabilidad 0.75, hoy solo funciona una de las dos y la observación es que el primer paquete fue a A.
- **La previa determina la respuesta**: Con previas de 0.8 para la máquina vieja y 0.2 para la nueva, la posterior de la nueva es $3/7$; con mitad para cada máquina, la misma observación da $3/4$. La información adicional no está en la observación.
- **Falta una aplicación**: Con solo la verosimilitud no se puede escribir una tabla de masas única; la sección 15.2 pasa la misma verosimilitud por tres mecanismos generadores y obtiene tres conjuntos de masas distintos: la elección del mecanismo no está en la verosimilitud.

### Ideas clave de esta unidad

- **Registrar el mecanismo**: Sea el número aleatorio latente $U$ con cuatro valores equiprobables, y que el mecanismo especifique a qué estación envía cada máquina bajo cada $U$. Tras observar A, enumera para cada $U$ el conjunto de parámetros que pueden producir A bajo ese $U$; el conjunto de cada fila es el conjunto compatible de ese $U$, y las filas no vacías se agregan por peso en masas.
- **Asignar masa por conjunto compatible**: Cuando $U=4$, ambas máquinas envían a B, así que esa fila se excluye. Los otros tres valores eran originalmente equiprobables; condicionando a que el conjunto compatible no sea vacío, cada valor tiene peso $(1/4)/(3/4)=1/3$.
- **Dos entradas**: La equiprobabilidad propia del mecanismo y el filtrado que aporta la observación; el filtrado solo elimina las filas incompatibles y los pesos restantes se renormalizan por la equiprobabilidad.
- **Lectura**: 2 y 3 solo permiten la máquina nueva, así que $\operatorname{Bel}(\{新\})=2/3$; los tres valores permiten la máquina nueva, así que $\operatorname{Pl}(\{新\})=1$. Su diferencia es la masa del conjunto de parámetros aún no determinado, aquí igual a $m(\{旧,新\})=1/3$.
- **Cambiar el mecanismo**: El modelo de $U$ compartida de 15.1, el modelo mutuamente excluyente de 15.2 y el modelo de números aleatorios independientes preservan las verosimilitudes por máquina 0.25 y 0.75, pero producen tres conjuntos de masas distintos; en el modelo independiente, de los 16 pares equiprobables se excluyen los 3 pares en que ambas máquinas envían a B, y las masas de los tres conjuntos no vacíos $\{旧\}$, $\{新\}$ y $\{旧,新\}$ son $1/13$, $9/13$ y $3/13$, respectivamente.

!!! important "Conclusión clave"
    Conservar solo los valores aleatorios latentes compatibles con la observación, renormalizarlos por igual y agregarlos en conjuntos de parámetros: $\operatorname{Bel}(\{新\})=2/3$, $\operatorname{Pl}(\{新\})=1$; cambiar el mecanismo da tres conjuntos distintos de masas para la misma verosimilitud.

### Límites y costos

- **La uniformidad es una hipótesis**: Que $U$ tome cuatro valores equiprobables es una entrada ajena a la observación, igual que una distribución previa; cambiar los pesos relativos entre las filas compatibles restantes no altera los conjuntos compatibles, pero cambia, por ejemplo, $\operatorname{Bel}(\{新\})$ y $\operatorname{Pl}(\{旧\})$, mientras que $\operatorname{Bel}(\{旧\})=0$ y $\operatorname{Pl}(\{新\})=1$ no cambian.
- **El mecanismo también es una entrada**: Los tres mecanismos de 15.1–15.2 usan átomos equiprobables y solo cambian la estructura conjunta, y también dan tres conjuntos de masas; lo que se omite es el paso de la previa, no el del mecanismo.
- **Dentro y fuera del intervalo**: Con la previa añadida en 15.3, la posterior de la máquina nueva $3/7$ cae fuera de $[\operatorname{Bel}(\{新\}),\operatorname{Pl}(\{新\})]=[2/3,1]$ de 15.1, mientras que $3/4$ con previas iguales cae dentro del intervalo. Multiplicar la previa por la observación solo sirve de comparación; la construcción de este capítulo no contiene previa.
- **Lecturas idealizadas**: Este capítulo da por hecho que lo leído es el destino real; las lecturas reales pasan por instrumentos, una pantalla puede quedarse fija o repetir solo el valor anterior, lo que abre la unidad 16.

!!! warning "Errores frecuentes"
    La misma verosimilitud da tres conjuntos de masas bajo los tres mecanismos de 15.1–15.2; si el mecanismo no se puede escribir, no hay respuesta única. Los átomos equiprobables son igualmente una entrada que no se ha omitido.
## 15.1 Inferir las máquinas compatibles a partir de una observación {#_1}

Para responder esta pregunta hay que cambiar «cuánto apoyo» por una forma que se pueda revisar línea por línea: qué valores de parámetros pueden producir la observación ya vista en el mismo sorteo aleatorio. Usa un mismo número aleatorio uniforme $U\in\{1,2,3,4\}$ para describir las salidas posibles de las dos máquinas. La máquina vieja solo envía a A cuando $U=1$, y la nueva envía a A cuando $U=1,2,3$. Tras observar A, enumera para cada valor de $U$ qué máquinas pueden producir esa observación.

| Sorteo | Máquina vieja | Máquina nueva | Parámetros compatibles con la observación |
| --- | --- | --- | --- |
| 1 | A | A | vieja, nueva |
| 2, 3 | B | A | nueva |
| 4 | B | B | conjunto vacío |

[![El sorteo 1 permite ambas máquinas, los sorteos 2 y 3 solo permiten la máquina nueva y el sorteo 4 es incompatible con A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

Cuando $U=4$, ambas máquinas envían a B, así que esa fila se excluye. Los otros tres valores eran originalmente equiprobables; condicionando a que el conjunto compatible no sea vacío, cada valor tiene peso $(1/4)/(3/4)=1/3$. Entre ellos, 2 y 3 solo permiten la máquina nueva, así que $\operatorname{Bel}(\{新\})=2/3$. Los tres valores permiten la máquina nueva, así que $\operatorname{Pl}(\{新\})=1$. El [capítulo 2](https://doi.org/10.1007/978-3-540-44792-4_2), el [capítulo 10](https://doi.org/10.1007/978-3-540-44792-4_10) y el [capítulo 30](https://doi.org/10.1007/978-3-540-44792-4_30) de la selección tratan la inferencia de parámetros a partir de muestras.

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2 La misma verosimilitud con otro mecanismo generador {#coupling}

El Bel y el Pl anteriores se deben a la convención de que «un solo número aleatorio gobierna las dos máquinas»; compartir $U$ es solo una forma de acoplar las dos verosimilitudes por máquina bajo el mismo muestreo, porque hoy solo funciona una máquina, esta estructura conjunta no tiene significado observacional y cambiarla cambia las masas. Si la máquina vieja envía a A solo cuando se sortea 4, tras observar A cada número corresponde a una sola máquina. Considera ahora un modelo en el que cada máquina usa un número aleatorio independiente. De los 16 pares equiprobables, solo $1\times1=1$ par envía a A solo con la máquina vieja (el 1 valor en que la vieja envía a A × el 1 valor en que la nueva no envía a A), $3\times3=9$ pares envían a A solo con la máquina nueva (los 3 valores en que la vieja no envía a A × los 3 valores en que la nueva envía a A) y $1\times3=3$ pares envían a A con ambas máquinas. Tras excluir los 3 pares en que ambas envían a B, las masas de los tres conjuntos no vacíos son $1/13$, $9/13$ y $3/13$, respectivamente. `generalized_bayes` usa este modelo de selección independiente.

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

En los tres modelos, las probabilidades de que la máquina vieja y la nueva envíen a A siguen siendo 0.25 y 0.75. Sin embargo, la probabilidad de que ambas máquinas satisfagan la observación cambia con la distribución conjunta de las salidas latentes: cuando se comparte $U$ (eventos anidados) es $1/4$, cuando las máquinas son mutuamente excluyentes es 0 y cuando son independientes es $3/16$. El tercer número de cada fila anterior es la probabilidad de que ambas máquinas satisfagan la observación dividida por la probabilidad de que al menos una lo haga. [Teorema de Bayes generalizado](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3 Añadir una previa y examinar un segundo paquete {#_2}

La construcción anterior evita deliberadamente la previa, así que solo puede expresar el rango que permite la observación en sí. Para compararla con una posterior hay que añadir primero la previa. El registro de arranque da probabilidades previas de 0.8 para la máquina vieja y 0.2 para la nueva. Los elementos focales de la previa son todos puntos. Al intersecar ese punto con un elemento focal de la observación, el punto solo se conserva si el elemento focal de la observación contiene esa máquina; por eso, antes de normalizar, la masa de cada punto es igual a su probabilidad previa multiplicada por su Pl. En el modelo de $U$ compartida de 15.1, los Pl de la máquina vieja y de la nueva son $1/3$ y 1, exactamente sus verosimilitudes respectivas divididas por la probabilidad común de compatibilidad $3/4$. Al normalizar se cancela ese factor común y la probabilidad posterior de la máquina nueva es

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

Si la previa reparte la mitad para cada máquina y se cambia la verosimilitud de la fórmula por Pl (el factor común se cancela), la misma expresión da $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$.

Si ambos paquetes los maneja la misma máquina y, dada la máquina, los dos sorteos son independientes, que el segundo paquete también vaya a A cambia las probabilidades posteriores de la máquina nueva frente a la vieja de $3:4$ a $9:4$. La probabilidad posterior de la máquina nueva sube a $9/13$.

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**Ejercicio.** Si el segundo paquete iba a B, ¿qué números de la primera tabla son compatibles con esa observación? 2 y 3 solo permiten la máquina vieja y 4 permite ambas máquinas, así que la segunda evidencia asigna $2/3$ a la máquina vieja y $1/3$ al conjunto completo. Las dos máquinas tienen probabilidad $3/16$ de producir primero A y luego B, así que la posterior debe volver a la previa.

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

Si la pregunta cambia a «¿adónde irá el próximo paquete?», las respuestas candidatas pasan a ser las estaciones. Compara la [predicción por recuento](possibility.md) con la [implementación de muestras a masas](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) y comprueba a qué clase de objeto pertenecen las claves de la salida.

Lo que queda sin responder es el lado de la observación: aquí se supone que la lectura es el destino real; las lecturas reales pasan por instrumentos, una pantalla puede quedarse fija o repetir solo el valor anterior, y entre la lectura y el estado hay una capa más, que es la entrada del capítulo siguiente.

## 15.4 Recursos relacionados {#resources}

[BFTA 2025, lección 5 · Inferencia estadística y funciones de creencia](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Con el ejemplo de las dos máquinas de este capítulo, escribe el conjunto de parámetros que aún pueden ser posibles tras condicionar a la observación.

## 15.5 Referencias {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Siguiente unidad — Modelos de pistas, lógica epistémica y auditoría](hints.md) · [Itinerario de aprendizaje](index.md)
