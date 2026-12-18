---
title: PyTorch로 증거 기반 분류·회귀 모델 학습하기
description: DSTZ와 PyTorch로 비의 유무와 강수량을 예측하고, 증거 분류 헤드를 학습하며, 두 뷰를 융합하고, 회귀 모델 출력에서 예측 불확실성을 추정합니다.
image: assets/forecast-density.png
---

# 증거 기반 분류·회귀 모델 학습하기

[날씨 예보](evidence.md) 예제를 이어 갑니다. 이제 기상 관측소는 센서 측정값 묶음을 제공하고, 우리는 비가 올지 예측하는 네트워크를 학습합니다. 모델은 각 클래스에 대한 지지량을 제시하는 동시에 아직 구분하지 못하는 부분도 남겨 두어야 합니다.

저장소 루트에서 `python -m pip install -e '.[edl,torch,jax]'`을 실행하면 이 페이지의 모든 예제를 실행할 수 있습니다. Python 3.12를 권장합니다. PyTorch 텐서 계산만 필요하면 `.[torch]`만 있으면 됩니다. NumPy 예제의 특수 함수와 MAT 데이터 읽기에는 모두 SciPy가 필요하며, 6뷰 실험만 재현하려면 `.[edl,torch]`를 설치하세요.

## 같은 예측 확률이 서로 다른 증거에 대응할 수 있다

네트워크는 각 클래스에 대해 음이 아닌 수 `e`를 출력합니다. 균일한 기본 비율 아래에서 K개 클래스에 각각 단위 사전을 더하면 집중도 `α = e + 1`을 얻습니다. 총 강도 `S = sum(α)`가 전체 집합에 남는 질량을 결정합니다.

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

두 예측 모두 비가 올 확률을 75%로 제시합니다. 첫 번째 증거는 질량의 절반을 전체 집합에 남기고, 두 번째 증거는 6분의 1만 남깁니다. 확률만 저장하면 이 차이를 잃게 됩니다.

