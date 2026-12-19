# 18　Cálculo aproximado y muestreo de alto conflicto

!!! abstract "Aspectos clave del capítulo"
    - **Pregunta**: Cuando cada lado tiene diez mil elementos focales y los pares suman unos cien millones, ¿se puede estimar el resultado de la conjunción mediante muestreo con una precisión dada?
    - **Preguntas guía**: Cuando cien millones de pares no se pueden recorrer uno a uno, ¿cómo se estima la masa de cada intersección con frecuencias de intersección? Si cien extracciones no encuentran ni un par compatible, ¿se puede concluir que hay conflicto total? Cuando los pares compatibles son raros o solo se conocen las probabilidades de inclusión, ¿cómo cambiar el muestreo para que las muestras no caigan en el conjunto vacío?
    - **Método**: Ambos lados extraen elementos focales de forma independiente según la masa y se acumulan las frecuencias de intersección; cuando el conflicto es raro se fija primero un lado y se extrae del lado compatible.
    - **Límites**: El tamaño de muestra y la semilla deben informarse con la conclusión; cuando $K$ se acerca a 1, que la intersección sea no vacía se vuelve un evento raro.

**Estructura del capítulo**

```mermaid
mindmap
  root((Cálculo aproximado y muestreo de alto conflicto))
    18.1 Estimación por frecuencia de intersección
      Extracción independiente de ambos lados
      Variable indicadora de conjunto vacío
    18.2 Alto conflicto y muestreo condicional
      Cien extracciones todas con conflicto
      Muestrear por probabilidad condicional y multiplicar el peso
    18.3 Probabilidad de inclusión
      Genera por defecto conjuntos no vacíos
    Límites
      Tamaño de muestra y semilla informados con la conclusión
      Solo se aplica a elementos focales numerables
```

### Repaso de lo anterior

La unidad 4 combinó dos informes por intersección: cada par de elementos focales se multiplica y se agrupa por intersección, la parte con intersección vacía se registra como $K$ y los términos no vacíos se dividen por $1-K$ bajo compatibilidad; el radar da lluvia 0.6 y conjunto completo 0.4, la estación terrestre da despejado 0.3 y conjunto completo 0.7, y los cuatro productos dan conjunto vacío 0.18, lluvia 0.42, despejado 0.12 y conjunto completo 0.28. La unidad 14 usó una tabla de cuatro celdas con A 0.6 y conjunto completo 0.4 por un lado, y B 0.5 y conjunto completo 0.5 por el otro, y obtuvo conjunto vacío 0.3, A 0.3, B 0.2 y conjunto completo 0.2, extrayendo además sus respectivos factores normalizadores. La unidad 17, cuando la familia permitida forma un árbol, convierte el emparejamiento en acumulaciones nodo a nodo mediante cadenas de ancestros, pero exige que el informe caiga en nodos y que la estructura sea cerrada; cuando la estructura no se cumple o hay demasiados elementos focales, todavía hace falta muestrear.

Estos cálculos exigen revisar por pares los elementos focales de ambos lados: diez mil elementos focales emparejados dos a dos son unos cien millones de pares, y recorrerlos por pares no deja margen para omitir nada; $m_{\cap}(S)$ se obtiene sumando la contribución de cada par cuya intersección es $S$, y la masa de conflicto $K$ solo proviene de los pares con intersección vacía, así que saltarse un par quita un término. Si es posible estimar estas masas con un número finito de extracciones dentro de una precisión dada, cómo dar un valor cuando los pares compatibles son tan raros que cien extracciones no encuentran ninguno, y cómo hacer que las muestras no caigan en el conjunto vacío cuando solo se conoce la probabilidad de inclusión, no estaba definido antes.

### Limitaciones de lo anterior

- **El número de pares crece al cuadrado**: Con 7 nodos de cuatro estaciones ya hay que emparejar 49 pares; duplicar el número de elementos focales cuadruplica los pares, y diez mil elementos focales emparejados dos a dos son unos cien millones de pares; la unidad 17 solo convierte el emparejamiento en acumulaciones por cadena de ancestros cuando la familia permitida forma un árbol, y cuando la estructura no se cumple sigue haciéndolo por pares.
- **Las agrupaciones por intersección no se pueden fusionar**: $m_{\cap}(S)$ suma los pares cuya intersección es $S$; saltarse un par quita un término.
- **Masa de conflicto**: $K$ solo proviene de los pares con intersección vacía, y contar sus contribuciones sigue exigiendo revisar todos los pares.
- **Cambiar de coordenadas también cuesta exponencial**: El número de pares que se multiplican por pares crece al cuadrado con el número de elementos focales; la unidad 2 solo convierte la conjunción no normalizada en multiplicación término a término tras pasar a coordenadas de comunalidad, a costa de recorrer $2^n$ términos.
- **Brecha de la aproximación**: El error debe informarse junto con el tamaño de muestra; cuando el conflicto es tan raro que no hay pares compatibles, todavía hay que dar un valor.

