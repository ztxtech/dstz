# 14　Descomposición canónica, conflicto interno y retracción de evidencia

!!! abstract "Puntos clave del capítulo"
    - **Problema**: ¿Puede una tabla combinada descomponerse en un único conjunto de factores simples y en qué término cae la masa de conflicto eliminada por la normalización?
    - **Preguntas guía**: ¿Cómo se deducen las ponderaciones de cada factor a partir de la tabla combinada tras multiplicar las funciones de común de dos factores simples? Si solo se sabe que al menos uno es fiable, ¿cómo se intercambia la dirección disyuntiva mediante complementos? Tras tomar logaritmos para convertir el producto en suma, ¿cómo se separa término a término cada ponderación?
    - **Método**: Tomar el logaritmo de la función de común y resolver término a término $w(S)$ mediante inversión de Möbius sobre superconjuntos; en la dirección disyuntiva se cambian los conjuntos por sus complementos.
    - **Fronteras**: La conjunción exige $m(\Omega)>0$ y la disyunción exige que la masa del conjunto vacío de la tabla original sea positiva; las ponderaciones pueden superar 1; la retracción requiere además conservar la tabla conjuntiva sin normalizar y la función de común.

**Estructura del capítulo**

```mermaid
mindmap
  root((Descomposición canónica y retracción de evidencia))
    14.1 Funciones de soporte simples
      Subconjuntos con ponderación
      El factor asigna w al conjunto completo
    14.2-14.3 Dualidad e inversión
      Cambiar el subconjunto por su complemento
      Tomar logaritmos y separar término a término
    14.4 Huellas de la normalización
      Ponderación del conjunto vacío 1/0.7
    14.5-14.6 Ponderaciones y retracción
      Ponderación del subconjunto no vacío 4/3
      Dividir por la función de común e invertir
    Fronteras
      Exigir masa de Ω mayor que 0
      Conservar la tabla sin normalizar
```

### Repaso de las unidades anteriores

La unidad 1 suma las masas de los elementos focales contenidos por completo en un evento para obtener la cota inferior Bel y suma las masas de los elementos focales que intersecan el evento para obtener la cota superior Pl. La unidad 2 cambia la masa por la función de común $Q(S)=\sum_{T\supseteq S}m(T)$, que suma las masas de los elementos focales que contienen $S$, hace que la conjunción sin normalizar se multiplique término a término en $Q$ y da los pasos para invertir de las cotas de vuelta a la masa. La unidad 4 multiplica por pares dos informes y los agrega por intersección: el radar da 0.6 a lluvia y 0.4 al conjunto completo, la estación terrestre da 0.3 a despejado y 0.7 al conjunto completo; tras emparejar quedan conjunto vacío 0.18, lluvia 0.42, despejado 0.12 y conjunto completo 0.28; bajo la condición de compatibilidad los términos no vacíos se dividen entre $1-K=0.82$ y la masa de lluvia pasa a $0.5122$. La unidad 5 compara el destino de la masa del conjunto vacío y en la sección 5.6 descompone las fuentes repetidas en factores de soporte simples, tomando la ponderación menor para un mismo factor.

Estas unidades o acumulan/invierten una sola evidencia o calculan la tabla combinada en sentido directo. En la tabla combinada, los productos de distintos pares de elementos focales ya se han sumado en la misma celda, y la normalización quita la masa del conjunto vacío de la tabla; partiendo de la tabla no se distinguen las contribuciones de cada informe ni se ve de cuántos informes se compone. Para resolver término a término cada factor y retraer uno de ellos, hace falta una coordenada en la que la conjunción se haga término a término y la operación inversa esté definida.

### Limitaciones anteriores

