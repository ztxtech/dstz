# Cambia backend di array

[`dstz.math.backend` API](../../../api/math/backend.md)

## Confermare quale libreria useranno i calcoli successivi {#usage-dstz.math.backend.get_backend}

[`get_backend` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.get_backend)

Se il tipo di array è diverso dal previsto, si può interrogare il backend nel blocco di codice dove avviene il calcolo.
Nell'esempio restituisce `'numpy'`, che indica l'uso attuale di NumPy. Se l'addestramento deve conservare i gradienti di PyTorch,
si passa con `use_backend('torch')` prima di chiamare le funzioni numeriche.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Cambiare backend solo per un tratto di calcolo {#usage-dstz.math.backend.use_backend}

[`use_backend` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.use_backend)

Si mettono nello stesso blocco `with` conversione di array, calcolo del modello e calcolo della perdita. Nell'esempio si stampa `numpy`,
che indica l'uso di NumPy dentro il blocco. Per i tensori PyTorch si passa `'torch'`, per gli array JAX `'jax'`.
Uscendo dal blocco si ripristina l'impostazione precedente; gli array già creati conservano il tipo originale.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Scrivere le stesse operazioni sugli array per più backend {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.array_namespace)

Quando si estendono gli algoritmi numerici, dentro il blocco `with` si chiamano le funzioni del backend corrente tramite `arrays`.
Nell'esempio `(1,)` crea un vettore di un solo elemento che, convertito in lista, è `[1.0]`.
Se si usa JAX, si mettono nel blocco anche le operazioni successive che richiedono la doppia precisione.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Portare i dati di input sul dispositivo del modello {#usage-dstz.math.backend.as_array}

[`as_array` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.as_array)

Gli interi letti da una lista si possono passare direttamente; nell'esempio `[0, 1]` diventa `[0.0, 1.0]` in doppia precisione.
Se il modello si trova su un dispositivo non predefinito di PyTorch, dopo il passaggio a `'torch'` si passa `like=features`,
in modo da mettere il nuovo array sullo stesso dispositivo del tensore delle caratteristiche.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Preparare matrici di base fisse per le regole di trasformazione {#usage-dstz.math.backend.constant}

[`constant` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.constant)

Si passano righe come liste di numeri di uguale lunghezza. Nell'esempio la lista esterna ha una sola riga con due voci, quindi la forma è `(1, 2)`.
Quello che si ottiene qui è sempre un array NumPy. Per calcolare insieme ai tensori del modello si usa poi `as_array` per passare al backend corrente.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Calcolare la funzione gamma logaritmica nelle perdite evidenziali {#usage-dstz.math.backend.special_functions}

[`special_functions` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.special_functions)

Scrivendo una perdita di classificazione o regressione, si sceglie prima il backend coerente con il modello, poi si prende `gammaln` o `digamma` da quel modulo.
Nell'esempio si usa `1.0` come autocontrollo: il valore della funzione gamma è 1, quindi il logaritmo è `0.0`.
Se il backend predefinito segnala che manca SciPy, installare `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Individuare i numeri non positivi prima di prendere il logaritmo {#usage-dstz.math.backend.checked}

[`checked` · Vedi principio e parametri](../../../api/math/backend.md#dstz.math.backend.checked)

Si genera l'array delle condizioni dall'input stesso, poi si passa il valore restituito ai calcoli successivi. Nell'esempio l'unico valore `1.0` è maggiore di zero,
quindi l'originale viene conservato. Nell'esecuzione immediata uno zero lancia il messaggio di errore indicato; durante il tracciamento JAX si deve invece controllare se il risultato contiene `NaN`.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
