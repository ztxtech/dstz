# 증거 저장 및 불러오기

[`dstz.serialization` API](../../api/serialization.md)

## 빈 분포를 읽을 수 있는 텍스트로 저장하기 {#usage-dstz.serialization.dumps}

[`dumps` · 원리와 인자 보기](../../api/serialization.md#dstz.serialization.dumps)

아직 관측을 받지 않았을 때 빈 분포를 저장해 두고 나중에 읽은 뒤 기록을 계속 추가할 수 있습니다. 예에서 버전은 1이고 기록 배열은 비어 있어 초점 요소를 하나도 쓰지 않았음을 뜻합니다. 파일에 저장할 때는 반환된 문자열을 UTF-8로 쓰세요.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## 외부 증거를 읽고 개별 가중치 확인하기 {#usage-dstz.serialization.loads}

[`loads` · 원리와 인자 보기](../../api/serialization.md#dstz.serialization.loads)

증거 파일을 받으면 먼저 전체 파일을 UTF-8로 읽은 뒤 텍스트를 파서에 전달하세요. 예에서는 문자열 레이블 甲을 조회해 0.5를 얻으므로 원래 가중치가 보존되었음을 알 수 있습니다. 완전한 확률 할당으로 쓰려면 빠진 나머지 절반의 질량도 확인해야 합니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 사전 키로 쓸 수 있는 복합 레이블 복원하기 {#usage-dstz.serialization._label}

[`_label` · 원리와 인자 보기](../../api/serialization.md#dstz.serialization._label)

JSON에서 지역과 번호로 구성된 레이블을 읽을 때는 디코딩 옵션을 켜서 배열을 받습니다. 예에서는 甲과 숫자 2의 순서를 유지하며, 얻은 튜플을 집합에 바로 넣을 수 있습니다. 반대 방향으로 쓸 때는 튜플을 전달하고 기본 옵션을 유지하세요.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### 쓰기 전에 순서 없는 초점 요소의 표현 확인하기 {#usage-dstz.serialization._encode}

[`_encode` · 원리와 인자 보기](../../api/serialization.md#dstz.serialization._encode)

내보낸 두 기록을 비교할 때는 먼저 집합이 형식 표시가 붙은 객체로 어떻게 바뀌는지 확인하세요. 예에서 입력한 두 숫자는 `set` 필드 아래에 나타나며 인코딩 텍스트 순서대로 1, 2로 정렬됩니다. 여러 자리 숫자의 텍스트 정렬은 숫자 정렬과 다를 수 있습니다.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### 파싱할 때 중복 필드 이름 찾기 {#usage-dstz.serialization._object}

[`_object` · 원리와 인자 보기](../../api/serialization.md#dstz.serialization._object)

외부 JSON을 확인할 때는 파서가 원래 키-값 쌍을 보존하게 하여 뒤의 중복 값이 앞의 값을 덮어쓰지 않게 하세요. 예에서는 version 필드가 한 번만 나타나므로 사전으로 복원할 수 있습니다. 같은 필드가 반복되면 두 값이 모두 1이어도 오류를 냅니다.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### 중첩 배열을 집합 구성원으로 복원하기 {#usage-dstz.serialization._members}

[`_members` · 원리와 인자 보기](../../api/serialization.md#dstz.serialization._members)

곱공간 레이블을 읽을 때 바깥 배열은 구성원을 나열하고 각 안쪽 배열은 복합 레이블 하나를 나타냅니다. 예에서는 1과 2로 만든 튜플 하나만 복원합니다. 독립된 원자 두 개를 나타내려면 바깥 배열에 나란히 두세요.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