### Ideas clave de esta unidad

- **La frecuencia es el estimador**: Cada par aparece con $m_1(X)m_2(Y)$, y la frecuencia con intersección $S$ estima $m_{\cap}(S)$ en esperanza.
- **Indicador de conflicto**: Vale 1 si la intersección es vacía y 0 si no; en la tabla de cuatro celdas de 18.1, de 10000 extracciones (`seed=42`), 2946 son conflicto y $\hat K=0.2946$.
- **Desviación estándar**: La varianza del indicador de una extracción es $K(1-K)$; con la tabla de cuatro celdas de 18.1 y el valor exacto $K=0.3$, la desviación estándar de la media muestral se estima $\sqrt{0.3\times0.7/10000}\approx0.00458$ (con $\hat K=0.2946$ da unos 0.00456); cuadruplicar el tamaño de muestra la reduce a la mitad.
- **Extracción condicional**: Se extrae primero $X$ según $m_1$ y luego se extrae el lado derecho según $m_2(Y)/\operatorname{Pl}_2(X)$ (se omite si $\operatorname{Pl}_2(X)=0$); se acumula $\operatorname{Pl}_2(X)$ en la intersección y se divide por el peso total.
- **Probabilidad de inclusión**: Cuando las dos probabilidades de inclusión bajan a 0.01, la extracción independiente produce el conjunto vacío con probabilidad $0.99^2=0.9801$; la extracción condicional produce un conjunto no vacío cada vez (18.3).

!!! important "Conclusión clave"
    Al extraer elementos focales de forma independiente según la masa, la esperanza de la frecuencia de intersección es $m_{\cap}(S)$; al informar el valor estimado $\hat K$ hay que informar también el tamaño de muestra y la semilla aleatoria, por ejemplo 10000 extracciones con `seed=42` dan $\hat K=0.2946$.

### Límites y costos

- **Error aleatorio**: Al cambiar la semilla, 0.2946 se mueve; el tamaño de muestra y la semilla deben informarse con la conclusión y la comprobación debe llevar tolerancia.
- **Eventos raros**: Con el mismo tamaño de muestra, los eventos raros son menos frecuentes y el error relativo se amplifica; cuando $K$ se acerca a 1, el evento raro pasa a ser la intersección no vacía, como muestra el ejemplo de cien extracciones de 18.2.
- **Dependencia izquierda-derecha y alto conflicto**: En la dirección original, la probabilidad de que las cien extracciones independientes ordinarias den todas conjunto vacío es de unos 0.9048, y en tal caso normalizar directamente lanzaría `ValueError` por no haber intersección no vacía; con el muestreo condicional cada extracción obtiene un AB compatible con A, con peso acumulado 0.1. Si se intercambian los lados y se hace muestreo condicional, la probabilidad de extraer B primero es 0.999, y entonces la probabilidad de que el lado derecho sea compatible con B es cero; la probabilidad de saltar las cien extracciones es también de unos 0.9048, el peso acumulado es cero y también se lanza `ValueError`; la masa compatible no normalizada exacta sigue siendo 0.001.
- **Costo de barrido**: El muestreo independiente ordinario solo necesita extraer ambos lados según la distribución en cada paso; el muestreo de importancia condicional debe filtrar los elementos focales derechos para cada elemento focal izquierdo distinto, y cuando la escala de elementos focales es grande hay que organizar antes los conjuntos compatibles o usar otra estrategia.
- **Elementos focales numerables**: Diez mil elementos focales se pueden numerar uno a uno; los elementos focales de intervalo no tienen numeración finita (véase el final de 18.3 y la unidad 19).

!!! warning "Error frecuente"
    Si la semilla y el tamaño de muestra no se informan con la conclusión, lecturas como 0.2946 no se pueden recalcular; cuando $K$ se acerca a 1, en cien extracciones puede no salir ni una intersección compatible.

## 18.1　Estimar el conflicto a partir de frecuencias de intersección {#_1}

