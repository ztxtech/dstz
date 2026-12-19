# Entorno de desarrollo y flujo de trabajo

Ejecute los siguientes comandos desde la raíz del repositorio. Las pruebas básicas solo requieren NumPy y pytest. Las pruebas combinadas de los tres backends, gráficos, documentación y bibliotecas de referencia independientes se recomienda ejecutarlas con Python 3.12.

```bash
python -m pip install -e . pytest
python -m pytest
```

## Validación completa

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` lista las pruebas saltadas y sus motivos. Si solo se instala el paquete básico, se saltan las pruebas de los backends opcionales y de las bibliotecas de referencia. Antes de enviar cambios que toquen estos módulos, vuelva a ejecutarlas en un entorno con las dependencias correspondientes instaladas.

## Extender ramas de investigación a partir de artículos {#research-branches}

Al leer trabajos de la biblioteca de artículos, atender solicitudes de reproducción o consultar otro artículo, escriba primero en una frase la pregunta que responde el artículo y compárela con las [ramas de investigación de Aprender haciendo](../guides/tutorial/index.md#branches). Una sola fuente puede originar una rama nueva. Las colecciones clásicas, las bibliotecas de métodos y las API existentes son solo puntos de entrada para encontrar contenido relacionado.

Cada vez que encuentre una fórmula, un algoritmo o una proposición localizable, regístrelo según el [método de anotación del original](documentation.md#paper-methods) y compruebe hasta dónde lo cubren la implementación actual y el tutorial.

Por ejemplo, el curso ya existente trata sobre qué elementos hay en un conjunto. Si un artículo pregunta además «¿cómo afecta el orden de los mismos miembros al soporte?», la representación de conjuntos original pierde la información necesaria para responder. Entonces hay que introducir los [conjuntos de permutaciones aleatorias](../guides/tutorial/ranking.md). Bajo la misma representación, cambiar la regla de fusión de ordenaciones permite añadir directamente un experimento comparativo en esa sección.

Tras confirmar una rama nueva, complete lo siguiente en la misma actualización.

1. Añada una subsección a una unidad adecuada, o cree una unidad nueva para una dirección que necesite explicación propia. Escriba la nueva pregunta, las hipótesis clave y la fuente original, y proporcione un [ejercicio comparativo](../guides/tutorial/papers.md#extend) que se pueda recalcular. El trabajo puramente teórico puede explicarse con definiciones, proposiciones o contraejemplos; cuando las interfaces existentes no basten, demuestre primero con cálculo a mano o con Python básico.
2. Añada la dirección a la tabla de ramas de investigación de `docs/guides/tutorial/index.md`, con un enlace directo al ejercicio. En `papers.md` liste los artículos representativos y los ejercicios correspondientes. Al añadir una unidad, actualice en sincronía el orden de autoaprendizaje y `tutorial_navigation` de `mkgenerate/mkinfo.json`.
3. Sincronice la navegación según el [proceso de mantenimiento de la documentación](documentation.md), ejecute los ejemplos del tutorial y la compilación estricta, y confirme que el lector puede encontrar el ejercicio tanto desde la tabla de ramas como desde las entradas de artículos.

## Añadir un algoritmo

Al recibir un DOI por un Issue, compruebe primero el artículo original, el parche candidato y los resultados de las pruebas aisladas según el [proceso de reproducción de artículos](paper.md).

1. Escriba primero un ejemplo mínimo calculable a mano que explique el marco de discernimiento, el significado del conjunto vacío y si las masas están normalizadas. Añada pruebas para conflicto, límites y entradas no válidas.
2. Elija el módulo según [Arquitectura y extensión](architecture.md). Reutilice las operaciones de elementos focales y los backends numéricos, y conserve las formas de llamada existentes.
3. En la documentación de la función indique entradas, valores devueltos, excepciones, ejemplos y fuente de las fórmulas. Al comparar con otras bibliotecas, registre la versión, las convenciones distintas y el [alcance realmente verificado](validation.md).
4. Demuestre una tarea completa en la documentación de uso. Sincronice los módulos nuevos o los cambios de navegación según el [proceso de mantenimiento de la documentación](documentation.md), revise las diferencias generadas y luego ejecute la validación completa.

La configuración de integración continua está en `.github/workflows/ci.yml`. Las pruebas básicas cubren Python 3.9, 3.11 y 3.13. Python 3.9 usa Ubuntu 24.04 porque `actions/setup-python` no tiene paquete de instalación x64 correspondiente en Ubuntu 26.04. Las tareas numéricas usan Python 3.12 y las tareas de documentación usan 3.13. La construcción de paquetes de distribución y la publicación en PyPI usan flujos de trabajo distintos.
