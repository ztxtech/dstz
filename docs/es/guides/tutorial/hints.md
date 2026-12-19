# 16　Modelos de indicios, lógica epistémica y auditoría

!!! abstract "Puntos clave del capítulo"
    - **Problema**: la correspondencia entre la lectura y el conjunto de respuestas depende del estado del dispositivo; cómo registrar como masa esa correspondencia condicionada por una hipótesis.
    - **Guía**: bajo cierta hipótesis sobre el dispositivo, ¿a qué conjunto de respuestas corresponde una lectura? ¿Saber que está en la zona norte permite deducir el sitio concreto? Si un justificante de la misma fuente se trata como dos evidencias independientes, ¿se sobreestima o se subestima el riesgo de auditoría?
    - **Método**: registrar ternas (hipótesis, probabilidad, conjunto de respuestas compatible) y sumar las probabilidades del mismo conjunto de respuestas; escribir la lógica epistémica como $\operatorname{Bel}(E)=P(K(E))$.
    - **Límites**: las probabilidades de estado y las relaciones de compatibilidad deben registrarse aparte; la desduplicación de fuentes es por nombre, así que un cambio de nombre de la misma fuente no se detecta.

**Estructura del capítulo**

```mermaid
mindmap
  root((Modelos de indicios y auditoría))
    16.1 Modelos de indicios
      Hipótesis con relación de compatibilidad
      Sumar por conjunto de respuestas
    16.2 Lógica epistémica
      Saber A o B
      Saber cuál de los dos
    16.3 Riesgo de auditoría
      Multiplicar justificantes independientes
      Contar la copia una sola vez
    Límites y costos
      El registro es una hipótesis adicional
      Solo se desduplica si coincide el nombre
```

### Repaso previo

La unidad 1 asigna cada registro a un conjunto candidato mediante la aplicación multivaluada $\Gamma$ y suma las probabilidades de los registros que caen en el mismo conjunto para obtener la masa $m(B)=P\{s:\Gamma(s)=B\}$; suma las masas que caen por completo dentro del evento para la cota inferior y las que se intersecan con el evento para la cota superior; el registro de lluvia se lee así como 0.42 y 0.82. La unidad 4 multiplica dos informes por pares y agrupa por intersección, dividiendo los términos no vacíos entre $1-K$. La unidad 15 escribe las observaciones de dos máquinas como los cuatro valores equiprobables de un mismo número aleatorio latente $U\in\{1,2,3,4\}$; tras observar A conserva solo los valores compatibles 1, 2 y 3 y los normaliza por igual, obteniendo $\operatorname{Bel}(\{\text{nuevo}\})=2/3$ y $\operatorname{Pl}(\{\text{nuevo}\})=1$.

Estos cálculos tratan la lectura directamente como etiqueta: a qué conjunto se lee, a ese conjunto se le asigna la masa, y la correspondencia entre lectura y conjunto de respuestas viene dada de antemano. La unidad 15 supone que lo leído es directamente el destino real; cuando la lectura pasa por un dispositivo, la misma lectura puede corresponder a conjuntos de respuestas distintos según el dispositivo funcione o se atasque, y la probabilidad de la parte atascada no tiene lugar en la tabla. Los Bel y Pl anteriores solo acumulan masa y no preguntan de cuántos justificantes procede. Este capítulo registra primero el estado del dispositivo y la relación de compatibilidad como un modelo de indicios, y luego trata la duplicación de fuentes en auditoría.

### Limitaciones anteriores

- **La lectura tomada como evidencia**: en las unidades 1 a 15, la masa se anota en el conjunto al que apunta la etiqueta (aplicación multivaluada de la unidad 1 e intersección por pares de la unidad 4), y la correspondencia entre lectura y estado se considera conocida.
- **El 0.2 no tiene destino**: al leer «zona norte», las probabilidades de funcionamiento y atasco son 0.8 y 0.2; anotar la lectura directamente como masa 1 en $\{A,B\}$ eleva $\operatorname{Bel}(\text{zona norte})$ de 0.8 a 1 y la masa 0.2 del atasco no tiene lugar propio.
- **Se confunden dos clases de saber**: con 0.8 anotado en $\{A,B\}$, $\operatorname{Bel}(\{A,B\})=0.8$ y $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$; si se subdivide 0.8 en 0.4 para A y 0.4 para B, entonces $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$, mientras $\operatorname{Bel}(\{A,B\})$ sigue en 0.8. Mirar solo $\operatorname{Bel}(\{A,B\})$ no distingue estos dos registros; hace falta $K(E)$ para separar «se puede determinar que está dentro de $\{A,B\}$» de «se puede determinar cuál de los dos es».
- **No se pregunta el origen**: $\operatorname{Bel}$ y $\operatorname{Pl}$ solo acumulan masa; si dos justificantes comparten origen, multiplicar el mismo 0.2 dos veces reduce el riesgo de 0.2 a 0.04 sin justificación.

