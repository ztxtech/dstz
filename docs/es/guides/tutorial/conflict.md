# 5　Conflictos, fiabilidad y fuentes duplicadas

!!! abstract "Puntos clave del capítulo"
    - **Problema**: qué significa la masa 0.18 del conjunto vacío tras el emparejamiento y si puede llamarse conflicto; cómo leer la misma tabla cuando las fuentes se repiten o el marco está incompleto.
    - **Guía**: ¿qué destinos posibles tiene la masa del conjunto vacío y adónde lleva cada uno el conflicto? ¿Qué miden, respectivamente, el tamaño del conjunto vacío, la distancia entre las distribuciones de probabilidad de apuesta (vector BetP) de dos evidencias y la distancia de Jousselme? ¿Basta uno solo de esos números para decidir que hay conflicto? Cuando el mismo registro se reenvía dos veces, ¿por qué no puede contarse como una fuente independiente?
    - **Método**: comparar los cuatro destinos de la masa del conjunto vacío, medir con la distancia BetP de Liu $\operatorname{difBetP}$ y con la distancia de Jousselme, y desduplicar las fuentes repetidas con la conjunción prudente cuando $m(\Omega)>0$.
    - **Límites**: la medida del conflicto y su tratamiento están separados; la asignación depende de la agrupación de fuentes y el coeficiente de descuento se da desde fuera; la regla de normalización de Dempster no está definida cuando $K=1$, aunque conservar el conjunto vacío o cambiar a otra regla de tratamiento sigue siendo calculable.

**Estructura del capítulo**

```mermaid
mindmap
  root((Conflictos, fiabilidad y fuentes duplicadas))
    5.1 Cuatro destinos
      Dejar el vacío y pasar al total
      Dar a la unión y repartir en proporción
    5.2 Orden de fusión
      Fusionar por pares cambia el reparto
      Varias fuentes en una sola pasada
    5.3-5.5 Coexistencia, marco abierto y fase
      Si coexisten, el conflicto no es disputa
      El vacío indica que el marco está incompleto
      La suma y el módulo de masas complejas se separan
    5.6-5.7 Desduplicación y descuento
      La conjunción prudente toma el peso menor
      La entrada duplicada no se amplifica
      El descuento no sustituye a la desduplicación
```

### Repaso previo

La unidad 4 multiplicó por pares los conjuntos candidatos de dos informes y agrupó los productos según su intersección: el radar asigna 0.6 a lluvia y 0.4 al conjunto total, la estación terrestre asigna 0.3 a despejado y 0.7 al conjunto total; de los cuatro productos, el par con intersección vacía da $K=0.6\times0.3=0.18$, y los otros tres se reparten por intersección en lluvia 0.42, despejado 0.12 y conjunto total 0.28. Bajo la condición de compatibilidad se dividen los términos no vacíos entre $1-K=0.82$, y la masa de lluvia pasa a $0.42/0.82\approx0.5122$. La unidad 4 también usó la regla disyuntiva para cambiar la intersección por la unión; en este ejemplo solo se obtiene el conjunto total con masa 1.

La unidad 4 solo mostró dos maneras de tratar la masa del conjunto vacío: la conjunción no normalizada la deja en el conjunto vacío y la regla de Dempster excluye el término vacío del numerador y toma como denominador la masa total no vacía $1-K$. Qué representa $0.18$ por sí mismo, si puede contarse como conflicto y qué otros destinos existen además de estos dos no se había respondido; la multiplicación por pares exige extracciones independientes, y el efecto de las fuentes repetidas y de la fiabilidad tampoco tenía lugar. Este capítulo compara primero los cuatro destinos de la masa del conjunto vacío y luego trata esos problemas de fuentes.

### Limitaciones anteriores

- **Significado y destino del conflicto sin fijar**: la unidad 4 solo mostró las dos prácticas de eliminarlo por normalización o dejarlo en el conjunto vacío; qué representa el 0.18 vacío tras el emparejamiento, si puede llamarse conflicto y cuándo se usa pasar al total, dar a la unión o repartir en proporción carecían de fundamento.
- **Independencia y fuentes repetidas**: la multiplicación por pares solo vale cuando las fuentes son independientes; dos dispositivos que leen el mismo registro cuentan dos veces el mismo apoyo, y con 0.5 para a y 0.5 para b la distancia de Jousselme (y más adelante $\operatorname{difBetP}$) es cero mientras el conflicto por emparejamiento es $2\times0.5\times0.5=0.5$.
- **La normalización amplifica las afirmaciones**: si A da 0.99 a a y 0.01 a c, y B da 0.99 a b y 0.01 a c, la masa compatible es $1-K=0.0001$ y, tras normalizar, $m(\{c\})=1$; cuando $K=1$ el denominador es cero y la regla no está definida (4.2, 4.3).

