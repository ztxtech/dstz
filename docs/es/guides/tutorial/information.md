---
title: Fórmula de la entropía de Deng y cálculo en Python · Incertidumbre en la teoría de la evidencia
description: Calcula con el mismo conjunto de elementos focales la entropía de Shannon, la no especificidad de Hartley ponderada y la entropía de Deng, compara cómo tratan las tres medidas el tamaño del conjunto de candidatos y deduce la distribución de máxima entropía.
image: assets/entropy.png
---

# 12　Incertidumbre y cantidad de información

!!! abstract "Puntos clave del capítulo"
    - **Problema**: ¿Cuánto de incierta es una función de masa? Se necesita un número que cubra a la vez la dispersión de las etiquetas de los elementos focales y el número de candidatos dentro de cada elemento focal.
    - **Preguntas guía**: ¿Con qué cantidad se puede escribir la dispersión de las etiquetas de los elementos focales y cuál el número de candidatos dentro de un elemento focal? Para que un término cuente solo la dispersión de etiquetas y otro solo el tamaño interno, ¿qué debe ponerse dentro del logaritmo? ¿Cuándo se cuenta el número de estados internos como número de subconjuntos y cuándo como número de permutaciones?
    - **Método**: $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$ suma los dos términos en una misma fórmula, donde $g(A)$ lo especifica el usuario.
    - **Fronteras**: los elementos focales son no vacíos, las masas están normalizadas, la suma recorre los elementos focales de masa positiva y los logaritmos son de base 2; la cota superior también depende de la familia de elementos focales.

**Estructura del capítulo**

```mermaid
mindmap
  root((Incertidumbre y cantidad de información))
    12.1 Dos problemas aleatorios
      Dispersión de etiquetas H
      Tamaño interno N
    12.2 Número de estados internos
      Conteo de subconjuntos no vacíos
      Permutaciones para eventos ordenados
    12.3-12.4 Entropía máxima y cotas superiores
      Masa proporcional al número de estados
      La cota superior varía con la familia de elementos focales
    12.5 Varianza y temperatura
      Varianza de la cantidad de información
      Transformación de temperatura
    Fronteras y costo
      Unificar la convención de conteo
```

### Repaso de las unidades anteriores

Las once unidades precedentes escriben una pieza de evidencia como función de masa $m$: la masa se reparte entre varios conjuntos candidatos (elementos focales) y las masas de los elementos focales suman 1. Al consultar un evento $A$, sumar la masa de los elementos focales contenidos por completo en $A$ da la cota inferior $\operatorname{Bel}(A)$, y sumar la masa de los elementos focales que intersecan $A$ da la cota superior $\operatorname{Pl}(A)$ (unidad 1); el radar da 0.6 a lluvia y 0.4 al conjunto completo, de donde se leen una cota inferior de 0.6 y una cota superior de 1 para lluvia, mientras la estación terrestre da 0.3 a despejado y 0.7 al conjunto completo. La unidad 4 multiplica por pares los elementos focales de los dos informes y los agrupa por intersección; la masa cuya intersección es vacía se registra como $K=0.6\times0.3=0.18$ y cada término no vacío se divide entre $1-K=0.82$; de las unidades 7 a 11 se construyen después tales tablas a partir de verosimilitudes, reglas, tablas de relaciones, vecinos cercanos y salidas de redes.

Estas lecturas solo liquidan un evento o un par de entradas: las cotas recorren la tabla de subconjuntos según el evento y la masa de conflicto mide solo la parte cuya intersección es vacía tras emparejar. Ninguna de ellas es un número único para cuán incierta es toda la evidencia. Cuando la masa se dispersa entre varios elementos focales, cuesta adivinar cuál de ellos la contiene; cuando la masa se concentra en un elemento focal grande, cuesta adivinar cuál candidato dentro de él es el correcto. Antes ninguna de estas dos incertidumbres tenía su propia definición ni había forma de escribirlas en una misma fórmula, y tampoco estaba definido cuántos estados contar dentro de un elemento focal.

### Limitaciones del tratamiento anterior