### Ideas de esta unidad

- **Registro**: el modelo de indicios (16.1) escribe una evidencia como un conjunto de hipótesis con probabilidades, cada una con una relación de compatibilidad $\Gamma$ que la lleva a los conjuntos de respuestas permitidos.
- **La masa sale de una suma**: la masa ya no es la cantidad registrada originalmente, sino la suma de las probabilidades de las hipótesis correspondientes al mismo conjunto de respuestas; el funcionamiento 0.8 corresponde a $\{A,B\}$ y el atasco 0.2 corresponde a $\{A,B,C\}$; la lectura decide primero qué estados se registran y, una vez registrados, la masa se agrega por conjunto de respuestas compatible, en lugar de tomar directamente como focal el conjunto al que corresponde la lectura.
- **Lectura**: $K(E)=\{s:\Gamma(s)\subseteq E\}$ es el conjunto de hipótesis bajo las cuales se puede determinar $E$, luego $\operatorname{Bel}(E)=P(K(E))$; $\Gamma(\text{normal})=\{A,B\}$ está contenido en la zona norte, de donde $\operatorname{Bel}(\text{zona norte})=0.8$; no está contenido en $\{A\}$ ni en $\{B\}$, de donde $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$.
- **Registro subdividido**: 16.2 asigna todo el 0.8 de la zona norte a A; `bel(a)` sube de 0 a 0.8 y este aumento proviene por completo de la hipótesis adicional añadida al registrar.
- **Auditoría**: solo se mira el origen de la masa, sin pasar por $\Gamma$; dos justificantes independientes dejan cada uno 0.2 al conjunto total y la parte aún compatible tras la intersección es $0.2\times0.2=0.04$; la copia se solapa en origen y se cuenta una sola vez, de modo que el indicador sigue en 0.2 (16.3).

!!! important "Fórmula central"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### Límites y costos

- **Carga de registro**: para calcular 0.8 hay que conocer tanto la proporción de cada estado como qué respuestas permite cada estado; las probabilidades de estado por sí solas no bastan (16.1).
- **Cada registro es una hipótesis**: si en lugar de eso se fuerza el 0.8 de la zona norte a un sitio individual, $\operatorname{Bel}(\text{zona norte})$ sigue siendo 0.8 en ambos registros, pero $\operatorname{Bel}(A)$ pasa de 0 a 0.8 (16.2).
- **Fuente**: la desduplicación de 16.3 se hace por nombre de la fuente; nombres iguales se consideran la misma fuente. Los justificantes de distinto nombre pero mismo origen real, por ejemplo una hoja de inventario copiada de un recibo, siguen requiriendo rastreo manual.
- **Escala**: al añadirse dispositivos uno a uno, los estados y los conjuntos de respuestas se combinan y los focales crecen rápidamente con el número de variables; el capítulo siguiente comprime este crecimiento con hipótesis jerárquicas.

!!! warning "Trampa frecuente"
    Tomar la lectura «zona norte» directamente como evidencia de un sitio equivale a suponer de antemano que el dispositivo funciona normal: $\operatorname{Bel}(\text{zona norte})$ sube de 0.8 a 1; la masa 0.2 del atasco debe tener lugar en la tabla.
## 16.1　Derivar la masa del conjunto de sitios a partir del estado del dispositivo {#_1}

