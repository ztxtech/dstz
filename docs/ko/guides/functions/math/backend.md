# 배열 백엔드 전환

[`dstz.math.backend` API](../../../api/math/backend.md)

## 다음 계산이 어떤 라이브러리를 사용할지 확인한다 {#usage-dstz.math.backend.get_backend}

[`get_backend` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.get_backend)

배열 형식이 예상과 다르면 계산이 실행되는 코드 블록 안에서 백엔드를 조회할 수 있다.
예는 `'numpy'`를 반환하여 현재 NumPy를 사용함을 보여 준다. 학습에서 PyTorch 기울기를 보존해야 하면
수치 함수를 호출하기 전에 `use_backend('torch')`로 전환한다.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## 한 계산에만 백엔드를 전환한다 {#usage-dstz.math.backend.use_backend}

[`use_backend` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.use_backend)

배열 변환, 모델 계산, 손실 계산을 같은 `with` 블록에 둔다. 예는 `numpy`를 출력하여
블록 안에서 NumPy를 사용함을 보여 준다. PyTorch 텐서를 처리하면 `'torch'`를, JAX 배열을 처리하면 `'jax'`를 전달한다.
블록을 나가면 이전 설정이 복원되고 이미 만든 배열은 원래 형식을 유지한다.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## 여러 백엔드에 같은 배열 연산을 작성한다 {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.array_namespace)

수치 알고리즘을 확장할 때는 `with` 블록 안에서 `arrays`를 통해 현재 백엔드의 함수를 호출한다.
예의 `(1,)`은 항목이 하나뿐인 벡터를 만들고 리스트로 바꾸면 `[1.0]`이 된다.
JAX를 사용할 때는 배정밀도가 필요한 후속 연산도 블록 안에 둔다.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## 입력 데이터를 모델이 있는 장치에 둔다 {#usage-dstz.math.backend.as_array}

[`as_array` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.as_array)

리스트에서 읽은 정수를 그대로 전달할 수 있으며 예의 `[0, 1]`은 배정밀도 `[0.0, 1.0]`이 된다.
모델이 PyTorch의 기본이 아닌 장치에 있으면 `'torch'`로 전환하고 `like=features`를 전달하여
새 배열을 특징 텐서와 같은 장치에 둔다.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## 변환 규칙용 고정 기저 행렬을 준비한다 {#usage-dstz.math.backend.constant}

[`constant` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.constant)

길이가 같은 수치 목록을 행으로 전달한다. 예의 바깥쪽에는 행이 하나뿐이고 그 행에 항목이 둘이므로 모양은 `(1, 2)`이다.
여기서 얻는 값은 항상 NumPy 배열이다. 모델 텐서와 함께 계산하려면 `as_array`로 현재 백엔드에 맞춘다.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## 증거 손실에서 로그 감마 함수를 계산한다 {#usage-dstz.math.backend.special_functions}

[`special_functions` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.special_functions)

분류나 회귀 손실을 작성할 때는 모델과 맞는 백엔드를 먼저 고른 다음 그 모듈의 `gammaln` 또는 `digamma`를 가져온다.
예는 `1.0`으로 자가 확인한다. 감마 함수 값은 1이므로 그 로그는 `0.0`이다.
기본 백엔드가 SciPy가 없다고 알리면 `dstz[edl]`을 설치한다.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## 로그를 취하기 전에 양수가 아닌 수를 점검한다 {#usage-dstz.math.backend.checked}

[`checked` · 원리와 인자 보기](../../../api/math/backend.md#dstz.math.backend.checked)

입력 자체로 조건 배열을 만들고 반환값을 후속 계산에 넘긴다. 예의 유일한 값 `1.0`은 0보다 크므로
원래 값을 유지한다. 즉시 실행에서 0을 만나면 지정한 오류를 내고, JAX 추적 중에는 결과의 `NaN`을 확인해야 한다.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
