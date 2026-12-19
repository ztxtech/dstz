# 20　Dos espectros del vector de masa

!!! abstract "Puntos clave del capítulo"
    - **Problema**: si existe un conjunto de coordenadas en el que fusiones como la conjunción o la diferencia simétrica actúen coordenada a coordenada, con transformación invertible, de modo que el resultado se pueda recuperar como vector de masa.
    - **Guía**: ¿qué coordenadas convierten el emparejamiento de la conjunción no normalizada en multiplicación punto a punto? Al multiplicar punto a punto los dos espectros e invertir, ¿se obtiene la diferencia simétrica o la intersección?
    - **Método**: la conjunción se multiplica término a término en coordenadas de función de comunalidad; la diferencia simétrica usa la matriz de Walsh–Hadamard (que es también un caso particular de la transformada de Fourier en frecuencias estándar).
    - **Límites**: ambas construcciones necesitan acordar el orden de los átomos para ordenar los índices; el producto de espectros de Walsh (y el producto de Fourier en frecuencias estándar) corresponde a la diferencia simétrica y no a la intersección.

**Estructura del capítulo**

```mermaid
mindmap
  root((Dos espectros del vector de masa))
    20.1 Transformada de Walsh–Hadamard
      Átomos con índice fijo
      Matriz de signos invertible
    20.2 Frecuencias de Fourier
      Una frecuencia con dos restricciones reales
      La rejilla corresponde a cuatro filas
    20.3 Producto de espectros
      La conjunción usa la función de comunalidad
      El producto de Walsh da la diferencia simétrica
    Límites
      Cambiar el orden de átomos reordena los índices
      Focales continuos sin tratar
```

### Repaso previo

La unidad 2 cambia la masa por la función de comunalidad $Q(A)=\sum_{B\supseteq A}m(B)$, es decir, suma las masas de los focales que contienen $A$; la conjunción no normalizada se convierte en ella en la multiplicación término a término $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Con el ejemplo de la unidad 2, $Q(\varnothing)=1$, $Q(\{a\})=0.9$, $Q(\{b\})=0.6$ y $Q(\{a,b\})=0.5$; dos evidencias con la misma tabla de masa e independientes multiplican los valores de $Q$ término a término y luego invierten, con lo que la masa de $\{a\}$ es $0.9^2-0.5^2=0.56$ y la del conjunto vacío es $1-0.9^2-0.6^2+0.5^2=0.08$. La conjunción de la unidad 4 empareja por intersección; contando todos los $2^n$ subconjuntos (incluidos el vacío y los de masa cero), con dos átomos hay que calcular 16 pares para 4 entradas, y con tres átomos 64 pares para 8 entradas; contando solo focales no vacíos son 9 y 49 pares, respectivamente. La unidad 17 cambia a nodos de árbol y la unidad 18 al muestreo, y cada una intercambia escala por hipótesis estructurales o por error aleatorio.

Estos métodos se quedan en coordenadas organizadas por subconjuntos. Las transformaciones directa e inversa de la función de comunalidad cuestan $O(n2^n)$ operaciones cada una y aún no se colocan junto a otro conjunto de coordenadas invertibles; asignar a cada focal un índice fijo, construir con coeficientes de signo una transformación y comprobar si en esas coordenadas la multiplicación término a término recupera la intersección o la diferencia simétrica no estaba definido antes.

### Limitaciones anteriores

- **Costo del emparejamiento**: contando todos los subconjuntos (incluidos el vacío y los de masa cero), con dos átomos hay 4 entradas y 16 emparejamientos; con tres átomos, 8 entradas y 64 emparejamientos; cada átomo añadido multiplica por cuatro el número de emparejamientos. Contando solo focales no vacíos son 9 y 49 pares.
- **Suma sobre subconjuntos**: para leer $\operatorname{Bel}(A)$ hay que sumar aún una vez más sobre los subconjuntos de $A$.
- **La conjunción no se descompone**: $m_{\cap}(S)$ queda determinado por las dos tablas completas; no existe una fórmula que dependa solo de $m_1(S)$ y $m_2(S)$.
- **Soluciones previas**: la unidad 17 cambia a nodos de árbol y la unidad 18 usa muestreo, a cambio de hipótesis estructurales o error aleatorio.
- **Las coordenadas de función de comunalidad no se compararon con el espectro**: la unidad 2 ya convierte la conjunción en multiplicación término a término mediante la función de comunalidad, con transformaciones directa e inversa de $O(n2^n)$ cada una, pero sin colocarlas junto a la transformación espectral.

