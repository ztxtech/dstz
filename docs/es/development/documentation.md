# Mantener la documentación y publicar

## Dónde escribir los cambios

| Contenido | Dónde editar | Forma de sincronización |
| --- | --- | --- |
| Tutoriales | `docs/guides/tutorial/` | Organiza los capítulos del curso en `tutorial_navigation`; el primer elemento es la entrada del curso |
| Documentación de uso | Guías de procedimiento en `docs/guides/` | Comienza por un problema real y da pasos completos. Las páginas nuevas se añaden a `guide_navigation` |
| Guías de uso de funciones | `Usage:` y `Examples:` en `dstz/` | Genera automáticamente `docs/guides/functions/`. Los títulos chinos de los módulos se configuran en `usage_titles` |
| API | Docstrings de módulos y funciones en `dstz/` | Estilo Google; tipos, opciones, valores de retorno, excepciones y `Examples` deben coincidir con la firma. El generador mantiene `docs/api/` |
| Documentación de desarrollo | `docs/development/` | Registra límites de módulos, procedencia de algoritmos, métodos de verificación y procesos de ingeniería. Las páginas nuevas se añaden a `development_navigation` |

`docs/index.md` solo sirve de guía. El repositorio y el paquete de distribución usan `README.md`. Los archivos fuente del tema del sitio, la navegación y las dependencias de documentación son `mkgenerate/mkinfo.json`; los resultados generados son `mkdocs.yml`, `docs/requirements.txt`, las guías de uso de funciones y las páginas de API.

## Documentación de funciones

Cada clase, función y método corresponde a una entrada de uso, incluidas las funciones privadas y locales. Los objetos reexportados comparten la entrada de su definición. Se pueden comparar el [uso](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) y la [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) de la misma función.

En el docstring de estilo Google, añade `Usage:` después del propósito y el principio y antes de la tabla de parámetros. La primera línea es un título de tarea que se puede leer por sí solo; tras una línea en blanco, explica cuándo usarlo, cómo preparar la entrada y cómo leer la salida real del ejemplo. El código de ejemplo solo se escribe en `Examples:`, y ambas partes lo comparten.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

La página de uso extrae la descripción de la tarea de `Usage:` y adjunta el transcript interactivo de `Examples:`. La página de API usa las plantillas de `docs/templates/` para convertir `Usage:` en un enlace a esa entrada. Ambos localizan las entradas por el módulo y el nombre del objeto donde se define, así que cambiar el título en chino no modifica el enlace.

1. La primera frase indica el propósito. En un algoritmo, define primero los símbolos y luego da la fórmula coherente con la implementación. Los docstrings con LaTeX empiezan con `r"""`. Las fórmulas en línea usan `$...$`; las fórmulas independientes empiezan y terminan con `$$` en líneas propias, con líneas en blanco antes y después y alineadas al borde izquierdo del texto. Indentar cuatro espacios más convierte el texto en un bloque de código.
2. `Args:` explica el significado de cada parámetro, su rango de valores, el comportamiento por omisión y todas las opciones finitas. El tipo se puede escribir en la firma o entre paréntesis después del nombre del parámetro. Cuando el único parámetro es `self` o no hay parámetros, escribe `**Args:** 无需传参。` en el cuerpo e indica el objeto o contexto que se usa.
3. `Returns:` indica el tipo de retorno y el significado de cada parte. Incluso en las operaciones in situ, aclara que se devuelve `None`. Describe cuando haga falta la forma, el orden de los ejes, la masa del conjunto vacío, la normalización, las unidades, el dispositivo y los efectos secundarios. El generador añade `Yields:`; las excepciones se listan en `Raises:`.
4. `References:` da papers localizables, números de ecuación, enlaces a documentación o ubicaciones del código fuente con versión. Explica los ajustes que este paquete hace al método original. En las funciones de utilidad general, indica las interfaces y convenciones del paquete de las que dependen.
5. `Examples:` usa `>>>` para mostrar importaciones completas, entradas concretas, llamadas y salidas comprobables. Los resultados de punto flotante se pueden redondear de forma adecuada. Las funciones locales se demuestran a través de su punto de entrada externo; el generador añade su descripción al final de la página del módulo.

El sitio usa Arithmatex para analizar las marcas matemáticas. MathJax se carga desde `unpkg.com` y compone las fórmulas como SVG. En una vista sin conexión y sin caché de scripts, la página conserva el TeX original. `tests/test_documentation.py` comprueba parámetros frente a firmas, valores de retorno, referencias, ejemplos y páginas exportadas. Doctest verifica por separado los resultados calculados de los ejemplos.

