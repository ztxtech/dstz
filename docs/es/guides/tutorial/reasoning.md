# 8　Evaluación multi-atributo y bases de reglas de creencia (BRB)

!!! abstract "Aspectos clave del capítulo"
    - **Pregunta**: Una misma evaluación la dan varios atributos, cada uno con su peso de preferencia y su fiabilidad de datos; ¿pueden los dos tipos de coeficientes entrar en la misma tabla de resultados?
    - **Preguntas guía**: En 8.1, el residuo tras el descuento por fiabilidad se transfiere al conjunto completo; si en su lugar se usa la regla ER de 8.2, ¿dónde aparecen respectivamente la fiabilidad y el peso?
    - **Método**: La fiabilidad descuenta los subconjuntos propios de una sola fuente (8.1) y los pesos entran en la regla ER solo al agregar entre atributos (8.2).
    - **Límites**: Los pesos de regla, los pesos de atributo y los coeficientes de fiabilidad se dan externamente en los ejemplos, y 8.3.3 ajusta aparte los consecuentes a partir de las calificaciones de pedidos (el original permite ajustarlos a partir de datos bajo restricciones); al encadenar atributos, las combinaciones de elementos focales que debe enumerar la tabla de masas conjunta crecen de forma exponencial con el número de variables.

**Estructura del capítulo**

```mermaid
mindmap
  root((Evaluación multi-atributo y bases de reglas de creencia))
    8.1 Descuento por fiabilidad
      Los subconjuntos propios se multiplican por r
      La parte reducida va al conjunto completo
      Conflicto y masa del conjunto completo
    8.2 Regla ER
      Soporte ponderado v
      Caso especial totalmente fiable
    8.3 Base de reglas de creencia
      Peso de activación
      Consecuente y residuo de peso
      Entrenamiento y alta/baja de reglas
    Límites
      Parámetros dados externamente o aprendidos
      Encadenamiento de atributos para la unidad siguiente
```

El ejemplo trabajado de este capítulo se muestra en la tabla siguiente:

| Fuente | Bueno | Regular | Peso $w$ | Fiabilidad $r$ |
| --- | ---: | ---: | ---: | ---: |
| Rapidez | 0.8 | 0.2 | 0.6 | 0.8 |
| Servicio | 0.3 | 0.7 | 0.4 | 0.5 |

### Repaso de lo anterior

Las operaciones de las unidades 1 a 7 actúan sobre la tabla de elementos focales y aún no tienen una estructura de filas entre atributos. Al consultar un evento $A$, sumar las masas de los elementos focales completamente dentro de $A$ da $\operatorname{Bel}(A)$, y sumar las masas de los elementos focales que intersecan $A$ da $\operatorname{Pl}(A)$ (unidad 1); la unidad 4 empareja dos tablas por intersección y multiplica sus masas, registra como $K$ la parte con intersección vacía y divide los términos restantes por $1-K$; la unidad 5 descuenta una sola fuente por fiabilidad $r$, multiplicando las masas de los subconjuntos propios por $r$ y transfiriendo al conjunto completo la parte reducida; por ejemplo, 0.6 y 0.4 con $r=0.8$ se convierten en 0.48 y 0.52 (aquí 0.4 ya es masa del conjunto completo, que queda en $0.4\times0.8+(1-0.8)=0.52$). La unidad 7, a su vez, rastrea el origen de una tabla: construye una tabla de masas a partir de un contorno de singletons, verosimilitudes, descripciones difusas o recuentos de muestras.

Ninguna de estas operaciones crea estructura entre atributos; solo cambian los pesos o la distribución de masas dentro de la tabla de elementos focales. La conjunción de la unidad 4 es simétrica respecto de los dos informes, y el descuento de la unidad 5 solo cambia las masas de los elementos focales dentro de una fuente; ninguno produce pesos entre atributos ni distingue la fiabilidad de los datos de la importancia del atributo. Cuando los atributos aportan componentes de una preferencia y cada atributo tiene su propia fiabilidad, antes no estaba definido si conviene descontar la fiabilidad en cada fila antes de combinar, o agregar de una vez a partir del soporte bruto, los pesos y los residuos de fiabilidad.

### Limitaciones de lo anterior