- **Lecturas por evento**: El radar da 0.6 a lluvia y 0.4 al conjunto completo; con Bel/Pl de la unidad 1 solo se leen una cota inferior de 0.6 y una cota superior de 1 para lluvia, y leer cada evento exige recorrer la tabla de subconjuntos; tras combinar con la estación terrestre en la unidad 4, la masa del conjunto vacío es 0.18. Ninguna de estas es una lectura de la incertidumbre de toda la evidencia.
- **Dos términos en direcciones opuestas**: Cuando toda la masa va a $\{甲,乙\}$, la dispersión de etiquetas es 0 y el tamaño interno es 1; al dividirla en $\{甲\}$ y $\{乙\}$ con 0.5 cada uno, los dos términos son 1 y 0 (12.1). Los dos términos se ordenan al revés y leerlos uno al lado del otro tampoco da un número.
- **Muestreo distinto**: La dispersión de etiquetas muestrea etiquetas de elementos focales y el tamaño interno primero extrae un elemento focal y luego mira cuántos candidatos quedan dentro; los dos experimentos muestrean objetos distintos, y una estimación más fina de uno no puede completar el otro. En el ejemplo de 12.1 las dos medidas se ordenan al revés.
- **Sin conteo interno**: El texto anterior trataba el elemento focal solo como un conjunto de miembros, y no definía cuántos estados distinguibles tiene dentro un elemento focal de tamaño $k$; 12.2 escribe en $g(A)$ el conteo por subconjuntos ($2^k-1$) o el conteo por permutaciones, y las dos convenciones dan números distintos.

### Aportes de esta unidad

- **Número de estados internos**: Un conjunto de tamaño $k$ tiene $2^k-1$ subconjuntos no vacíos; escribir este número como $g(A)$ y colocarlo en el término logarítmico de $H_g$ hace que la magnitud del segundo término dependa de $g(A)$ de cada elemento focal.
- **Convivencia de los dos términos**: $H(m)$ cuenta cómo se distribuyen las etiquetas de los elementos focales, y el término logarítmico interno $\sum_A m(A)\log_2 g(A)$ cuenta cuántos estados distinguibles tiene dentro cada elemento focal; al escribirlos en $H_g$, ambos términos se suman en la misma fórmula y no hace falta elegir otra función de combinación. $N(m)$ es solo el término interno cuando $g(A)=|A|$ y no equivale al término interno de la entropía de Deng.
- **Entropía de Deng**: Se toma $g(A)=2^{|A|}-1$; cuando toda la masa va a $\{甲,乙\}$ vale $\log_2 3\approx1.585$ bit, y al dividirla en dos conjuntos unitarios $H=1$, $N=0$, con los dos términos en orden inverso.
- **Eventos ordenados**: Se usa en cambio el número total de permutaciones parciales no vacías contenidas en un evento ordenado de longitud $k$, $\sum_{j=1}^k k!/(k-j)!$; 甲, 乙, 甲乙, 乙甲 suman 4 estados internos, y el mismo par de átomos da 2 bit.
- **Distribución óptima**: Sea $Z=\sum_A g(A)$ y $p_g(A)=g(A)/Z$ sobre la familia permitida de elementos focales; $H_g$ es igual a $\log_2 Z$ menos la divergencia KL entre $m$ y $p_g$, así que el máximo es $\log_2 Z$.

!!! important "Fórmula central"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    La entropía de Deng toma $g(A)=2^{|A|}-1$; la entropía RPS toma el número de permutaciones parciales no vacías.

### Fronteras y costo

