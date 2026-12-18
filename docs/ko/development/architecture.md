# 아키텍처와 확장

## 하나의 증거가 거치는 모듈

두 개의 일기예보를 예로 든다. `Element({"雨"})`가 사건의 의미를 정하고 `Evidence`가 그것이 받은 질량을 기록한다. `ds_rule`은 초점 요소의 교집합을 구하고 질량의 곱을 누적한 뒤 비어 있지 않은 질량의 합으로 정규화한다. 순열로 바꾸면 어느 쪽의 순서를 남길지는 순열의 교집합이 정한다. 질량을 결합하는 단계는 그대로 재사용할 수 있다.

| 책임 | 모듈 | 확장할 때 지킬 관례 |
| --- | --- | --- |
| 사건과 분포 | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | 키의 값이 동등성을 정한다. 사전에 넣은 뒤에 키를 바꾸지 않는다. 가중치는 부동소수점을 쓰며 각 알고리즘이 정규화 요구를 따로 확인한다 |
| 초점 요소 구조 | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | 집합, 순열, 그래프는 빈 값과 교집합 연산이 다르다. 곱 틀의 튜플 원자는 집합 안에 둔다 |
| 증거 연산 | [evpiece](../api/evpiece/index.md) | 단항·이항 연산은 `combine_focals`를 재사용한다. 충돌을 유지할지, 정규화할지, 재분배할지는 규칙이 정한다 |
| 수치 표현 | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | 배열의 마지막 축은 같은 원자 순서로 부분집합을 부호화하고 앞의 차원은 배치에 쓴다. 수치 라이브러리의 차이는 백엔드에 모은다 |
| 학습 | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | 범주 증거, 단일 클래스와 전체 집합의 질량, 완전한 멱집합 질량의 세 출력을 구분한다 |
| 저장과 플롯 | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | JSON은 초점 요소 유형과 가중치를 기록한다. 플롯은 필요할 때 Matplotlib를 불러온다 |

## 숫자 백엔드 추가 방법

배열 알고리즘은 `dstz.math.backend`를 통해 배열 네임스페이스, 배정밀도 변환, 특수 함수를 얻는다. 현재 백엔드는 `ContextVar`에 저장되며 `use_backend`를 나가면 이전 선택을 복원한다. 코드 블록 안에서 예외가 나더라도 바깥 설정은 유효하다.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

백엔드를 추가할 때는 `dstz/math/backend.py`에 이름을 등록하고 같은 모듈에서 장치, 정밀도, 브로드캐스팅, 특수 함수의 차이를 처리한다. 공통 연산자를 쓰는 상위 알고리즘은 바꿀 필요가 없다. `tests/test_backend.py`는 패키지 안 수치 라이브러리의 가져오기 위치, 문맥 복원, 희소 결과와 배열 결과의 일치를 확인한다. 새 백엔드에는 대응하는 기울기와 배치 테스트도 더한다.

희소 `Evidence`는 Python 부동소수점을 저장한다. `mass_vector`는 그것을 배열로 부호화하고 `from_mass_vector`와 `edl.to_evidence`는 단일 결과를 객체로 되돌린다. 훈련 손실에는 텐서를 직접 써야 하며 객체로 되돌린 뒤에는 그 경로로 역전파할 수 없다.

## 국소 소거가 충돌을 보존하는 방법

[네트워크 추론](../api/evpiece/network.md)은 다변량 초점 요소를 허용된 할당의 집합으로 표현한다. 변수를 소거할 때는 먼저 그 변수를 포함하는 인자를 결합하고 같은 이름의 열이 모두 같을 것을 요구한 뒤, 그 열을 삭제하고 투영이 같은 초점 요소를 합친다. 변수는 처음 나타난 순서로 처리하고 반환값은 조회 순서로 늘어놓는다.

열이 남지 않은 독립 성분에도 두 결과가 있다. `{()}`는 양립하는 할당이 있음을 뜻하고 공집합은 없음을 뜻한다. 성분을 버리면 충돌을 과소평가한다. 원래 질량을 구할 때 결합은 질량의 곱을 쓴다. 정규화를 구할 때 공집합은 다시 비어 있지 않은 집합이 될 수 없으므로 미리 버릴 수 있다. 비어 있지 않은 경로는 로그 영역에서 누적하고 마지막에 최대 로그 질량을 빼고 지수화하여 극히 작은 양립 질량을 0으로 잘못 판정하지 않는다.