Cien millones de pares no se pueden recorrer uno a uno, así que aquí se sustituyen por un número finito de extracciones independientes: se supone que las dos evidencias son independientes entre sí y que cada extracción es independiente de las demás, y en cada una se extrae un elemento focal de cada lado según la distribución de masas. Se prueba este método de muestreo con la tabla de cuatro celdas de la [unidad 14](decomposition.md). El vector registra en orden las masas del conjunto vacío, A, B y AB. Solo hay conflicto si el lado izquierdo extrae A y el derecho extrae B, con probabilidad $0.6\times0.5=0.3$. La intersección de A con el conjunto completo da A, también con probabilidad 0.3. Cuando el lado izquierdo extrae el conjunto completo, la intersección la decide el lado derecho, y B y AB reciben $0.4\times0.5=0.2$ cada uno.

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

Cada intersección vacía se registra como 1 y las demás como 0. De 10000 extracciones independientes, 2946 son conflicto, con media muestral $\hat K=0.2946$. La varianza del indicador de una extracción es $K(1-K)$, así que la desviación estándar de la media muestral es $\sqrt{K(1-K)/10000}\approx0.00458$. Esta estimación queda 0.0054 por debajo del valor exacto, unas 1.18 desviaciones estándar. Para reducir a la mitad la desviación estándar hace falta cuadruplicar el tamaño de muestra. El código usa `seed=42`; fijar la semilla permite reproducir esta estimación. Para cualquier conjunto $S$, la estimación de $m_{\cap}(S)$ es también una estimación de frecuencia insesgada, con varianza $m_{\cap}(S)(1-m_{\cap}(S))/N$, y se puede informar el error con aproximación normal o invertir para obtener el tamaño de muestra; las varianzas de ambos tipos de estimación tienen la forma $p(1-p)/N$, solo cambia el parámetro de probabilidad.

## 18.2　Cien extracciones con conflicto, ¿permite concluir conflicto total? {#_2}

Al normalizar el muestreo independiente ordinario, el denominador es el número de muestras con intersección no vacía; en el muestreo condicional, el denominador pasa a ser el peso acumulado, y si no se obtiene ninguna, la frecuencia condicional o la normalización no se pueden calcular. Aquí se calcula primero qué tan frecuente es este caso. El lado izquierdo solo apoya A, y el derecho da a B masa 0.999 y al conjunto completo masa 0.001. Solo hay intersección no vacía cuando el lado derecho extrae el conjunto completo. Por tanto, aunque exista un par de elementos focales compatible, la probabilidad de que las 100 extracciones independientes den todas intersección vacía es $0.999^{100}\approx0.9048$.