- **Convenciones**: Solo se suman los elementos focales de masa positiva; la entropía de Shannon, la no especificidad y la entropía de conjuntos de permutaciones omiten automáticamente los términos de masa cero, mientras `deng_entropy` y `information_var` exigen eliminar primero de la entrada los términos de relleno de masa cero; de lo contrario lanzan `ValueError`; los logaritmos son de base 2 y la unidad es el bit; $g(A)$ lo da el usuario.
- **Convención de conteo**: Un mismo elemento focal binario, cuando toda la masa se concentra en él, vale 1.585 bit con conteo por conjuntos y 2 bit con conteo por permutaciones; dos evidencias solo pueden compararse bajo la misma convención.
- **La cota superior depende de la familia de elementos focales**: Para tres átomos, en el lado de conjuntos hay en total 19 estados internos y en el de permutaciones 117, con cotas superiores de 4.2479 bit y 6.8704 bit; usar solo el único conjunto de tres elementos da $\log_2 7$, que es 1.4406 bit menos que la cota superior del lado de conjuntos $\log_2 19$; cuando en la práctica solo aparecen algunos elementos focales, se recalcula $Z$ con los elementos focales permitidos.
- **Las tres medidas tienen enfoques distintos**: No son tres aproximaciones de una misma cantidad; en el ejemplo de 12.1 la dispersión de etiquetas y el tamaño interno se ordenan al revés, y al pasar los eventos ordenados al conteo por permutaciones la entropía del mismo elemento focal binario cambia de 1.585 bit a 2 bit (12.2). La combinación entre permutaciones y los elementos focales de tipo grafo se dejan para la siguiente unidad.

!!! warning "Errores frecuentes"
    Tomar el número de subconjuntos o de permutaciones cambia la entropía: un mismo elemento focal binario, cuando toda la masa se concentra en él, vale 1.585 bit con conteo por conjuntos y 2 bit con conteo por permutaciones; antes de comparar, unifica la convención de conteo.

## 12.1　Dos problemas aleatorios distintos {#_1}

Cada medida corresponde a un experimento aleatorio; esta sección primero los separa: uno extrae la etiqueta de un elemento focal y el otro, tras extraer un elemento focal, mira cuántos candidatos quedan dentro. Se supone que los elementos focales son no vacíos y que las masas están normalizadas. Los logaritmos son de base 2 y la unidad es el bit. Solo se suman los elementos focales de masa positiva. Al ver la etiqueta del elemento focal misma como resultado de un muestreo, la entropía de Shannon mide la dispersión de las etiquetas.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

La no especificidad de Hartley ponderada calcula en cambio, una vez obtenido un elemento focal, la escala logarítmica necesaria para distinguir sus candidatos.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