- **Coordenadas de masa**: La conjunción se hace por pares; las contribuciones de distintos factores a la misma celda se suman y del total no se separa cada término.
- **No se ve el número de informes**: Un informe que da 0.6 a A y 0.4 al conjunto completo produce la misma tabla que dos informes en la misma dirección que dejan cada uno $\sqrt{0.4}$ al conjunto completo; desde la tabla no se ve de qué informes se compone y por tanto no se puede decidir cuál retraer.
- **El conflicto no deja rastro**: La unidad 4 divide la parte que no coincide entre la constante de normalización y registra la masa del conjunto vacío como $K$; la unidad 5 compara los cuatro destinos de la masa del conjunto vacío; el radar y la estación terrestre dan conjunto vacío 0.18, lluvia 0.42, despejado 0.12 y conjunto completo 0.28; tras dividir entre 0.82, lluvia es 0.5122; en la tabla normalizada no hay masa de conjunto vacío y el conflicto solo queda en el escalado de las otras tres celdas.
- **Solo se calculó en sentido directo**: La multiplicación de funciones de común de la unidad 2 y la agregación por intersección de la unidad 4 calculan la tabla combinada a partir de informes conocidos; aún no está definido deducir de la tabla combinada los factores de cada informe. Retraer un informe caducado requiere primero dividir por su factor correspondiente y luego invertir (14.6), paso que antes no existía.

### Aportes de la unidad

- **Función de común**: $Q(S)=\sum_{T\supseteq S}m(T)$ representa la probabilidad de que un elemento focal aleatorio contenga $S$; la intersección contiene $S$ si y solo si ambos elementos focales contienen $S$, y la conjunción independiente multiplica término a término la función de común.
- **Por qué tomar logaritmos**: Un factor simple que soporta $T$ contribuye 1 a $Q(S)$ cuando $S\subseteq T$ y contribuye $w(T)$ en caso contrario; tomar logaritmos convierte el producto en suma y la inversión de Möbius sobre superconjuntos separa término a término, donde cada término corresponde a un solo subconjunto (14.3).
- **Disyunción**: Tomar complementos intercambia la conjunción y la disyunción; exige que la masa del conjunto vacío de la tabla disyuntiva original sea positiva; tras tomar complementos se convierte en la masa del conjunto completo de la tabla conjuntiva (14.2).
- **Huellas de la normalización**: Dividir entre 0.7 para $S$ no vacío solo amplía $Q(S)$ en la misma proporción y $Q(\Omega)/Q(S)$ no cambia; solo $Q(\varnothing)$, siempre igual a 1, no cambia con ello, por lo que la descomposición produce una ponderación generalizada adicional; la sección 14.4 lo comprueba con $K=0.3$.

!!! important "Fórmula central"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### Fronteras y costo

- **El logaritmo debe estar definido**: La conjunción exige $m(\Omega)>0$ y la disyunción exige que la masa del conjunto vacío de la tabla original sea positiva; si solo se reparte masa entre los dos conjuntos unitarios A y B, $Q(\Omega)=0$ y el algoritmo de ponderaciones finitas de 14.3 llega aquí a su límite.
- **Ponderaciones mayores que 1**: El $1-w$ asignado a ese subconjunto es negativo y el factor ya no corresponde a un informe; la ponderación del conjunto vacío en 14.4, $w(\varnothing)=1/0.7\approx1.4286$, y $w(A)=4/3$ tras añadir la estación C en 14.5, muestran que el factor generalizado solo se encarga del escalado.
- **La retracción requiere archivo**: Hay que conservar la tabla conjuntiva sin normalizar y la función de común del informe retraído; cada $Q_2(S)$ del informe retraído debe ser positiva, de lo contrario la división término a término produce $0/0$ (14.6). En 14.6 dos informes de la misma dirección que dejan cada uno $\sqrt{0.4}$ dan la misma tabla que un solo informe, así que para localizar el registro caducado todavía hay que consultar el número de fuente.
- **Valores puntuales**: Todo el conjunto de ponderaciones es un valor puntual calculado de una tabla; no dice cuán exacto es si el informe proviene de una muestra; cómo dar cotas cuando los parámetros se determinan a partir de una muestra lo retoma la unidad 15.

!!! warning "Errores frecuentes"
    Truncar $w(\varnothing)=1.4286$ o escribirlo por separado como un informe ordinario produce errores: el conjunto vacío recibe una masa negativa; esta ponderación se encarga del escalado al reconstruir, y truncarla vuelve a introducir el conflicto original (14.4).

