---
title: Teoría de la evidencia continua · Integración, conflicto y fusión de intervalos aleatorios
description: Construye intervalos cerrados a partir de dos extremos aleatorios, calcula en el plano de extremos las probabilidades de que un intervalo caiga dentro, se interseque o cubra otro, y comprueba después con Python por qué la masa de conflicto de dos instrumentos independientes es un tercio.
image: assets/intervals.png
---

# 19　Evidencia continua y solapamiento de intervalos

!!! abstract "Puntos clave del capítulo"
    - **Problema**: Un instrumento informa de un intervalo cerrado $[l,r]$ con extremos continuos; cómo representarlo y combinarlo.
    - **Guía**: Cuando los extremos toman valores continuos, ¿se pueden enumerar todavía los elementos focales uno a uno? Un intervalo que cae dentro de $[a,b]$, que interseca $[a,b]$ o que cubre $[a,b]$, ¿a qué región del plano de extremos corresponde en cada caso? ¿Cómo se comparan los extremos de dos instrumentos respecto al conflicto?
    - **Método**: Ordenar para construir la densidad $f(l,r)=2$, integrar sobre tres regiones para obtener Bel, Pl y Q, y ordenar cuatro extremos para calcular el conflicto.
    - **Límite**: La densidad de los extremos debe darse de antemano, y que el conflicto sea $1/3$ exige que los cuatro extremos originales sean variables aleatorias continuas independientes e idénticamente distribuidas (extremos que coinciden con probabilidad cero); si los extremos se reducen a una rejilla finita, la conclusión cambia con la densidad de la rejilla y solo converge a $1/3$ al subdividir indefinidamente.

**Estructura del capítulo**

```mermaid
mindmap
  root((Evidencia continua y solapamiento de intervalos))
    19.1 Intervalos y tres regiones
      Densidad en el plano de extremos
      Contención, intersección y cobertura
    19.2 Conflicto entre dos instrumentos
      Ordenar cuatro extremos
      Refinamiento de la rejilla y límite
    Límites
      La densidad es un supuesto adicional
      Los elementos focales continuos no tienen índice finito
```

### Repaso anterior

La unidad 1 suma las masas de los elementos focales contenidos por completo en un evento para obtener la cota inferior $\operatorname{Bel}$ y suma las masas de los elementos focales que intersecan el evento para obtener la cota superior $\operatorname{Pl}$; la función de comunalidad $Q(S)=\sum_{T\supseteq S}m(T)$ de la unidad 2 suma las masas de los elementos focales que contienen $S$. La unidad 4 multiplica por pares los elementos focales de dos informes y los agrupa por intersección: el radar da 0.6 a lluvia y 0.4 al conjunto total, la estación terrestre da 0.3 a despejado y 0.7 al conjunto total, y los cuatro productos se agrupan en 0.18 para el conjunto vacío, 0.42 para lluvia, 0.12 para despejado y 0.28 para el conjunto total; bajo compatibilidad se divide después entre $1-K=0.82$. La unidad 18 usa la tabla de cuatro celdas de la unidad 14 (izquierda A 0.6, AB 0.4; derecha B 0.5, AB 0.5; valor exacto $K=0.3$) para mostrar cómo sustituir el recorrido por muestreo: extraer un elemento focal de cada lado según la masa y contar las intersecciones; de 10 000 extracciones, 2946 son conflictivas, lo que da $\hat K=0.2946$.

Todos estos cálculos exigen que los elementos focales puedan enumerarse y numerarse uno a uno: Bel, Pl y Q son sumas de un número finito de masas de elementos focales, la conjunción empareja elementos focales de ambos lados y el muestreo también extrae elementos focales uno a uno según la distribución de masas. Cuando un instrumento informa de intervalos cerrados con extremos continuos, hay infinitos elementos focales, no hay números de fila para ordenarlos y el emparejamiento no puede agotarse, así que la cota inferior, la cota superior y la masa de conflicto no pueden leerse con un número finito de sumas; antes no había contenido sobre cómo definir en el plano de extremos las probabilidades de caer dentro, intersecar y cubrir, ni sobre cuál debería ser la masa de conflicto de dos instrumentos independientes.

