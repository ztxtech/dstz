# Inferencia multivariable y predicción de estados

## Inferir el estado de la carretera a partir de la evidencia de lluvia

La estación meteorológica asigna una masa de 0.8 a «lluvia», y el 0.2 restante solo dice que puede llover o que puede no llover.
En este escenario simplificado, con lluvia la carretera está mojada y sin lluvia está seca. Poner los dos casos permitidos en el mismo elemento focal
significa que solo se conoce esta relación y que todavía no se ha elegido ninguno de los dos casos.

[![Lluvia implica carretera mojada. Sin lluvia implica carretera seca.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

Con una variable se usan conjuntos de átomos; con varias variables, conjuntos de tuplas. El orden de columnas de cada fila coincide con los nombres de las variables del factor y la salida sigue el orden de la consulta. Las variables con el mismo nombre deben usar la misma convención de valores. Las masas de cada evidencia suman uno.

## Comprobar el conflicto

Si el sensor de la carretera afirma que la carretera está seca, entra en conflicto con la parte de la evidencia de la estación meteorológica que apoya explícitamente la lluvia.
Use primero `normalize=False` para ver la masa del conjunto vacío y decida después si acepta el resultado normalizado.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

El 1.0 normalizado solo refleja el 0.2 restante. El conflicto de todos los componentes se acumula en el conjunto vacío, incluidos los componentes que no están conectados con la variable consultada. En conflicto total solo se puede consultar el resultado sin normalizar; la llamada predeterminada lanza `ValueError`.

Junte solo evidencias de conjuntos finitos aptas para la conjunción. Reutilizar la misma fuente cuenta la evidencia dos veces. Las relaciones intermedias en una red densa pueden ser grandes, y el orden de los factores afecta al coste de cálculo. Un producto de masas extremadamente pequeño puede salir del rango de representación de punto flotante. Si solo se necesita el resultado normalizado, llame directamente al modo predeterminado, que calcula en el dominio logarítmico.

## Predecir el instante siguiente

Suponga que, si hoy llueve, la masa de que mañana siga lloviendo es 0.75 y la de que cambie a despejado es 0.25. Si hoy está despejado, mañana estará despejado con certeza. El pronóstico de hoy deja 0.2 repartido entre los dos estados del tiempo; ¿cómo se calcula el destino mañana de esa parte?

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

El 0.8 que apoya explícitamente que hoy llueva se reparte entre lluvia y despejado de mañana, que reciben 0.6 y 0.2. Para el 0.2 que hoy no se distingue hay que tomar la unión de los sucesores de los dos estados. De él, 0.05 tiene las dos transiciones apuntando a despejado y el 0.15 restante sigue sin distinguirse. Así se obtienen 0.6, 0.25 y 0.15.

`markov_predict` sirve cuando se da la evidencia de los sucesores de cada estado y las transiciones son independientes. Si lo que se conoce son los valores conjuntos permitidos entre varias variables, use [infer_marginal](../api/evpiece/network.md) para describir directamente esas restricciones.