- **Solo una tabla de elementos focales**: Las operaciones de las unidades 1 a 6 se despliegan sobre una tabla de elementos focales (la unidad 4 fusiona dos informes y la unidad 5 trata fuentes), la unidad 7 la construye a partir de un contorno y este capítulo la expande en varias filas, una por atributo.
- **Ninguna de las dos operaciones produce pesos**: Ni la conjunción de la unidad 4 ni el descuento de la unidad 5 producen pesos, y ninguna distingue la confiabilidad de los datos de la importancia del atributo.
- **El mismo valor numérico**: La cuota favorable de rapidez 0.8 y la fiabilidad 0.8 tienen el mismo valor; el peso 0.6 por el soporte de grado 0.8 da 0.48, y la masa 0.6 por la fiabilidad 0.8 también da 0.48; el producto solo no permite distinguir cuál se multiplicó, pero ambos tienen significados y pasos de acción distintos.
- **La conjunción es simétrica**: En el caso especial de ER de esta página, los pesos de atributo no pueden escribirse directamente en la conjunción; entran solo en los coeficientes lineales y los productos de 8.2.

### Ideas clave de esta unidad

- **Dos rutas**: 8.1 es descuento de Shafer más combinación de Dempster y usa solo fiabilidad; la fórmula ER de 8.2 usa directamente $p$ bruto, pesos $w$ y $(1-r)$, no usa la salida de 8.1, y peso y fiabilidad ocupan posiciones distintas en el mismo paso.
- **8.1 usa solo fiabilidad**: Multiplique las masas de cada subconjunto propio por $r$ y transfiera al conjunto completo la parte reducida; luego aplique la combinación de Dempster a las dos tablas descontadas, de modo que el conflicto y la masa del conjunto completo quedan determinados por los dos pasos.
- **El peso entra en 8.2**: El soporte ponderado es $v_{ji}=w_i p_{ji}$; los dos primeros términos corresponden al residuo de fiabilidad de un lado por el soporte del otro lado para ese grado, y el tercer término corresponde a que ambos lados apuntan conjuntamente al mismo grado.
- **Comprobar el caso especial de ER**: Cuando ambos informes son totalmente fiables, los dos primeros términos se anulan y el valor de «bueno», $0.24/(0.24+0.14)\approx0.6316$, coincide con la conjunción normalizada de las masas de singleton originales.
- **El consecuente se guarda aparte**: Una regla puede apoyar a la vez varias conclusiones, y la parte indecisa no necesita comprimirse a un singleton.

!!! important "Fórmulas clave"
    $$t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2},\qquad p_j=\frac{t_j}{\sum_k t_k}$$

    El ámbito de aplicación se da en 8.2: dos evidencias independientes, los elementos focales de cada evidencia contienen un solo grado (sin conjuntos compuestos), una misma evidencia puede apoyar a la vez varios grados con sumas de soporte por fila igual a 1, y $0\le w_i\le1$, $0\le r_i\le1$, $\sum_k t_k>0$.

### Límites y costos

- **Parámetros dados externamente**: En esta página, 8.3.3 solo ajusta los consecuentes (el original permite además ajustar bajo restricciones los pesos de regla y los pesos de atributo); cuando las creencias de «bueno» de las reglas rápida y lenta se toman como 0.7 y 0.2 (vectores consecuentes $(0.3,0.7)$ y $(0.8,0.2)$, respectivamente), el error cuadrático medio (MSE) es 0.006667 y la suma de errores cuadráticos es 0.02; los pesos y los coeficientes de descuento siguen dados externamente en el ejemplo.
- **Cientos o incluso miles de reglas**: Es difícil determinar por completo por juicio subjetivo las creencias del consecuente, el peso de regla y los pesos de atributo de cada regla (Yang et al. 2007).
- **Alcance del caso especial**: La fórmula de 8.2 exige que los elementos focales de cada evidencia contengan un solo grado (sin conjuntos compuestos) y que los soportes de cada fila sumen 1; cuando un informe solo da la mitad o aparecen elementos focales compuestos, hay que volver a la fórmula general y enumerar las intersecciones de elementos focales.
- **Espacios de salida distintos**: La combinación con descuento de 8.1 incluye una entrada de conjunto completo, con tres columnas $(0.5931,0.2739,0.1330)$; el caso especial de ER de 8.2 da solo $(0.6825,0.3175)$. Escalar las dos primeras columnas de 8.1 para que sumen 1 da $(0.6840,0.3160)$, que no es igual al resultado de ER, y forzar el escalado también borra la entrada del conjunto completo. La diferencia no está solo en el espacio de salida: ER normaliza aparte el peso y la fiabilidad y los escribe en el mismo paso, lo que no es la misma fórmula que el descuento de Shafer de 8.1, así que las dos rutas no se pueden obtener una de otra escalando.
- **Alta y baja de reglas**: Al añadir una copia al pedido rápido, «bueno» sube de 0.4370 a 0.5413; la dificultad de encadenar atributos queda para la unidad 9.

