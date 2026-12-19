# Guía de lectura capítulo por capítulo de la colección clásica

*Classic Works of the Dempster-Shafer Theory of Belief Functions*, publicado por Springer en 2008, reúne una introducción y 29 artículos seleccionados. El catálogo de la editorial cuenta como editores a Roland R. Yager y Liping Liu, mientras que la línea de autores de los capítulos 1, 11 y 24 usa Ronald R. Yager. Para buscar artículos individuales puedes usar la firma que aparece en el capítulo. [Catálogo de la editorial](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Firma de la introducción](https://doi.org/10.1007/978-3-540-44792-4_1)

Para una primera lectura puedes seguir el orden de los capítulos 3, 5, 14, 25, 28 y 29. Toma como ejemplo los [registros de la estación meteorológica](bounds.md) y, al leer cada capítulo, anota los objetos que trata, las hipótesis que introduce y los resultados que calcula. Por ejemplo, en el registro el 40 % no permite distinguir entre lluvia y despejado. Al estudiar la representación, explica a qué conjunto pertenece esa masa. Al estudiar la decisión, explica cómo se usa para calcular la pérdida esperada de una acción. Lee el capítulo 1 al final para reconstruir las conexiones históricas entre estas preguntas.

La tabla siguiente sigue los números de capítulo y las páginas de la colección. Los enlaces llevan a cada capítulo y los títulos breves indican un ángulo de lectura. Para las publicaciones originales y la investigación posterior, consulta la [bibliografía por temas](papers.md). Los ejemplos de los ejercicios fueron diseñados aparte para este tutorial. Al estudiar la descomposición de funciones de creencia, puedes usar primero el [ejercicio de conflicto interno](decomposition.md#internal) del capítulo 15 para distinguir la masa de conflicto del peso de conflicto, y luego volver a la [descomposición canónica](decomposition.md) para revisar los factores antes y después de la normalización.

## Probabilidad, conjuntos aleatorios y funciones de creencia

| Capítulo y páginas | Autores y título breve | Qué preguntarse al leer | Ejercicio relacionado |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager — Introducción | ¿Por qué los editores reunieron la inferencia estadística, la inteligencia artificial y la decisión en un mismo libro? | [Dos probabilidades puntuales idénticas](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster — Inferencia posterior a partir de muestras | ¿Qué restricciones aportan las muestras y qué decisiones quedan en manos de quien infiere? | [Inferir parámetros a partir de observaciones](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster — Aplicaciones multivaluadas | ¿Qué dos eventos del espacio de probabilidad original inducen, respectivamente, la cota inferior y la superior? | [Tres tipos de registros](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster — Generalización de la inferencia bayesiana | Cuando toda la masa se concentra en puntos únicos, ¿por qué se recupera una probabilidad aditiva? | [Prior y dos observaciones](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen — Conjuntos aleatorios | ¿La aleatoriedad está en el conjunto o en algún punto dentro del conjunto? | [Probabilidades compatibles](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer — Bernoulli y Lambert | ¿Por qué las primeras preguntas sobre el soporte llevaron a la aditividad? | [Saber una disyunción y saber por separado](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer — Asignación de probabilidad | ¿Cómo se rastrea hasta su evidencia el soporte de un evento? | [Masa y creencia](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett — Métodos de cálculo | ¿Qué estructura de la evidencia permite enumerar menos conjuntos? | [Acumulación a lo largo de cadenas de ancestros](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer — Construir probabilidad | Para la misma información, ¿qué juicios exige cada construcción de un modelo de probabilidad distinto? | [Tres construcciones con la misma verosimilitud](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer — Modelos paramétricos | Dado un modelo de observación, ¿cómo se representa el soporte de los parámetros? | [Modelo paramétrico de una máquina](inference.md) |

**Discusión en grupo.** Reúne registros de observación con números de instrumento en una tabla de masas. Calcula Bel y Pl por separado a partir de los registros originales y de la tabla de masas, y compara ambos resultados. Si dos observaciones provienen del mismo instrumento, ¿qué campos permiten todavía identificar su origen después de agregarlas? Explica qué información debe conservarse antes de la fusión.

## Cálculo, conflicto y representación del conocimiento

| Capítulo y páginas | Autores y título breve | Qué preguntarse al leer | Ejercicio relacionado |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager — Entropía y especificidad | Cuando el soporte se concentra en un conjunto grande, ¿qué tipo de incertidumbre permanece? | [Dos ordenaciones de entropía](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe — Espacios jerárquicos de hipótesis | Si solo se admiten los nodos de un árbol, ¿la intersección sigue cayendo en el árbol? | [Árbol de hipótesis cerrado bajo intersección](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky — Lenguajes y diseños de juicio | ¿Cambiar la forma de preguntar a los expertos produce respuestas con la misma granularidad? | [Cuestionario que solo admite una estación](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade — Perspectiva conjuntista | ¿Qué relaciones entre conjuntos hacen que un contorno de puntos únicos baste para describir un evento conjunto? | [Tres contornos idénticos](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang — Pesos de evidencia y conflicto interno | ¿En qué se distinguen el conflicto dentro de una función de soporte y la discrepancia entre dos fuentes? | [Calcular el peso de conflicto interno a partir de dos soportes simples](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat — Sistemas de razonamiento evidencial | Al registrar por separado fuentes, hipótesis y relaciones, ¿qué errores resultan más fáciles de localizar? | [Rastrear un albarán de recepción](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini — Lógica epistémica | ¿Qué diferencia hay entre «saber A o B» y «saber A, o saber B»? | [Alcance de un operador de conocimiento](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan — Combinar evidencia jerárquica | ¿Cómo reducen las restricciones de árbol los resultados intermedios que hay que conservar? | [Conjunción exacta en árboles y contraejemplo entre regiones](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray — Inversión de Möbius | ¿Bajo qué condiciones una tabla monótona de cotas inferiores puede invertirse en masas no negativas? | [Contraejemplo de masa negativa](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer — Axiomas de propagación | ¿Qué condiciones algebraicas hacen equivalentes eliminar primero en local y proyectar al final? | [Inferencia con tres variables](networks.md) |

**Discusión en grupo.** Dibuja un ejemplo pequeño para las «hipótesis jerárquicas» de los capítulos 12 y 18 y para los «factores locales que comparten variables» del capítulo 20. Después compara los [conjuntos de grafos aleatorios](graphset.md). ¿Los nodos del grafo representan hipótesis, variables o entidades observadas?

## Extensiones, decisión y aprendizaje a partir de datos

| Capítulo y páginas | Autores y título breve | Qué preguntarse al leer | Ejercicio relacionado |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen — Elementos focales difusos | ¿Qué describen, respectivamente, la pertenencia de «la temperatura es alta» y la masa de la fuente de observación? | [Difuso y aleatorio](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray — Actualización bayesiana | ¿Qué rango se obtiene al actualizar una por una las probabilidades compatibles? | [Filtrar muestras entregadas](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer — Riesgo de auditoría | Si dos informes comparten un registro anterior, ¿dónde debe marcarse? | [Cálculo de riesgo de dos comprobantes](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager — Decisión bajo incertidumbre | ¿Cómo cambia la elección la actitud del decisor ante el peor caso? | [Coste del paraguas](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets — Disyunción y Bayes generalizado | Dadas las probabilidades de observación bajo cada hipótesis, ¿qué tipo de evento origina el término del conjunto vacío? | [Disyunción y conjunción](combination.md#_1) · [Seleccionados y no seleccionados](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney — Modelos de indicios | ¿Cómo restringe un mundo hipotético probabilístico las respuestas posibles? | [Estado del equipo y respuestas compatibles](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova — Varios clasificadores de red | ¿Qué paso interpreta las salidas de la red como evidencia combinable? | [Combinación de reconocedores de caracteres y lectura conjunta con enfoques multivista modernos](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes — Modelo de creencia transferible | ¿En qué nivel se conserva el conjunto vacío y en qué nivel empieza a valorarse la acción? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux — Clasificación por vecinos más cercanos | ¿Qué parte de la masa cambia con la distancia entre un vecino y la muestra por clasificar? | [Elegir vecinos según el punto de consulta](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster — Inferencia estadística logicista | Volviendo al capítulo 2, ¿qué papel cumplen las muestras, las incógnitas y las restricciones lógicas? | [Muestras, números aleatorios auxiliares y restricciones lógicas](inference.md) |

**Lectura entre épocas.** Después de los capítulos 27 y 29, compara las [redes de prototipos](learning.md) y la [clasificación con Dirichlet](deep.md) en cuanto a señal de entrenamiento, forma de la salida, objeto de asignación de masa e hipótesis combinadas. Para comparar el rendimiento de clasificación, usa la misma partición de datos, las mismas definiciones de clase y la misma métrica de evaluación. Conserva la representación de salida original de cada método y explica cómo se obtiene de ella la predicción de clase.

## Recursos relacionados {#resources}

El [curso público de la sociedad](papers.md#resources) presenta los temas y ejercicios correspondientes a cada lección. Al llegar a los axiomas de propagación del capítulo 20, puedes dibujar primero la cadena de tres variables con el modelo gráfico de la lección 4 y luego volver al libro para identificar las condiciones de las que depende la eliminación.

## Referencias (References) {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Bibliografía por temas](papers.md) · [Linaje de investigación](traditions.md) · [Ruta de aprendizaje](index.md)
