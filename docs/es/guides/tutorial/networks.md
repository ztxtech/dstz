# 9　Propagación multivariada y predicción de estados

!!! abstract "Puntos clave del capítulo"
    - **Problema**: cada relación declara solo qué variables involucra, y el marco no está fijado de antemano; cuando el tiempo, la calzada y la velocidad toman tres valores cada uno hay 27 átomos y $2^{27}$, unos $1.34\times10^{8}$, posiciones.
    - **Guía**: ¿se puede escribir directamente la tabla conjunta de 27 átomos? Cada relación involucra solo dos o tres de ellos; ¿basta conservar las filas que permite? Al conectar las relaciones, ¿qué variable hay que eliminar primero para no perder información?
    - **Método**: no construir la tabla conjunta; escribir cada relación como filas permitidas y usar solo las dos operaciones de conexión y eliminación para obtener lecturas a lo largo de la variable objetivo (9.1).
    - **Límite**: el costo está en las precondiciones del orden de eliminación, en el tamaño de las tablas intermedias y en la convención de fuerza de apoyo entre filas.

**Estructura del capítulo**

```mermaid
mindmap
  root((Propagación multivariada y predicción de estados))
    9.1 Conexión y eliminación
      Filas permitidas
      Las variables compartidas tienen valores iguales
      Sumar masas tras la proyección
    9.2 Consultar hacia atrás desde el resultado
      El conflicto pasa al conjunto vacío
      Normalizar el resultado condicional
    9.3 El instante siguiente
      La regla disyuntiva toma uniones
      Las masas de transición se pueden multiplicar
    Límite
      El orden de eliminación tiene precondiciones
      Cambiar el orden cambia el tamaño de la tabla intermedia
```

### Repaso previo

Los cálculos de las ocho primeras unidades se desarrollan sobre una tabla de masas con un marco fijo, con la masa repartida entre varios conjuntos candidatos (elementos focales). La unidad 4 intersecta dos tablas por pares, anota como $K$ la masa de intersección vacía y divide cada término no vacío entre $1-K$; la regla disyuntiva cambia la intersección por la unión. La unidad 8 añade a cada atributo un peso $w_i$ y una fiabilidad $r_i$: el descuento por fiabilidad multiplica por $r_i$ la masa de los subconjuntos propios y transfiere la parte reducida al conjunto total; la regla ER (razonamiento evidencial) calcula primero el apoyo ponderado de cada grado $v_{ji}=w_i p_{ji}$ ($p_{ji}$ es el apoyo que da el informe $i$ al grado $j$) y luego agrega con $t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}$. Tomando como ejemplo la puntualidad (bueno 0.8, regular 0.2, $w=0.6$, $r=0.8$) y el servicio (bueno 0.3, regular 0.7, $w=0.4$, $r=0.5$) de la unidad 8, «bueno» obtiene 0.3216; al sumarlo con el 0.1496 de «regular» y normalizar se obtiene 0.6825.

Estas fórmulas suponen que las variables ya están listadas como elementos focales en un mismo marco. Con atributos en paralelo todavía se puede enumerar elemento por elemento, pero cuando la salida de un atributo se convierte en la entrada del siguiente, las variables involucradas en cada atributo no son las mismas: si el tiempo, la calzada y la velocidad toman tres valores cada uno, hay 27 resultados mutuamente excluyentes (átomos) y $2^{27}$, unos $1.34\times10^{8}$, posiciones posibles de elementos focales; emparejar dos de estas tablas sobre todas las posiciones puede llegar al cuadrado de $2^{27}$ en el peor caso. El final de la unidad 8 se detiene aquí; el texto anterior no registraba qué variables se comparten ni definía la conexión y la eliminación.

### Limitaciones anteriores