Los dos estados del dispositivo dan cada uno un conjunto de respuestas; a continuación hay que decidir cuánta masa ocupa cada relación de compatibilidad y en qué conjunto se anota al final la masa. El modelo de indicios de Kohlas y Monney describe la evidencia con un conjunto de hipótesis con probabilidades y relaciones de compatibilidad. Aquí, en el estado normal solo quedan A y B y, en el estado atascado, los tres sitios son posibles. Al sumar las probabilidades de los estados correspondientes al mismo conjunto de respuestas se obtiene la asignación básica de creencia. [Capítulo 26 de la antología](https://doi.org/10.1007/978-3-540-44792-4_26)

[![Un escáner que funciona permite A o B. Un escáner atascado también permite C.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　¿Saber A o B permite deducir que se sabe cuál de los dos? {#knowledge}

La masa 0.8 sobre $\{A,B\}$ aún no dice si A o B quedan determinados; hay que volver la masa a los estados para verlo. Sea $\Gamma(s)$ el conjunto de respuestas permitidas por el estado $s$. En este modelo finito, $K(E)=\{s:\Gamma(s)\subseteq E\}$ representa todos los estados bajo los cuales se puede determinar que el evento $E$ se cumple, y por ello $\operatorname{Bel}(E)=P(K(E))$. En el estado normal, $\{A,B\}$ cae por completo dentro de la zona norte, pero no está contenido en el conjunto puntual $\{A\}$ ni en $\{B\}$. En el estado atascado también se permite C, así que ninguno de los dos estados determina un sitio concreto. [Capítulo 17 de la antología](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

Por tanto, la probabilidad de los estados que permiten determinar «en la zona norte» es 0.8, y la probabilidad de los estados que permiten determinar «en A» o «en B» es 0 en ambos casos. Si al registrar se fuerza solo la entrada «zona norte» hacia un sitio individual, por ejemplo asignando todo el 0.8 de la zona norte a A y conservando el 0.2 del conjunto total, el `bel(a, report)` recalculado sube de 0 a 0.8; también se puede dividir 0.8 en 0.4 para A y 0.4 para B, con lo que `bel(a)` y `bel(b)` suben a 0.4, y el cambio proviene igualmente de la hipótesis de subdivisión añadida al registrar. Este aumento proviene por completo de la hipótesis adicional del registro. [Capítulo 6 de la antología](https://doi.org/10.1007/978-3-540-44792-4_6) · [Capítulo 13](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　Riesgo de auditoría de dos justificantes {#audit}

$\operatorname{Bel}$ y $\operatorname{Pl}$ solo acumulan masa y no preguntan de cuántos documentos procede; si dos justificantes tienen el mismo origen, fusionarlos multiplica dos veces el mismo 0.2 y el riesgo queda rebajado. Al comprobar «la mercancía está realmente en almacén», este ejemplo mide el riesgo de auditoría con $\operatorname{Pl}(\text{no almacenado})$, es decir, la masa total aún compatible con «no en almacén». Un recibo de entrega asigna 0.8 a «en almacén» y deja 0.2 al conjunto total. El segundo justificante puede ser una copia del recibo o una hoja de inventario in situ obtenida de forma independiente con la misma asignación de masa. El código desduplica por nombre de fuente.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

El focal de cualquier justificante que sea «en almacén» excluye «no en almacén» al intersecarse. Los dos justificantes independientes toman el conjunto total con una masa de $0.2\times0.2=0.04$, y ese es el indicador de riesgo tras la fusión. La copia se cuenta una sola vez y el indicador de riesgo sigue en 0.2. En ninguno de los dos casos hay un focal que apoye por separado «no en almacén», así que su Bel es 0 en ambos. Si el encargado del inventario copia el recibo, aunque el número de formulario sea distinto, también debe rastrearse a la misma fuente. Este ejemplo examina solo una afirmación; para el caso de varios procesos que comparten procedimientos de control entre cuentas, puede seguir con el [sistema de razonamiento del capítulo 16](https://doi.org/10.1007/978-3-540-44792-4_16), el [riesgo de auditoría del capítulo 23](https://doi.org/10.1007/978-3-540-44792-4_23) y el [experimento de distribución con fuente incierta](lab.md#uncertain-source).

Queda la escala: en este ejemplo, dos estados y tres sitios solo dan dos focales; al añadirse dispositivos uno a uno, los estados y los conjuntos de respuestas se combinan y los focales crecen rápidamente con el número de variables. El capítulo siguiente comprime este crecimiento con hipótesis jerárquicas.

## 16.4　Recursos relacionados {#resources}

La [lección 1 del BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) presenta las funciones de creencia. Liste como conjunto las respuestas posibles de cada estado del dispositivo y calcule el grado de apoyo con las definiciones de las notas.

## 16.5　Referencias (References) {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[Unidad siguiente　Hipótesis jerárquicas y fusión dispersa](hierarchy.md) · [Ruta de aprendizaje](index.md)
