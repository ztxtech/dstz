# El método matricial de Smets y la combinación rápida

El radar anuncia lluvia y la estación terrestre anuncia despejado. En la [tabla de intersecciones de los dos pronósticos](evidence.md#forecast-conflict) calculamos un conflicto de 0.18. Con solo cuatro celdas, rellenar la tabla celda por celda es cómodo. Supóngase que los dos informes tienen 1.024 focales cada uno: habría que rellenar más de un millón de celdas. ¿Se puede calcular directamente cada entrada del resultado?

La idea de Smets cambia de pregunta. Para cada conjunto $A$, primero se pregunta si la intersección **contiene** $A$, y después se recupera la masa de las intersecciones que son **exactamente** $A$. La primera pregunta pueden responderla por separado las dos fuentes, y al final se multiplican los valores de la misma posición.

## Dejar primero una respuesta comprobable

Supóngase que las dos fuentes son independientes y hablan del tiempo en el mismo lugar y momento. El radar asigna 0.6 a lluvia y la estación terrestre 0.3 a despejado, dejando cada una el resto de su masa al conjunto total. Sea $R$ lluvia, $D$ despejado y $\Omega=\{R,D\}$. Ejecute los bloques de código en orden con el backend NumPy predeterminado.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Las cuatro posiciones son, en orden, conjunto vacío, lluvia, despejado y conjunto total. `conjunctive_rule` interseca por pares y suma los productos con la misma intersección. Solo el par «lluvia con despejado» tiene intersección vacía, así que la primera entrada es $0.6\times0.3=0.18$. Los dos vectores de masa deben usar el mismo `frame`; de lo contrario las posiciones de lluvia y despejado se desalinean.

## Por qué con una función común basta multiplicar

[![Multiplicar las funciones de comunalidad fila por fila e invertir produce las masas 0.18, 0.42, 0.12 y 0.28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

Sean $B,C$ los conjuntos candidatos de los dos informes. Para que su intersección contenga un conjunto dado $A$, ambos lados deben contener $A$.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

Al sumar las masas de todos los focales de un informe que contienen $A$ se obtiene la función de comunalidad $q(A)$. La independencia hace que la masa conjunta de cada par de focales sea igual al producto de las dos. Por eso la suma sobre todos los pares se puede separar.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

Por ejemplo, los dos focales del radar permiten lluvia y de la estación terrestre solo el conjunto total permite lluvia. Tras la conjunción, la masa que permite lluvia es $1\times0.7=0.7$, que incluye además el 0.28 que permite los dos tiempos.

| Conjunto a contener | Radar $q_1$ | Estación $q_2$ | Ambos contienen $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| Conjunto vacío | 1 | 1 | 1 |
| Lluvia | 1 | 0.7 | 0.7 |
| Despejado | 0.4 | 1 | 0.4 |
| Conjunto total | 0.4 | 0.7 | 0.28 |

## Escribir esta tabla como matriz

Trate la masa $m$ como vector columna. Las filas de la matriz $M_q$ son los conjuntos que se consultan y las columnas son los focales que aportan masa. Escriba 1 cuando el conjunto de la columna contiene al de la fila y 0 en los demás casos. La segunda fila selecciona lluvia y el conjunto total, y produce exactamente el «permite lluvia» anterior.

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` hace el producto escalar de cada fila de la matriz con el vector de masa. Al combinar se usa `q1 * q2` como **multiplicación elemento a elemento** (producto de Hadamard, escrito $\odot$), que conserva una respuesta por conjunto. El producto escalar `q1 @ q2` de dos vectores unidimensionales suma las cuatro entradas y produce 2.38, con el que ya no se distingue lluvia de despejado.

### Recuperar la masa desde la función de comunalidad

Se calcula desde el fondo de la tabla hacia arriba. El conjunto total no tiene un superconjunto mayor, de modo que su masa es 0.28. La masa que solo apoya lluvia es $0.7-0.28=0.42$ y la que solo apoya despejado es $0.4-0.28=0.12$. Al restar estas tres entradas del total 1, al conjunto vacío le quedan 0.18. Este paso se llama inversión de Möbius.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

El código resuelve directamente la ecuación $M_qm_{\cap}=q_{\cap}$. `matrix_rule` reúne la transformación, la multiplicación y la resolución en una sola llamada.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

La conjunción conserva primero el conflicto. Para normalizar según la regla de Dempster, divida las masas no vacías entre el total no vacío 0.82 y ponga el conjunto vacío a cero. Con conflicto total el total no vacío es cero y `ds_rule` lanza `ValueError`.

Observe la primera fila de la tabla. Todos los conjuntos contienen al conjunto vacío, así que $q(\varnothing)$ de la transformación vectorial es la **masa total** e iguala 1 incluso tras la conjunción. El conflicto se lee en `raw[0]`. La consulta escalar [`q`](../api/math/func.md#dstz.math.func.q) de DSTZ solo suma focales no vacíos, así que en este ejemplo consultar el conjunto vacío da 0.82.

### Cómo la matriz de combinación de Smets se vuelve diagonal

Fije el informe del radar y denote como matriz $S_1$ la operación «conjuntar con el radar». Smets la llama matriz de especialización de Dempster (specialization matrix). Si la estación terrestre diera toda su masa al $j$-ésimo conjunto, ¿adónde iría esa masa tras la conjunción? La columna $j$ da la respuesta. El término $\operatorname{diag}(q_1)$ de la fórmula coloca las entradas de $q_1$ en la diagonal y rellena el resto con ceros.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

El índice 2 corresponde a despejado. La masa 0.6 con la que el radar solo apoya lluvia cae al conjunto vacío al intersecarse con despejado, y el resto 0.4 queda en despejado. La estación terrestre da realmente 0.3 a despejado, de modo que esta columna aporta $0.3\times0.6=0.18$ de conflicto.

En coordenadas de masa, una columna puede repartir masa en varias posiciones. En coordenadas de función de comunalidad, $M_q S_1 M_q^{-1}$ solo tiene valores en la diagonal. La componente $j$ solo se multiplica por su propio coeficiente $q_1[j]$. Esa es la interpretación matricial de la multiplicación término a término.

## Qué matriz cambiar al tomar la unión

La regla disyuntiva entrega la masa de cada par de focales a la unión. Para que la unión caiga dentro de $A$, ambos lados deben caer dentro de $A$. Por eso se usa la suma sobre subconjuntos $b$ (implicability), que incluye también la masa del conjunto vacío. Con el mismo orden de subconjuntos, la matriz de suma sobre subconjuntos $M_b$ es exactamente la transpuesta de $M_q$.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

Esta vez las uniones de las cuatro parejas son el conjunto total. Al cambiar a una entrada con conflicto hay que distinguir $b(A)$ de la creencia $\operatorname{Bel}(A)$: difieren en $m(\varnothing)$. Con `powerset_transform(..., domain="implicability")` se conserva ese término.

## Dónde se ahorra el cómputo

La matriz explícita permite comprobar cada coeficiente. En el cálculo por lotes real, `powerset_transform` aprovecha la estructura repetida de la matriz y suma y resta por bits binarios. Con el vector del radar, se procesa primero el bit de lluvia y luego el de despejado. En cada ronda solo se emparejan las dos posiciones que difieren en ese bit.

| Paso | Conjunto vacío | Lluvia | Despejado | Conjunto total |
| --- | ---: | ---: | ---: | ---: |
| Masa inicial | 0 | 0.6 | 0 | 0.4 |
| Sumar la componente con lluvia a la componente sin lluvia correspondiente | 0.6 | 0.6 | 0.4 | 0.4 |
| Sumar la componente con despejado a la componente sin despejado correspondiente | 1 | 1 | 0.4 | 0.4 |

Al terminar la segunda ronda, las cuatro posiciones son exactamente el resultado de `Mq @ left`. La inversión cambia la suma de cada par por una resta. Para procesar varios informes a la vez, coloque los subconjuntos en la última dimensión. Abajo cada informe ocupa una fila, de modo que para comprobar la multiplicación matricial hay que multiplicar por la transpuesta `Mq.T` a la derecha.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Con $n$ átomos, una transformación rápida hace $n$ rondas y en cada una actualiza $2^{n-1}$ posiciones. Dos transformaciones directas, una inversa y $2^n$ multiplicaciones intermedias suman un tiempo de $O(n2^n)$, y cada vector ocupa $O(2^n)$ espacio.

Con 10 átomos, enumerar por pares dos tablas de masa completas exige comprobar $4^{10}=1\,048\,576$ pares. Según los pasos matemáticos, las tres transformaciones hacen 15.360 sumas y restas y entre las dos funciones de comunalidad solo hace falta multiplicar 1.024 componentes correspondientes. El tiempo real depende además del backend, la lectura y escritura de arrays y el tamaño del lote. Por ejemplo, la implementación de NumPy multiplica en cada ronda por un factor de signo. Los dos pronósticos iniciales solo tienen dos focales cada uno, así que calcular directamente las cuatro intersecciones es muy cómodo.

### Ejercicio　Cuando llega un tercer informe independiente

Una tercera fuente asigna 0.5 a lluvia y 0.5 al conjunto total. Prediga primero el conflicto. El 0.18 original sigue en el conjunto vacío y, de la masa 0.12 que solo apoyaba despejado, otra mitad se cruza con lluvia; el conflicto debe subir a 0.24. Si solo interesa el resultado final, se puede multiplicar siempre en el espacio de funciones de comunalidad e invertir una sola vez al final.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

Aquí `axis=0` multiplica a lo largo de las fuentes y conserva todos los subconjuntos. Reenviar el mismo pronóstico vuelve a contar el apoyo de la misma fuente, así que antes de usar este método hay que comprobar el origen del mensaje.

## Qué se puede leer cuando la frecuencia vale cero y π

Conserve el orden de subconjuntos `∅, A, B, AB`. En el origen todas las masas tienen el mismo signo, por lo que el valor espectral es 1.
Ajuste la frecuencia de A a π y las dos componentes que contienen A cambian de signo. En el ejemplo siguiente la masa que contiene A es
`0.3 + 0.5 = 0.8`, y el valor en esa frecuencia es `0.2 - 0.8 = -0.6`.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

Con solo esos vértices se pueden recuperar todas las masas. Si además se quiere ver la fase en frecuencias intermedias, extienda una rejilla según el orden de los átomos, con cada eje desde 0 y tomando un periodo completo con espaciado uniforme, sin repetir el 2π. `indexing="ij"` garantiza que el primer eje corresponda a A y el segundo a B.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

La derivada parcial mixta de la transformada de Fourier en el origen multiplicada por $i^{|S|}$ da exactamente la masa de los focales que contienen $S$, es decir, $q(S)$.
Por eso `powerset_transform(m)` puede calcular de una vez todos los momentos mixtos en el origen. Multiplicar los espectros de Walsh–Hadamard de dos evidencias e invertir da la diferencia simétrica. Si ambos lados solo apoyan A, el XOR pone la masa en el conjunto vacío y el XNOR en el conjunto total.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

Véase [Fourier transform of basic probability assignment, ecuaciones (22)–(24), (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) y [Walsh-Hadamard Transform of Basic Probability Assignment, ejemplo 2, proposición 8](https://doi.org/10.1007/978-3-032-41960-6_30).

## Elegir la interfaz y leer las fuentes

| Datos disponibles | Por dónde empezar |
| --- | --- |
| Un diccionario con pocos focales | Use la [intersección por pares](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) para conservar el conflicto |
| Querer comprobar la matriz fila por fila | Use [construir la matriz de transformación](functions/math/matrix/const.md) y [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) |
| Dos lotes de vectores ya codificados | Use [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) para conjuntar o disjuntar |
| Varios informes independientes, solo se quiere la masa final | Use [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform), multiplique a lo largo de las fuentes e invierta una vez |

- P. Smets (2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). El [manuscrito público del autor](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18), sección 3, trata la transformación rápida; las tablas 11 y 12 de la sección 10.1 dan la diagonalización de las matrices de conjunción y disyunción, respectivamente. Las matrices `QfrM` y `BfrM` del artículo corresponden a $M_q$ y $M_b$ de aquí.
- R. Kennes y P. Smets (UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). Compare la transformación rápida con la implementación de [`powerset_transform`](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) y observe cómo se emparejan los subconjuntos en cada ronda.
