---
title: Aprendizaje profundo evidencial (Evidential Deep Learning) y estimación de la incertidumbre
description: Si dos clasificadores dan las mismas probabilidades, ¿cómo saber cuál tiene evidencia más sólida? Use DSTZ para construir distribuciones de Dirichlet a partir de salidas de redes y comparar funciones de pérdida EDL, fusión multivista y regresión evidencial.
image: assets/dirichlet.png
---

# 11　Aprendizaje profundo evidencial

!!! abstract "Puntos clave del capítulo"
    - **Problema**: softmax solo está determinado por las diferencias por pares; un mismo par `[0.5,0.5]` puede provenir de ignorancia total o de mucha evidencia, y el vector de probabilidades no tiene un lugar para la cantidad total de evidencia.
    - **Guía**: para conservar un total por clase, ¿qué activación no negativa debe sustituir a softmax en la capa final? ¿Cómo obtener de salidas no negativas un apoyo por clase, una masa indecisa y una concentración total? Tras entrenar con una pérdida distinta, ¿la misma media predictiva preferirá una concentración mayor o menor?
    - **Método**: dar a cada clase una evidencia no negativa $e_k$, tomar $\alpha_k=e_k+1$ y $S=\sum_k\alpha_k$; entonces $b_k=e_k/S$ y $u=K/S$, donde $K$ es el número de clases.
    - **Límites**: tratar las salidas no negativas como parámetros de Dirichlet es una elección de modelado; cuán grandes deben ser $e_k$ lo decide el objetivo de entrenamiento y un cambio de pérdida cambia la calibración.

**Estructura del capítulo**

```mermaid
mindmap
  root((Aprendizaje profundo evidencial e incertidumbre))
    11.1 Distribución de Dirichlet
      Salidas no negativas y asignación de masa
    11.2 Pérdida y calibración
      Error cuadrático
      Ordenación y calibración
    11.3-11.5 Fusión
      Conjunción de dos reconocedores
      Aumento de evidencia con dos vistas
      Cambiar la regla cambia el destino del conflicto
    11.6 Elementos focales representables
      Límites de singulares y del conjunto completo
      Elementos focales de conjunto
    11.7 Dos varianzas en la regresión
      Ruido de observación y varianza de la media
```

### Revisión previa

Hasta la unidad 10, la evidencia se escribía como tabla de masas, con la masa colgada de conjuntos candidatos (elementos focales), y las operaciones se hacían sobre la tabla. La unidad 10 convierte por $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ la distancia del punto de consulta $x$ a los prototipos (puntos representativos) $v_i$ en apoyo, donde $\alpha_i$ es el apoyo máximo y $\gamma_i$ es la intensidad de decaimiento por distancia; cada clase $k$ recibe $s_i u_{ik}$ según la pertenencia $u_{ik}$ del prototipo a ella, y el resto $1-s_i$ queda para el conjunto completo. Cuando el punto de consulta está en 1, el punto medio entre 0 y 2, los dos prototipos dan 0.5 a su propia clase y dejan 0.5 al conjunto completo; al intersectar por pares y descartar el conjunto vacío como en la unidad 4, A, B y el conjunto completo reciben $0.25/0.75=1/3$ cada uno. La unidad 5 coloca la masa de intersecciones vacías en el conjunto vacío, el conjunto completo, la unión o la reparte en proporción entre ambos lados; el BetP de la unidad 6 reparte después la masa de cada elemento focal no vacío entre sus átomos (resultados individuales) y normaliza por el total no vacío, como añadir la mitad de 0.40 a 0.42 para obtener 0.62.

Estas lecturas presuponen una tabla de masas ya escrita sobre un marco fijo; el apoyo de la unidad 10 lo da directamente una función de distancia y cada parámetro corresponde a una cantidad identificable. La salida de la capa final de una red, en cambio, es un vector de probabilidades softmax cuyos componentes suman 1; el mismo par `[0.5,0.5]` puede provenir de ignorancia total o de mucha evidencia, el vector no tiene un lugar para la cantidad total de evidencia y, cuando dos redes dan cada una un vector de probabilidades, no hay una operación de conjunción ya lista.

### Limitaciones anteriores

- **Solo responde de forma relativa respecto a las clases**: softmax emite solo proporciones relativas, sin un término total, así que no distingue la ignorancia total de mucha evidencia (los dos casos pueden corresponder a $u=1$ y $u=0.1$).
- **La lectura de la unidad 10 depende de prototipos**: la capa de prototipos produce apoyo a partir de posiciones y pertenencias de prototipos, y no puede usarse directamente en una red que solo emite probabilidades softmax.
- **Dos redes sin escala común**: cuando cada una de dos redes da un vector de probabilidades, `[0.5, 0.5]` no revela la fuerza de apoyo de cada una y no existe una operación de conjunción entre vectores de probabilidad; las secciones 11.3 y 11.4 leen cada informe como masa antes de fusionarlos.