- **Marco fijado de antemano**: las ocho primeras unidades reciben un marco fijo y listan la masa como elementos focales sobre ese marco; la escala la determina el número de variables.
- **El emparejamiento es cuadrático**: al fusionar dos de estas tablas se empareja sobre todas las posiciones posibles de elementos focales ($2^{27}$), llegando a $1.8\times10^{16}$ en el peor caso.
- **Las fuentes cubren solo relaciones locales**: la estación meteorológica solo da lluvia 0.8 y sin decidir 0.2; la relación entre calzada y velocidad solo lista mojado-lento, seco-lento y seco-rápido. Todas son relaciones locales; no se lista una tabla conjunta de tres variables.
- **Extender significa tabla conjunta**: extender una por una las restricciones locales a todas las variables y luego intersectar exige cálculo término a término sobre una tabla conjunta que lista todos los átomos.
- **Sin notación para encadenar**: al final de la unidad 8 se quiere conectar la salida de un atributo como entrada del siguiente, pero no hay notación para qué variables se comparten; 9.1 las escribe en los nombres de las variables.

### Ideas de esta unidad

- **Dos operaciones bastan**: la conexión conserva solo las filas en las que coinciden las variables compartidas; eliminar una variable borra su columna y fusiona las filas duplicadas dentro del mismo elemento focal.
- **La proyección suma**: cuando distintos elementos focales se proyectan al mismo conjunto, sus masas se suman; la conexión tiene el mismo origen que la conjunción de la unidad 4, y la eliminación corresponde a la marginalización.
- **No se construye la tabla conjunta**: en 9.1 el pronóstico tiene 2 elementos focales, la tabla de calzada tiene 1 elemento focal con 2 filas y la de velocidad tiene 1 elemento focal con 3 filas; la lectura sigue siendo $m(\{慢\})=0.8$, $m(\{快,慢\})=0.2$.
- **La tabla de relación tiene masa 1**: dar masa 1 a toda la tabla significa que la restricción se cumple; asignar masa separadamente a cada fila especificaría además el apoyo relativo entre filas, cosa que el final de 9.3 deja como no tratada.
- **Condiciones de compatibilidad**: Shenoy y Shafer reducen el cálculo local a combinación, marginalización y sus condiciones de compatibilidad, asegurando que el orden de eliminación no cambia la lectura final.

!!! important "Conclusión clave"
    Escritas las relaciones como filas permitidas y usando solo las dos operaciones de conexión y eliminación, se puede obtener la lectura sin construir la tabla conjunta.

### Límite y costo

- **Eliminar tiene precondiciones**: antes de eliminar una variable hay que conectar todos los factores que la mencionan; si las relaciones posteriores no la mencionan, se puede proyectar antes sin afectar el resultado. En 9.1 el tiempo se elimina antes solo porque la relación de velocidad necesita únicamente la calzada; si otra restricción menciona a la vez tiempo y velocidad, hay que esperar a que estén todos juntos.
- **Cambiar el orden cambia las tablas intermedias**: el orden de eliminación no cambia la lectura final, pero sí el tamaño de las tablas intermedias; cuánta diferencia produce reordenar se puede calcular en el ejercicio de 9.4, y en el peor caso todavía puede quedar una tabla conjunta muy grande.
- **Restricciones duras**: cuando 9.2 observa velocidad rápida, el 0.8 que apoyaba a la lluvia pasa por completo al conjunto vacío; del 0.2 que estaba sin decidir solo queda la parte compatible con tiempo despejado, y tras normalizar $0.2/(1-0.8)=1$; la conclusión depende de la fila que dice que una calzada mojada solo permite ir lento.
- **Dependencia de fuentes no tratada**: cuando dos relaciones provienen del mismo lote de registros, fusionarlas como fuentes independientes cuenta dos veces.
- **Masa de transición**: pasar al instante siguiente exige especificarla aparte; así se obtienen las tres masas 0.4, 0.5 y 0.1 de mañana en 9.3; de dónde viene la masa queda para la unidad 10.

!!! warning "Errores frecuentes"
    Si hay otra restricción que menciona a la vez tiempo y velocidad, conectar solo localmente tiempo y calzada antes de proyectar la dejaría fuera; hay que conectar todos los factores que involucran al tiempo antes de eliminarlo.

