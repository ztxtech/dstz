# Revisar los parches generados a partir de papers

El proceso de envío está en [Solicitar la reproducción de un algoritmo de un paper](../guides/paper.md). Cada ejecución procesa un DOI y el código candidato solo se guarda en los artefactos de Actions. El flujo de trabajo no tiene permiso para escribir en el repositorio, publicar comentarios, fusionar ni publicar.

Al leer el texto original, compáralo con el [índice de ramas de investigación](../guides/tutorial/index.md#branches). Si el paper propone una dirección de investigación que el curso aún no cubre, añade un ejercicio según [Ampliar ramas de investigación a partir de papers](index.md#research-branches). Este paso se puede completar a partir del texto original aunque falle la generación del parche candidato o ya exista una implementación equivalente.

## Comprobar los valores numéricos con el original

1. En `report.json`, verifica `run_id` con el ID que aparece al final de la URL de la página de ejecución de Actions. `run_attempt` indica el número de intento de esta ejecución. Revisa también `base`, `doi`, `host`, `pdf_sha256` y los números de página del PDF. La numeración de páginas empieza en la primera página del archivo. Cuando aparece `layout_fractions`, abre el PDF original y comprueba cada numerador y denominador. Si un preprint se revisó, compara primero el resumen del archivo y luego revisa si cambiaron las fórmulas.
2. Lee las funciones y los dos ejemplos de `candidate.patch`. Confirma las convenciones como el conjunto vacío, el conjunto completo, el conflicto, la normalización y la base de los logaritmos. Cuando un vector numérico representa el conjunto potencia, los índices son máscaras de bits de subconjuntos y el índice 0 corresponde al conjunto vacío. Recalcula los valores esperados con ejemplos del original o con una derivación independiente. La función y los ejemplos salen del mismo modelo y pueden compartir el mismo error.
3. En un directorio de trabajo aislado, comprueba el alcance del parche y confirma que solo añade `dstz/paper_*.py` y `tests/test_paper_*.py`. No ejecutes el parche en esta máquina hasta terminar la revisión.
4. Compáralo con la API existente. Si ya existe una implementación equivalente, prefiere añadir un ejemplo independiente. Si hace falta una función nueva, elige el módulo según [Arquitectura y extensión](architecture.md), envía los cálculos por lotes a través de `dstz.math.backend` y añade pruebas de límites, excepciones y coherencia entre backends. Escribe ejemplos de uso en la documentación de uso, genera las páginas de API según [Mantener la documentación y publicar](documentation.md) y verifica la navegación.

El paso 3 se puede realizar con estos dos comandos para ver el alcance del parche y comprobar si se aplica. Ninguno de los dos escribe en el árbol de trabajo.

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## Etapas del flujo de trabajo

| Etapa | Procesamiento y restricciones | Cómo diagnosticar |
| --- | --- | --- |
| Solicitud | `scripts/paper_request.py` lee el DOI y el objetivo del archivo de eventos. Prevalece el campo DOI del formulario. Las ediciones ajenas al formulario se omiten directamente | Contrasta con la etiqueta del formulario y comprueba si hay varios DOI distintos |
| `download` | `scripts/paper_source.py` reconoce los DOI de arXiv; para los demás DOI consulta las ubicaciones abiertas en [OpenAlex](https://developers.openalex.org/). Solo accede a sitios HTTPS permitidos, comprueba en cada redirección que la dirección sea pública y limita el PDF a 32 MiB | Verifica la versión abierta, los límites de frecuencia del servicio y los dominios. No añadas URL arbitrarias al descargador |
| `extract` | `pdftotext` extrae las primeras 100 páginas. `scripts/paper_text.py` selecciona como máximo 9500 caracteres según pistas como el objetivo, el método y los ejemplos. Cuando un número de ecuación identifica una ubicación única, usa solo un fragmento de la página correspondiente y escribe el número de página y el de ecuación en las restricciones de generación | Revisa `pages` y `equation`. Si el número de página es ambiguo, verifica un fragmento que abarque varias páginas. Si no se identifica el número indicado, se puede usar el nombre del método del original |
| `model` | Usa [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) y [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3) con inferencia en CPU. El flujo verifica el SHA-256 del programa y del GGUF | Revisa las descargas, los valores de verificación, los códigos de salida y los tiempos de espera. Al actualizar dependencias, vuelve a verificar las fuentes y los resúmenes |
| `validate` | `scripts/paper_draft.py` comprueba números de página, números de ecuación o frases del original, restringe la sintaxis del cuerpo de la función y construye dos aserciones con constantes numéricas. Admite escalares y listas numéricas unidimensionales; las pruebas excluyen los booleanos. Los dos valores esperados deben distinguirse dentro de la tolerancia de la prueba | `validation_errors` registra el campo concreto o la posición de truncamiento. Cuando el modelo indica claramente que no encuentra respaldo, la validación se detiene |
| `pytest`, `failed`, `review` | `scripts/paper_workflow.py` ejecuta las dos pruebas en una copia temporal. La ejecución sin terminar, el fallo y la revisión humana pendiente corresponden a esos tres estados | Si una prueba falla, revisa `pytest.txt`. No sustituyas los valores esperados calculados a mano por la salida de la función |

Al convertir un PDF a texto, las líneas de fracción pueden desaparecer. `fraction_hints` exige que el número de ecuación aparezca una sola vez en el fragmento de página, que haya espacio en blanco a la derecha del signo igual y que el numerador y el denominador estén alineados en la misma columna. Dos fracciones simples pueden aparecer una al lado de la otra. Si una línea contiene además otras operaciones o texto, el flujo conserva solo el original para evitar truncar `K / S + 1` en `K / S`. Si el fragmento termina en medio de la línea del denominador, unos puntos suspensivos finales indican que la línea está incompleta y el flujo omite la pista de fracción. El modelo y el revisor ven las mismas pistas de fracción.

`attempt` indica el número de generaciones del modelo dentro de esta ejecución, con un máximo de 660 segundos de inferencia por intento. Si la primera salida se trunca, el flujo descarta el contenido incompleto y pide al modelo que acorte la respuesta. Si el primer borrador tiene un error de formato, el modelo lo corrige según el campo señalado. Ambos casos comparten como máximo un reintento y la salida de las pruebas no se devuelve al modelo.

Al revisar un ejemplo, lee primero `inputs` en el orden de los parámetros. Si la función recibe solo un `list[float]`, tanto `[2, 0]` como `[[2, 0]]` significan pasar un vector. Dos parámetros escalares se pasan como `[2, 0]`. Si el escape repetido de caracteres de salto de línea impide analizar el cuerpo de la función, primero se restauran los saltos de línea y luego se ejecutan las mismas comprobaciones de sintaxis y parámetros. El diagnóstico distingue errores de sintaxis, variables no definidas, reescritura de parámetros y falta de valor de retorno.

La conversión de PDF, la inferencia y las pruebas usan cada una un contenedor sin red, sin privilegios y de solo lectura. Solo se monta el directorio de entrada de esa etapa y se limitan la memoria, el número de procesos y el tiempo de ejecución. El contenedor de pruebas recibe solo el código del paquete y los archivos candidatos. Los PDF temporales, los fragmentos, los modelos y las credenciales del repositorio no entran en el paquete de revisión.

## Verificación y reejecución

Las pruebas sin conexión cubren eventos, fuentes abiertas, fragmentos, parches y parámetros de contenedor, y usan fixtures escritos a mano para simular procesos externos. La inferencia real exige ejecutar el flujo en la rama predeterminada de GitHub. Las personas mantenedoras pueden lanzarlo manualmente, sin abrir un Issue público.

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

Abre la ejecución correspondiente y confirma el estado y los artefactos. El nombre del artefacto de una ejecución manual usa el número de ejecución en lugar del número de Issue. Al volver a ejecutar la misma tarea, distingue los artefactos por el número de ejecución.