!!! warning "Error frecuente"
    Mezclar peso, soporte de grado y fiabilidad en un solo coeficiente pierde la identificabilidad: peso 0.6 por soporte de grado 0.8 y masa 0.6 por fiabilidad 0.8 dan ambos 0.48, y el producto solo no permite saber si 0.8 es el soporte del grado o la fiabilidad.

## 8.1　Calcular primero el descuento por fiabilidad {#_1}

Liquérese primero la columna de fiabilidad, porque el descuento se hace elemento focal por elemento focal, sobre objetos distintos de los pesos de atributo. El descuento por fiabilidad multiplica las masas de los subconjuntos propios por $r$ y transfiere al conjunto completo la masa reducida, expresando que esa parte del soporte no puede distinguir grados. En el orden «bueno, regular, conjunto completo», el informe de rapidez tras el descuento es $(0.64,0.16,0.20)$ y el de servicio es $(0.15,0.35,0.50)$. Suponga que los dos informes pueden servir como evidencias independientes sobre la misma calificación y combínelos con la regla de Dempster.

[![Reliability discounting leaves 0.20 uncommitted for speed and 0.50 for service.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

Cuando los dos informes apoyan grados opuestos se produce conflicto, con masa $K=0.64\times0.35+0.16\times0.15=0.248$. Solo cuando ambos lados conservan el conjunto completo la intersección es el conjunto completo. Por tanto, tras normalizar, la masa del conjunto completo es $0.20\times0.50/(1-K)\approx0.1330$. Este paso usa solo la fiabilidad; la sección siguiente introduce los pesos de atributo.

## 8.2　Calcular a mano la regla ER de Yang y Xu {#yang-xu-er}

El 0.133 calculado en la sección anterior no depende de los dos pesos; el 0.6 y el 0.4 de la tabla solo actúan entre atributos. La regla ER describe precisamente esa acción y escribe el residuo de la fiabilidad como un coeficiente $(1-r_i)$. Tómese el caso especial del artículo de 2013 con dos evidencias independientes, donde los elementos focales de cada evidencia contienen un solo grado (sin conjuntos compuestos) y los soportes de cada fila suman 1. ER es la abreviatura de *evidential reasoning*. El soporte que el $i$-ésimo informe da al grado $j$ se denota $p_{ji}$, y el soporte ponderado se denota $v_{ji}=w_i p_{ji}$. En este caso especial, el producto que apunta conjuntamente al mismo grado y los dos términos que conservan un solo lado forman la puntuación sin normalizar.

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

Por ejemplo, para «bueno», los soportes ponderados de rapidez y servicio son 0.48 y 0.12. Al sustituir se obtiene $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$. Los soportes ponderados de «regular» son 0.12 y 0.28, con puntuación $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$. Tras obtener estas dos puntuaciones según la ecuación (40) del corolario 3 del original se dividen por la puntuación total 0.4712 según la ecuación (29). El factor de proporción común a todos los grados se cancela en la división. [Yang y Xu 2013, regla ER de dos fuentes](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

Este caso especial de ER solo asigna soporte final a los grados de evaluación. La combinación con descuento del paso anterior también emite el conjunto completo, así que los espacios de salida difieren. Si el informe mismo tiene la entrada «bueno o regular», hay que enumerar las intersecciones de elementos focales en la fórmula general y distinguir la parte sin evaluación del residuo de fiabilidad. Forzar el escalado de las dos primeras columnas para que sumen 1 borra esa información.

**Variante.** Haga que ambos informes sean totalmente fiables y mantenga positivos los pesos. Los dos primeros términos de la fórmula se anulan y el producto común de pesos se cancela en numerador y denominador. El resultado para «bueno» es $0.24/(0.24+0.14)\approx0.6316$. Entonces coincide exactamente con la conjunción normalizada de las dos masas de singleton originales. Si la suma de puntuaciones de ambos lados es cero para algún grado (por ejemplo, totalmente fiables y con soportes de grados disjuntos), el denominador también es cero.

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　Cómo da una evaluación una base de reglas de creencia {#brb}

La fórmula de 8.2 exige que los elementos focales de cada evidencia contengan un solo grado y que los soportes de cada fila sumen 1 (sin conjuntos compuestos); cuando un informe solo da la mitad o aparecen elementos focales compuestos, hay que volver a la fórmula general y enumerar las intersecciones de elementos focales. Una base de reglas de creencia (Belief Rule Base, BRB) escribe esa agregación como una tabla de reglas, guarda los consecuentes aparte y permite que una regla apoye a la vez varias conclusiones. Por ejemplo, un experto considera que, si la entrega es rápida, la creencia de que la evaluación es «buena» es 0.8 y la de que es «regular» es 0.2. Reuniendo tales reglas y dando como entrada un registro concreto de rapidez se puede inferir la evaluación final con RIMER. Véanse primero estas dos reglas.

| Antecedente de la regla | Peso de regla | Consecuente bueno | Consecuente regular |
| --- | ---: | ---: | ---: |
| Rápido | 1 | 0.8 | 0.2 |
| Lento | 0.5 | 0.1 | 0.9 |

Convierta la rapidez en una puntuación de 0 a 100, donde más alto significa más rápido. Tome 0 y 100 como valores de referencia de lento y rápido. Una puntuación de 60 cae entre ambos; la interpolación lineal da lento 0.4 y rápido 0.6. Observe que los valores de referencia se dan en orden ascendente, mientras que la tabla de reglas pone «rápido» en la primera fila.

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　Cómo se reparten el peso de activación dos reglas {#activation}

Fijado un único antecedente, «rapidez», las dos reglas corresponden a rápido y lento. Las coincidencias de entrada son 0.6 y 0.4, y los pesos de regla son 1 y 0.5, respectivamente. Con un solo atributo y peso de atributo relativo igual a 1, se divide cada producto por la suma de los productos y se obtiene el peso de activación.

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

Las intensidades de las dos reglas son $1\times0.6=0.6$ y $0.5\times0.4=0.2$. El peso de activación de la primera es $0.6/0.8=0.75$, así que la masa que asigna a «bueno» es $0.75\times0.8=0.6$. Si las coincidencias de ambas reglas son a la vez cero, hay que añadir reglas que cubran esa entrada; dividir directamente se topa con un denominador cero.

Si cada regla exige que se cumplan varios condiciones a la vez, se eleva cada coincidencia de antecedente $\alpha_{ki}$ de la $k$-ésima regla a la potencia del exponente normalizado $\delta_i/\max_j\delta_j$ y se multiplica por el peso de regla $\theta_k$. Primero se calcula la intensidad relativa $s_k$ y luego se normaliza por la suma de intensidades de todas las reglas. [Yang et al. 2006, RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang et al. 2007, ecuación (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

Aquí el rango de $\delta_i/\max_j\delta_j$ se calcula según los atributos antecedentes que usa esa regla; DSTZ adopta pesos de atributo compartidos, con el mismo conjunto de $\delta_i$ para todas las reglas.

Los pesos de atributo deben ser no negativos y al menos uno positivo. Los atributos de peso cero no participan en el producto, así que aunque su coincidencia sea cero la regla aún puede activarse. Si algún atributo de peso positivo tiene coincidencia cero, la intensidad de toda la regla es cero. La normalización exige además que al menos una regla tenga intensidad positiva.

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

¿Por qué «bueno» obtiene 0.6994? Las masas que cada regla reparte entre «bueno», «regular» y el residuo de peso son $(0.6,0.15,0.25)$ y $(0.025,0.225,0.75)$. Cuando ambas reglas apoyan «bueno», o una apoya «bueno» y la otra solo conserva el residuo de peso, la intersección es «bueno». Sumando esos tres términos se obtiene 0.47125. Análogamente, «regular» obtiene 0.2025. Los consecuentes de ambas reglas están completos, así que lo indeciso es cero. Al normalizar se excluyen el conflicto y la parte que ambos lados conservan por peso, y el denominador es $0.47125+0.2025=0.67375$$.

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　Si el consecuente solo está escrito a medias, ¿adónde va el soporte que falta? {#incomplete}

Cambie la rapidez a 50 puntos y haga que las dos reglas tengan el mismo peso. La primera solo da 0.5 a «bueno» y deja indecisa la otra mitad. La segunda apoya por completo a «regular». Aquí hay que distinguir dos cantidades que quedan en el conjunto completo.

| Regla | Bueno | Regular | Consecuente indeciso | Retenido por peso |
| --- | ---: | ---: | ---: | ---: |
| Rápido | 0.25 | 0 | 0.25 | 0.5 |
| Lento | 0 | 0.5 | 0 | 0.5 |

La masa con intersección vacía es $0.25\times0.5=0.125$, y la masa que ambas reglas retienen por peso es $0.5^2=0.25$. Tras quitar esos dos términos, el denominador es 0.625. La masa indecisa de la primera regla multiplicada por el residuo de peso de la segunda deja todavía $0.25\times0.5=0.125$ sin grado determinado. Por eso la última entrada del vector devuelto es $0.125/0.625=0.2$.

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**Ejercicio.** Añada un antecedente más, «respuesta del servicio oportuna», que ambas reglas exigen que se cumpla. Suponga que su coincidencia es 1 y que su peso de atributo es el doble que el de rapidez. Cambie las coincidencias de rápido y lento de rapidez a 0.2 y 0.8, con las dos reglas de igual peso. La coincidencia del servicio es 1 y contribuye igual a la intensidad de ambas reglas. El exponente de rapidez es 0.5: sin contar el peso de atributo, la razón rápido-lento es 1 a 4, y tras ponderar pasa a 1 a 2 (la razón es $\sqrt{0.2}/\sqrt{0.8}=1/2$). Al calcular la evaluación final, vuelva a usar el consecuente completo `beliefs` de 8.3.1.

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　Deducir el consecuente a partir de las calificaciones de pedidos {#training}

Hay tres pedidos con calificación real. Dos pedidos rápidos obtuvieron 0.6 y 0.8, y un pedido lento obtuvo 0.2. Tomando las utilidades de «regular» y «bueno» como 0 y 1, en ese orden, el consecuente se escribe $[1-p,p]$ y la calificación prevista es $p$. Cuando cada pedido activa una sola regla, las dos reglas se pueden ajustar por separado.

La suma de errores cuadráticos de los pedidos rápidos es $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$, mínima en $p=0.7$. El pedido lento solo tiene una observación y su valor óptimo es 0.2. Verifique estos dos consecuentes con inferencia hacia adelante; observe que aquí el orden de los grados es «regular, bueno».

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

Este es un caso especial del modelo de entrenamiento numérico de [Yang et al. 2007, §III-B](https://doi.org/10.1109/TSMCA.2007.897606). Cuando ambas reglas se activan a la vez, el error de un mismo pedido depende de los dos consecuentes. El original permite además ajustar bajo restricciones los pesos de regla y los pesos de atributo.

### 8.3.4　Si la calificación es igual, ¿también lo es el error por grado? {#distribution-training}

Cambie los grados a malo, medio y bueno, con utilidades 0, 0.5 y 1 en ese orden. El primer cliente solo da una calificación media, y otro grupo de clientes da mitad calificación mala y mitad buena. Si la regla predice una calificación media para ambos, ¿qué retroalimentación dan la puntuación media y el error por grado?

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

Si solo se registra la puntuación, el error de ambas predicciones es cero. Si se registra la distribución de grados, el error cuadrático del término de calificación media pasa de 0 a 1. [Yang et al. 2007, §III-C, D](https://doi.org/10.1109/TSMCA.2007.897606) tratan por separado el entrenamiento con salida de distribución y con salida mixta. Si el primer pedido solo tiene puntuación y el segundo tiene distribución, se pueden calcular por separado el error de puntuación del primero y los tres errores por grado del segundo. Este ejercicio calcula los términos que componen el objetivo de optimización; cómo ponderar objetivos distintos se ve en las ecuaciones (13)–(22) del original.

### 8.3.5　Cómo transmiten juicios dos niveles de reglas {#hierarchical}

El primer nivel da, según la rapidez, una distribución de «regular, bueno», y el segundo nivel predice a partir de ella si el cliente volverá a pedir. Haga que las dos reglas del segundo nivel correspondan a «regular» y «bueno», con creencias de recompra 0.1 y 0.9, respectivamente. Compare dos formas de entrada: primero conservando el juicio completo del primer nivel y luego conservando solo el grado con mayor puntuación.

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

El primer nivel da $(0.3,0.7)$ y las dos reglas superiores de igual peso lo toman como peso de activación; las dos columnas de cada fila de `repeat` son, en orden, «no recompra, recompra». La masa sin normalizar de la recompra se combina término a término con el método de 8.3.2: $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$, y la de no recompra es 0.1489; tras normalizar, la creencia de recompra es de unos 0.759. En el segundo cálculo solo se conserva «bueno», por lo que la regla correspondiente a «regular» pierde el peso de activación 0.3 que tenía. Si los datos de entrenamiento solo tienen el resultado de recompra, se pueden ajustar juntos los parámetros de los dos niveles según el error de predicción del nivel superior. [Yang et al. 2007, §IV, ecuaciones (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) tratan ese entrenamiento conjunto. El ejemplo anterior fija los parámetros y muestra la transmisión nivel a nivel.

### 8.3.6　Cuando llega un pedido nuevo, ¿hay que añadir reglas? {#online}

Si un registro nuevo tiene exactamente el mismo antecedente que uno existente, ¿qué ocurre al añadir una regla duplicada? Reutilizando los consecuentes aprendidos arriba, añada una copia al pedido rápido y compare un pedido intermedio entre rápido y lento.

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

Tras duplicar, las tres reglas ocupan un tercio cada una y el peso de activación total del pedido rápido sube de la mitad a dos tercios. La creencia de «bueno» pasa así de 0.4370 a 0.5413, aunque la copia no aporta información nueva de evaluación. [Zhou et al. 2010](https://doi.org/10.1016/j.eswa.2009.07.067) usan en §4 la utilidad estadística para decidir el alta y la baja de reglas y actualizan los parámetros pedido a pedido. Tomando como ejemplo la ecuación (9), suponga que las sumas de intensidad de coincidencia sin normalizar de las dos reglas sobre los pedidos históricos son 8 y 2, y que las calificaciones medias de los consecuentes son 0.7 y 0.2. Multiplicando la calificación de cada regla por su proporción de intensidad acumulada se obtiene su contribución.

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

Si en el futuro aumenta la proporción de pedidos lentos, la contribución de la segunda regla también aumentará. Pruebe a cambiar las intensidades a `[2, 8]` y observe de nuevo el orden de contribuciones de las dos reglas. La actualización en línea completa debe comprobar además las condiciones para añadir reglas y el umbral de poda.

### 8.3.7　Cuándo hay que extender la base de reglas de creencia {#extended}

La BRB tradicional de arriba asigna un único grado de referencia a cada antecedente. Si un pedido histórico se registra como «rápido 0.7, lento 0.3», conservar solo «rápido», el de mayor coincidencia, pierde el 0.3 de «lento». La base de reglas de creencia extendida (EBRB) permite guardar distribuciones en los antecedentes de las reglas. Los máximos elegidos por los dos registros históricos siguientes coinciden; solo conservando la fila completa se ve su diferencia. [Liu et al. 2013, representación y generación de reglas extendidas](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

Este paso solo compara la representación de los antecedentes. La [interfaz BRB](../functions/evpiece/brb.md) actual maneja entradas completas, reglas conjuntivas con pesos de atributo compartidos y coincidencia de antecedentes con un único grado de referencia (una regla da una coincidencia por atributo); el consecuente puede ser una distribución sobre varios grados y también puede conservar lo indeciso. Siga el [código fuente de brb_inference](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) para ver cómo se propagan respectivamente `unknown` y `unused`. Si se quieren aprender pesos a partir de muestras o generar reglas con distribución, continúe con los [artículos de entrenamiento de parámetros y reglas extendidas](papers.md#rule-papers).

Los ejemplos de este capítulo y el ajuste de 8.3.3 solo toman como dados externos los pesos de regla, los pesos de atributo y los coeficientes de fiabilidad (descuento); el original y trabajos posteriores permiten ajustar o estimar esos parámetros a partir de datos bajo restricciones, véanse los artículos de entrenamiento de parámetros y reglas extendidas. Queda otro punto sin tratar: aquí los atributos son paralelos, mientras que en una evaluación real la salida de un atributo suele ser la entrada del siguiente; cuando crece el número de variables, las combinaciones de elementos focales que debe enumerar la tabla de masas conjunta crecen exponencialmente con el número de variables. La unidad 9 trata ese encadenamiento.

## 8.4　Recursos relacionados {#resources}

Los ejemplos de este capítulo solo tienen dos o tres atributos y unas pocas reglas; cuando la escala crece hay que cambiar de implementación y revisar con una referencia externa. La [lección 3 de BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) presenta la combinación de funciones de creencia. Use como contraste las dos evaluaciones completas de este capítulo: fije primero pesos y fiabilidades en 1 y luego reduzca un solo peso.

## 8.5　Referencias {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[Unidad siguiente　Propagación multivariable y predicción de estados](networks.md) · [Ruta de aprendizaje](index.md)