[![Beta(3, 1)과 Beta(9, 3)은 평균 0.75를 공유한다. 두 번째 분포가 더 집중되어 있다.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

이진 분류에서는 비 확률 성분 하나만 꺼내면 Beta 분포로 그 밀도를 그릴 수 있습니다. 점선은 두 예측이 공유하는 평균을 나타냅니다.

| 양 | 공식 | 쓰이는 곳 |
| --- | --- | --- |
| 단일 클래스 질량 `belief` | `e / S` | 한 클래스를 지지하는 부분 |
| 전체 집합 질량 `uncertainty` | `K / S` | 아직 어느 클래스에도 배정되지 않은 부분 |
| 예측 확률 `probability` | `α / S` | 전체 집합 질량을 균일하게 나눈 뒤의 결정 |

## 고전적 DST에 연결하기

독립적인 다른 장치가 `[0, 2]`를 출력하며 비가 오지 않는 쪽으로 기울어 있습니다. 두 장치의 증거를 질량 할당으로 변환한 뒤 Dempster 조합을 수행합니다.

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

두 의견이 서로 반대여서 충돌 질량은 `0.5 × 0.5 = 0.25`입니다. 나머지 세 초점 요소는 각각 3분의 1을 받습니다. `plot_evidence(result)`로 구간을 확인할 수 있습니다. 그래프 초점 요소가 인과 간선이나 경로를 표현하기를 원한다면 간선과 그래프 연산을 별도로 제공해야 합니다. 분류 점수 자체에는 그런 정보가 없습니다.

## PyTorch로 분류 헤드 학습하기

`classification_loss`는 **음이 아닌 증거**와 같은 모양의 원-핫 라벨을 요구합니다. 네트워크의 원시 출력에 Softplus를 적용합니다. 반환값은 배치 차원을 유지하므로, 어떻게 집계할지는 호출자가 결정합니다.

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"`는 예측 분산을 포함한 기대 제곱 오차, `"log"`는 음의 로그 주변 우도, `"digamma"`는 교차 엔트로피의 기댓값입니다. 셋 중 하나를 고릅니다. `kl_weight`의 기본값은 0입니다. `min(1.0, epoch / 10)`을 넘기면 처음 10에포크 동안 잘못된 클래스에 대한 증거의 페널티를 점차 높일 수 있습니다. 한 스텝에서 손실이 줄어드는지 확인하면 그래디언트 연결을 검증할 수 있지만, 일반화 성능은 별도의 홀드아웃 데이터로 측정해야 합니다.

## 두 뷰를 함께 학습하기

서로 다른 센서의 증거를 `(..., 뷰 수, 클래스 수)` 모양으로 쌓습니다. 모든 뷰에서 클래스 순서가 같아야 합니다. `fuse_views`는 단일 클래스와 전체 집합만 사용해 멱집합 열거를 생략합니다. 두 뷰인 경우 각 클래스에 대해 `e₁ + e₂ + e₁ e₂ / K`를 계산하며, 이는 Dempster 조합 후의 단일 클래스 질량과 전체 집합 질량의 비에서 이끌어 낼 수 있습니다.

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss`는 각 뷰와 융합 결과의 `digamma` 위험에 KL 정규화를 더합니다. 입력은 같은 표본에 대한 서로 다른 측정이어야 합니다. 같은 장치의 출력을 두 번 복제하면 Dempster 조합이 지지량을 중복 계산합니다. 겹칠 수 있는 출처라면 추론 단계에서 [신중한 접속 결합](evidence.md)과 비교해 보세요.

### 6뷰 손글씨 숫자로 한 번 학습하기

[TMC 저자 저장소의 원본 MAT 파일](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat)을 내려받고, 저장소 루트에서 아래 명령을 실행하면서 마지막 인자를 파일 경로로 바꾸세요. 스크립트는 데이터 다이제스트를 검증하며, 데이터는 패키지에 포함되어 배포되지 않습니다.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

여섯 묶음의 특징은 같은 숫자에서 나왔습니다. 각 묶음은 선형 계층 하나와 Softplus로 10개 클래스의 증거를 만듭니다. 실행이 끝나면 `accuracy`는 예측이 맞은 비율, `uncertainty`는 평균 전체 집합 질량, `brier`는 예측 확률과 실제 라벨의 제곱 오차를 뜻합니다. 데이터 분할, 전처리, 비교용 결과는 [알고리즘 검증과 재현](../development/validation.md)에서 볼 수 있습니다.

## 회귀 헤드로 강수량 예측하기

분류 헤드를 네 개의 출력으로 바꾸고 `nig_parameters`를 통과시켜 정규-역감마 분포의 `(γ, ν, α, β)`를 얻습니다. `γ`는 예측 평균, `ν`는 그 평균의 정밀도 가중치, `α`와 `β`는 각각 역감마 분포의 형상과 척도입니다. `ν > 0`, `α > 1`, `β > 0`이 필요합니다.

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

첫 번째 예에서는 목표가 평균과 정확히 같으므로 오차 정규화가 0이고, Student t 음의 로그 우도는 `ln(8/3)`입니다. 단위가 밀리미터라면 데이터 잡음 분산 `β / (α − 1)`과 평균의 사후 분산 `β / (ν (α − 1))`은 모두 1제곱밀리미터이고, 예측 분산은 2제곱밀리미터입니다. 같은 예측 밀도가 서로 다른 매개변수 조합에서 나올 수 있습니다. 실제 응용에서는 예측 구간의 커버리지도 검사해야 하며, 이 두 값만으로 모델이 보정되었다고 판단할 수 없습니다.

## JAX로 바꾸거나 프로토타입으로 분류 헤드 대체하기

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses`는 표본과 각 프로토타입의 거리에 따라 지지를 감쇠시킨 뒤 Dempster 규칙으로 융합합니다. 위의 출력은 이미 질량입니다. 처음 두 항은 두 클래스에, 마지막 항은 전체 집합에 주어집니다. 이 배열의 마지막 축 길이는 `K + 1`로, 분류 헤드의 `K`개 증거 값이나 완전한 멱집합의 `2**K`개 성분과는 의미가 다릅니다.

학습 중에는 텐서 형태를 유지합니다. `to_evidence`는 단일 표본을 Python 부동소수점으로 변환하므로 학습 후의 해석과 결정에 적합합니다. JAX 컴파일 중에는 무효한 값이 `NaN`으로 전파되므로 데이터 입구에서 먼저 입력을 검사하세요. [알고리즘과 출처](../development/validation.md)에서 논문, 저자 코드, 이 패키지의 구현 범위를 확인할 수 있습니다.

## 클래스 라벨이 없을 때

증거 C-평균 클러스터링(ECM)은 한 표본을 여러 클러스터로 이루어진 집합에 배정할 수 있게 합니다. 두 초기 중심을 0과 2에 두면 가운데 표본 1은 정확히 두 중심의 평균에 위치합니다.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

이 표본의 질량은 모두 복합 초점 요소에 있습니다. 첫 번째 열은 공집합으로, 이상치 부분을 나타냅니다. `delta`가 클수록 질량을 공집합에 넘기는 비용이 커집니다. 완전 멱집합 ECM은 표본마다 `2**클러스터 수`개의 값을 저장하므로 클러스터가 적을 때 적합합니다. 실제 데이터에서는 여러 초기 중심을 비교하고 `objective`와 `converged`를 함께 보아 결과를 판단해야 합니다.
