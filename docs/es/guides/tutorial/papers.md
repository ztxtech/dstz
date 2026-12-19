# Elegir artículos según la pregunta

Empieza por elegir una pregunta de investigación y compara después las entradas, hipótesis y salidas de dos referencias. La segunda columna enumera las preguntas que hay que responder durante la lectura detenida; la tercera ofrece el ejercicio correspondiente o la entrada al texto original. Los títulos de libros y artículos se abrevian; el título completo y los datos de publicación están en las [referencias](#references) al final de la página. Los números de capítulo y de página de la antología se consultan en la [guía capítulo por capítulo](classics.md). Si buscas apuntes complementarios, actas de congresos u otras implementaciones, salta a [Cursos y software](#resources).

## Estación 1: probabilidades inferiores e inferencia estadística

| Referencia | Pregunta de lectura detenida | Comprobación práctica |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | ¿Cómo dan cotas de probabilidad las dos imágenes inversas, interior y exterior, de una aplicación multivaluada? | [Construir masa con cuatro registros](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | ¿Qué partes de la información muestral de la inferencia estadística se pueden combinar? | [Comparar dos condicionamientos](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | ¿Qué dependencias hay entre el soporte simple, los pesos, la suma ortogonal y el refinamiento del marco? | [Conjunción](combination.md) y [descomposición canónica](decomposition.md) |
| [Fagin y Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | ¿Por qué actualizar una a una las probabilidades compatibles conserva un intervalo más amplio? | [Calcular 0.4 y 0.7](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | ¿Cómo afectan el tamaño de la muestra y la fuerza de la previa al intervalo de predicción? | [Dejar sitio a los candidatos con conteo cero](possibility.md) |
| [Martin y Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | ¿Cómo restringe la validez del conjunto aleatorio predictivo el soporte de las afirmaciones falsas? | [Deducir una cobertura del 90% a partir de un Pl puntual](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | ¿Cómo llevar los requisitos de fiabilidad de la inferencia a la evaluación de acciones? | Calcula primero la [pérdida esperada en el peor caso de llevar paraguas](decisions.md) y consulta después en el texto original contra qué referencia evalúa la integral de Choquet las acciones |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | ¿Qué diferencia hay entre la posición de una función de creencia en el espacio de creencias y el conjunto de distribuciones que admite en el espacio de probabilidad? | [Enumerar los cuatro vértices del conjunto credal](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | ¿Qué regiones del plano de extremos corresponden a contención, intersección y cobertura? | [Integración sobre intervalos](continuous.md) |

**Ejemplo resuelto.** Sea un intervalo aleatorio cuyos extremos satisfacen $0\le l\le r\le1$, con densidad conjunta 2. Para que el intervalo quede completamente en la mitad izquierda se requiere $0\le l\le r\le1/2$; la región de integración es un triángulo de área $1/8$, con probabilidad $2\times1/8=1/4$. Para que el intervalo cubra el punto medio se requiere $0\le l\le1/2\le r\le1$; la región de integración es un rectángulo de área $1/4$, con probabilidad $2\times1/4=1/2$.

## Estación 2: creencia, posibilidad y acción

| Referencia | Pregunta de lectura detenida | Comprobación práctica |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | ¿Por qué una distribución de posibilidad evalúa las uniones con el máximo? | [Conjuntos anidados](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | ¿Cómo se convierte en elementos focales el soporte condicional de una observación bajo cada hipótesis? | [Construcción del producto de verosimilitudes](possibility.md) |
| [Smets y Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | ¿Cuándo se conserva la masa del conjunto vacío y cuándo se reparte entre los átomos de decisión? | [Dos niveles de juicio](decisions.md) |
| [Cobb y Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | ¿Cómo cambia las razones relativas normalizar el Pl puntual? | [Comparar dos transformaciones](decisions.md) |
| [Dubois, Prade y Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | Cuando una probabilidad puntual corresponde a varias masas, ¿cómo se elige una representación anidada? | [BetP inversa](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | ¿Cómo determinan conjuntamente la creencia, la masa no asignada y la tasa base la probabilidad esperada? | [Cambiar la tasa base](deep.md#opinion); para los operadores de opinión generales, consulta el texto original |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | ¿Qué criterios dan una acción única y cuáles solo eliminan acciones dominadas? | [Cambiar el costo del paraguas](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | ¿Cómo se distinguen la aleatoriedad y los límites conceptuales dentro de un mismo modelo? | [Maximizar primero o promediar primero](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | ¿Cómo cambia la altura de la intersección del producto la probabilidad de que se muestree un par de elementos focales? | [Calcular la altura de la intersección](possibility.md#random-fuzzy); para los tres esquemas de muestreo, consulta el texto original |

## Estación 3: conflicto, dependencia y cálculo

| Referencia | Pregunta de lectura detenida | Comprobación práctica |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, reimpresión](https://doi.org/10.1142/9789814261302_0033) | ¿Por qué un candidato que ambos lados apoyan apenas puede recibir toda la masa condicional? | [Un término compatible entre diez mil](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | Cuando el conflicto se asigna al conjunto completo, ¿cómo afecta el tamaño del marco a la respuesta? | [Introducir un tercer candidato](conflict.md) |
| [Dubois y Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | ¿Cómo hacer que los pares compatibles tomen la intersección y los pares en conflicto conserven una unión local? | [Comparar el destino del conflicto](conflict.md) |
| [Kennes y Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | ¿Cómo evitar una matriz de transformación explícita acumulando a lo largo de un bit? | [Multiplicación e inversión](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | ¿Por qué la conjunción multiplica sumas de superconjuntos y la disyunción multiplica sumas de subconjuntos? | [Recalcular la séptima columna de las dos matrices de la tabla 10 del manuscrito del autor](transforms.md#smets-table), y luego ver la [diagonalización de matrices](../matrix.md) |
| [Jousselme, Grenier y Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | ¿Cómo pueden ser más cercanos elementos focales distintos que se intersecan que los que son disjuntos? | [Comparar la razón de intersección sobre unión con la distancia](conflict.md#redistribution) |
| [Smarandache y Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | Para devolver el conflicto de cada par a ambos lados, ¿qué productos hay que conservar en el cálculo? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin y Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | En un conflicto multiorigen, ¿cuánto corresponde a cada origen? | [PCR6 con varios orígenes pasados a la vez](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | ¿Qué situaciones se confunden si solo se examina la masa del conjunto vacío? | [Dos informes idénticos](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | Tras observar conflicto, ¿qué hipótesis de modelado merece volver a examinarse? | [Revisar las fuentes](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | ¿Qué tipo de descomposición permite que la información solapada actúe una sola vez? | [Descomposición multifactor y conjunción prudente](decomposition.md) |
| [Cheng y Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | ¿Cuántas contribuciones de fase de átomos contiene un punto de frecuencia? | [Puntos de frecuencia complejos e inversión](spectral.md#fourier) |
| [Cheng y Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | ¿Por qué pueden provenir valores espectrales negativos de masas no negativas? | [Rellenar a mano una tabla de signos de cuatro filas](spectral.md) |
| [Landes y Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | ¿Cuándo dan evaluaciones distintas aumentar el soporte de una hipótesis y estrechar un intervalo de probabilidad? | [Comparar un radar independiente con un informe reenviado](lab.md); para los contraejemplos de las dos proposiciones, consulta el texto original |
| [Pichon, Landes y Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | Con un modelo evidencial, ¿cómo se representa una fuente parcialmente fiable? ¿Qué hipótesis cambia la conclusión? | Lee junto con la entrada anterior y calcula primero el [descuento por fiabilidad](conflict.md) |
| [Dezert y Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | Si las proposiciones originales permiten solapamiento, ¿qué intersecciones pueden seguir siendo no vacías? ¿Cuáles quedan excluidas por las restricciones? | [Enumerar los estados de empaquetado para comparar](conflict.md#overlap); para la construcción del hiperconjunto de potencias, consulta el texto original |
| [Shenoy y Shafer · Axioms for Probability and Belief-Function Propagation, edición de la antología](https://doi.org/10.1007/978-3-540-44792-4_20) | ¿Qué propiedades distributivas debe cumplir el cálculo local? | [Eliminación de variables](networks.md) |
| [Sangalli, Krak y de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | ¿Cuánto más ancho es el intervalo conservador obtenido al propagar Bel y Pl respecto de las probabilidades compatibles de la enumeración directa de la red? | [Cadena de tres variables](networks.md); para los algoritmos aproximados de redes credales, consulta el texto original |

## Estación 4: juicio multiatributo y representaciones extendidas {#rule-papers}

| Referencia | Pregunta de lectura detenida | Comprobación práctica |
| --- | --- | --- |
| [Yang et al. 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | ¿Qué determina el grado de activación de una regla y qué determina su consecuente? | [Emparejamiento, activación y síntesis en una base de reglas de creencia](reasoning.md#brb) |
| [Yang et al. 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | ¿Cómo se estiman a partir de muestras de entrenamiento los pesos de las reglas, los pesos de los atributos y las creencias del consecuente? | [Inferir el consecuente a partir de puntuaciones de pedidos](reasoning.md#training) |
| [Zhou et al. 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | Cuando llega una muestra nueva, ¿conviene añadir una regla o ajustar una antigua? | [Efecto de añadir una regla dos veces](reasoning.md#online) |
| [Chang et al. 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | ¿Qué antecedentes y reglas conviene conservar? | [Poner a cero el peso de un atributo](reasoning.md#activation); para la búsqueda de estructura, consulta el texto original |
| [Liu et al. 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | ¿Cómo puede una sola regla conservar la incertidumbre de la propia entrada? | [Antecedentes de BRB tradicional y EBRB](reasoning.md#extended) |
| [Yang y Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | ¿Dónde entran, respectivamente, la importancia y la fiabilidad? | [Calcular a mano un caso especial de dos fuentes](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | ¿Cómo se expresa que una respuesta fuera del marco puede seguir siendo posible? | [Dos orígenes de la misma tabla](conflict.md#open-world); para la combinación generalizada, consulta el texto original |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | Con masa compleja, ¿cómo se definen magnitud, fase y conflicto? | [Comparar el orden de la suma y el módulo](conflict.md#complex); para la combinación compleja, consulta el texto original |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | Cuando solo se asigna el ochenta por ciento del soporte, ¿qué información borra la normalización? | [Recalcular la representación integral de la ecuación (17)](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | ¿Qué lado decide el orden que conserva la intersección? | [Intercambiar las entradas izquierda y derecha](graphset.md) |
| [Wang, Li y Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | ¿Cómo produce el conflicto de orden varios resultados candidatos? | [Dos clasificaciones invertidas](ranking.md) |
| [Cheng et al. 2026 · Adjacency Matrix Encoding for Random Permutation Sets](https://doi.org/10.1016/j.cja.2026.104569) | ¿Cómo obtener una clasificación a partir de puntuaciones repetidas y asignar después masa a los candidatos? | [Codificación de adyacencia y clasificación](ranking.md) |
| [Zhan, Li y Deng 2024 · Random Graph Set, preprint v2](https://arxiv.org/abs/2402.13058v2) | ¿Qué propiedades pertenecen a las operaciones genéricas de patrones y cuáles dependen del operador de grafos elegido? | [Aristas directas y proyección](graphset.md) y [aristas no observadas](graphset.md#partial-graphs) |

## Estación 5: cantidad de información y conteo estructural

| Referencia | Pregunta de lectura detenida | Comprobación práctica |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | ¿Los valores de una variable aleatoria son átomos, elementos focales o estados internos? | [Comparar los dos problemas de muestreo](information.md) |
| [Dubois y Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | ¿Por qué la cardinalidad logarítmica media cuantifica la no especificidad? | [Medida de Hartley ponderada](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | ¿Por qué un elemento focal de tamaño dos corresponde a tres estados internos no vacíos? | [Tomar el máximo de dos átomos](information.md) |
| [Chen y Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | ¿Cómo crecen los estados internos cuando se cuentan eventos ordenados? | [Entropía de permutaciones](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng y Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | ¿Por qué los eventos de distinta longitud reciben masas distintas en la distribución óptima? | Compara la [ecuación (19) del preprint](https://arxiv.org/abs/2203.11941v1) con la [distribución de máxima entropía](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) e intenta [quitar el orden](information.md#forget-order) |
| [Zhan et al. 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | ¿Qué medida cambia cuando cambia la regla de generación de eventos internos? | [Deducir el número de estados y la cota superior de la entropía](information.md#maximum); para la dimensión de información, consulta el texto original |
| [Zhan, He y Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | ¿Cómo se corresponden la selección de subconjuntos en dos niveles con tres estados de codificación? | [Dos tablas de verdad](patterns.md#truth) |

## Estación 6: de los vecinos más cercanos a las redes neuronales

| Referencia | Pregunta de lectura detenida | Comprobación práctica |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | A medida que se aleja un vecino con etiqueta conocida, ¿qué parte de la masa aumenta? | [Mover el punto de consulta](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | ¿Qué controlan, respectivamente, la posición del prototipo, la fiabilidad y la pertenencia? | [Capa de masas de prototipos](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux y Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | Si solo se dispone de distancias entre pares de objetos, ¿cómo aprender una partición en conjuntos? | Consulta el texto original y compáralo con los requisitos de entrada de ECM |
| [Masson y Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | ¿Cómo compiten los costos de los conglomerados compuestos y de los valores atípicos? | [Muestra del punto medio](learning.md) |
| [Sensoy et al. 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | ¿Puede una misma media predictiva provenir de concentraciones totales distintas? | [Pérdida de clasificación](deep.md) |
| [Amini et al. 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | ¿La densidad predictiva determina de forma única las dos varianzas? | [Fijar la distribución t de Student](deep.md) |
| [Tong, Xu y Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | ¿Cómo se pasan las características neuronales a la capa de prototipos y qué acepta la capa de decisión? | [Dimensiones de la salida de prototipos](learning.md) |
| [Han et al. 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | ¿Cómo simplifica la combinación la razón entre la masa de una sola clase y la masa del conjunto completo? | [Entrenamiento con seis vistas](../learning.md) y [partición de datos](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | ¿Cómo aprender la aplicación a objetos nuevos a partir de las relaciones por pares entre los objetos de entrenamiento? | Consulta el texto original y compáralo con el [agrupamiento](learning.md) |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | ¿Cómo describe un número difuso aleatorio a la vez la posición central y la difusividad? | Consulta el texto original y compáralo con el [modelo normal-inverso-gamma](deep.md) |
| [Shen et al. 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | Al aumentar los datos, ¿cambia como se espera la cantidad usada como incertidumbre de segundo orden? | [Misma media, distinta concentración](deep.md) |
| [Juergens et al. 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | ¿Las soluciones de distintas pérdidas de segundo orden quedan determinadas de forma única? | Consulta el texto original y compáralo con la [descomposición de la varianza predictiva](deep.md) |
| [Zhou et al., BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | Si los canales de clasificación son mutuamente excluyentes, ¿cómo produce la red elementos focales que pueden solaparse? | [Elementos focales compuestos en la clasificación de tres clases](deep.md#power-set); para el entrenamiento de Power-Set Network, consulta el texto original |

## Cursos, actas y software {#resources}

La Sociedad de Funciones de Creencia y Aplicaciones (BFAS) publicó las diapositivas de las 11 lecciones de la escuela BFTA 2025 celebrada en Granada. Elige una lección en el [programa](https://www.bfasociety.org/BFTA2025/index.html#programme) y descarga su PDF. Los ejercicios de la tabla usan DSTZ; hazlos primero y compáralos después con las definiciones de las diapositivas.

| ¿Qué quieres profundizar? | Lección correspondiente | Ejercicio para traer de vuelta |
| --- | --- | --- |
| De una evidencia a varias evidencias | Lección 1: Fundamentos; Lección 2: Inconsistencia; Lección 3: Combinación | ¿Por qué la distancia entre [informes idénticos](conflict.md) es cero, mientras que su conflicto conjuntivo es 0.5? |
| Cómo evitar la enumeración exhaustiva | Lección 4: Modelos gráficos; Lección 10: Aproximación | En la [cadena de tres variables](networks.md), ¿qué paso se puede eliminar de forma exacta? ¿Por qué el [muestreo con alto conflicto](sampling.md) puede omitir todos los pares compatibles? |
| El significado estadístico de las cotas superior e inferior | Lección 5: Inferencia estadística; Lección 6: Probabilidades imprecisas | Usa los [dos condicionamientos](conditioning.md) para mostrar cómo un mensaje nuevo cambia las proporciones muestrales |
| Cuando la propia descripción es difusa | Lección 7: Conjuntos aleatorios y conjuntos difusos aleatorios; Lección 9: Teoría de la evidencia generalizada | [Intercambia el máximo y el promedio](possibility.md#random-fuzzy) y escribe la información conjunta que se pierde |
| Entrenar y elegir acciones | Lección 8: Toma de decisiones; Lección 11: Aprendizaje automático evidencial | [Fija las probabilidades de clase](deep.md#view-conflict), luego varía la regla de combinación y el umbral de revisión manual |

**Seguir artículos nuevos.** Entra en las actas desde las [conferencias pasadas de BFAS](https://www.bfasociety.org/#conferences). Las [actas de BELIEF 2026](https://doi.org/10.1007/978-3-032-41960-6) en Nankín reúnen 39 artículos. Tres entradas de la tabla anterior se marcan por edición del congreso; los capítulos se publicaron en línea en octubre de 2026 y el año de copyright del volumen es 2027. Al leerlas junto con la [conferencia ISIPTA 2025 sobre probabilidades imprecisas](https://proceedings.mlr.press/v290/), comprueba primero cómo define cada lado la «independencia de fuentes» y la «fiabilidad».

**Calcular el mismo número dos veces.** El [directorio de software de la sociedad](https://www.bfasociety.org/#software) incluye herramientas como TBM, iBelief, pyds y evclust. Toma los dos mensajes originales del [experimento integral](lab.md): obtén primero la masa del conjunto vacío $K=0.18$ en DSTZ y busca después `conflict` en el [código fuente de pyds](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py). Esa función devuelve el peso de conflicto $w=-\ln(1-K)$, que aquí es aproximadamente 0.19845. Puedes recuperar la masa del conjunto vacío con $1-\exp(-w)$. Si quieres hacer tus propios experimentos, elige un problema en los [conjuntos de datos de la sociedad](https://www.bfasociety.org/#datasets) o reutiliza la partición de datos del [experimento de seis vistas](../learning.md).

## Ampliar el tutorial con un artículo {#extend}

Al leer un artículo nuevo, compara primero su pregunta de investigación con los [experimentos de rama](index.md#branches) existentes. Por ejemplo, si se escriben AB y BA como conjuntos, los dos registros resultan idénticos. Para estudiar cómo cambia el orden el soporte, parte de este par de registros y calcula por separado el [soporte para miembros idénticos y el soporte para orden compatible](ranking.md). Si la diferencia entre ambos soportes se debe al orden, conserva las permutaciones originales en el experimento.

Empieza por una entrada que puedas calcular a mano. Indica con claridad el marco, las métricas, la ubicación de las fórmulas, la versión y la salida que hay que comprobar en el texto original. Da un método de comparación con la misma entrada y cambia después una condición para que ambos métodos den respuestas distintas. Por ejemplo, con solo dos átomos mutuamente excluyentes, una unión local puede coincidir con el conjunto completo. Añade un tercer átomo para poder verificar fácilmente la diferencia entre Yager y Dubois–Prade.

Para implementaciones existentes, sigue la [guía de uso de funciones](../functions/index.md) hasta la [API y el código fuente](../../api/index.md). Antes de validar entre bibliotecas, consulta las [diferencias de entrada y normalización](../coverage.md). Para métodos aún no implementados, la [entrada de reproducción de artículos](../paper.md) permite aportar el trabajo original y los resultados esperados; los parches candidatos deben superar igualmente la [revisión frente al texto original y la verificación numérica](../../development/paper.md).

## Referencias {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Ruta de aprendizaje](index.md) · [Linaje de investigación](traditions.md) · [Guía capítulo por capítulo de la antología clásica](classics.md)
