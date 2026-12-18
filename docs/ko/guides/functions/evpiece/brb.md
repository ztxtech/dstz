# 믿음 규칙 기반으로 등급 분포 추론

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## 측정값을 각 단계의 일치도로 변환하기 {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · 원리와 인자 보기](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

각 속성은 자신의 오름차순 참조값을 사용합니다. 예에서 70은 60과 100 사이에 있으므로 중간 및 높은 단계의 일치도는 각각 0.75와 0.25입니다. 규칙 전건에 따라 해당 열을 고르세요.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## 현재 입력이 어떤 규칙을 활성화하는지 확인하기 {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · 원리와 인자 보기](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

각 행은 규칙이고, 각 열은 입력과 그 규칙 전건 하나의 일치도입니다. 예에서 둘째 규칙의 가중치가 절반이 되어 활성화 비가 3 대 2에서 3 대 1로 바뀝니다.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## 여러 믿음 규칙에서 등급 분포 추론하기 {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · 원리와 인자 보기](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

규칙을 행에 맞추고 후건의 각 열은 같은 등급 순서로 채웁니다. 예에서 두 규칙의 활성화 정도는 같고 첫째 규칙 신뢰도의 절반은 할당되지 않았습니다. 출력의 마지막 항목은 병합 후에도 어떤 등급에도 할당되지 않은 몫입니다.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