La primera fila tiene un solo elemento focal, así que $H=0$. Ese elemento focal contiene dos átomos, así que $N=\log_2 2=1$. En la segunda fila los dos elementos focales aparecen con igual probabilidad, así que $H=1$. Cada elemento focal contiene un solo átomo, así que $N=0$. La tercera columna es la entropía de Deng de la sección siguiente. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois y Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![La entropía de Shannon y la no especificidad ordenan el par y los dos conjuntos unitarios en orden inverso.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2　Incorporar la estructura interna a la fórmula {#_2}

Con los dos términos separados, al evaluar una evidencia todavía hay que elegir un experimento; para escribirlos en una misma fórmula primero hay que aclarar de dónde viene el número de estados internos. Un conjunto de tamaño $k$ tiene $2^k-1$ subconjuntos no vacíos. La entropía de Deng coloca este número en la definición de cantidad de información. Denotando con $g(A)$ el número elegido de estados internos, al expandir la fórmula siguiente se ven el término de Shannon anterior y el logaritmo del número de estados internos ponderado por la masa: el término interno $\sum_A m(A)\log_2 g(A)$ es igual a $N(m)$ cuando $g(A)=|A|$; la entropía de Deng toma $g(A)=2^{|A|}-1$, cuyo término interno difiere de $N(m)$.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

Con $g(A)=2^{|A|}-1$, los tres subconjuntos no vacíos del conjunto binario son los dos conjuntos unitarios 甲 y 乙 y el propio conjunto. Cuando toda la masa se concentra en ese conjunto, la entropía de Deng es $\log_2 3\approx1.585$ bit. Para eventos ordenados sin átomos repetidos, si se cuentan todas las permutaciones parciales no vacías, un evento de longitud $k$ da $\sum_{j=1}^k k!/(k-j)!$ estados. 甲, 乙, 甲乙, 乙甲 son en total cuatro, y por tanto 2 bit. Esta elección refleja cómo la medida considera la estructura interna del elemento focal. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Entropía de conjuntos de permutaciones de Chen y Deng](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3　Cómo varía la masa de los elementos focales con el número de estados internos en la entropía máxima {#_3}

Además de comparar dos evidencias, al capítulo le queda un problema de optimización: fijada la familia de elementos focales, qué distribución de masa es la más incierta. Se fija una familia finita permitida de elementos focales y números positivos $g(A)$. Sea $Z=\sum_A g(A)$ y $p_g(A)=g(A)/Z$. Al sustituir $g(A)=Zp_g(A)$ se obtiene

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

donde

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

Aquí la divergencia KL es de base 2, no negativa y nula solo cuando las dos distribuciones coinciden. Por tanto el máximo es $\log_2 Z$ y la masa óptima es proporcional al número de estados. Con dos átomos, los $g$ de los tres elementos focales no vacíos valen, en orden, $1$, $1$, $3$, con $Z=5$; los pesos de las permutaciones son $1$, $1$, $4$, $4$, con $Z=10$. Así, el denominador de normalización de la distribución por conjuntos es 5 y el de la distribución por permutaciones es 10. [Entropía máxima de conjuntos de permutaciones](https://arxiv.org/abs/2203.11941) · [Estudio de Zhan et al. sobre la entropía de información generalizada y la dimensión de información](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4　La entropía de un elemento focal y la cota superior de todo el marco {#maximum}

La distribución óptima de la sección anterior supone fija la familia de elementos focales; al liberar la familia, la cota superior pasa a ser función del tamaño del marco. Tres átomos forman un elemento focal con masa 1. Este elemento focal tiene 7 subconjuntos no vacíos y su entropía de Deng es $\log_2 7$. Si se permite repartir la masa entre cualquier subconjunto no vacío del marco, ¿cuánto puede subir todavía la cota superior?

| Tamaño del elemento focal | Número de conjuntos × estados por conjunto | Número de permutaciones × estados por permutación |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| Total | 19 | 117 |

La columna de conjuntos también se puede contar de otra forma. Se elige un elemento focal $S$ y luego un $T$ no vacío dentro de él. Cada átomo tiene tres destinos: fuera de $S$, dentro de $S$ y fuera de $T$, o dentro de $T$. Restando el caso en que $T$ es vacío se obtiene $3^n-2^n$. Si se denota fuera de $S$ como $-1$ (falso), dentro de $S$ y fuera de $T$ como $1$ (verdadero) y dentro de $T$ como $0$ (semiverdadero), se ve por qué [la codificación ternaria de la entropía máxima de Deng](../structure.md) tiene al menos un 0 en cada fila. Esta restricción proviene del problema de conteo de aquí; al registrar observaciones cotidianas aún se pueden conservar juicios totalmente verdaderos o totalmente falsos.

Se comparan tres formas de verificación. Primero se toma el logaritmo de los totales de la tabla; luego se pide la cota superior usando solo el número de átomos; por último se genera la distribución que alcanza la cota superior y se calcula la entropía término a término.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

Usar solo un conjunto ternario da unos 1.44 bit menos que la cota superior del lado de conjuntos. Compara [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) y [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) para ver cuál usa la diferencia de potencias y cuál la recurrencia por longitud. Si en la práctica solo pueden aparecer algunos elementos focales de la tabla, hay que recalcular $Z$ con los elementos focales permitidos.

## 12.5　Varianza de la cantidad de información y transformación de temperatura {#temperature}

La entropía de Deng es el promedio de la cantidad de información de cada elemento focal ponderado por la masa; el mismo promedio puede venir de valores por término muy distintos. A y AB tienen cada uno la mitad de la masa. Repartiendo según el número de subconjuntos no vacíos, la masa unitaria de A es $1/2$ y la de AB es $1/6$. Al tomar el logaritmo negativo de ambos, las cantidades de información difieren en $\log_2 3$ bits. Con pesos iguales, la varianza de la cantidad de información es exactamente este cuadrado de la diferencia dividido entre cuatro.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` primero eleva a la potencia $t$ la masa de cada estado interno, luego multiplica por el número de estados y normaliza. Por tanto en este ejemplo

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

Cuando $t=2$, las masas de los dos elementos focales son 0.75 y 0.25, y la razón de masas unitarias es $0.75/(0.25/3)=9$. La varianza de la cantidad de información es $0.75\times0.25\times(\log_2 9)^2\approx1.8841$. Con $t=0$, las cuatro opciones internas tienen igual peso y la varianza de la cantidad de información baja a cero. Si se quiere recuperar la distribución de máxima entropía de todo el marco binario anterior, aún hay que añadir el elemento focal unitario $\{B\}$. Prueba a añadirlo con masa positiva a la entrada y luego tomar la potencia cero. [Artículo sobre la transformación de temperatura](https://doi.org/10.1016/j.physa.2026.131662) · [Código fuente de la varianza de cantidad de información](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6　Ejercicio　¿Qué se obtiene al maximizar la entropía y luego olvidar el orden? {#forget-order}

¿Cómo se cuentan los estados internos determina $g(A)$ y también la cota superior calculada arriba; proyectar la distribución ordenada de vuelta a conjuntos permite verificar si las dos convenciones de conteo dan el mismo número. Volvamos a los dos átomos. Convierte cada permutación de `ordered_max` anterior en un conjunto. Cuando dos órdenes se convierten en el mismo conjunto, primero suma sus masas y luego calcula la entropía de Deng. ¿Esperas que el resultado sea igual a la entropía de `unordered_max`?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**Respuesta.** Cada uno de los dos órdenes tiene cuatro estados internos; tras combinarlos, el conjunto de dos elementos ocupa $8/10$. Al contar directamente por conjuntos, solo ocupa $3/5$. Los 0.1320 bit de diferencia son exactamente la divergencia KL de la distribución proyectada respecto de la distribución óptima por conjuntos. Para llevar esta idea a grafos hay que especificar primero si las etiquetas de los vértices se distinguen, si las aristas tienen dirección y si los grafos isomorfos se combinan. Distintas disposiciones cambian $g(A)$.

Desde [el uso de la cantidad de información](../functions/math/stat/moment.md) hasta [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) y [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy), compara el conteo de estados internos. Lee también [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) para ver cómo el generador de eventos determina los pesos.

La entropía de Shannon, la no especificidad, la entropía de Deng y la entropía RPS se pueden comparar aquí, pero no sustituirse entre sí. Las preguntas que quedan están en el propio elemento focal: el conteo por conjuntos sigue tratando el elemento focal como un conjunto, los miembros no tienen orden ni relaciones de conexión; el conteo por permutaciones solo se usa para estados internos y entropía, y la combinación entre permutaciones y los elementos focales de grafo quedan para la siguiente unidad.

## 12.7　Recursos relacionados {#resources}

- **Curso abierto**　[Notas de clase de teoría de la información MIT 6.441](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) En el capítulo 1 se pasa de la entropía a la divergencia. Lee primero la desigualdad de la sección 2.1 y luego vuelve a la deducción de la entropía máxima para encontrar la condición de igualdad.
- **Libro gratuito**　El libro de MacKay [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) empieza por la probabilidad en el capítulo 2. Considera las dos evidencias iniciales como dos fuentes y piensa cuántos bits se necesitan para registrar la etiqueta de un elemento focal obtenida en un muestreo.
- **Libro de texto**　Lee el capítulo 2 «Entropía, entropía relativa e información mutua» de [el libro de teoría de la información de Cover y Thomas](https://doi.org/10.1002/047174882X.ch2). Primero extrae un elemento focal según la masa y luego extrae con igual probabilidad un estado interno suyo. Dedúcelo con la regla de la cadena de la entropía y mira a qué término de $H_g$ corresponde cada uno de los dos muestreos.
- **Recálculo en Python**　Usa [la función `entropy` de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) para comprobar el último ejercicio. Ordena las dos distribuciones en el orden 甲, 乙, 甲乙; pasa primero la distribución proyectada y luego la de máxima entropía. Si especificas `base=2`, la unidad del resultado es el bit.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8　Referencias (References) {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[Siguiente unidad　De conjuntos a permutaciones y conjuntos de grafos](graphset.md) · [Ruta de aprendizaje](index.md)
