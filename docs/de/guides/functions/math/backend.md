# Array-Backends wechseln

[`dstz.math.backend` API](../../../api/math/backend.md)

## Bestätigen, welche Bibliothek die nächsten Berechnungen verwendet {#usage-dstz.math.backend.get_backend}

[`get_backend` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.get_backend)

Wenn der Arraytyp von den Erwartungen abweicht, kann man zuerst im Codeblock der Berechnung den Backend abfragen.
Das Beispiel gibt `'numpy'` zurück, was bedeutet, dass derzeit NumPy verwendet wird. Soll das Training die Gradienten von PyTorch behalten,
schaltet man vor dem Aufruf der Zahlenfunktionen mit `use_backend('torch')` um.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Das Backend nur für einen Abschnitt der Berechnung umschalten {#usage-dstz.math.backend.use_backend}

[`use_backend` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.use_backend)

Legen Sie Arrayumwandlung, Modellrechnung und Verlustrechnung in denselben `with`-Block. Das Beispiel gibt `numpy` aus,
was die Verwendung von NumPy im Block bedeutet. Bei PyTorch-Tensoren übergibt man `'torch'`, bei JAX-Arrays `'jax'`.
Das Verlassen des Codeblocks stellt die ursprüngliche Einstellung wieder her; bereits erzeugte Arrays behalten ihren Typ.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Denselben Arraycode für mehrere Backends schreiben {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.array_namespace)

Beim Erweitern numerischer Algorithmen ruft man im `with`-Block über `arrays` die Funktion des aktuellen Backends auf.
Das Beispiel `(1,)` erzeugt einen Vektor mit einem Eintrag; in eine Liste umgewandelt ergibt er `[1.0]`.
Bei JAX legt man die weiteren Rechnungen, die Doppelgenauigkeit benötigen, ebenfalls in den Block.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Eingabedaten auf das Gerät des Modells legen {#usage-dstz.math.backend.as_array}

[`as_array` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.as_array)

Aus Listen gelesene ganze Zahlen können direkt übergeben werden; im Beispiel wird `[0, 1]` zu `[0.0, 1.0]` mit doppelter Genauigkeit.
Befindet sich das Modell auf einem nicht standardmäßigen PyTorch-Gerät, schaltet man auf `'torch'` um und übergibt `like=features`,
damit das neue Array auf demselben Gerät wie der Merkmalstensor liegt.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Feste Basismatrizen für Transformationsregeln vorbereiten {#usage-dstz.math.backend.constant}

[`constant` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.constant)

Übergeben Sie gleich lange Zahlenlisten zeilenweise. Im Beispiel hat die äußere Liste nur eine Zeile mit zwei Einträgen, daher ist die Form `(1, 2)`.
Das Ergebnis ist immer ein NumPy-Array. Soll damit zusammen mit einem Modelltensor gerechnet werden, wandelt man es mit `as_array` in das aktuelle Backend um.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Die Logarithmus-Gammafunktion in Evidenzverlusten berechnen {#usage-dstz.math.backend.special_functions}

[`special_functions` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.special_functions)

Beim Schreiben von Klassifikations- oder Regressionsverlusten wählt man zuerst das zum Modell passende Backend und ruft dann `gammaln` oder `digamma` aus diesem Modul ab.
Das Beispiel verwendet `1.0` zur Selbstkontrolle: Der Gammafunktionswert ist 1, daher ist der Logarithmus `0.0`.
Meldet das Standard-Backend fehlendes SciPy, installieren Sie `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Vor dem Logarithmieren nichtpositive Werte erkennen {#usage-dstz.math.backend.checked}

[`checked` · Prinzip und Parameter ansehen](../../../api/math/backend.md#dstz.math.backend.checked)

Erzeugen Sie mit der Eingabe selbst das Bedingungsarray und übergeben Sie den Rückgabewert an die weitere Berechnung. Im Beispiel ist der einzige Wert `1.0` größer null,
daher bleibt der Originalwert erhalten. Bei sofortiger Ausführung wirft ein Nullwert die angegebene Fehlermeldung; bei JAX-Trace sollte man auf `NaN` im Ergebnis prüfen.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