### Ideas clave de esta unidad

- **Punto de partida**: la sección 11.1 elimina el softmax de la capa final en favor de una activación no negativa, emite un número no negativo $e_k$ por clase y toma $\alpha_k=e_k+1$ y $S=\sum_k\alpha_k$ como parámetros de Dirichlet.
- **Tres cantidades de un mismo conjunto de salidas**: $b_k=e_k/S$ registra el apoyo relativo, $u=K/S$ registra lo que aún no se ha comprometido y $S$ registra el total.
- **Reparto uniforme entre clases**: con tasa base uniforme y concentración inicial 1, repartir por igual la masa del conjunto completo da la media de Dirichlet: $b_k+u/K=(e_k+1)/S$.
- **Lectura término a término**: $b_k$ y $u$ se escriben directamente en Bel/Pl, las reglas de conjunción se aplican como de costumbre y la masa de conflicto también se puede calcular.
- **Cambiar la escala no basta**: softmax descarta la escala donde vive el total, y una transformación que solo depende de diferencias por pares no puede recuperarla.

!!! important "Fórmulas centrales"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### Límites y coste

- **Pérdida de dos conjuntos de evidencia**: la sección 11.2 calcula la pérdida de error cuadrático para las dos salidas de evidencia $(0,0)$ y $(9,9)$ (ambas con probabilidad predicha `[0.5,0.5]`), y obtiene 0.6667 y 0.5238 respectivamente.
- **Si un $u$ menor es más fiable está por verificar**: si un $u$ menor es más fiable debe comprobarse por separado en un conjunto de retención mediante ordenación y calibración (sección 11.2).
- **Preferencia del error cuadrático**: con la misma media, la pérdida de error cuadrático premia una concentración mayor; la regularización del entrenamiento, la función de activación de evidencia y el desplazamiento del conjunto de prueba pueden afectar el $u$ observado (sección 11.2).
- **Alcance y entrenamiento**: cuando la cabeza de clasificación solo acepta singulares y el conjunto completo, no puede asignar masa directamente a $\{甲,乙\}$; si se exige conservar las mismas probabilidades predictivas, la masa solo puede repartirse de nuevo entre singulares, con lo que se estrechan los límites superior e inferior de los singulares (sección 11.6); cuando el extractor de características es compartido, el aumento necesita respaldo en los datos (sección 11.4).

!!! warning "Errores frecuentes"
    Un mismo par `[0.5,0.5]` puede venir de $u=1$ o de $u=0.1$; antes de ordenar por $u$ para pedir revisión, confirme primero que la tasa de error en un conjunto de retención varía de verdad con $u$.

## 11.1　De las salidas no negativas a la distribución de Dirichlet {#dirichlet}

Como el vector de probabilidades no tiene total, la capa final elimina softmax y usa una activación no negativa como ReLU o Softplus, que emite un número no negativo por clase. En el modelo de clasificación de Sensoy et al., la red emite un número no negativo $e_k$ para cada una de las $K$ clases. Aquí $K$ denota el número de clases. Con tasa base uniforme y concentración inicial unitaria, el parámetro de Dirichlet de cada clase es $\alpha_k=e_k+1$ y la concentración total es $S=\sum_k\alpha_k$. La distribución de Dirichlet describe una distribución sobre el vector entero de probabilidades de clase. Su media es

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

Escribiendo la masa del singular como $b_k=e_k/S$ y la masa del conjunto completo como $u=K/S$, repartir por igual la masa del conjunto completo da exactamente la misma media.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