[![With conflict probability 0.999 per draw, all 100 draws conflict with probability 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

La normalización exige condicionar a que la intersección sea no vacía. El recuento no vacío de este lote es cero, así que no se puede calcular la frecuencia condicional. Se puede extraer primero el elemento focal izquierdo $X$ según $m_1$ y luego extraer $Y$ entre los elementos focales del lado derecho que intersecan $X$. La masa total de los candidatos es $\operatorname{Pl}_2(X)$, así que la probabilidad de extracción de cada candidato pasa a ser $m_2(Y)/\operatorname{Pl}_2(X)$.

Para restaurar el peso relativo original de cada par de elementos focales, se acumula $\operatorname{Pl}_2(X)$ en la intersección en cada extracción y al final se divide por el peso total acumulado. Si $\operatorname{Pl}_2(X)=0$, se omite esa extracción. En general, dado $X$ se extrae $Y$ según $m_2(Y)/\operatorname{Pl}_2(X)$ y se usa $\operatorname{Pl}_2(X)\mathbf 1\{X\cap Y=C\}$ como contribución al $C$ no vacío; tomando la esperanza conjunta sobre el $X$ de la extracción y el $Y$ extraído condicionalmente se obtiene $m_\cap(C)$; la esperanza del peso total de las contribuciones no vacías de una extracción, $\operatorname{Pl}_2(X)$, es $1-K$, y la del peso acumulado en $N$ extracciones es $N(1-K)$; la normalización se hace con el peso acumulado real. El cociente sin normalizar $H(C)/N$ es insesgado; el cociente normalizado $\hat m(C)=H(C)/\sum_D H(D)$ es una estimación de razón, sesgada en muestras finitas pero convergente al crecer $N$. `importance_sampling=True` exige también `normalize=True`, o la interfaz lanza `ValueError`. En este ejemplo $X$ vale siempre A y en el lado derecho solo se puede elegir el conjunto completo. Las 100 extracciones acumulan $100\times0.001=0.1$ en A, es decir, todo el peso acumulado, y tras normalizar A vale 1.0.

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**¿Por qué multiplicar de vuelta por la masa compatible?** Suponga que el lado izquierdo asigna 0.5 a cada uno de los singletons A y B, y el derecho 0.9 y 0.1, respectivamente. Dado el singleton izquierdo, el derecho solo puede extraer el mismo singleton. Si solo se cuentan las veces, las frecuencias de A y B tienden ambas a 0.5. Al multiplicar de vuelta por la masa compatible, sus contribuciones esperadas por extracción son $0.5\times0.9=0.45$ y $0.5\times0.1=0.05$. Tras normalizar se obtienen 0.9 y 0.1, lo que concuerda con el cálculo exacto: la conjunción exacta sin normalizar es A 0.45, B 0.05, $K=0.5$, y solo tras normalizar son 0.9 y 0.1.

**Volviendo al ejemplo de alto conflicto, ¿qué pasa si se intercambian los lados?** La probabilidad de extraer primero B es 0.999; en ese caso el otro lado solo tiene A, con probabilidad de compatibilidad cero. La probabilidad de que las 100 extracciones se salten todas sigue siendo de unos 0.9048. Entonces el peso acumulado es cero, la normalización no está definida y la función lanza `ValueError`. La masa compatible no normalizada exacta del ejemplo sigue siendo 0.001. La conjunción exacta es conmutativa, pero la eficiencia del muestreo condicional depende de qué lado se extrae primero. En el [código fuente del muestreo condicional](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) se puede ver el `_conditional_hits` que llama `monte_carlo_conjunctive` para localizar dónde se omiten los elementos focales izquierdos incompatibles.

## 18.3　Cuando solo se conocen las probabilidades de inclusión de cada hipótesis {#_3}

El conjunto vacío consume muestras de otra manera: cuando las probabilidades de inclusión son pequeñas, lo extraído de forma independiente suele ser el conjunto vacío. En el modo de normalización predeterminado, para estimar la masa de los conjuntos de un solo punto a partir de las probabilidades de inclusión hay que condicionar las muestras a que el conjunto sea no vacío; de lo contrario, la extracción independiente cae casi siempre en el conjunto vacío (`normalize=False` también conserva el conjunto vacío para estimar la masa sin normalizar). La [construcción bayesiana generalizada](possibility.md) supone que A y B se incluyen de forma independiente en un mismo conjunto aleatorio con probabilidades 0.6 y 0.3. La probabilidad de que al menos uno se incluya es $1-0.4\times0.7=0.72$. La probabilidad de que solo A se incluya es $0.6\times0.7=0.42$, y condicionando a que el conjunto sea no vacío, la masa del conjunto de un solo punto A es $0.42/0.72\approx0.5833$.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` genera por defecto directamente conjuntos no vacíos. En este ejemplo se incluye primero A con probabilidad $0.6/0.72$. Si A ya está incluido, B se incluye todavía con probabilidad 0.3. Si A no está incluido, B debe incluirse. Este es el caso de dos hipótesis; con varias hipótesis se calcula la probabilidad condicional de extracción de cada término por la recursión hacia atrás $q_i=p_i+(1-p_i)q_{i+1}$, y antes del primer acierto se usa $p_i/q_i$. Cuando ambas probabilidades de inclusión bajan a 0.01, la extracción independiente da el conjunto vacío con probabilidad $0.99^2=0.9801$, mientras que la extracción condicional directa sigue dando un conjunto no vacío cada vez. [Teorema bayesiano generalizado de Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Uso del muestreo](../functions/evpiece/sampling.md)

El costo es el error aleatorio: hace falta cuadruplicar el tamaño de muestra para reducir a la mitad la desviación estándar, y tanto la semilla como el tamaño de muestra deben figurar en la conclusión. Queda pendiente el problema del número de elementos focales: diez mil elementos focales se pueden numerar uno a uno y extraer según la masa, pero los elementos focales de intervalo no tienen numeración finita y la distribución de muestreo debe definirse primero. La unidad siguiente trata la evidencia continua y el solapamiento de intervalos.

## 18.4　Recursos relacionados {#resources}

La [lección 10 de BFTA 2025 · Cálculo aproximado de funciones de creencia](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece notas públicas. Fije un presupuesto de muestreo y registre cuántas muestras efectivas quedan cuando el conflicto aumenta.

## 18.5　Referencias {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Unidad siguiente　Evidencia continua y solapamiento de intervalos](continuous.md) · [Ruta de aprendizaje](index.md)
