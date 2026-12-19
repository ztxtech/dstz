# Solicitar la reproducción de un algoritmo de un paper

Abre el [formulario de reproducción de papers](https://github.com/ztxtech/dstz/issues/new?template=paper.yml) e introduce un título y un DOI. Cuanto más concreto sea el algoritmo que quieres reproducir, más fácil será encontrar la fórmula correspondiente. Por ejemplo, para calcular la incertidumbre a partir del vector de evidencia de un clasificador, rellénalo así.

| Campo | Ejemplo |
| --- | --- |
| Título del paper | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| Fórmula o algoritmo objetivo | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

La [fórmula (1)](https://arxiv.org/pdf/1806.01768#page=3) de este paper divide el número de clases entre la intensidad total. Con la entrada `[2, 0]`, las intensidades de las dos clases son 3 y 1, y la incertidumbre es `2 / 4 = 0.5`. Con la entrada `[0, 0]`, la incertidumbre es 1. Este ejemplo se puede comprobar directamente con la [interfaz de EDL](../api/edl.md) existente.

El campo objetivo puede incluir solo el número de fórmula y el nombre del método. Para comprobar un límite concreto, conviene indicar con claridad los parámetros y el valor de retorno. El `list[float]` del ejemplo anterior significa que la función recibe un vector de evidencia con un componente por clase. Al buscar fórmulas, se omiten los números de ejemplo que aparecen entre corchetes.

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

Ambos ejemplos son de clasificación binaria. Prueba ahora con el caso de tres clases `[1, 1, 1]`: la intensidad total es `2 + 2 + 2 = 6`, así que `u = 3 / 6 = 0.5`. Si el código fija el número de clases en 2, calculará `2 / (3 + 2) = 0.4`.

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## Cómo ver los resultados

1. Tras enviarlo, localiza el `Issue #<número>` correspondiente en la [lista de reproducción de papers de Actions](https://github.com/ztxtech/dstz/actions/workflows/paper.yml) y abre el resumen de la ejecución.
2. Tras iniciar sesión en GitHub, descarga `paper-<número>-<intento>` en **Artifacts**. El archivo comprimido se conserva 14 días. `report.json` registra el DOI, el sitio de origen, el resumen del archivo y el progreso. Si la generación tiene éxito, también hay `candidate.patch` y `pytest.txt`, que contienen respectivamente el parche de la función y de las pruebas, y la salida medida.
3. Contrasta la fórmula, el orden de las entradas y el ejemplo con el paper. Por ejemplo, en el caso anterior el numerador es el número de clases `K`. Si tanto la función generada como su ejemplo omiten `K`, las dos pruebas aún pueden pasar. Sustituir con evidencia cero revela el problema: en clasificación binaria, `1 / S` solo da `0.5`, mientras que la fórmula original `K / S` debería dar `1`. Los mantenedores revisan las interfaces existentes y las condiciones de aplicación antes de decidir si se integra.

## Cuando no se obtiene un parche

- **Falta el texto completo**. El sistema consulta un PDF público a partir del DOI. Puedes cambiar el DOI por el de un preprint público. No hace falta subir el texto completo ni dar una cuenta; el flujo no abre ningún archivo adjunto ni enlace de descarga del Issue.
- **No se encuentra la fórmula**. Los escaneos, las fórmulas en imagen y la maquetación a dos columnas pueden afectar el reconocimiento. Conviene escribir el nombre del algoritmo y el número de fórmula del texto original; el campo objetivo lee como máximo 160 caracteres. Concéntrate en una función cada vez que se pueda verificar con un escalar o una lista numérica unidimensional.
- **Falla el ejemplo**. Abre `pytest.txt` para ver el valor esperado y el valor real y añade el cálculo a mano en el Issue. Los mantenedores pueden consultar el [flujo de revisión](../development/paper.md) para localizar el problema.

Un Issue ordinario también se activa si en el título o el cuerpo aparece por sí solo un DOI o un enlace `doi.org`. Modificar el DOI o el objetivo del formulario vuelve a ejecutarlo. Editar solo otro texto o publicar un comentario no lo vuelve a ejecutar.
