# 다변수 간 관계로 주변 분포 추론

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## 날씨와 노면 관계에서 노면 상태 추론하기 {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · 원리와 인자 보기](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

날씨와 노면을 열 이름 순서로 행에 맞추고, 구별할 수 없는 여러 행은 같은 초점 요소에 넣습니다. 예에서 비가 오든 눈이 오든 노면은 젖으므로 노면만 조회하면 젖음 질량 1.0을 얻습니다. 다른 보고를 추가한 뒤 서로 모순되는 몫을 보고 싶으면 정규화를 끄고 공집합 질량을 확인하세요.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 표를 조인하기 전에 변수 열 이름 확인하기 {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · 원리와 인자 보기](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

관계 표를 가져올 때 열 이름을 원래 순서대로 튜플에 넣고 먼저 중복 이름과 공백뿐인 열을 확인하세요. 예에서 날씨와 노면 상태는 유효한 두 이름이므로 반환값이 None이고 판정 결과는 True입니다. 다음으로 실제 데이터 행의 열 수와 순서도 확인해야 합니다.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### 같은 관계로 이어지는 여러 경로 합치기 {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · 원리와 인자 보기](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

추론 결과의 총질량을 확인할 때는 먼저 표에 일반 질량이 저장되어 있는지 자연로그 질량이 저장되어 있는지 확인하세요. 예에서는 빈 표에 일반 경로를 하나 기록한 뒤 표에서 0.5를 읽습니다. 대수 모드를 쓰면 모든 경로를 먼저 대수로 바꿔야 하며, 표의 값을 바로 더하는 것으로는 총질량을 나타낼 수 없습니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### 두 센서 보고의 공유 열 맞추기 {#usage-dstz.evpiece.network._join}

[`_join` · 원리와 인자 보기](../../../api/evpiece/network.md#dstz.evpiece.network._join)

두 표에 있는 같은 물리량을 값으로 맞추려면 열 이름과 단위가 같아야 합니다. 예에서 양쪽 모두 온도 30만 지지하므로 조인 후에도 같은 열 하나, 같은 행 하나, 단위 질량이 되어 비교 결과는 True입니다. 두 열 이름이 다르면 조인은 이를 서로 다른 변수로 취급합니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### 동명 열에 일치하는 행이 없는 이유 찾기 {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · 원리와 인자 보기](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

바깥 조인 함수에 온도 열만 포함하는 두 보고를 전달하고, 충돌을 보기 위해 원래 질량을 유지합니다. 예에서 한쪽은 30만, 다른 쪽은 31만 있으므로 두 기록을 모두 만족하는 행이 없어 결과는 공집합입니다. 먼저 단위와 측정 정밀도를 확인한 뒤 두 관측이 정말 양립할 수 없는지 판단하세요.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### 마지막 열을 소거한 뒤 일관성 질량 확인하기 {#usage-dstz.evpiece.network._project}

[`_project` · 원리와 인자 보기](../../../api/evpiece/network.md#dstz.evpiece.network._project)

어떤 변수 묶음이 조회와 무관할 때 빈 튜플을 대상 열로 사용하여 그 부분에 남는 일관성 질량을 확인할 수 있습니다. 예에서 온도 30 행은 투영 후 빈 튜플이 되고, 이를 포함하는 집합에는 여전히 질량 1.0이 있습니다. 한 행을 가진 0열 표와 행이 전혀 없는 빈 관계를 구별하세요. 후자는 충돌을 뜻합니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