Las dos filas de evidencia de entrada son $(0,0)$ y $(9,9)$; al sumar la concentración inicial unitaria dan $(1,1)$ y $(10,10)$. Las concentraciones totales de las dos filas son 2 y 20, así que las masas del conjunto completo son $2/2=1$ y $2/20=0.1$. El vector de probabilidades de la primera fila se reparte de forma uniforme sobre el segmento de dos clases, y el de la segunda se concentra cerca del punto medio. Ambas dan un 50 % de probabilidad predicha a A. Si solo se obtiene una etiqueta de clase, al puntuar estas dos predicciones con la verosimilitud marginal $p(y\mid\alpha)=\alpha_y/S$ ambas obtienen $1/2$, la misma puntuación. Interpretar un $u$ menor como mayor fiabilidad requiere todavía una verificación independiente. [Sensoy, Kaplan y Kandemir 2018, ecuaciones (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) es uniforme. Beta(10, 10) se concentra alrededor de la misma media 0.5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

El eje horizontal representa la probabilidad que el modelo da a la clase A y el eje vertical la densidad de probabilidad. En clasificación binaria, la distribución marginal de la probabilidad de A es la distribución Beta de la figura.

### 11.1.1　Tasas base en la lógica subjetiva {#opinion}

Una opinión binaria escribe el apoyo, la oposición y lo indeciso como $(b,d,u)$, y los tres suman 1. Si la parte indecisa se reparte a A según la tasa base $a$, la probabilidad proyectada es $b+au$. Compare dos opiniones que, repartidas por igual, dan ambas 0.5 a A. Al subir la tasa base de A de 0.5 a 0.8, ¿cuál resulta más afectada? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

El cambio de la probabilidad proyectada es $(0.8-0.5)u$. Las partes indecisas de las dos opiniones son 1 y 0.1, así que los cambios son 0.3 y 0.03. Aquí se fija la opinión y solo se cambia la convención de proyección. El `edl.dirichlet` de arriba usa la concentración inicial uniforme de sumar 1 a cada clase ($\alpha_k=e_k+1$).

## 11.2　Qué ocurre al cambiar de pérdida {#loss}

La sección 11.1 lee $u$ como grado de evidencia insuficiente, pero cuán grande debe ser $e_k$ lo decide el objetivo de entrenamiento, y cambiar de pérdida cambia la calibración; por eso conviene comparar con otra función objetivo. Supongamos que la clase verdadera es A y el vector de etiquetas es $y=(1,0)$. Al tomar el error cuadrático esperado sobre la probabilidad predicha, cada clase aporta el cuadrado del sesgo de la media más la varianza de Dirichlet. Sea $\mu_k=\alpha_k/S$.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

El primer término de las dos predicciones es 0.5 y el segundo es $0.5/3$ y $0.5/21$, respectivamente. Aquí se usa `mse`, con la regularización KL desactivada.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

Con la misma media, este objetivo premia una concentración mayor. Qué regularización se añada al entrenar, cómo se elija la función de activación de evidencia y hacia dónde se desplace el conjunto de prueba pueden afectar el $u$ observado. Para comprobar si identifica errores, fije el conjunto de entrenamiento y el modelo, ordene por $u$ de menor a mayor, dibuje en el conjunto de retención la relación entre la proporción de muestras retenidas y la tasa de error, y compárela con ordenar por máxima probabilidad predicha de mayor a menor. La calibración de probabilidades exige revisar aparte la tasa de acierto dentro del mismo intervalo de probabilidad. [Análisis de Shen et al. sobre EDL](https://arxiv.org/abs/2402.06160) · [Análisis de Juergens et al. sobre pérdidas de segundo orden](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　Cómo dan dos reconocedores un único juicio {#classifiers}

Con la evidencia de un solo modelo lista, aún hay que unir dos informes en uno, y entre vectores de probabilidad no hay operación de conjunción. El [capítulo 27 de la antología](https://doi.org/10.1007/978-3-540-44792-4_27) trata la combinación de clasificadores en reconocimiento de caracteres. Supongamos que dos reconocedores leen el carácter A y representan sus dos informes con funciones de apoyo simples de grado 0.8 y 0.6. Si las fuentes son independientes, la masa que ambas conservan en el conjunto completo es $0.2\times0.4=0.08$. Las otras tres intersecciones son A, así que A recibe una masa de $1-0.08=0.92$.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

Si los dos reconocedores comparten el mismo resultado de preprocesamiento, una mancha podría hacer que ambos fallaran a la vez. Compare primero en muestras con manchas la frecuencia de error conjunta con el producto de las dos frecuencias de error, y después juzgue si la hipótesis de independencia es razonable. La sección siguiente usa un modelo multivista moderno para construir la masa directamente a partir de la cantidad de evidencia de cada vista.

## 11.4　Cómo se fusionan dos vistas {#tmc}

La intersección término a término también funciona, con el coste de que el número de pares crece como el producto de los elementos focales de ambos lados; con muchas clases hay que enumerarlos todos. Si se conservan los singulares y el conjunto completo, la evidencia fusionada se puede calcular directamente dentro de un tensor. Sean $e_k$ y $f_k$ las evidencias de la clase $k$ en las dos vistas. La masa de cada clase tras la conjunción proviene de tres términos: «clase con la misma clase», «clase con el conjunto completo» y «conjunto completo con clase». De $b_k=e_k/S$ y $u=K/S$ se deduce que la cantidad de evidencia se recupera de la razón de masas $K b_k/u$. Al dividir la suma de esos tres términos entre el producto de las dos masas del conjunto completo, los factores de normalización se cancelan. Multiplicando después por el número de clases se obtiene

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

Cuando las dos vistas apoyan respectivamente a A y B, los términos cruzados $e_k f_k/K$ de cada clase son cero y la evidencia fusionada es $(2,2)$. La última línea repite la entrada de la misma vista y la evidencia de A sube a $2+2+2\times2/2=6$. Si las dos vistas comparten el extractor de características, hay que comprobar si este aumento tiene respaldo en los datos. Puede usar la vista duplicada como control y comparar la ganancia que aporta una segunda vista real. [TMC de Han et al.](https://arxiv.org/abs/2102.02051) · [Datos de seis vistas y entrenamiento](../learning.md)

### 11.4.1　Qué se pierde al mirar solo el resultado fusionado durante el entrenamiento {#joint-loss}

Las dos opiniones anteriores apoyaban respectivamente a A y B. Al sumar 1 a los vectores de evidencia $[2,0]$ y $[0,2]$ de la sección anterior, los vectores de concentración de las dos vistas son $\alpha=[3,1]$ y $[1,3]$; al sumar 1 a la evidencia fusionada $[2,2]$ se obtiene $\alpha=[3,3]$. Supongamos que el valor verdadero es A y, siguiendo [Han et al., ecuaciones (8)–(11)](https://arxiv.org/abs/2102.02051v1), desactivemos temporalmente la regularización KL. La pérdida de cada opinión es $\psi(S)-\psi(\alpha_{\text{甲}})$. Con parámetros enteros positivos, usando $\psi(i+1)-\psi(i)=1/i$, basta sumar los recíprocos desde $\alpha_{\text{甲}}$ hasta $S-1$.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

Al mirar solo la pérdida fusionada de 0.7833 no se distingue qué vista dio la evidencia a la clase equivocada. El entrenamiento conjunto incluye las tres pérdidas y la segunda vista es la que más aporta. En el [ejemplo de entrenamiento multivista](../learning.md) se puede volver a activar la regularización KL con `multiview_loss`.

## 11.5　Si se cambia la regla de fusión, ¿cambia la probabilidad de clasificación? {#view-conflict}

Cambiar la regla de fusión cambia dónde cae la masa de conflicto, y la probabilidad de decisión tras repartir por igual el conjunto completo puede no reaccionar a ello. Volvamos a las dos vistas con opiniones opuestas. Cada vista da la mitad de su masa a la clase que apoya y deja la otra mitad en el conjunto completo. De las cuatro intersecciones por pares, una es vacía y la cantidad de conflicto es 0.25. Si se adopta la regla de Yager, que transfiere esa parte al conjunto completo, veamos la salida de los dos modelos.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

La regla de Dempster divide cada una de las tres masas no vacías entre 0.75, y la masa del conjunto completo es $0.25/0.75=1/3$. La regla de Yager suma el conflicto al conjunto completo, cuya masa es $0.25+0.25=0.5$. En los dos resultados las masas de A y B son simétricas y, tras repartir por igual la masa del conjunto completo, la probabilidad de decisión de A es 0.5 en ambos. Si el sistema pide revisión humana cuando la masa del conjunto completo supera 0.4, solo el segundo resultado entra en revisión. Este umbral es una hipótesis del ejercicio. Vuelva a las [reglas de combinación de la unidad 5](conflict.md) y averigüe adónde fue a parar el conflicto de 0.25 en cada caso.

## 11.6　En clasificación ternaria, ¿puede la red expresar sola «A o B»? {#power-set}

Con una evidencia por clase más el conjunto completo, los únicos lugares donde puede haber masa son los singulares y el conjunto completo; para dar «A o B» hay que permitir que el elemento focal no sea un singular. Tras añadir la tercera clase C, se quiere dar una masa de 0.6 a «A o B» y dejar el resto 0.4 en el conjunto completo. Si se cambia a una cabeza de clasificación que solo permite clases únicas y el conjunto completo, ¿se pueden conservar los límites inferior y superior originales manteniendo las probabilidades predictivas?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

El segundo reparte 0.6 por igual entre A y B y mantiene la masa del conjunto completo en 0.4. Al invertir la fórmula $e_k=K b_k/u$, la cantidad de evidencia de ambas clases es $3\times0.3/0.4=2.25$. La probabilidad de decisión de A sigue siendo $0.3+0.4/3\approx0.4333$, pero el límite inferior de A sube a 0.3 y el superior baja a $0.3+0.4=0.7$. Si se conservan los tres límites inferiores de los singulares del primer caso, las tres masas de los singulares del segundo deben ser todas cero; solo se podría dar 1 al conjunto completo, lo que empujaría la probabilidad predicha de C a un tercio. Esta contradicción proviene de los elementos focales que se permiten emitir. Con este ejemplo en mente, lea el Power-Set Network propuesto por Zhou et al. en BELIEF 2026, compruebe cómo los canales de clasificación se corresponden con elementos focales que pueden intersectarse y cómo valoran los autores el cribado de incertidumbre. [Resumen y texto original del artículo](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　Variante de regresión　¿Se puede descomponer una misma distribución predictiva en dos varianzas? {#regression}

La salida continua no tiene clases a las que asignar evidencia, y la varianza predictiva mezcla el ruido de observación con la incertidumbre de la media. En el modelo normal-inversa-gamma, los parámetros son, en orden, la posición $\gamma$, el peso de precisión de la media $\nu$, la forma $\alpha$ y la escala $\beta$. La distribución predictiva es una distribución t de Student con $2\alpha$ grados de libertad, posición $\gamma$ y cuadrado de escala $\beta(1+\nu)/(\nu\alpha)$. Se toma $\gamma=0,\alpha=2$ y se prueban dos pares distintos de $\nu,\beta$.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**Solución.** Los dos casos tienen 4 grados de libertad y cuadrado de escala 1. Para $d>2$ grados de libertad, la varianza de la distribución t de Student es el cuadrado de escala multiplicado por $d/(d-2)$, así que en este ejemplo la varianza total es 2 en ambos. Sin embargo, el reparto entre la varianza del ruido de los datos $\beta/(\alpha-1)$ y la varianza de la media $\beta/[\nu(\alpha-1)]$ es distinto. Los dos conjuntos de parámetros dan exactamente la misma distribución predictiva con descomposiciones diferentes, lo que muestra que ni la distribución predictiva ni la verosimilitud de una misma observación determinan por sí solas la descomposición de la varianza; se necesitan mediciones repetidas, cambiar el tamaño de la muestra de entrenamiento o hipótesis adicionales. Para comprobar la descomposición se puede medir repetidamente con la misma entrada y cambiar el número de muestras de entrenamiento para observar la respuesta de ambos términos. [Amini et al. 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　Si la distribución predictiva es la misma, ¿también lo es la pérdida de regresión? {#der-loss}

Con los dos conjuntos de parámetros anteriores, la densidad predictiva es la misma y la verosimilitud logarítmica negativa para la misma observación también lo es. [Amini et al., ecuaciones (8)–(10)](https://arxiv.org/abs/1910.02600v2) añaden además $\lambda |y-\gamma|(2\nu+\alpha)$. Tome $\lambda=1$ y compruebe si el término de regularización los distingue.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

Cuando la predicción acierta exactamente, las pérdidas de los dos conjuntos de parámetros son iguales. Con una desviación absoluta de 1, los términos de regularización son 4 y 8, y la pérdida total del segundo conjunto es mayor en 4. En el [ejemplo de entrenamiento de regresión](../learning.md) se puede usar `regression_loss` para comparar la pérdida total con coeficiente de regularización 0 y 1.

Desde el [uso de la salida de clasificación](../functions/edl.md#usage-dstz.edl.dirichlet) vaya a [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss) y [fuse_views](../../api/edl.md#dstz.edl.fuse_views). Durante el entrenamiento, conserve los tensores del backend. `to_evidence` convierte una sola muestra en números de punto flotante de Python y es adecuado para consultas tras la inferencia. Los dos términos de varianza correspondientes a los parámetros de regresión se pueden comprobar en [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction).

Dos costes: la escala de la evidencia la fija la pérdida, y $u$ debe comprobarse mediante ordenación y calibración en un conjunto de retención; cuando la cabeza de clasificación solo acepta singulares y el conjunto completo, no puede representar directamente «A o B» y, con las mismas probabilidades predictivas, los límites inferior y superior de los singulares se estrechan. El capítulo siguiente trata las medidas: cómo se combinan en un único número de incertidumbre la dispersión de la masa sobre las etiquetas de los elementos focales y el número de candidatos dentro de cada elemento focal.

## 11.8　Recursos relacionados {#resources}

Haga una comparación con la [distribución de Dirichlet de PyTorch](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet). Pase a `Dirichlet` un vector de concentración y diez veces ese vector, y compare la `mean` y la `variance` de los dos objetos. Con la misma media, ¿qué conjunto de muestras está más concentrado?

## 11.9　Referencias {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Siguiente unidad　Incertidumbre e información](information.md) · [Ruta de aprendizaje](index.md)
