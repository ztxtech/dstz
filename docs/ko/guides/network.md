# 다변수 추론과 상태 예측

## 강우 증거로 노면 상태 추론하기

기상 관측소는 “비”에 질량 0.8을 배정하고, 남은 0.2는 비가 올 수도 있고 아닐 수도 있다는 것만 말한다.
이 단순화한 상황에서 비가 오면 노면은 젖고 비가 오지 않으면 노면은 마른다. 허용되는 두 경우를 같은 초점 요소에 두면
이 관계만 알고 있으며 아직 어느 한쪽을 고르지 않았다는 뜻이다.

[![비가 오면 노면이 젖고, 비가 오지 않으면 노면이 마른다.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

단일 변수는 원자의 집합을, 여러 변수는 튜플의 집합을 사용한다. 각 행의 열 순서는 그 요인의 변수 이름과 같고
출력은 질의 순서를 따른다. 같은 이름의 변수는 같은 값 규약을 써야 한다. 각 증거의 질량 합은 1이다.

## 충돌 확인하기

노면 센서가 노면이 마르다고 단정하면, 비를 명시적으로 지지하는 기상 관측소 증거 부분과 충돌한다.
먼저 `normalize=False`로 공집합의 질량을 살펴본 다음 정규화 결과를 쓸지 결정한다.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

정규화된 1.0은 남은 0.2만 반영한다. 질의 변수와 연결되지 않은 성분을 포함해 모든 성분의 충돌이 공집합에 계산된다.
완전 충돌일 때는 정규화하지 않은 결과만 볼 수 있으며, 기본 호출은 `ValueError`를 던진다.

접속 결합에 적합한 유한 집합 증거만 함께 둔다. 같은 출처를 반복 사용하면 증거가 중복 계산된다. 밀집 네트워크의 중간 관계는 클 수 있고, 요인 순서는 계산량에 영향을 준다. 매우 작은 질량의 곱은 부동 소수점 표현 범위를 벗어날 수 있다. 정규화된 결과만 필요하면 기본 모드를 직접 호출한다. 기본 모드는 로그 영역에서 계산한다.

## 다음 시점 예측하기

오늘 비가 올 때 내일도 비가 올 질량이 0.75, 맑아질 질량이 0.25라고 하자. 오늘 맑으면 내일은 반드시 맑다. 오늘 예보가 두 날씨에 0.2를 남겼다면 이 부분이 내일 어디로 가는지 어떻게 계산할까?

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

오늘 비를 명시적으로 지지하는 0.8은 내일 비와 맑음으로 나뉘어 각각 0.6과 0.2가 된다. 오늘 구별할 수 없는 0.2는 두 상태의 후속 상태를 합집합한다. 이 중 0.05는 두 전이가 모두 맑음을 가리키는 부분이고 나머지 0.15는 여전히 구별되지 않는다. 이렇게 0.6, 0.25, 0.15가 나온다.

`markov_predict`는 각 상태의 후속 증거가 주어지고 전이가 독립일 때 적용된다. 여러 변수 사이에서 허용되는 결합 값의 집합을 아는 경우에는 [infer_marginal](../api/evpiece/network.md)로 그 제약을 직접 기술한다.