## 9.1　Conectar las tablas de relaciones según las variables compartidas {#_1}

Para evitar construir la tabla conjunta de tres variables, primero hay que cambiar la representación: escribir cada relación como un conjunto de filas permitidas, declarando solo qué variables involucra. La primera permite (lluvia, mojado) y (despejado, seco); la segunda permite (mojado, lento), (seco, lento) y (seco, rápido). Dar masa 1 a toda la tabla de la relación significa que la restricción se conoce. Asignar masa separada a cada fila especificaría además el apoyo relativo entre filas.

[![A wet road allows only slow traffic. A dry road allows both slow and fast traffic.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

Al conectar dos tablas solo se fusionan las filas con valores iguales en las variables compartidas. Al eliminar una variable se borra su columna y se fusionan las filas duplicadas dentro del mismo elemento focal. Si distintos elementos focales se proyectan al mismo conjunto, se suman sus masas.

Primero se conecta el pronóstico con la primera tabla de relación por el tiempo y se elimina el tiempo. La masa 0.8 corresponde a calzada mojada y la masa 0.2 corresponde a calzada tanto seca como mojada. Luego se conecta la segunda tabla por la calzada y se elimina la calzada. La calzada mojada solo permite ir lento, así que $m(\{慢\})=0.8$. Las calzadas seca y mojada juntas permiten ir rápido y lento, así que $m(\{快,慢\})=0.2$. Eliminar el tiempo antes es válido porque todos los factores que lo mencionan ya se conectaron y la relación de velocidad posterior solo necesita la calzada; si hubiera otra restricción que mencionara a la vez tiempo y velocidad, habría que esperar a procesar juntos todos los términos que involucran al tiempo.

Shenoy y Shafer reducen este tipo de cálculo local a combinación, marginalización y sus condiciones de compatibilidad. El orden de eliminación cambia el tamaño de las tablas intermedias. En el peor caso todavía puede aparecer una tabla conjunta muy grande. [Axiomas de propagación, capítulo 20 de la antología](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　Consultar la evidencia hacia atrás desde el resultado {#_2}

9.1 solo propaga las tablas de relación hacia el lado de la velocidad. La pregunta inversa es si se puede inferir el tiempo hacia atrás a partir de una observación. Si en el mismo momento se observa además velocidad rápida, en la tabla de relación solo la calzada seca permite ir rápido, así que el tiempo solo puede ser despejado. Este mensaje excluye a la vez el 0.8 que originalmente apoyaba a la lluvia. Primero se mira el conflicto y luego el resultado condicional.

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

El elemento focal que originalmente apoyaba a la lluvia no tiene fila compatible, así que su masa 0.8 pasa por completo al conjunto vacío. El 0.2 restante solo es compatible con tiempo despejado; tras normalizar, la masa del tiempo despejado es $0.2/(1-0.8)=1$. Esta conclusión depende de la restricción dura «una calzada mojada solo permite ir lento». Cuando un vehículo real también puede ir rápido sobre calzada mojada, hay que permitir que aparezca esa fila. Si las dos relaciones provienen del mismo lote de registros de entrenamiento, hay que considerar aparte la dependencia de fuentes.

## 9.3　Conjuntos candidatos del instante siguiente {#_3}

Las dos direcciones de 9.1 y 9.2 se detienen en el mismo instante. Al pasar al instante siguiente, la pregunta deja de ser «qué filas son compatibles» y pasa a ser «qué permite mañana cada uno de estos estados candidatos de hoy», y un conjunto candidato no tiene por qué contener un solo estado. Supongamos que hoy llueve; mañana puede llover o estar despejado, cada uno con probabilidad un medio. Si hoy está despejado, mañana necesariamente está despejado. Si el conjunto candidato de hoy es $\{雨,晴\}$, los dos estados iniciales pueden cumplirse, así que al predecir hay que conservar los sucesores que permite cualquiera de ellos. `markov_predict` usa la regla disyuntiva para tomar la unión de los conjuntos de sucesores de los distintos estados, ponderando por el producto de las masas de transición. En este ejemplo, el estado despejado del elemento focal $\{雨,晴\}$ pasa necesariamente a despejado; cuando el estado lluvioso pasa a lluvia con probabilidad 0.5, la unión con el sucesor del estado despejado da $\{雨,晴\}$; cuando pasa a despejado con probabilidad 0.5, la unión es $\{晴\}$.

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

El 0.8 que hoy solo apoya a la lluvia contribuye con 0.4 a la lluvia y 0.4 al tiempo despejado de mañana. El 0.2 sin decidir de hoy contribuye con 0.1 al tiempo despejado de mañana y 0.1 al conjunto total. Por tanto las tres masas son, en orden, 0.4, 0.5 y 0.1.

**¿Por qué se pueden multiplicar las masas de transición?** `markov_predict` supone que, dado el elemento focal actual, se extrae de forma independiente un conjunto de sucesores para cada estado posible que contiene. Supongamos que el elemento focal actual contiene dos estados, cada uno de los cuales pasa a x o a y con la misma probabilidad. Con extracciones independientes, de las cuatro combinaciones equiprobables dos producen sucesores distintos, así que la probabilidad de que la unión sea {x, y} es $2/4=0.5$. Si los dos estados comparten una sola extracción, al salir x ambos pasan a x y al salir y ambos pasan a y, con lo que esa probabilidad pasa a ser 0. Los dos modelos tienen las mismas probabilidades de transición de una fila, pero mecanismos de transición conjunta distintos.

**Variante.** ¿Qué se obtiene si primero se calcula el BetP del pronóstico de hoy y luego se aplica una transición probabilística ordinaria? La probabilidad de lluvia de hoy es 0.9 y la de lluvia de mañana es 0.45. En este ejemplo, predecir primero y luego tomar BetP también da 0.45. Cambiemos a tres estados actuales posibles, todos en el mismo elemento focal, de los cuales dos van necesariamente a x y uno necesariamente a y. Si se reparte primero por partes iguales, x recibe dos tercios; si se toma primero la unión de sucesores y luego se reparte, x recibe solo la mitad. Al tomar la unión, el mismo sucesor x producido por dos estados se conserva una sola vez.

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

Entra a [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) desde [el ejemplo multivariado](../network.md) y busca qué filas conserva `_join` y cómo `_project` fusiona un mismo resultado. Lee luego la llamada de [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) a `disjunctive_rule`. El grafo de aquí representa cómo se conectan las variables entre sí. La [unidad de conjuntos de grafos](graphset.md) mete el grafo entero en un elemento focal; ¿qué objeto trata cada uno?

Quedan tres cosas: el orden de eliminación solo explica las precondiciones, y cuánto difiere el tamaño de las tablas intermedias al reordenar hay que calcularlo en el ejercicio de 9.4; las tablas de relación tratan cada restricción como restricción dura, y la confianza entre filas y si dos relaciones provienen del mismo lote de registros no se tratan aquí; de dónde viene la masa misma se da siempre por conocida. La última es la pregunta que retoma la unidad 10: solo hay muestras, sin una tabla dada por expertos.

## 9.4　Recursos relacionados {#resources}

[BFTA 2025 Lección 4 · Modelos gráficos y cálculo local](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Cambia el orden de eliminación de la cadena de tres variables y registra la tabla intermedia más grande en cada cálculo (por número total de entradas, es decir, filas por columnas): al eliminar primero el tiempo el máximo es de 8 entradas, mientras que al eliminar primero la calzada el máximo es de 9; si solo se cuentan filas o elementos focales, los dos órdenes alcanzan un máximo de 4 filas y 2 elementos focales. Las tablas intermedias se pueden calcular a mano paso a paso por cada conexión y proyección, o inspeccionar llamando a `_join` y `_project` del código fuente; cambiar el orden de `factors` cambia el orden de eliminación.

## 9.5　Referencias (References) {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Unidad siguiente　Vecinos cercanos, prototipos y agrupamiento](learning.md) · [Ruta de aprendizaje](index.md)