## Documentación multilingüe

El sitio ofrece chino simplificado, inglés, francés, español, alemán, portugués, ruso, italiano, japonés y coreano. El chino simplificado es el idioma predeterminado y las páginas fuente están directamente en `docs/`; los demás idiomas conservan las mismas rutas relativas dentro de `docs/<locale>/`. Los nombres de idioma, la información del sitio y el texto de la interfaz se escriben juntos en `localization` de `mkgenerate/mkinfo.json`.

Las traducciones del texto escrito a mano de cada idioma se mantienen junto con el texto fuente. Al traducir títulos, descripciones y texto de tablas, conserva los bloques de código, las fórmulas, los destinos de los enlaces, las rutas de las imágenes, los anclajes explícitos, las directivas de plantilla y los identificadores bibliográficos. Las traducciones de docstrings de Python se guardan por módulo en `docs/i18n/<locale>/docstrings/<module>.json`, con claves que son la ruta completa del módulo, la clase, el método o la función. Los nombres de las secciones de estilo Google se mantienen en inglés; `Examples` debe coincidir literalmente con el código fuente, porque las pruebas ejecutan los ejemplos que contiene.

Los idiomas distintos del predeterminado desactivan el respaldo de página completa. Si falta una página, un catálogo de módulos, la traducción de un objeto o un recurso de interfaz, la compilación estricta y las pruebas fallan en lugar de publicar una página traducida que aún contiene chino. La compilación añade alias de validación para las imágenes y los medios compartidos de cada idioma, de modo que las traducciones pueden conservar las rutas relativas originales y aun así pasar las comprobaciones estrictas de enlaces. Al final de la compilación, el índice de búsqueda de Material se divide por idioma: el idioma predeterminado usa `search/search_index.json` y los demás usan `<locale>/search/search_index.json`, y tanto las peticiones XHR como las de fetch consultan solo el índice del idioma actual. Cada idioma genera también su propia página 404; la 404 raíz conserva el contenido en chino y redirige a la página correspondiente cuando la URL fallida tiene el prefijo de un idioma.

El generador escribe las páginas de API y las guías de uso de funciones de cada idioma en `docs/<locale>/api/` y `docs/<locale>/guides/functions/`; no las modifiques a mano. Después de añadir o quitar un objeto con docstring, actualiza los catálogos de idioma y las páginas de módulo correspondientes y luego ejecuta:

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

La compilación escribe el muro de papers, la biblioteca de papers y el grafo de conocimiento en chino simplificado en la raíz del sitio y en las páginas correspondientes de cada directorio de idioma. El texto de interfaz y las traducciones de visualización de papers, etiquetas, relaciones y comentarios de figuras están en `data/i18n/gallery/<locale>/`; los identificadores estables, los alias de coincidencia, las fórmulas, el código y los términos de búsqueda siguen en los archivos fuente en chino. Cada página de idioma incluye un enlace canónico, enlaces a los otros idiomas y una entrada a la documentación de ese idioma. Al cambiar de idioma se conservan los parámetros de consulta y la ubicación actual dentro del sitio. Los detalles de métodos y papers abiertos también se registran en la cadena de consulta, de modo que cambiar de idioma reabre el mismo contenido. Al añadir texto visible, completa las traducciones de todos los idiomas y ejecuta `python -m pytest tests/test_gallery.py`.

## Sincronización y comprobaciones