### Limitaciones de lo anterior

- **Lista finita de elementos focales**: Los elementos focales de las dieciocho unidades anteriores son finitos; con diez mil en cada lado, los pares son unos cien millones, y el muestreo de la [unidad 18](sampling.md) también se limita a elementos focales finitos.
- **Intervalos no numerables**: Los intervalos no tienen número de fila y no pueden enumerarse uno a uno; los pares son infinitos y Bel no puede leerse con un número finito de sumas; tampoco había antes una regla para escribir lecturas continuas como densidad de extremos.
- **Regiones continuas sin definir**: A qué región del plano de extremos corresponde que un intervalo caiga dentro de $[a,b]$, que interseque $[a,b]$ o que lo cubra, y cómo integrar sobre ella, no se había definido antes.

### Ideas de esta unidad

- **Intervalo aleatorio**: Se extraen independientemente dos números uniformes de $[0,1]$; el menor es $L$ y el mayor $R$, y el intervalo cerrado $[L,R]$ es el elemento focal.
- **Densidad de extremos**: Para $l<r$, los pares originales $(l,r)$ y $(r,l)$ dan el mismo par de extremos tras ordenarse, así que $f(l,r)=2$, con soporte $0\le l\le r\le1$ y área $1/2$.
- **Tres regiones** ($0\le a\le b\le1$): integrar sobre $a\le l\le r\le b$ da $(b-a)^2$; sobre $l\le b,\ r\ge a$ da $1-a^2-(1-b)^2$; sobre $l\le a,\ r\ge b$ da $2a(1-b)$.
- **Masa de conflicto**: Tras ordenar los cuatro valores extraídos, la posición del primer instrumento forma $\binom{4}{2}=6$ combinaciones equiprobables; solo las dos primeras o las dos últimas quedan separadas, así que el conflicto es $2/6=1/3$.
- **La rejilla cambia el resultado**: Al reducir los extremos a una rejilla finita, los extremos pueden coincidir y el contacto cuenta como intersección, por lo que la masa de conflicto se desplaza con la densidad de la rejilla (19.2).
- **Condiciones**: Cada instrumento forma su intervalo ordenando dos lecturas originales continuas independientes e idénticamente distribuidas; las dos fuentes son mutuamente independientes y usan la misma distribución continua (lo que hace que las cuatro lecturas originales sean i.i.d.); en ese caso el conflicto depende solo de la estructura de orden y vale $1/3$. Si solo se da una densidad continua arbitraria de intervalos (como $f(l,r)=6(1-r)$), el conflicto puede no ser $1/3$ aunque las dos fuentes sean i.i.d.

!!! important "Fórmula central"
    $$f(l,r)=2,\quad 0\le l\le r\le1;\qquad \operatorname{Bel}=(b-a)^2,\ \operatorname{Pl}=1-a^2-(1-b)^2,\ Q=2a(1-b),\quad 0\le a\le b\le1$$

### Límites y costos

- **La densidad es una elección**: La uniforme es solo la elección de esta página; si la distribución de extremos del instrumento tiene otro origen, primero hay que obtener la densidad del modelo de lectura. Al cambiar la densidad sobre el mismo soporte, las condiciones de clasificación de cada región de 19.1 no cambian, solo cambia el integrando; si la nueva densidad no se puede factorizar como $2g(l)g(r)$ (es decir, no es el resultado de ordenar dos lecturas independientes de una misma distribución continua), la probabilidad de conflicto de 19.2 cambia en general.
- **Masa puntual exacta**: Cuando el instrumento informa de puntos exactos con probabilidad positiva, la masa sobre la diagonal debe contarse aparte.
- **Lectura puntual**: En un modelo sin masa puntual exacta, para $a=b=0.5$, $\operatorname{Pl}=Q=0.5$, y la probabilidad de caer por completo dentro es cero.
- **No es una distribución de tamaños**: La densidad describe qué intervalos informa el instrumento, no la distribución de tamaños dentro del intervalo; mezclarlas lleva a leer mal Bel y Pl.
- **Sin índices finitos para emparejar**: La sección 19.2 de esta página solo deduce el conflicto y el Pl puntual de dos observaciones independientes del mismo modelo; la densidad de fusión de una conjunción continua general se obtiene del producto de comunalidades y de derivadas parciales mixtas, como se indica en la implementación y la documentación de la API, y no se deduce aquí; para aplicar métodos matriciales o espectrales del marco finito, primero hay que discretizar los extremos.