## 14.1　Dos soportes simples combinados {#_1}

Al retraer hay que eliminar un solo informe; veamos primero qué tabla resulta al combinar dos informes de este tipo. El envío está en una de las dos estaciones A y B, y el conjunto completo se denota $\Omega$. El primer clasificador da un soporte de 0.6 a A y deja el resto al conjunto completo. El segundo da un soporte de 0.5 a B y también deja el resto al conjunto completo. Un informe que solo asigna masa a un subconjunto propio no vacío y al conjunto completo se llama **función de soporte simple**. Denotando con $w$ la masa que se deja al conjunto completo, los $w$ de los dos factores son 0.4 y 0.5 respectivamente.

[![Los dos soportes asignan 0.30 al conflicto, 0.30 a A, 0.20 a B y 0.20 al marco completo.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

Las cuatro celdas son, en orden, conjunto vacío, A, B y conjunto completo. Suponiendo que los dos informes son independientes, se toma la intersección por pares y se multiplican las masas correspondientes. A proviene de que el primer informe soporta A y el segundo conserva el conjunto completo, con masa $0.6\times0.5=0.3$. Cuando los dos informes soportan A y B respectivamente, la intersección es vacía y la masa de conflicto también es $0.6\times0.5=0.3$.

## 14.2　Direcciones de descomposición de la conjunción y la disyunción {#dual}

La descomposición conjuntiva supone que ambos informes son válidos; cuando solo se sabe que al menos uno es fiable, la combinación pasa a la regla disyuntiva y los factores también se recalculan en la dirección disyuntiva. La regla disyuntiva toma la unión de cada par de elementos focales, y las dos direcciones se intercambian mediante complementos. Para verificar la dualidad entre disyunción y conjunción, primero se toman los complementos de los elementos focales de los dos soportes simples del ejemplo anterior; entonces el conjunto completo se convierte en el conjunto vacío. El nuevo factor solo asigna masa a un subconjunto propio y al conjunto vacío. Por las leyes de De Morgan, conjugar primero y luego tomar complementos es igual a tomar complementos de cada uno y luego disyuntar. Hay que conservar el término del conjunto vacío para verificar esto.

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

En un marco binario el complemento corresponde a intercambiar los índices 0 y 3, 1 y 2. Para encontrar los factores de esta tabla disyuntiva se puede primero sustituir término a término cada elemento focal por su complemento, hacer la descomposición conjuntiva de la sección siguiente y luego tomar el complemento de los conjuntos de los factores. Aquí se exige que la masa del conjunto vacío de la tabla disyuntiva original sea positiva, y resulta ser exactamente la masa del conjunto completo de la tabla conjuntiva. [Regla disyuntiva de Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3　Deducir los factores canónicos a partir del resultado conjuntivo {#_2}

La sección anterior solo mostró que las dos direcciones se pueden intercambiar; aún falta un algoritmo para resolver las ponderaciones de una tabla. Pasamos a las coordenadas de [función de común](transforms.md). El conjunto completo se denota $\Omega$. Aquí se usa la suma sobre superconjuntos incluida la masa del conjunto vacío, $Q(\varnothing)=1$. La función de común $Q(S)=\sum_{T\supseteq S}m(T)$ representa la probabilidad de que el elemento focal aleatorio contenga $S$. La intersección contiene $S$ si y solo si ambos elementos focales contienen $S$, por lo que la conjunción independiente multiplica término a término la función de común. En este ejemplo $Q(A)=m(A)+m(AB)=0.5$, y análogamente $Q(B)=0.4$.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

¿Por qué el factor de A usa $Q(A)$ como denominador? En las dos coordenadas del conjunto completo y A, el factor que soporta B contribuye 0.5 en ambas, y al dividir se cancela. El factor que soporta A contribuye 0.4 y 1 en los dos lugares respectivamente, así que $w(A)=Q(\Omega)/Q(A)=0.2/0.5$. Análogamente $w(B)=0.2/0.4$. Un factor de ponderación 1 deja toda la masa al conjunto completo y puede omitirse en la tabla devuelta.

En general, un factor simple que soporta $T$ contribuye 1 a $Q(S)$ cuando $S\subseteq T$ y contribuye $w(T)$ en caso contrario. Por tanto $Q(S)$ es el producto de las ponderaciones de todos los factores cuyo conjunto de soporte $T$ no contiene $S$ (es decir, $S\not\subseteq T$). Tomar logaritmos convierte el producto en suma y luego la inversión de Möbius sobre superconjuntos separa los términos. Para cada subconjunto propio $S$ (incluido el conjunto vacío; tomando $S=\varnothing$ se obtiene $w(\varnothing)$) se tiene

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

Fijado el marco, $m(\Omega)>0$ garantiza que cada logaritmo esté definido. La base del logaritmo se fija arbitrariamente; cambiar de base solo cambia las cantidades intermedias y no cambia $w$; el código y el texto siguiente usan el logaritmo natural $\ln$. Las ponderaciones quedan determinadas unívocamente por $Q(S)$ (ignorando factores neutros de ponderación 1); esto es, los factores canónicos son únicos, pero el número de informes originales no se puede determinar a partir de la tabla (14.6). Si solo se asigna masa a los dos conjuntos unitarios A y B, $Q(\Omega)=0$, y este algoritmo de ponderaciones finitas llega a su frontera. Compara `log` e `inverse=True` en [el código fuente de canonical_weights](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights). [Denœux, Combinación de evidencia no independiente](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4　Tras la normalización, ¿adónde fue el conflicto interno? {#internal}

La inversión de 14.3 usa la tabla conjuntiva de 14.1 que aún conserva el conjunto vacío 0.3, pero el sistema guarda la versión normalizada: se elimina el término del conjunto vacío y las otras tres celdas se dividen todas entre 0.7. Tras dividir así, ¿cambian las ponderaciones obtenidas?

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

Para $S$ no vacío, $Q(S)$ se amplía a la vez $1/0.7$ veces, por lo que $Q(\Omega)/Q(A)$ y $Q(\Omega)/Q(B)$ no cambian. $Q(\varnothing)$ sigue siendo 1, así que la descomposición produce un factor generalizado adicional $w(\varnothing)=1/0.7$. Si se escribe por separado como un informe ordinario, el conjunto vacío recibiría una masa negativa. Esta ponderación mayor que 1 se encarga del escalado al reconstruir, y truncarla vuelve a introducir el conflicto original.

Para esta función de soporte separable construida aquí a partir de dos soportes simples ordinarios mediante conjunción (normalizada por la regla de Dempster), el logaritmo de la ponderación del factor del conjunto vacío es $\ln w(\varnothing)=-\ln(1-K)$ (a menudo llamado ponderación de conflicto en la literatura), donde $K=0.3$ proviene de los dos factores que la construyen. Si se toman dos copias del resultado normalizado como informes independientes, solo los dos emparejamientos cruzados de A y B producen conflicto, y la masa del conjunto vacío es $2\times(3/7)\times(2/7)=12/49\approx0.244898$. Al leer [Zhang, capítulo 15 de la colección](https://doi.org/10.1007/978-3-540-44792-4_15), fíjate en qué condiciones se necesitan para extender esta definición a funciones de soporte generales.

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5　Sin masa del conjunto vacío, ¿también pueden superar 1 las ponderaciones? {#1}

La ponderación mayor que 1 de la sección anterior caía en el conjunto vacío y aún se puede leer como el destino del conflicto. Cuando en la tabla no hay masa de conjunto vacío, ¿pueden aún superar 1 las ponderaciones? Se añade la estación C y se reparte la masa en tres partes iguales entre AB, AC y ABC. Todos los elementos focales contienen A y se intersecan entre sí. Prueba a explicarlo solo con factores ordinarios que soportan AB y AC. En cuanto los dos factores soportan AB y AC respectivamente, aparece masa en el conjunto unitario A, pero en la tabla original la masa del elemento focal unitario $\{A\}$ es $m(\{A\})=0$ (aunque los tres elementos focales contienen A, $\operatorname{Pl}(\{A\})=1$ y $\operatorname{Bel}(\{A\})=0$).

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

Al sustituir en la fórmula de inversión se obtiene $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$. Si se toman los dos factores ordinarios de 14.5 con ponderaciones $1/2$ que soportan AB y AC respectivamente, tras conjugar dejan $1/4$ en A; si se multiplica por la función de común el factor generalizado que soporta A con ponderación $w(A)=4/3$, todos los $Q(S)$ con $S\not\subseteq A$ se multiplican por $4/3$ (incluidos $Q(B)$, $Q(C)$, $Q(BC)$, y los $Q(AB)$, $Q(AC)$, $Q(ABC)$ realmente usados en la inversión). Tras invertir, las masas de $AB$, $AC$ y $ABC$ pasan cada una de $1/4$ a $1/3$, la de $A$ baja de $1/4$ a 0, y las de $B$, $C$, $BC$ y el conjunto vacío siguen siendo 0. En este ejemplo, una ponderación mayor que 1 aparece directamente en un subconjunto no vacío.

## 14.6　Retraer un informe conocido y probar una copia {#_3}

Retraer un informe caducado equivale a eliminar su factor del resultado combinado, lo que exige conservar la tabla conjuntiva sin normalizar. Si se conserva la conjunción original, se puede dividir término a término por la función de común del informe conocido y luego invertir. La masa del conjunto completo del segundo clasificador es 0.5, así que todos los divisores son positivos. Por ejemplo, tras retraer el segundo informe, $Q_1(A)=0.5/0.5=1$, $Q_1(AB)=0.2/0.5=0.4$, por lo que $m_1(A)=1-0.4=0.6$. Si se cambia el segundo informe para que reparta toda la masa a B, entonces $Q_2(A)=Q_2(AB)=0$: la A del primero y la B del segundo se intersecan en vacío, y la AB del primero con B interseca en B; si el primero aún contenía masa que soporta B, también caería en la celda B, así que solo con la tabla conjuntiva no se pueden distinguir las proporciones originales de B y AB. En este ejemplo extremo aparecen dos $0/0$, y el código, tras tomar 0, no devuelve el primer informe. El código siguiente sigue usando la tabla original `raw` de 14.1 y el segundo informe `second` (masa del conjunto completo 0.5), así que puede retraer el segundo informe y recuperar el primero.

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

La conjunción cautelosa toma la ponderación menor para un mismo factor; el 0.4 existente al encontrarse de nuevo con 0.4 sigue siendo 0.4. Si se cuenta dos veces el primer informe mediante conjunción independiente, de la masa que antes soportaba B, $0.2\times0.6=0.12$ pasa al conjunto vacío y la masa de conflicto sube a $0.3+0.12=0.42$. **¿Se puede determinar a partir de la descomposición qué registro es el duplicado?** Dos informes en la misma dirección que dejan cada uno $\sqrt{0.4}$ al conjunto completo también dejan 0.4 tras conjugar. Para localizar qué registro caducó todavía hay que consultar el número de fuente.

Quedan dos carencias: no se reconoce cuáles de los informes combinados fueron los que se introdujeron, y hay que consultar el número de fuente; las ponderaciones son valores puntuales calculados de una tabla y, si el informe proviene de una muestra, no se dice cuán exacto es. Cómo dar cotas cuando los parámetros se determinan a partir de una muestra lo retoma el capítulo siguiente.

## 14.7　Recursos relacionados {#resources}

[BFTA 2025 3ª lección · Combinación de funciones de creencia](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Usa dos copias del mismo informe para comparar la conjunción cautelosa y la conjunción independiente.

## 14.8　Referencias (References) {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[Implementación matricial de la retracción](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [Siguiente unidad　Inferir parámetros a partir de muestras](inference.md) · [Ruta de aprendizaje](index.md)