### Ideas de esta unidad

- **La conjunción multiplica por coordenadas**: bajo la conjunción no normalizada, ambos soportan $S$ si y solo si cada uno contiene $S$, luego $Q_{\cap}(S)=Q_1(S)Q_2(S)$.
- **Costo de la conjunción**: $Q$ y $m$ están ligados por zeta/Möbius y hacen falta dos transformaciones directas, una inversión (de $O(n2^n)$ cada una) y $2^n$ multiplicaciones.
- **La diferencia simétrica va por operación de grupo**: en $(\mathbb{Z}_2)^n$ los caracteres son $(-1)^{|S\cap X|}$, que ordenados por $(S,X)$ forman la matriz de Walsh–Hadamard, invertible por ortogonalidad; la convolución de diferencia simétrica se vuelve multiplicación punto a punto en el espectro.
- **Los dos operan sobre cosas distintas**: el producto de espectros recupera $X\triangle Y$ y no $X\cap Y$; si ambos solo soportan $A$, el producto de espectros da el conjunto vacío y la conjunción da $A$ (20.3).

!!! important "Fórmula central"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{conjunción no normalizada})$$

### Límites y costos

- **Orden de los átomos**: ambas transformaciones necesitan acordar el orden de los átomos para ordenar los índices de entrada; cambiar el orden solo reordena los índices y el eje de frecuencias, y el resultado se permuta en consecuencia.
- **Crecimiento de escala**: cada átomo añadido hace que las frecuencias pasen de $2^n$ a $2^{n+1}$, con el mismo origen que el problema de escala de las unidades 17 y 18.
- **Número de frecuencias**: una frecuencia general da dos restricciones, parte real e imaginaria; contando frecuencias independientes, invertir $2^n$ componentes necesita al menos $2^{n-1}$ frecuencias (con masas reales, la frecuencia negativa y la positiva son conjugadas y no pueden contarse dos veces). Esta es una cota inferior de conteo; la interfaz de transformada inversa de esta página exige al menos dos puntos equidistantes por eje, así que la rejilla estándar $\{0,\pi\}^n$ usa las $2^n$ completas.
- **Lo que este capítulo no trata**: la discretización de focales continuos no se trata aquí; el orden y la estructura no están en las coordenadas de conjuntos y se dejan para las unidades 21 y 22.

!!! warning "Trampa frecuente"
    La multiplicación término a término de la función de comunalidad es la conjunción; el producto de espectros de Walsh (y el producto del espectro de Fourier en las frecuencias estándar $\{0,\pi\}^n$) da la convolución de diferencia simétrica (XOR), mientras que el producto de Fourier en frecuencias generales no es esa convolución. Si ambos solo soportan $A$, el producto de espectros de Walsh pone la masa $1$ en el conjunto vacío y la conjunción la pone en $A$.

## 20.1　Qué cuenta la transformada de Walsh–Hadamard {#walshhadamard}

Para que cada conjunto caiga en un índice, fije primero el orden de los átomos A, B. A ocupa el bit más bajo y B el siguiente. Los índices enteros 0, 1, 2, 3 guardan en orden el conjunto vacío, A, B y AB. Para cada conjunto de consulta $S$, los focales que comparten con él un número impar de átomos llevan signo negativo y los de número par signo positivo.

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| Consulta | Conjunto vacío | A | B | AB | Suma ponderada |
| --- | ---: | ---: | ---: | ---: | ---: |
| Conjunto vacío | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0.6 |
| B | +1 | +1 | −1 | −1 | −0.4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

Al consultar A, los focales que contienen A llevan signo negativo y el resto positivo, por lo que $W(A)=0.2-(0.3+0.5)=-0.6$. Al consultar AB, la masa total de los dos conjuntos puntuales iguala a la masa de AB, de modo que $W(AB)=0$. Los coeficientes de aquí representan la diferencia entre la masa del grupo con coincidencia par y la del grupo con coincidencia impar.

