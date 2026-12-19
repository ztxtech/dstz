# Índice de la API

::: dstz
    options:
      show_source: false
      extra:
        submodules: |
          | Miembro directo | Tipo | Propósito |
          | --- | --- | --- |
          | [`dstz.clustering`](clustering.md) | Módulo | Agrupamiento c-means evidencial con el conjunto de potencias completo. |
          | [`dstz.core`](core/index.md) | Subpaquete | Use `Element` para representar elementos focales y `Evidence` para registrar la masa asignada a cada elemento focal. |
          | [`dstz.edl`](edl.md) | Módulo | Salidas de clasificación y regresión, pérdidas por muestra y conversión a DST para el aprendizaje profundo evidencial. |
          | [`dstz.element`](element/index.md) | Subpaquete | Representar elementos focales mediante conjuntos, permutaciones o grafos dirigidos, y compararlos y combinarlos según sus respectivas reglas. |
          | [`dstz.enn`](enn.md) | Módulo | Calcula el soporte a partir de las distancias entre muestras y prototipos, y lo fusiona en una asignación de masa. |
          | [`dstz.evpiece`](evpiece/index.md) | Subpaquete | Operaciones de combinación, descomposición, transformación y muestreo organizadas según la semántica evidencial. |
          | [`dstz.math`](math/index.md) | Subpaquete | Consultar el apoyo de eventos, transformar vectores de masa por lotes, calcular entropía e información y seleccionar el backend numérico. |
          | [`dstz.serialization`](serialization.md) | Módulo | Texto JSON versionado para evidencia dispersa. |
          | [`dstz.visualization`](visualization.md) | Módulo | Presenta intervalos de creencia de evidencia de conjuntos y la estructura de elementos focales de tipo permutación y grafo. |