[![Los dos resultados fuera de la diagonal contribuyen cada uno con 0.25 al conflicto.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` mide la masa de intersección vacía en la conjunción no normalizada (la suma de los productos emparejados de las dos tablas); si se cumple la independencia debe juzgarse aparte. La distancia de Jousselme compara primero los dos vectores de masa y luego usa el cociente entre intersección y unión para asignar similitud a los focales que se solapan. Weiru Liu examina a la vez las dos cantidades: la masa del conjunto vacío y la distancia entre las distribuciones de probabilidad de apuesta (BetP, definida en la unidad 6) de las dos evidencias

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

donde $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$; solo se declara conflicto cuando ambas superan un umbral dado. En este ejemplo las dos distribuciones BetP coinciden, $\operatorname{difBetP}=0$, y la distancia de Jousselme calculada aquí también es cero. Como contraste, en 4.1 las BetP del radar y de la estación terrestre son lluvia 0.8/despejado 0.2 y lluvia 0.35/despejado 0.65, con $\operatorname{difBetP}=0.45$ y $K=0.18$; los dos números miran aspectos distintos. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier y Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### Ideas de esta unidad

- **La masa del conjunto vacío puede colocarse**: 5.1 compara los cuatro destinos con dos evidencias que apoyan puntos mutuamente excluyentes de intersección vacía: la conjunción no normalizada lo deja en el conjunto vacío, Yager lo da al conjunto total, Dubois–Prade lo da a la unión y PCR5 lo reparte en proporción.
- **La Pl de c solo vale 1 con Yager**: en los otros tres casos vale 0; la medida del conflicto y su tratamiento están separados, y el tratamiento cambia la conclusión por sí solo.
- **La independencia se trata aparte**: reenviar y copiar rompen la independencia; la conjunción prudente de Denœux descompone primero ambas partes en el mismo conjunto de factores de soporte simple, toma el peso menor para un mismo factor y no amplifica las entradas repetidas (5.6).
- **Reparto en tres capas**: medida, desduplicación y descuento ocupan cada uno su lugar; ningún coeficiente único puede asumirlas todas.

!!! important "Conclusión clave"
    Las tres definiciones son distintas: para el mismo par de informes $K=0.5$, mientras la distancia entre las dos distribuciones BetP y la distancia de Jousselme valen 0.

### Límites y costos

- **Mismo marco**: tanto la masa del conjunto vacío como $\operatorname{difBetP}$ deben calcularse sobre el mismo marco; con fuentes repetidas la masa del conjunto vacío se amplifica, y cuando las dos distribuciones de probabilidad de apuesta coinciden y $\operatorname{difBetP}=0$, $K=0.5$ es solo una salida del emparejamiento y según Liu 2006 no constituye conflicto.
- **Todas las fuentes dadas de una vez**: la PCR6 y la PCR5 aplicada por pares dan resultados distintos, y la agrupación de tres fuentes reescribe a cuál de las partes vuelve el conflicto (5.2).
- **Condiciones de la conjunción prudente**: la descomposición exige el mismo marco y que la masa del conjunto total sea estrictamente positiva; los pesos canónicos pueden ser mayores que 1, y la interpretación directa como probabilidades solo vale para factores de soporte simple ordinarios (5.6).
- **Descuento y conjunto vacío**: el coeficiente de descuento no se deduce de los datos; el conjunto vacío también puede indicar que el marco no menciona todos los candidatos (sección 5.4), y sobre qué total se divide al normalizar lo da la sección 6.1, que calcula BetP con el total no vacío y conserva la tabla original para consultar el conflicto.
- **Límite de entrega**: esta unidad entrega cotas, destinos y criterios; la ordenación de acciones queda para la unidad 6.

!!! warning "Trampa frecuente"
    Cuando el mismo registro se reenvía dos veces, el conflicto por emparejamiento $K=0.5$ con 0.5 para a y 0.5 para b solo refleja que a y b son mutuamente excluyentes y que el conteo se duplicó; no puede tomarse como conflicto entre dos fuentes independientes. En este ejemplo $m(\Omega)=0$, y esta implementación no puede hacer directamente la descomposición canónica, así que esa evidencia solo puede conservarse una vez o tratarse con una regla específica. Si se usa descuento para lograr $m(\Omega)>0$, hay que declarar que altera la evidencia e informar los parámetros, y no puede llamarse una comparación neutra.

## 5.1　Un conflicto, cuatro destinos {#_1}

Para colocar la masa de conflicto en algún conjunto, se toma primero un ejemplo extremo. Supóngase un marco con tres átomos mutuamente excluyentes a, b, c. Dos evidencias afirman una a y la otra b. La intersección de los dos focales es vacía y la masa de conflicto es 1. Compare las cuatro reglas siguientes y decida cuál deja a c como posibilidad.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| Regla | Interpretación de este par en conflicto | Cuando el conflicto es parcial |
| --- | --- | --- |
| Conjunción no normalizada | Registra que ambos no pueden cumplirse a la vez | El conjunto vacío acumula todos los productos en conflicto |
| Yager | Retira el juicio; todo queda en suspenso dentro del conjunto total | Entrega el conflicto acumulado al conjunto total explícito |
| Regla mixta de Dubois–Prade | Conserva al menos los candidatos mencionados por las dos partes del conflicto | Cada par en conflicto va a su propia unión; los pares compatibles siguen intersecándose |
| PCR5 | La masa en disputa vuelve a las dos partes | Si las dos masas son $x,y>0$, del producto $xy$ vuelve a la primera $x^2y/(x+y)$ |

De estos cuatro resultados, solo la regla de Yager asigna el conflicto al conjunto total que contiene c, por lo que la Pl de c es 1. La regla de Dubois–Prade asigna este par en conflicto a {a,b}, así que la Pl de c es 0.

La disyunción toma la unión de **todos** los pares. Si se cambia una parte por {a,b} y la otra sigue siendo {a}, se ve la diferencia entre la disyunción y la regla mixta de Dubois–Prade. La PCR6 con varias fuentes exige pasar todas las fuentes de una vez; repartir el conflicto una vez a mitad de camino puede cambiar el resultado. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois y Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　Por qué fusionar de una vez y fusionar por pares dan resultados distintos {#redistribution}

Cuando el conflicto se reparte entre ambas partes, cuánto vuelve a cada una depende de cuántas fuentes participan en el conflicto, y el orden de fusión reescribe ese número. Tres fuentes independientes asignan toda su masa a a, a y b. La PCR6 reparte el producto del conflicto en proporción a la masa con que cada fuente participa en él. Las tres masas valen 1, cada fuente recibe $1/3$ y dos de ellas corresponden a a, que suma $2/3$. Si primero se fusionan los dos informes que apoyan a, el resultado intermedio solo conserva la masa 1 de a y ya no refleja el número original de fuentes. Al fusionarlo después con b, cada parte recibe $1/2$. Con dos fuentes la PCR6 equivale a la PCR5, por eso abajo se ilustra la fusión por pares con dos aplicaciones de PCR5.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

Las cuatro últimas líneas usan en cambio a y ab, que son compatibles. La intersección conserva a, la unión conserva ab y el promedio equivale a elegir un informe con igual probabilidad. La ponderación simétrica de Florea da la intersección cuando no hay conflicto y aumenta el peso de la unión cuando el conflicto crece; la regla pondera intersección y unión como $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$. Si el segundo informe se cambia por uno que da la mitad a b y la mitad a ab, el conflicto es 0.5 y la masa de a es $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$. [Florea et al.](https://doi.org/10.1016/j.inffus.2008.08.007) · [Convenciones de ponderación](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

La última línea compara dos informes con un solo focal cada uno. En ese caso el cuadrado de la distancia es 1 menos el cociente entre intersección y unión. El cociente de a con ab es un medio; el de a con b es cero. Dos conjuntos distintos con algún miembro común ya dejan huella en la distancia.

## 5.3　Si dos descripciones pueden coexistir {#overlap}

Los cuatro destinos anteriores dan por supuesto que a y b son mutuamente excluyentes. Si las dos descripciones pueden coexistir de entrada, la premisa de intersección vacía deja de valer y la masa de conflicto tampoco apunta a una disputa real. Sustituya a y b por «frágil» y «requiere frío». Dos sensores confirman cada uno uno de los dos atributos. ¿Sigue valiendo la afirmación de que la intersección es vacía?

El DSmT de Dezert y Smarandache parte de las proposiciones y permite conservar expresiones formadas con intersecciones y uniones. El modelo libre conserva la intersección de los dos atributos y el modelo híbrido puede excluir ciertos casos según las restricciones del dominio. Al leer el artículo original conviene identificar primero qué intersecciones se declaran vacías en el modelo y revisar después la regla de combinación. [Introducción a DSmT](https://arxiv.org/abs/0903.0279) El ejemplo siguiente refina primero las proposiciones a estados de envasado mutuamente excluyentes y luego calcula sobre el marco refinado con la intersección ordinaria de conjuntos y la regla de Dempster; las fórmulas de combinación de los modelos libre e híbrido de DSmT no se desarrollan en esta página.

En este pequeño ejemplo se puede partir de cuatro estados de envasado mutuamente excluyentes: tres tienen soporte y el cuarto, «ninguno de los dos», queda excluido a la vez por los dos sensores y con masa cero. Cada átomo es una descripción completa y cada sensor conserva dos de ellos. Así se puede hacer la comparación con operaciones de conjuntos ordinarias.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

El cuarto estado, «ninguno de los dos», no aparece en el marco del código, lo que equivale a masa cero. Si la regla del dominio prohíbe de verdad «ambos», se elimina ese estado y el conflicto vuelve a 1. Lo que cambia el resultado en el ejemplo es qué estados se permiten. La PCR5 anterior, en cambio, reparte un conflicto ya producido dentro del marco dado.

## 5.4　Qué significa el conjunto vacío cuando faltan candidatos {#open-world}

La masa del conjunto vacío tiene otro origen posible: no indica imposibilidad, sino que el marco no menciona algún candidato. Dos clasificadores eligen estación entre a y b, pero existe otra estación aún no registrada. Considere dos tablas de masa total 1. La primera tiene una sola fuente, que deja 0.2 a una posibilidad fuera del marco. La segunda proviene de dos fuentes de mundo cerrado: una solo apoya a y la otra asigna 0.2 a b y deja el resto. ¿Se puede distinguir el origen de las dos tras conjuntar?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

En la interpretación de mundo abierto de la [teoría de la evidencia generalizada](https://doi.org/10.1007/s10489-015-0661-2), el término vacío de la primera tabla expresa que el marco es incompleto. El 0.2 de la segunda tabla se remonta a informes mutuamente excluyentes. Las dos tablas tienen las mismas entradas positivas, pero el tratamiento depende del proceso de recolección. Si ya se ha confirmado una estación adicional c, se puede ampliar el marco de forma explícita, asignarle esta entrada y consultar la cota superior de «en a o b». Este ejemplo compara solo representación y semántica. `conflict_mass` y la distancia de Jousselme exigen entradas de mundo cerrado; para calcular ambas cantidades sobre una tabla de mundo abierto hay que ampliar primero el marco o tratar el término vacío por separado. La [unidad 6](decisions.md) calcula BetP sobre la tabla que conserva el término vacío normalizando por el total no vacío y lista aparte el 0.56 con denominador 1 como contraste.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　Cómo el número D conserva la parte aún no asignada {#d-numbers}

Dos grupos de evaluadores dan 60 y 90 puntos en la misma escala sobre cien. El grupo A asigna a las dos puntuaciones soportes de 0.4 y 0.4, con 0.2 sin asignar. El grupo B asigna 0.5 a cada puntuación. Si solo se calcula el promedio ponderado con los soportes ya dados, ambos grupos obtienen 75. ¿Se puede ver en ese promedio cuál de los dos grupos conserva opinión?

La definición 9 del [artículo de los números D](https://arxiv.org/abs/1405.3175v1) permite que el total sea menor que 1 y que las descripciones candidatas se solapen. Aquí se toma el caso numérico de punto de la ecuación (16) con el término vacío igual a cero. La representación integral de la ecuación (17) es $I(D)=\sum_i b_i v_i$, donde $b_i$ es la puntuación y $v_i$ el soporte de esa puntuación.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

Las tres columnas son, en orden, la parte no asignada, el valor de la integral y el promedio calculado con la parte asignada. El valor integral del grupo A es 15 puntos menor que los 75 del grupo B; es solo una relación aritmética frente a B y coincide además con $0.2\times75$: la parte no asignada no aporta puntuación. Conservar las dos primeras columnas es lo que distingue «todos dan 60 puntos» de «solo se ha asignado el ochenta por ciento del soporte y la parte asignada promedia 75».

## 5.5　Cuando la masa misma tiene fase {#complex}

Las secciones anteriores suponen que la masa es real y que se puede sumar término a término. La [asignación de creencia compleja](https://doi.org/10.1007/s10489-019-01617-y) escribe la masa como un número complejo con amplitud y fase. Con los números complejos de Python se construye un ejemplo binario cuya masa del conjunto vacío es cero y cuyas partes imaginarias de los dos puntos se cancelan. Compare «sumar primero y tomar el módulo después» con «tomar el módulo primero y sumar después».

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

Los módulos de las dos masas complejas son menores que 1, pero su suma es $1.4142>1$, así que los módulos no pueden sumarse directamente como probabilidades. Si se reemplazan por dos masas reales de 0.5, la diferencia de fase desaparece y los dos órdenes coinciden. Aquí se usan los números complejos de Python para trabajar las restricciones de la masa compleja. `Evidence` de DSTZ almacena masas reales. Los números complejos que aparecen en la [transformada de Fourier](spectral.md#fourier) provienen de multiplicar masas reales por factores de frecuencia.

## 5.6　Cuánta confianza añade reenviar una vez {#_2}

Las fuentes repetidas muestran aquí su efecto: la conjunción exige que los dos informes sean independientes, y reenviar o copiar rompe justo esa condición. Un informe nuevo asigna 0.6 a a y deja el resto al conjunto total. Si dos fuentes independientes informan así, solo queda sin confirmar a cuando ambas dejan la masa en el conjunto total, de modo que la masa que apoya explícitamente a a es $1-0.4^2=0.84$. Si lo que hubo fue el mismo mensaje reenviado dos veces, el registro de fuentes ya basta para desduplicar.

Cuando las fuentes pueden solaparse en parte, la conjunción prudente de Denœux descompone primero ambas partes en el mismo conjunto de factores de soporte simple. En este ejemplo basta un factor. Ese factor asigna $w=0.4$ al conjunto total y $1-w=0.6$ a $\{a\}$. La conjunción independiente multiplica los dos pesos; la conjunción prudente toma el peso menor para el mismo factor. Si la misma entrada se repite con el mismo peso, el mínimo sigue siendo él mismo.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

La última línea muestra el descuento por fiabilidad. Supóngase que la fuente es fiable con probabilidad 0.8 y que, cuando no es fiable, solo apoya al conjunto total. Tras el descuento, la masa de a es $0.8\times0.6=0.48$ y la del conjunto total es $0.8\times0.4+0.2=0.52$. El descuento describe la fiabilidad de una sola fuente. La conjunción prudente trata el solapamiento de información entre varias fuentes. En general los pesos canónicos pueden ser mayores que 1, y interpretarlos directamente como probabilidades solo vale para factores de soporte simple ordinarios. La descomposición actual de DSTZ exige el mismo marco y que la masa del conjunto total sea estrictamente positiva. [Combinación de fuentes no independientes de Denœux](https://doi.org/10.1016/j.artint.2007.05.008)

Para recuperar varios soportes simples a partir de un resultado de conjunción, siga con la [descomposición canónica, el conflicto interno y la retirada de evidencia](decomposition.md).

## 5.7　Variante: ¿basta descontar la fiabilidad de una copia en lugar de desduplicar {#_3}

Si se conjunta el original con una copia de fiabilidad 0.8 tratándolos como fuentes independientes, ¿se puede prescindir de la desduplicación?

**Respuesta.** El descuento trata la fiabilidad y la desduplicación trata la repetición; las dos cosas no son intercambiables. Si se conjunta el original con una copia de fiabilidad 0.8 como fuentes independientes, la masa de a es $1-0.4\times0.52=0.792$, que sigue siendo mayor que 0.6 del original. Revise [cómo se descuenta](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting) y el [código de la conjunción prudente](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) para localizar, respectivamente, la multiplicación por la fiabilidad y la toma del peso menor. Volviendo al radar 0.6 y a la estación terrestre 0.3 de 4.1, el conflicto 0.18 se reparte en proporción a las masas de ambas partes: lluvia recibe $0.18\times0.6/0.9=0.12$ y despejado 0.06; sumadas las partes compatibles quedan 0.54 y 0.18, mientras el conjunto total sigue en 0.28. [Código de PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Estos resultados todavía no permiten ordenar acciones: con la regla de Yager la Pl de c es 1, la PCR5 reparte masa y no preferencias, y el coeficiente de descuento debe darse desde fuera. La unidad 6 parte de estas cotas y las convierte en números comparables.

## 5.8　Recursos relacionados {#resources}

La [lección 2 del BFTA 2025 · Medición de la inconsistencia](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece notas públicas. Con los dos informes idénticos de este capítulo, compruebe uno por uno qué indicadores son cero y cuáles no, y explique la diferencia.

## 5.9　Referencias (References) {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Unidad siguiente　De la creencia a la acción](decisions.md) · [Ruta de aprendizaje](index.md)
