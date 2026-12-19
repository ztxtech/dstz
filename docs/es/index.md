---
title: Documentación y tutoriales de la biblioteca de Python
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ Teoría de la evidencia {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Package on PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT License](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Source on GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

Una estación meteorológica tiene 0.42 de evidencia a favor de que llueva y 0.18 a favor de que no llueva; el 0.40 restante por ahora no permite distinguir entre ambos. ¿Cómo conviene conservar esta información? Cuando otro dispositivo da el juicio contrario, ¿cómo se calcula el conflicto?

[![Estación meteorológica con 0.42 para lluvia, 0.40 para cualquiera de los dos resultados y 0.18 para ausencia de lluvia](assets/weather.png){ .lesson-figure }](assets/weather.png)

Empieza con [un pronóstico del tiempo](guides/evidence.md), usa DSTZ en Python para calcular el intervalo de creencia, compara la [regla de combinación de evidencias de Dempster–Shafer](guides/tutorial/combination.md) y representa el resultado. También puedes usar [conjuntos de permutaciones aleatorias y conjuntos de grafos aleatorios](guides/tutorial/graphset.md) para conservar el orden y la conectividad, o el [aprendizaje profundo evidencial](guides/tutorial/deep.md) para estimar la incertidumbre de la predicción.

Para un estudio sistemático, empieza con [Aprender teoría de la evidencia haciendo](guides/tutorial/index.md). Explica primero en qué se diferencian dos registros que ambos informan una probabilidad de lluvia del 50 % y después sigue los ejemplos hasta la implementación de las funciones. Por último, encuentra en el [experimento de reparto](guides/tutorial/lab.md) un mensaje duplicado que cambia la decisión.

En la [biblioteca de métodos de teoría de la evidencia](https://ztxtech.github.io/dstz/es/) puedes buscar algoritmos por artículo o por nombre de función, consultar figuras y tablas del original, derivaciones matemáticas e implementaciones de funciones, y copiar ejemplos y pruebas de Python. Prueba a empezar por la [clasificación con aprendizaje profundo evidencial](https://ztxtech.github.io/dstz/es/#method/edl), selecciona en el [grafo de linaje de artículos](https://ztxtech.github.io/dstz/es/#map/edl) predecesores, sucesores y etiquetas similares, y compara artículos clásicos y recientes en cada dirección. También puedes explorar la [cronología por etiquetas](https://ztxtech.github.io/dstz/es/#map/all) o buscar en la [biblioteca de artículos actualizada a diario](https://ztxtech.github.io/dstz/es/#papers).

| Entrada | Qué puedes encontrar aquí |
| --- | --- |
| [Tutorial](guides/tutorial/index.md) | Practicar con los ejercicios de *Aprender teoría de la evidencia haciendo*, recorrer el [linaje de investigación](guides/tutorial/traditions.md) y consultar los [30 capítulos de la colección clásica](guides/tutorial/classics.md) y los [artículos por temas](guides/tutorial/papers.md) |
| [Documentación de uso](guides/index.md) | Instalación y primeros pasos, o [buscar funciones por tarea](guides/functions/index.md) para ver cómo preparar las entradas, elegir las opciones y leer las salidas |
| [API](api/index.md) | Consultar por módulo las firmas de funciones, los parámetros, los valores de retorno, las excepciones y los ejemplos de uso |
| [Documentación de desarrollo](development/index.md) | Capas de código, extensiones del backend, procedencia de algoritmos, experimentos de reproducción, pruebas y mantenimiento de la documentación |
