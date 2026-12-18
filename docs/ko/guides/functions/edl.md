# 분류 및 회귀 모델 학습

[`dstz.edl` API](../../api/edl.md)

## 분류 확률과 각 클래스를 직접 지지하는 증거를 구분한다 {#usage-dstz.edl.Opinion}

[`Opinion` · 원리와 인자 보기](../../api/edl.md#dstz.edl.Opinion)

분류 결과를 보고할 때 예측 확률과 특정 클래스에 할당되지 않은 질량을 함께 보여 줄 수 있다.
예에서 첫 번째 클래스가 직접 받은 질량은 0.5이고 나머지 0.5는 전체 집합에 남는다.
두 클래스가 이 질량을 균등하게 나누면 첫 번째 클래스의 예측 확률은 0.75가 된다.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## 단일 관측의 예측 표준편차를 계산한다 {#usage-dstz.edl.Prediction}

[`Prediction` · 원리와 인자 보기](../../api/edl.md#dstz.edl.Prediction)

다음 관측의 변동 범위를 보고할 때는 두 분산을 더한 뒤 제곱근을 취한다.
예의 예측 평균은 5, 노이즈 분산은 2, 평균의 사후 분산은 1이므로 예측 표준편차는 약 1.732이다.
평균 자체의 표준편차만 관심 있다면 뒤 항에만 제곱근을 취한다.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## 분류 헤드의 증거를 예측 확률로 바꾼다 {#usage-dstz.edl.dirichlet}

[`dirichlet` · 원리와 인자 보기](../../api/edl.md#dstz.edl.dirichlet)

학습 때의 클래스 순서대로 음수가 아닌 증거를 넣고 수치의 크기를 보존한다. 먼저 합을 1로
조정하지 않는다. 예에서는 첫 번째 클래스만 증거 2를 받았지만 두 클래스가 균일 사전 분포를
공유하므로 두 번째 클래스의 예측 확률은 0.25로 남는다. 클래스 하나를 골라야 할 때는
확률이 가장 큰 열을 고르고 같은 순서로 레이블을 찾는다.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## 날씨 분류 결과를 증거 결합 규칙에 넘긴다 {#usage-dstz.edl.to_evidence}

[`to_evidence` · 원리와 인자 보기](../../api/edl.md#dstz.edl.to_evidence)

배치에서 예측 하나를 꺼내 출력 열 순서대로 비와 비 없음 레이블을 채운다.
예에서 조회한 0.5는 두 레이블로 된 전체 집합에 속하며, 아직 절반의 질량이 두 날씨를
구분하지 못한다는 뜻이다. 다른 기상 관측소의 결과와 융합하기 전에 양쪽이 같은 레이블
집합을 쓰는지 확인한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## 같은 샘플의 서로 다른 뷰 증거를 합친다 {#usage-dstz.edl.fuse_views}

[`fuse_views` · 원리와 인자 보기](../../api/edl.md#dstz.edl.fuse_views)

같은 샘플의 각 뷰를 행으로 놓고 같은 열이 항상 같은 클래스에 대응하는지 확인한다.
예에서 두 뷰가 첫 번째 클래스에 증거 2를 주면 융합 후 6이 되고, 두 번째 뷰만 지지하는
다른 클래스는 1이 된다. 이 수들은 1을 넘을 수 있으므로 확률을 보고할 때는 융합 결과를
`dirichlet`에 넘긴다.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## 증거가 0인 샘플로 분류 손실을 확인한다 {#usage-dstz.edl.classification_loss}

[`classification_loss` · 원리와 인자 보기](../../api/edl.md#dstz.edl.classification_loss)

이진 분류 학습을 디버깅할 때는 먼저 증거 0과 첫 번째 클래스의 one-hot 레이블을 쓰고
정규화 가중치를 0으로 둔다. 기본 제곱 오차는 확률의 분산을 포함하여 0.6667을 낸다.
로그 손실로 바꾸면 대상 클래스 확률이 절반이 되어 0.6931에 해당한다.
학습 에포크 간 손실을 비교할 때는 계산 방식을 고정한다.
NumPy로 `kind="digamma"`나 0이 아닌 `kl_weight`를 시도하기 전에 저장소 루트에서
`python -m pip install -e '.[edl]'`을 실행해 SciPy를 설치한다.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## 다중 뷰 학습에서 각 손실 항의 합을 확인한다 {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · 원리와 인자 보기](../../api/edl.md#dstz.edl.multiview_loss)

예는 NumPy로 digamma 함수를 계산한다. 저장소 루트에서
`python -m pip install -e '.[edl]'`을 실행해 SciPy를 설치한다.
같은 샘플의 여러 뷰는 one-hot 레이블 하나를 공유하므로 레이블에 뷰 차원을 더할 필요가 없다.
예에서 두 뷰 모두 증거가 0이어서 각각 손실 1을 내고, 융합 결과가 다시 1을 기여해 합계는 3이다.
학습에 배치 평균이 필요하면 반환 결과를 샘플에 대해 평균한다.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## 회귀 헤드의 원시 점수를 유효한 매개변수로 바꾼다 {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · 원리와 인자 보기](../../api/edl.md#dstz.edl.nig_parameters)

네트워크 마지막 층은 대상마다 실수 네 개를 출력한다. 이 네 열을 함께 변환에 넘긴다.
예에서는 첫 번째 열의 평균 2를 유지한다. 뒤의 세 열은 모두 0을 입력하므로 변환 후
형상 매개변수는 약 1.6931, 정밀도 가중치와 척도는 약 0.6931이 된다.
예측 분산과 학습 손실을 계산할 때는 같은 매개변수를 공유해 두 번 변환하지 않는다.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## 관측 노이즈와 평균의 불확실성을 따로 확인한다 {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · 원리와 인자 보기](../../api/edl.md#dstz.edl.regression_prediction)

두 회귀 모델을 비교할 때는 같은 단위의 대상과 변환된 네 열 매개변수를 사용해 두 분산을
각각 확인한다. 예의 1.0은 평균의 사후 분산만 나타내며 데이터 노이즈가 2.0을 더 기여한다.
한 번의 관측에 대한 예측 오차 범위를 평가하려면 합이 3.0인 예측 분산을 사용한다.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## 회귀 예측이 대상값에 맞았을 때의 손실을 확인한다 {#usage-dstz.edl.regression_loss}

[`regression_loss` · 원리와 인자 보기](../../api/edl.md#dstz.edl.regression_loss)

예는 NumPy로 로그 감마 함수를 계산한다. 저장소 루트에서
`python -m pip install -e '.[edl]'`을 실행해 SciPy를 설치한다.
매개변수 조합마다 대상값 하나를 준비하고 먼저 대상값을 예측 평균과 정확히 같게 맞춘다.
예에서는 잔차가 0이므로 증거 벌점이 사라지지만 예측 분포에는 폭이 있어
음의 로그 우도는 0.9808이 된다. 정규화 계수의 효과를 보려면 대상값을 1로 바꾸고
계수가 0일 때와 기본값일 때의 결과를 비교한다.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 회귀 매개변수의 열 순서와 값 오류를 진단한다 {#usage-dstz.edl._nig_components}

[`_nig_components` · 원리와 인자 보기](../../api/edl.md#dstz.edl._nig_components)

외부 모델을 연결할 때는 먼저 변환된 매개변수 한 행을 꺼내 세 번째 열에 형상 매개변수가
들어 있는지 확인한다. 예에서 분리한 세 번째 성분은 2이며, 분산 계산 시 1보다 커야 한다는
요구를 만족한다. 이 열이 아직 네트워크의 원시 점수라면 먼저 nig_parameters로 행 전체를 변환한다.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