Ejecuta estos comandos desde la raíz del repositorio. Después de modificar un módulo, `Usage:`, `Examples:` o la descripción de una función local, sincroniza y comprueba ambas secciones.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` conserva las páginas escritas a mano. Si a un objeto le falta la guía de uso o la salida esperada, o si una página generada pierde su módulo correspondiente, el generador señala la ubicación y detiene la escritura. `--check` comprueba en modo de solo lectura los archivos generados y verifica que cada idioma tenga las mismas rutas y la misma cantidad de páginas escritas a mano que el idioma predeterminado; la falta o el exceso de una página hace fallar la comprobación. La compilación estricta también revisa las páginas Markdown ausentes de la navegación, los enlaces entre páginas y la resolución de objetos de Python.

Cuando cambies el comportamiento de una función, actualiza también los tutoriales y ejemplos que la usan. Ejecuta los ejemplos de API y de Markdown como se describe en [Verificación completa](index.md) para evitar que la documentación se compile mientras los ejemplos no funcionan.

## Exportación independiente

`-o` exporta la configuración, la página de inicio, los tutoriales, la documentación de uso, la API, la documentación de desarrollo y las ilustraciones a un directorio independiente. La compilación usa el paquete actualmente instalado. El comando siguiente genera una vista previa en un directorio temporal sin modificar `site/` en el repositorio.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

Cuando `--config` especifica otra configuración que reutiliza los tutoriales o la documentación de uso de este repositorio, el generador completa desde `mkgenerate/mkinfo.json` los elementos faltantes de `usage_titles`, `markdown_extensions`, `extra_css` y `extra_javascript`. Si una configuración antigua ya incluye *动手学证据理论* en `guide_navigation`, se puede mover toda la entrada del curso a `tutorial_navigation` y conservar las direcciones originales de las páginas.

En escritorio, el índice largo se desplaza dentro de la barra lateral izquierda. `docs/stylesheets/sidebar.css` resta de la altura de la ventana `2.4rem` de la barra superior y `1.2rem` de relleno arriba y abajo de la barra lateral. Al actualizar el tema, usa [Combinar conjuntos, permutaciones y grafos](../guides/functions/evpiece/dual.md) para comprobar que el final de la página puede desplazarse hasta el último elemento del índice, y confirma al mismo tiempo que el menú lateral aún se abre en móvil.

## Mantener el sitio del proyecto

La [biblioteca de métodos](https://ztxtech.github.io/dstz/es/) y la documentación de la API se compilan desde el mismo commit. En `example/gallery.yml` se registran, para cada método, la cita bibliográfica, la interfaz, las definiciones de variables, las fórmulas de LaTeX y las derivaciones. Los ejemplos y las pruebas importan cada uno las funciones que necesitan y dependen solo del paquete base. Las pruebas usan `assert` para verificar un ejemplo independiente, y dos bloques de código imprimen por separado los resultados esperados. En la compilación se extrae la implementación del mismo commit y las fórmulas se convierten a MathML.

En `assets/gallery/figures/index.yml` se registran los números de figura verificados, las versiones, las páginas, las fuentes y las interpretaciones. Cuando la figura original se puede mostrar, se completa `image`; cuando solo hay pie o número de página, se conserva una entrada al texto original. Las tarjetas de métodos sin fuente de figura muestran la fórmula.

La primera cara, el muro de papers, reúne los 200 registros más citados del corpus de búsqueda actual, los papers citados realmente por la documentación de MkDocs, `data/paper_methods.yml` y `example/gallery.yml`, y los papers de reglas. Toma la unión de estos tres grupos y ordena por número de citas. Las tarjetas y los filtros solo indican niveles de citas: Top 10, Top 20, Top 50 y Top 200; los niveles son acumulativos, así que un paper Top 10 también pertenece a Top 20, Top 50 y Top 200. La imagen de la tarjeta se elige en orden: figura original de la biblioteca de métodos, figura del paper y fórmula del paper. Si no hay ninguna, la compilación genera una portada SVG reproducible; si la imagen original no carga, la tarjeta recurre a la fórmula en el navegador y, si no hay fórmula, a la portada. Las fórmulas de los papers se escriben en `data/paper_visuals.yml`, con la `citation` del registro principal como clave (un DOI o un identificador de arXiv). Cada registro incluye `formula` (LaTeX completo), un `preview_formula` opcional (fórmula compacta para la tarjeta), `note` con la ubicación en el texto original y `source` para la verificación. Si hay una imagen original redistribuible, se añaden también `image`, `label`, `caption`, `source_url` y `credit`. La compilación valida las claves, la conversión de LaTeX a MathML, los enlaces HTTPS y las rutas de imágenes locales.

### Mantener las etiquetas de investigación y las conexiones entre papers

El [mapa de investigación](https://ztxtech.github.io/dstz/es/#map) muestra por omisión todo el grafo de conocimiento de la investigación: aparecen a la vez todas las etiquetas de investigación (actualmente 27) y los nodos de papers del muro, y los papers aún no asignados a una dirección se agrupan en «Papers sin clasificar». Las etiquetas se conectan mediante relaciones de predecesor, sucesor y semejanza, y los nodos de papers se conectan con su dirección. La página no exige elegir antes un paper o una dirección: permite arrastrar, acercar, buscar, filtrar por fuente del paper, cambiar el tipo de conexión y el diseño. Al hacer clic en una etiqueta se ven papers clásicos, los papers más recientes de la biblioteca y otros papers de la misma dirección; al hacer clic en un paper se ven vistas previas visuales, direcciones de investigación, papers relacionados y enlaces a los detalles del método o del paper. La vista de cronología de etiquetas permite recorrer todas las direcciones por año. Los datos de etiquetas del grafo vienen de `data/labels.yml`, los nodos de papers del muro de papers y las descripciones de citas de `data/relations.yml`; la implementación está en `assets/gallery/graph.js` y la compilación incrusta los datos con `#graph-index`.