La matriz de signos $H$ es simétrica, cada fila tiene producto interno 4 consigo misma y 0 con las demás filas, así que $H^2=4I$. La transformada inversa repite las mismas sumas y restas y divide entre 4; en general, con $n$ átomos $H^2=2^n I$ y la inversa divide entre $2^n$; la inversión de Fourier depende también de la ortogonalidad discreta de una rejilla equidistante de periodo completo por eje. La cancelación en coma flotante puede dejar residuos de unos $10^{-17}$; el código comprueba la masa recuperada con error absoluto antes de redondear. [Cheng y Deng, Walsh–Hadamard transform](https://doi.org/10.1007/978-3-032-41960-6_30)

[![La coincidencia par aporta 0.2 y la impar −0.8, lo que da un coeficiente de Walsh de −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　Qué puede recuperar una frecuencia de la transformada de Fourier {#fourier}

La tabla de signos de la subsección anterior se calculó a mano consulta por consulta; aquí se pregunta cuántas incógnitas fija una frecuencia. Sean $u,v$ las frecuencias angulares de A y B, respectivamente, en radianes. Por cada átomo que contiene un focal, se suma el ángulo de fase correspondiente en el exponente. AB contiene los dos átomos a la vez y su ángulo de fase es $u+v$. Sustituyendo las masas de este ejemplo se obtiene

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

Un número complejo solo da dos restricciones reales, parte real y parte imaginaria. Si las cuatro celdas de masa son desconocidas, incluso con la masa total fijada en 1 normalmente no se pueden recuperar de forma única a partir de una sola frecuencia. Al hacer que $u,v$ tomen cada uno 0 o $\pi$ se obtienen cuatro frecuencias. Como $e^{-i\pi}=-1$, cada átomo con $\pi$ aporta un signo negativo por cada aparición en el focal, así que estas cuatro frecuencias corresponden exactamente a las cuatro filas de la tabla anterior.

El primer eje de la rejilla es A y el segundo B. Al recorrer en orden de fila, después de la frecuencia cero se lee primero $(0,\pi)$, que es el coeficiente de B, y luego el de A. Solo tras transponer queda el orden conjunto vacío, A, B, AB. `inverse_fourier_transform` recibe directamente la rejilla original.

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　Tras multiplicar espectros, ¿qué combinación se calcula {#_1}

El resultado de multiplicar punto a punto en el espectro no tiene por qué ser la conjunción; primero hay que confirmar a qué combinación corresponde al invertirlo. Para focales $X,Y$ extraídos de forma independiente, para que la intersección contenga un conjunto no vacío $S$ ambos deben contener $S$. Por eso la función de comunalidad de la conjunción no normalizada cumple $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Al multiplicar espectros de Walsh, el producto de los dos signos es

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

Los átomos que pertenecen a la vez a $X$ y a $Y$ aportan 0 o 2 al exponente y no cambian la paridad. Por tanto, la transformada inversa del producto de espectros de Walsh da la asignación de masa de la diferencia simétrica $X\triangle Y$. Si las dos evidencias solo soportan A, la intersección es A y la diferencia simétrica es el conjunto vacío.

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

El primer resultado tiene masa 1 en el conjunto vacío porque la diferencia simétrica de dos conjuntos iguales es vacía. `combine_vectors` calcula por defecto la conjunción no normalizada y el segundo resultado deja toda la masa en A. Si la segunda evidencia solo soporta B, ¿en qué conjunto ponen la masa 1 la diferencia simétrica y la intersección, respectivamente? Lea además el [artículo original de la transformada de Fourier](https://doi.org/10.1016/j.ins.2025.122818), el [código del espectro](../../api/math/matrix/spectral.md) y el [ejemplo de rejilla más densa](../matrix.md).

El costo es que el espectro solo reconoce conjuntos y no la forma interna del conjunto. Las permutaciones $(A,B)$ y $(B,A)$ caen, al proyectarse al conjunto de soporte, en la misma entrada de masa $\{A,B\}$; los caminos «primero B, luego A» y «primero A, luego B» dan la misma masa y ni el conflicto ni la fusión permiten leer el orden. La unidad 21 escribe el orden en la codificación y la unidad 22 hace que la misma estructura de grafo lleve su propio juicio: justo las componentes que aquí se pierden.

## 20.4　Recursos relacionados {#resources}

Genere la matriz de signos de orden cuatro con [`hadamard` de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html): `H = hadamard(4)`. Ordene la masa de este capítulo en el vector `m` según conjunto vacío, A, B, AB, compare `H @ m` con el resultado a mano y luego recupere el vector original con `H @ (H @ m) / 4`.

## 20.5　Referencias (References) {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[Unidad siguiente　Codificación por permutaciones y decisión por ordenación](ranking.md) · [Ruta de aprendizaje](index.md)