!!! warning "Error frecuente"
    Con una rejilla de 101 puntos, el conflicto sigue siendo aproximadamente 0.327 y no $1/3$; contar el contacto como intersección reduce el conflicto, y solo el refinamiento infinito converge.

## 19.1　Contención, intersección y cobertura de intervalos {#_1}

Esta página toma como elementos focales los intervalos cerrados que dos instrumentos informan sobre una misma magnitud. Cada vez, un solo instrumento extrae de forma independiente y uniforme dos números de $[0,1]$; el menor es $L$ y el mayor $R$, y el intervalo $[L,R]$ es un informe. La densidad conjunta de los extremos es $f(l,r)=2$ ($0\le l\le r\le1$), el triángulo de soporte tiene área $1/2$ y la integral da masa total 1.

Los intervalos no se pueden enumerar uno a uno, pero sí las regiones del plano de extremos: para determinar si un intervalo informado cae por completo dentro de $[a,b]$, si interseca $[a,b]$ o si cubre $[a,b]$, primero se delimitan tres regiones. Toma $0\le a\le b\le1$, con variables de integración el extremo izquierdo $l$ y el extremo derecho $r$.

| Pregunta | Condición | Resultado |
| --- | --- | --- |
| Todo el segmento está dentro, Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| Al menos un punto en común, Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| Cubre todo el objetivo, Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