Basta con editar `data/labels.yml` para actualizar el grafo. El identificador en inglés de cada elemento se usa para los enlaces y `name` es el nombre visible.

| Campo | Mantenimiento |
| --- | --- |
| `classic` | Elige un paper representativo que explique el método central de la dirección. Escribe un identificador de método o un DOI de `data/papers.jsonl`. El grafo prefiere el año de publicación indicado en la página del método; si no existe, usa el año del registro bibliográfico. |
| `methods` | Identificadores de métodos que pertenecen claramente a esta dirección. Un método puede pertenecer a varias direcciones; los métodos usados como papers clásicos también se escriben aquí. |
| `include` | Opcional. Para papers difíciles de clasificar solo por el título, escribe tras verificarlo una lista de DOI de la biblioteca semilla. |
| `aliases` | Nombres en chino e inglés y abreviaturas de la misma técnica, como `EDL` y `evidential deep learning`. Los alias completos se usan para búsqueda y etiquetado. |
| `terms` | Frases para hacer coincidir títulos. La compilación ignora mayúsculas, acentos y guiones, y solo compara frases separadas por comas o punto y coma. Una coincidencia con cualquiera de las frases añade el paper. Los registros nuevos diarios siguen la misma regla. |
| `previous` | Etiquetas inmediatamente anteriores, que representan el trabajo previo que conviene leer para estudiar esta dirección. El año del paper clásico anterior debe ser más temprano; el script de compilación completa los sucesores en sentido inverso. |
| `similar` | Direcciones relacionadas. Solo hay que escribir un lado; la compilación genera los enlaces en ambos sentidos. |

Los papers más recientes de la biblioteca se seleccionan por `published` en orden descendente, con la precisión de fecha de la fuente de datos. Un preprint puede ser anterior a la fecha de publicación formal. Para papers con la misma etiqueta, se muestran primero los registros que comparten más etiquetas con el artículo seleccionado y luego se ordenan por fecha. Después de añadir una dirección, revisa las coincidencias, sobre todo las frases compartidas por varios campos.

Las citas reales y las correspondencias de métodos se guardan en `data/relations.yml`. Una cita va del paper citado al paper que cita e incluye `reference` y `url`. Las correspondencias de métodos llevan `note`. En la página del método, despliega «Citas y correspondencias de métodos» para consultar la fuente original. Los registros que aún no coinciden con ninguna etiqueta aparecen como «Pendientes de clasificar» y se pueden buscar en la biblioteca de papers.

### Buscar papers por técnica y problema de investigación

