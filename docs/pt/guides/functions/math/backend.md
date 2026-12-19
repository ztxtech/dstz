# Alternar entre backends de arrays

[`dstz.math.backend` API](../../../api/math/backend.md)

## Confirmar que biblioteca vão usar os cálculos seguintes {#usage-dstz.math.backend.get_backend}

[`get_backend` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.get_backend)

Se o tipo de array for diferente do esperado, consulte primeiro o backend dentro do bloco de código onde o cálculo é executado.
O exemplo devolve `'numpy'`, indicando que se usa NumPy. Se o treino tiver de conservar os gradientes do PyTorch,
mude com `use_backend('torch')` antes de chamar as funções numéricas.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Mudar de backend apenas para um cálculo {#usage-dstz.math.backend.use_backend}

[`use_backend` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.use_backend)

Coloque a conversão de arrays, o cálculo do modelo e o cálculo da perda no mesmo bloco `with`. O exemplo imprime `numpy`,
mostrando que se usa NumPy dentro do bloco. Passe `'torch'` para processar tensores do PyTorch, ou `'jax'` para arrays do JAX.
Sair do bloco restaura a definição anterior; os arrays já criados mantêm o seu tipo original.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Escrever as mesmas operações de arrays para vários backends {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.array_namespace)

Ao estender algoritmos numéricos, chame as funções do backend atual através de `arrays` dentro de um bloco `with`.
No exemplo, `(1,)` cria um vetor com um único elemento, que se torna `[1.0]` quando convertido em lista.
Se usar JAX, coloque também dentro do bloco as operações seguintes que precisam de dupla precisão.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Colocar os dados de entrada no dispositivo onde está o modelo {#usage-dstz.math.backend.as_array}

[`as_array` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.as_array)

Os inteiros lidos de uma lista podem ser passados diretamente; `[0, 1]` no exemplo torna-se `[0.0, 1.0]` em dupla precisão.
Se o modelo estiver num dispositivo não predefinido do PyTorch, mude para `'torch'` e passe `like=features`,
para que o novo array fique no mesmo dispositivo que o tensor de características.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Preparar matrizes de base fixas para as regras de transformação {#usage-dstz.math.backend.constant}

[`constant` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.constant)

Passe listas de números de igual comprimento por linha. O exemplo tem apenas uma linha externa com duas entradas, pelo que a forma é `(1, 2)`.
O resultado obtido é sempre um array NumPy. Para calcular com tensores do modelo, converta-o para o backend atual com `as_array`.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Calcular a função log-gama nas perdas evidenciais {#usage-dstz.math.backend.special_functions}

[`special_functions` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.special_functions)

Ao escrever perdas de classificação ou regressão, escolha primeiro o backend coerente com o modelo e depois obtenha `gammaln` ou `digamma` desse módulo.
O exemplo faz uma autoverificação com `1.0`: o valor da função gama é 1, pelo que o seu logaritmo é `0.0`.
Se o backend predefinido indicar que falta SciPy, instale `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Verificar números não positivos antes de tomar o logaritmo {#usage-dstz.math.backend.checked}

[`checked` · Ver princípio e parâmetros](../../../api/math/backend.md#dstz.math.backend.checked)

Gere o array de condições a partir da própria entrada e depois passe o valor devolvido aos cálculos seguintes. No exemplo, o único valor `1.0` é maior que zero,
pelo que o valor original é conservado. A execução imediata lança a mensagem de erro indicada quando encontra zero, enquanto no rastreamento do JAX se deve verificar se há `NaN` no resultado.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