Bel exige que las dos extracciones caigan dentro de $[a,b]$, con probabilidad $(b-a)^2$. Para Pl, los intervalos son disjuntos solo cuando los dos números son menores que $a$ o ambos mayores que $b$, así que se restan $a^2$ y $(1-b)^2$ de 1. La función de comunalidad $Q$ exige que el extremo izquierdo no supere $a$ y que el extremo derecho no sea menor que $b$; al integrar sobre el rectángulo se obtiene $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$. Con otras densidades de extremos se integra sobre la región correspondiente de la tabla. [Smets 2005, ecuaciones (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![Para el intervalo de 0.25 a 0.75, las tres regiones sombreadas dan Bel 0.25, Pl 0.875 y Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

En la figura se toma $a=0.25$ y $b=0.75$. El eje horizontal es el extremo izquierdo y el eje vertical, el extremo derecho. Dentro del triángulo de soporte la densidad es uniforme e igual a 2, así que multiplicar el área de cada región oscura por 2 da los valores de la figura.

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

Cuando $a=b=0.5$, tanto la intersección como la cobertura exigen que el intervalo contenga el punto medio, así que $\operatorname{Pl}=Q=0.5$. Caer por completo dentro de un solo punto exige $L=R=0.5$, con probabilidad cero. Cuando el objetivo se amplía a $[0,1]$, todos los intervalos caen dentro de él; dentro del soporte $[0,1]$, solo $L=0,R=1$ lo cubre, y ese evento tiene probabilidad cero, así que $Q=0$. Si el instrumento informa de puntos exactos con probabilidad positiva, hay masa de probabilidad sobre la diagonal del plano de extremos, que debe contarse aparte de la integral bidimensional de densidad.

## 19.2　Cuándo entran en conflicto dos instrumentos independientes {#_2}

Las tres regiones anteriores solo dicen dónde caen las lecturas de un instrumento; al combinar dos lecturas, el conflicto proviene de que los dos intervalos no se intersecan, así que hay que extraer dos pares de extremos a la vez. Supón que cada instrumento produce lecturas de forma independiente según el modelo de 19.1 (las dos fuentes están idénticamente distribuidas y son mutuamente independientes). Sean $L_{\ast}=\max(L_1,L_2)$ y $R_{\ast}=\min(R_1,R_2)$. Si $L_{\ast}\le R_{\ast}$, la intersección es el intervalo cerrado $[L_{\ast},R_{\ast}]$; en caso contrario hay conflicto. El contacto exacto también cuenta como intersección y tiene probabilidad cero en este modelo.

Los cuatro valores originales extraídos son i.i.d.; tras ordenarlos, las dos posiciones que ocupa el primer instrumento forman $\binom{4}{2}=6$ combinaciones equiprobables. Los dos intervalos solo quedan separados cuando el primero ocupa las dos primeras posiciones o las dos últimas, así que la masa de conflicto es $2/6=1/3$. Si se reducen los extremos a $n$ puntos equidistantes de una rejilla (numerados $0,\ldots,n-1$), cada instrumento extrae con reemplazo dos extremos de esos $n$ puntos de forma independiente (se permite que los dos extremos de un mismo instrumento coincidan) y luego los ordena, contando el contacto todavía como intersección. Entre las extracciones ordenadas, las que tienen índice máximo $k$ son $(k+1)^2-k^2=2k+1$; las dos extracciones ordenadas del otro intervalo, ambas estrictamente mayores que $k$, son $(n-1-k)^2$; el factor 2 representa el intercambio de las dos fuentes arriba y abajo, por lo que tras ordenar los cuatro extremos la probabilidad de conflicto es $\frac{2}{n^4}\sum_{k=0}^{n-1}(2k+1)(n-1-k)^2$. Para $n=11$ es $370/1331\approx0.278$, para $n=101$ unos 0.327, para $n=1001$ unos 0.333, y solo con refinamiento infinito se alcanza $1/3$. `raw.bel(0, 1)` acumula las masas de todas las intersecciones no vacías y da $1-1/3=2/3$. Pasar dos veces el mismo objeto `sensor` solo significa que dos instrumentos independientes tienen la misma densidad, no que una misma lectura se haya reenviado dos veces; la implementación calcula el producto como dos fuentes independientes.

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

La intersección contiene el punto medio si y solo si los dos intervalos contienen el punto medio. Por independencia, el Pl puntual antes de normalizar es $0.5^2=0.25$. Contener el punto medio ya garantiza que la intersección sea no vacía, así que condicionar a que la intersección sea no vacía solo exige dividir entre la probabilidad de compatibilidad $2/3$, lo que da 0.375.

**Variante.** Cambia el punto medio por $x\in[0,1]$; la probabilidad de que un solo instrumento lo cubra es $2x(1-x)$. El Pl puntual normalizado es $[2x(1-x)]^2/(2/3)$; en los extremos $x=0,1$ vale 0, y en el punto medio $x=0.5$ vale $0.375$. Prueba este resultado con $x=0.25$.

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

Si una de las dos lecturas es solo una copia reenviada de la primera, los dos registros están completamente correlacionados y no constituyen una segunda fuente independiente; en ese caso la intersección es el intervalo original, un solo instrumento tiene $\operatorname{Pl}(0.5)=0.5$, y no se puede aplicar la fórmula de `combine` independiente (de lo contrario se obtendría 0.375); véanse las fuentes duplicadas de la unidad 5. Continúa con el [conflicto condicional del tercer instrumento](../evidence.md#interval-evidence) y con el [código fuente de la fusión de intervalos](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine).

Lo que queda sin resolver es la estructura de la combinación: la intersección de elementos focales continuos sigue siendo un intervalo, y la sección 19.2 de esta página solo deduce el conflicto y el Pl puntual de dos observaciones independientes del mismo modelo; la densidad de fusión de una conjunción continua general se obtiene del producto de comunalidades y de derivadas parciales mixtas, no tiene índices finitos que ordenar y no se deduce aquí; para aplicar métodos matriciales o espectrales del marco finito, primero hay que discretizar los extremos.

## 19.3　Recursos relacionados {#resources}

Comprueba la función de comunalidad con la [doble integral de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html). La integral exterior es sobre el extremo izquierdo y la interior sobre el extremo derecho. `dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` da 0.125. Ten en cuenta que el integrando recibe primero la variable interior `r`.

## 19.4　Referencias (References) {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[Unidad siguiente　Dos espectros del vector de masa](spectral.md) · [Ruta de aprendizaje](index.md)