La [biblioteca de papers](https://ztxtech.github.io/dstz/es/#papers) permite filtrar a la vez por técnica, problema de investigación y año. Por ejemplo, selecciona [aprendizaje profundo evidencial y diagnóstico de fallos](https://ztxtech.github.io/dstz/es/#papers/edl/faults), haz clic en la etiqueta azul de dirección de investigación para entrar en el grafo y en la etiqueta verde de problema para ver tareas similares. Buscar `EDL`, `deep evidential learning` o «证据深度学习» encuentra el mismo identificador, `edl`.

Las direcciones de investigación existentes reutilizan los identificadores de `data/labels.yml`. Otras técnicas y problemas se escriben en `data/tags.yml`, con cada fila formada, en orden, por un identificador, una categoría (`technique` o `problem`), un nombre visible y frases de coincidencia. Antes de añadir uno, revisa los nombres y alias existentes y añade los sinónimos a la entrada original. La compilación comprueba identificadores duplicados y conflictos de nombres entre etiquetas, ignorando mayúsculas, acentos, espacios y signos de puntuación al comparar. Cada compilación vuelve a etiquetar toda la biblioteca, de modo que las revisiones del vocabulario también actualizan los papers antiguos.

La evidencia de etiquetado incluye métodos verificados, papers asignados, frases del título, palabras clave de la fuente y términos del resumen. Cuando falta evidencia para un problema de investigación, se puede dejar vacío. En el `papers.json` descargado, `tags` de nivel superior es el vocabulario, mientras que `tags` de cada paper asocia identificadores con la evidencia de etiquetado. `labels` guarda los identificadores de técnicas que pueden entrar en el grafo.

La búsqueda incremental extrae de los resúmenes que ofrecen arXiv, OpenAlex y Crossref las frases de varias palabras del vocabulario. `abstract_terms` guarda las frases coincidentes; `abstract:` indica que el resumen menciona el concepto, que puede aparecer en el contexto o en un experimento de comparación. Para confirmar qué algoritmo propone o adopta un paper, consulta la ubicación en el texto original que indica `paper:`.

Después de verificar el enlace de código que los autores dan en la página del paper o del proyecto, escribe la página principal del repositorio de GitHub en el campo `repository` del registro. La biblioteca de papers permite buscar por nombre de repositorio. Las entradas aún no asociadas se pueden encontrar en SQLite con `WHERE repository IS NULL`.

`papers.sqlite` asocia registros y etiquetas mediante `citation`. La clave primaria compuesta de `paper_tags` garantiza que una misma etiqueta aparezca una sola vez por paper. `tags` registra nombres visibles y categorías, `tag_aliases` guarda alias de búsqueda y `sources` guarda la fecha de la búsqueda exitosa más reciente. La consulta siguiente lista los papers que usan EDL para diagnosticar fallos y la evidencia de cada etiqueta.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

Los registros guardan, según lo que ofrece la fuente, el tipo de documento, la editorial, el idioma, el volumen y número, las páginas, el número de artículo, el identificador de OpenAlex y la entrada del método. `keywords`, `issn`, `isbn` y `authors` usan arreglos JSON. `keywords` conserva la clasificación o las palabras clave que da la fuente; las etiquetas normalizadas se consultan mediante `paper_tags`.

### Anotar métodos según el texto original {#paper-methods}

El título y las palabras clave ayudan a elegir papers. Cuando leas en el texto original pasos que se puedan recalcular, escribe el método en `data/paper_methods.yml`. Por ejemplo, el paper de Yang et al. de 2007 usa activación por reglas y además discute varios objetivos de entrenamiento. Buscar `brb-activation` encuentra los dos papers que comparten ese paso, y buscar `brb-numerical-training` localiza el modelo de optimización con salida numérica.

1. Verifica el DOI o el número de arXiv y la versión en `data/papers.jsonl`. Para un paper nuevo, añade primero el registro y conserva los dos identificadores del mismo trabajo. Cuando el capítulo y la revista original tengan DOI propios, cita la versión que realmente leíste.
2. En `data/paper_methods.yml`, reutiliza el `id` de un método existente y añade a `sources` `[identificador bibliográfico, ubicación en el original y contenido calculado]`. Los preprints se escriben como `1806.01768v3`. Para un método nuevo, crea otra entrada con un `id` único, `name` y el `branch` de `data/labels.yml`. Un mismo paper puede respaldar varios métodos. Los trabajos puramente teóricos pueden registrar definiciones, proposiciones o contraejemplos. Cuando encuentres una dirección nueva, añade a la vez [ramas y ejercicios](index.md#research-branches).
3. En `api`, escribe el nombre completo de la función que implementa este paso. `tutorial` apunta a la sección del tutorial práctico que demuestra el método, por ejemplo `reasoning.md#activation`. Si solo se demuestra un caso especial o un paso local, usa `exercise`. Cuando no exista la entrada correspondiente, omite el campo. Comprueba las anotaciones y los ejemplos con `python -m pytest tests/test_gallery.py tests/test_documentation.py`.

Ejecuta `python -m scripts.paper_coverage` para verificar localmente las citas y las entradas de métodos. `--site` permite indicar un directorio de vista previa con `papers.json`, y `--resume-pages` permite leer una instantánea ya publicada. Los registros y las anotaciones se combinan por identificador. Cuando cambia la versión de un preprint, vuelve a leer el párrafo correspondiente antes de actualizar el número. Al compilar el sitio del proyecto, `papers.json` y `paper_tags.evidence` de SQLite conservan la ubicación en el texto original que empieza por `paper:`, y se pueden filtrar por identificador de método. Cada anotación solo indica la procedencia de los pasos enumerados.

### Compilación y búsqueda diaria

Ejecuta los comandos siguientes desde la raíz del repositorio. Abre `index.html` en el directorio temporal para ver una vista previa de la página de inicio. Omitir `--refresh` permite compilar la biblioteca de métodos sin conexión.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` publica cuando `main` se actualiza, todos los días a las 02:17 UTC o cuando se ejecuta manualmente desde `main`. El flujo ejecuta cada ejemplo y prueba de la página, y verifica salidas y enlaces de API. `--resume-pages` lee el `papers.json` publicado; en local, por omisión, lee la instantánea del directorio de vista previa. Ambos se combinan con `data/papers.jsonl` y después se vuelven a consultar las fuentes durante los siete días anteriores a su fecha exitosa más reciente.

arXiv prioriza la fecha de revisión y, cuando el servicio está ocupado, completa registros por lotes según la fecha de primer envío. Crossref busca los DOI registrados recientemente y OpenAlex busca frases de título por fecha de publicación. Los términos de búsqueda están en `scripts/paper_library.py`. La deduplicación usa DOI, número de arXiv, enlace al original y título junto con el apellido del primer autor: la versión publicada formalmente es el registro principal, mientras que los demás identificadores de reimpresiones en libros o preprints van a `versions`. Cuando el título se reescribe y los autores y el conjunto de términos se solapan mucho, `library.consolidate` vuelve a fusionar el preprint. `published` conserva la precisión original de la fecha.

Semantic Scholar completa los recuentos de citas por lotes; los números faltantes se consultan uno a uno mediante Crossref, y `citation_source` y `cited_at` registran la fuente y la fecha de los datos. Los papers de congreso sin DOI o aún no indexados pueden no tener número temporalmente, en cuyo caso la entrada muestra solo el nombre del evento. La biblioteca de papers ordena por omisión de más a menos citas y se puede cambiar al orden por fecha de publicación; cuando la API limita la frecuencia, la consulta se puede repetir, y `.agents/local/citation-cache.json` registra los DOI ya consultados.

`ccf`, `ccf_type` y `venue_short` proceden de `data/venues.yml`, un archivo generado a partir de la [lista recomendada CCF 2026](https://ccf.atom.im/):

```bash
python -m scripts.paper_venues --update
```

La coincidencia de revistas usa el nombre completo, el nombre del evento, las abreviaturas y los alias. Las revistas se comparan solo por nombre exacto y alias, para evitar clasificar erróneamente «Journal of Advanced Computational Intelligence and Intelligent Informatics» como «Computational Intelligence»; los nombres de congreso admiten el prefijo «Proceedings of» y el año. Las categorías cambian con la versión del catálogo; después de actualizar, vuelve a compilar.

Las actas sin DOI (NeurIPS, ICML, ICLR, UAI, etc.) se añaden en la compilación diaria mediante el filtro de congresos de Semantic Scholar. UAI y AISTATS, publicados por PMLR, solo ofrecen páginas web; su registro guarda la página original en `link`, que el sitio usa como entrada «Texto original». Los demás congresos tienen DOI de Crossref y entran en la base de datos a medida que aparecen nuevos DOI. Para completar y ordenar de una vez:

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

El comando busca congresos CCF de clase A y B, completa citas, fusiona títulos iguales, asigna categorías y después escribe de vuelta en `data/papers.jsonl` y actualiza `.agents/local/paper-duplicates.md`. `--enrich` consulta Semantic Scholar por lotes y omite un lote cuando hay límite de frecuencia; los restantes se completan uno a uno con Crossref.

Cuando falla una sola fuente, se conservan sus registros antiguos y su fecha de búsqueda. Se detiene la publicación si fallan todas las fuentes o si falla la validación de una instantánea histórica. Se puede descargar el archivo del sitio desde el último flujo de Pages exitoso, extraer `papers.json` al directorio de vista previa y ejecutar de nuevo el comando de compilación para recuperarse. Los registros nuevos pueden solicitar su implementación mediante el [formulario de reproducción](../guides/paper.md).

## Comprobaciones antes de publicar

Read the Docs usa el entorno de Python indicado en `.readthedocs.yaml`, `docs/requirements.txt` y el `mkdocs.yml` confirmado en el repositorio. Los archivos generados deben confirmarse junto con el código fuente. Antes de publicar un paquete de Python, revisa la versión en `pyproject.toml`, el contenido de la distribución y la instalación en un entorno limpio.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

Los comandos anteriores solo hacen la compilación y la validación locales. Las publicaciones por etiqueta y los ensayos de TestPyPI los gestiona `.github/workflows/publish.yml`; consulta las [instrucciones de publicación del README](https://github.com/ztxtech/dstz#发布).
