---
title: Instalar DSTZ y fusionar dos evidencias en Python
description: Instala DSTZ con pip y ejecuta tu primer ejemplo de fusión de evidencias. Instala según necesidad las extensiones de trazado, entrenamiento con PyTorch y diferenciación automática con JAX.
---

# Instalación y primeros pasos

Si ya sabes qué problema quieres resolver, puedes consultar directamente [el uso por tarea](functions/index.md).
Por ejemplo, para saber cuánto discrepan dos dispositivos, primero mira [cómo calcular el conflicto](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule),
y después salta del ejemplo a la API correspondiente para ver la fórmula, los parámetros y el valor de retorno.

## Instalación

Las versiones publicadas se instalan con `python -m pip install dstz`. Esta guía se mantiene sincronizada con el código del repositorio; para ejecutar todas las funciones nuevas, instala la versión actual desde la raíz del repositorio.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

El paquete base requiere Python 3.9 o superior y NumPy. Las extensiones `plot`, `edl` y `torch` también admiten Python 3.9 o superior; la extensión `jax` instala JAX 0.8.1 o superior, que requiere Python 3.11 o superior. Para ejecutar todos los tutoriales se recomienda Python 3.12, e instalar las extensiones según necesidad.

| Uso | Python mínimo | Comando de instalación |
| --- | --- | --- |
| Dibujar y exportar gráficos de evidencia | 3.9 | `python -m pip install -e '.[plot]'` |
| Calcular pérdidas con funciones especiales usando NumPy | 3.9 | `python -m pip install -e '.[edl]'` |
| Entrenamiento con PyTorch y lectura de datos MAT de seis vistas | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| Arreglos y diferenciación automática con JAX | 3.11 | `python -m pip install -e '.[jax]'` |
| Ejecutar todos los ejemplos de esta sección | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## Primera fusión

El radar asigna masa 0.6 a que llueva y deja el 0.4 restante para los dos resultados meteorológicos. La estación terrestre tiene masa 0.3 a favor de que no llueva. Primero veamos cuánto conflicto hay entre los dos pronósticos.

[![Los informes del radar y de la estación se solapan de cuatro maneras. Lluvia y no lluvia entran en conflicto con masa 0.18.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

Cuando las dos fuentes son independientes, se puede usar la regla de Dempster para dividir las masas no vacías entre `1 − 0.18`. Tras la fusión, la masa que apoya explícitamente la lluvia es 0.5122. Si se cuentan también los casos en que la lluvia aún no ha sido descartada, la cota superior llega a 0.8537.

## Leer la API junto con el ejemplo

Desde [el uso de dos informes independientes](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule) entra en [la API de `ds_rule`](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) y verifica punto por punto `forecast = ds_rule(radar, station)`.

| Qué quieres confirmar | Qué sección leer | Cómo leer esta llamada |
| --- | --- | --- |
| ¿Por qué solo dos argumentos? | `Parameters` | `ev1` y `ev2` reciben `radar` y `station`, respectivamente. `curItem` construye los elementos focales con `Element` por defecto, así que puede omitirse. |
| ¿El resultado sirve directamente como probabilidad de lluvia? | `Returns` | `forecast` es una nueva `Evidence`. Usa `forecast[rain]` para leer la masa de un solo elemento focal, y `bel` y `pl` para ver el intervalo de apoyo de un evento. |
| ¿Por qué el denominador es 0.82? | Fórmula y `References` | Sustituye la masa de conflicto `K = 0.18` en `1 − K`. Aquí las dos entradas tienen masa total 1. |
| ¿Y si los dos dispositivos son totalmente opuestos? | `Raises` | Cuando el conflicto es total el denominador es cero y `ds_rule` lanza `ValueError`. Puedes comprobar el conflicto antes con `conflict_mass`. |

Al usar tus propios datos, primero ejecuta `Examples` por separado, verifica la salida esperada bajo el aviso y luego reemplaza la entrada. Al hacer clic en «Ver uso» puedes volver a la explicación operativa de la misma función.

## Continuar por tarea

Si quieres entender por qué las fórmulas se definen así, lee [Teoría de la evidencia a mano](tutorial/index.md). En [Cómo se combinan dos mensajes](tutorial/combination.md) se ve de dónde salen los cuatro productos de masa anteriores; después prueba el caso en que el mismo pronóstico se reenvía dos veces en [Conflicto y dependencia de fuentes](tutorial/conflict.md).

| Qué quieres hacer | Ejemplo |
| --- | --- |
| Entender Bel, Pl y BetP, comparar el tratamiento del conflicto y dibujar intervalos | [Leer la evidencia de un solo pronóstico](evidence.md) |
| Pasar de la tabla de intersecciones a la multiplicación elemento a elemento y combinar muchos informes por lotes | [El método matricial de Smets y la combinación rápida](matrix.md) |
| Expresar orden y conectividad, cambiar de biblioteca de arreglos y calcular cantidades de información | [Conjuntos, permutaciones, grafos y backends numéricos](structure.md) |
| Inferir el estado de la carretera a partir del clima o predecir el instante siguiente | [Inferencia multivariada y predicción de estados](network.md) |
| Construir evidencia a partir de salidas de red y entrenar modelos de clasificación, regresión y múltiples vistas | [Entrenar modelos de clasificación y regresión evidenciables](learning.md) |
| Guardar conjuntos, permutaciones, grafos y masas cero explícitas | [Guardar y restaurar evidencia con JSON](serialization.md) |
| Alinear las convenciones de conflicto, descuento y transformaciones con otras bibliotecas | [Migrar desde otras bibliotecas de evidencia](coverage.md) |
| Enviar el DOI de un artículo y ver funciones candidatas y ejemplos numéricos | [Solicitar la reproducción del algoritmo de un artículo](paper.md) |
