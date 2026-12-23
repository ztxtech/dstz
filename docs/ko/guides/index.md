---
title: DSTZ 설치와 Python으로 두 증거 융합하기
description: pip으로 DSTZ를 설치하고 첫 번째 증거 융합 예제를 실행합니다. 필요에 따라 시각화, PyTorch 학습, JAX 자동 미분 확장을 설치합니다.
---

# 설치와 빠른 시작

해결하려는 문제를 이미 알고 있다면 바로 [작업별 사용법](functions/index.md)을 확인할 수 있습니다.
예를 들어 두 장치가 얼마나 크게 엇갈리는지 알고 싶다면 먼저 [충돌 계산 방법](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule)을 본 뒤, 예제에서 해당 API로 이동해 공식, 매개변수, 반환값을 확인하세요.

## 설치

배포된 버전은 `python -m pip install dstz`로 설치할 수 있습니다. 이 안내서는 저장소 소스와 동기화되어 있으므로, 모든 새 기능을 실행하려면 저장소 루트에서 현재 버전을 설치하세요.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

기본 패키지는 Python 3.9 이상과 NumPy가 필요합니다. `plot`, `edl`, `torch` 확장도 Python 3.9 이상을 지원합니다. `jax` 확장은 JAX 0.8.1 이상을 설치하며 Python 3.11 이상이 필요합니다. 모든 튜토리얼을 실행하려면 Python 3.12를 권장하며, 확장은 필요에 따라 설치하세요.

| 용도 | 최소 Python | 설치 명령 |
| --- | --- | --- |
| 증거 그림을 그려 내보내기 | 3.9 | `python -m pip install -e '.[plot]'` |
| NumPy로 특수 함수가 포함된 손실 계산하기 | 3.9 | `python -m pip install -e '.[edl]'` |
| PyTorch 학습과 6뷰 MAT 데이터 읽기 | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| JAX 배열과 자동 미분 | 3.11 | `python -m pip install -e '.[jax]'` |
| 이 섹션의 모든 예제 실행하기 | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## 첫 번째 융합

레이더는 비에 질량 0.6을 주고 나머지 0.4는 두 날씨에 남겨 두었습니다. 지상국은 비가 오지 않음을 질량 0.3으로 지지합니다. 먼저 두 예보에 얼마나 많은 충돌이 있는지 봅니다.

[![레이더와 지상국 보고는 네 가지 방식으로 겹친다. 비와 비 아님은 질량 0.18로 충돌한다.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

두 출처가 서로 독립이면 Dempster 규칙으로 비어 있지 않은 질량을 `1 − 0.18`로 나눕니다. 융합 후 비를 명시적으로 지지하는 질량은 0.5122입니다. 비를 아직 배제하지 못한 경우까지 더하면 상한은 0.8537에 이릅니다.

## 예제와 함께 API 읽기

[독립적인 두 보고의 사용법](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule)에서 [`ds_rule`의 API](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)로 들어가면 방금 실행한 `forecast = ds_rule(radar, station)`을 항목별로 확인할 수 있습니다.

| 확인하려는 것 | 볼 항목 | 이 호출을 읽는 방법 |
| --- | --- | --- |
| 왜 매개변수가 두 개뿐인가? | `Parameters` | `ev1`과 `ev2`가 각각 `radar`와 `station`을 받습니다. `curItem`은 기본적으로 `Element`로 초점 요소를 만들므로 생략할 수 있습니다. |
| 결과를 그대로 강우 확률로 쓸 수 있는가? | `Returns` | `forecast`는 새로운 `Evidence`입니다. 단일 초점 요소의 질량은 `forecast[rain]`으로 읽고, 어떤 사건의 지지 범위는 `bel`과 `pl`로 확인합니다. |
| 왜 분모가 0.82인가? | 공식과 `References` | 충돌 질량 `K = 0.18`을 `1 − K`에 대입합니다. 여기서 두 입력의 총 질량은 각각 1입니다. |
| 두 장치가 완전히 반대라면? | `Raises` | 완전히 충돌하면 분모가 0이 되어 `ds_rule`은 `ValueError`를 발생시킵니다. 먼저 `conflict_mass`로 충돌을 확인할 수 있습니다. |

자신의 데이터로 바꿀 때는 먼저 `Examples`만 실행해 프롬프트 아래에 표시된 예상 출력과 대조한 뒤 입력을 바꾸세요. “사용법 보기”를 누르면 같은 함수의 사용 설명으로 돌아갈 수 있습니다.

## 작업별로 이어 가기

공식이 왜 이렇게 정의되는지 알고 싶다면 [직접 해 보는 증거 이론](tutorial/index.md)을 읽으세요. [두 메시지가 합쳐지는 방법](tutorial/combination.md)에서 위의 네 가지 질량 곱이 어디에서 나오는지 볼 수 있고, 이어서 [충돌과 출처 의존성](tutorial/conflict.md)에서 같은 예보가 두 번 전달되는 경우를 시험해 볼 수 있습니다.

| 하고 싶은 일 | 예제 |
| --- | --- |
| Bel, Pl, BetP를 이해하고 충돌 처리 방식을 비교하며 구간을 그리기 | [하나의 예보로 증거 읽기](evidence.md) |
| 교집합 표에서 원소별 곱셈으로 이끌어 내고 여러 보고를 일괄 융합하기 | [Smets의 행렬법과 빠른 조합](matrix.md) |
| 순서와 연결 관계를 표현하고 배열 라이브러리를 전환하며 정보량 계산하기 | [집합, 순열, 그래프와 수치 백엔드](structure.md) |
| 날씨에서 노면 상태를 추론하거나 다음 시점을 예측하기 | [다변수 추론과 상태 예측](network.md) |
| 네트워크 출력으로 증거를 구성하고 분류, 회귀, 다뷰 모델을 학습하기 | [증거 기반 분류·회귀 모델 학습](learning.md) |
| 집합, 순열, 그래프와 명시적 0 질량을 저장하기 | [JSON으로 증거 저장 및 복원하기](serialization.md) |
| 다른 라이브러리의 충돌, 할인, 변환 규약에 맞추기 | [다른 증거 라이브러리에서 이전하기](coverage.md) |
| 논문 DOI를 제출하고 후보 함수와 수치 예제 보기 | [논문 알고리즘 재현 요청하기](paper.md) |
