# 작업별 함수 찾기

[`dstz` API](../../api/index.md)

왼쪽 열에서 하려는 작업을 찾아 열면 데이터 준비, 옵션 선택, 결과 해석 방법을 볼 수 있습니다. 함수 이름을 이미 알고 있다면 오른쪽 열에서 해당 API로 바로 이동하세요.

각 예제는 따로 실행할 수 있습니다. `>>>`와 `...`은 Python 입력 프롬프트이며, 프롬프트가 없는 줄은 예상 출력입니다. 스크립트에 넣을 때는 프롬프트 뒤의 코드만 복사하고 이어지는 줄의 들여쓰기를 유지하세요.

API에서는 먼저 함수 서명과 매개변수 표 `Parameters`를 봅니다. `required`는 반드시 넘겨야 하는 인수이고 나머지는 생략할 수 있으며, 생략하면 `Default` 열의 값을 사용합니다. `Returns`는 반환값의 각 항목, `Raises`는 오류 조건, `References`는 원 논문이나 소스를 설명합니다. ‘사용법 보기’를 누르면 예제로 돌아갈 수 있습니다.

- [증거 클러스터링](clustering.md) · `dstz.clustering`
- [증거 표현](core/index.md) · `dstz.core`
- [분류 및 회귀 모델 학습](edl.md) · `dstz.edl`
- [초점 요소 구성](element/index.md) · `dstz.element`
- [프로토타입 거리로 질량 계산](enn.md) · `dstz.enn`
- [증거 결합 및 추론](evpiece/index.md) · `dstz.evpiece`
- [수치 계산](math/index.md) · `dstz.math`
- [증거 저장 및 불러오기](serialization.md) · `dstz.serialization`
- [증거 분포 그리기](visualization.md) · `dstz.visualization`

## 증거 클러스터링

| 하고 싶은 일 | API |
| --- | --- |
| [두 클러스터 중심의 한가운데 떨어진 표본 찾기][usage-dstz.clustering.ECMResult] | [`ECMResult`](../../api/clustering.md#dstz.clustering.ECMResult) |
| [알려진 중심 두 개로 클러스터링 배정 결과 확인하기][usage-dstz.clustering.evidential_cmeans] | [`evidential_cmeans`](../../api/clustering.md#dstz.clustering.evidential_cmeans) |

## 초점 요소 정의 및 비교

| 하고 싶은 일 | API |
| --- | --- |
| [사용자 지정 초점 요소의 식별 필드 고르기][usage-dstz.core.atom.Item] | [`Item`](../../api/core/atom.md#dstz.core.atom.Item) |
| [하위 클래스가 기본 클래스 초기화를 마쳤는지 확인하기][usage-dstz.core.atom.Item.__init__] | [`Item.__init__`](../../api/core/atom.md#dstz.core.atom.Item.__init__) |
| [하위 클래스가 선언한 식별 필드 확인하기][usage-dstz.core.atom.Item.idattr] | [`Item.idattr`](../../api/core/atom.md#dstz.core.atom.Item.idattr) |
| [두 기록이 같은 초점 요소를 공유할 수 있는지 판단하기][usage-dstz.core.atom.Item.__eq__] | [`Item.__eq__`](../../api/core/atom.md#dstz.core.atom.Item.__eq__) |
| [입력 순서가 다른 사전 키 확인하기][usage-dstz.core.atom.Item.__hash__] | [`Item.__hash__`](../../api/core/atom.md#dstz.core.atom.Item.__hash__) |
| [후보 집합과 순서 있는 후보 목록 구별하기][usage-dstz.core.atom.Element] | [`Element`](../../api/core/atom.md#dstz.core.atom.Element) |
| [기존 순위를 순열 초점 요소로 저장하기][usage-dstz.core.atom.Element.__init__] | [`Element.__init__`](../../api/core/atom.md#dstz.core.atom.Element.__init__) |
| [추가 정보가 중복 제거에 영향을 주지 않는 이유 살펴보기][usage-dstz.core.atom.Element.idattr] | [`Element.idattr`](../../api/core/atom.md#dstz.core.atom.Element.idattr) |
| [날씨 레이블 하나를 범례에 표시하기][usage-dstz.core.atom.Element.__str__] | [`Element.__str__`](../../api/core/atom.md#dstz.core.atom.Element.__str__) |
| [디버깅 출력에서 순열 순서 식별하기][usage-dstz.core.atom.Element.__repr__] | [`Element.__repr__`](../../api/core/atom.md#dstz.core.atom.Element.__repr__) |
| [집합 초점 요소에 후보가 몇 개 있는지 세기][usage-dstz.core.atom.Element.__len__] | [`Element.__len__`](../../api/core/atom.md#dstz.core.atom.Element.__len__) |
| [순열 레이블을 원래 순서대로 하나씩 읽기][usage-dstz.core.atom.Element.__iter__] | [`Element.__iter__`](../../api/core/atom.md#dstz.core.atom.Element.__iter__) |
| [레이블이 망라하는 서로 다른 원자 세기][usage-dstz.core.atom.atom_set] | [`atom_set`](../../api/core/atom.md#dstz.core.atom.atom_set) |

## 질량 함수 생성 및 갱신

| 하고 싶은 일 | API |
| --- | --- |
| [단일 범주와 후보군의 질량 기록하기][usage-dstz.core.distribution.Evidence] | [`Evidence`](../../api/core/distribution.md#dstz.core.distribution.Evidence) |
| [기존 매핑에서 증거 분포 구성하기][usage-dstz.core.distribution.Evidence.__init__] | [`Evidence.__init__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__) |
| [기존 가중치를 하나씩 쓰거나 갱신하기][usage-dstz.core.distribution.Evidence.__setitem__] | [`Evidence.__setitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__) |
| [표지로 기존 기록의 가중치 찾기][usage-dstz.core.distribution.Evidence.__getitem__] | [`Evidence.__getitem__`](../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__) |

## 분류 및 회귀 모델 학습

| 하고 싶은 일 | API |
| --- | --- |
| [분류 확률과 각 클래스를 직접 지지하는 증거를 구분한다][usage-dstz.edl.Opinion] | [`Opinion`](../../api/edl.md#dstz.edl.Opinion) |
| [단일 관측의 예측 표준편차를 계산한다][usage-dstz.edl.Prediction] | [`Prediction`](../../api/edl.md#dstz.edl.Prediction) |
| [분류 헤드의 증거를 예측 확률로 바꾼다][usage-dstz.edl.dirichlet] | [`dirichlet`](../../api/edl.md#dstz.edl.dirichlet) |
| [날씨 분류 결과를 증거 결합 규칙에 넘긴다][usage-dstz.edl.to_evidence] | [`to_evidence`](../../api/edl.md#dstz.edl.to_evidence) |
| [같은 샘플의 서로 다른 뷰 증거를 합친다][usage-dstz.edl.fuse_views] | [`fuse_views`](../../api/edl.md#dstz.edl.fuse_views) |
| [증거가 0인 샘플로 분류 손실을 확인한다][usage-dstz.edl.classification_loss] | [`classification_loss`](../../api/edl.md#dstz.edl.classification_loss) |
| [다중 뷰 학습에서 각 손실 항의 합을 확인한다][usage-dstz.edl.multiview_loss] | [`multiview_loss`](../../api/edl.md#dstz.edl.multiview_loss) |
| [회귀 헤드의 원시 점수를 유효한 매개변수로 바꾼다][usage-dstz.edl.nig_parameters] | [`nig_parameters`](../../api/edl.md#dstz.edl.nig_parameters) |
| [회귀 매개변수의 열 순서와 값 오류를 진단한다][usage-dstz.edl._nig_components] | [`_nig_components`](../../api/edl.md#dstz.edl._nig_components) |
| [관측 노이즈와 평균의 불확실성을 따로 확인한다][usage-dstz.edl.regression_prediction] | [`regression_prediction`](../../api/edl.md#dstz.edl.regression_prediction) |
| [회귀 예측이 대상값에 맞았을 때의 손실을 확인한다][usage-dstz.edl.regression_loss] | [`regression_loss`](../../api/edl.md#dstz.edl.regression_loss) |

## 인접 행렬로 순열 인코딩 및 복원

| 하고 싶은 일 | API |
| --- | --- |
| [순열 안의 레이블 확인하기][usage-dstz.element.adjacency._labels] | [`_labels`](../../api/element/adjacency.md#dstz.element.adjacency._labels) |
| [고정된 틀에서 부분 순위 기록하기][usage-dstz.element.adjacency.encode_adjacency] | [`encode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency) |
| [이산 행렬의 원래 항목 읽기][usage-dstz.element.adjacency._binary_square] | [`_binary_square`](../../api/element/adjacency.md#dstz.element.adjacency._binary_square) |
| [인접 행렬에서 순위 복원하기][usage-dstz.element.adjacency.decode_adjacency] | [`decode_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency) |
| [잘못된 순열 인코딩 걸러내기][usage-dstz.element.adjacency.is_valid_adjacency] | [`is_valid_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency) |
| [순위 중간의 후보 삭제하기][usage-dstz.element.adjacency.restrict_adjacency] | [`restrict_adjacency`](../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency) |
| [구성원이 같은 것과 순서가 같은 것 구분하기][usage-dstz.element.adjacency.adjacency_contains] | [`adjacency_contains`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains) |
| [공통 후보가 어느 순위를 따를지 결정하기][usage-dstz.element.adjacency.adjacency_intersection] | [`adjacency_intersection`](../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection) |

## 집합과 부분 집합 생성

| 하고 싶은 일 | API |
| --- | --- |
| [스칼라와 단일점 집합 기록 합치기][usage-dstz.element.combination.focal_set] | [`focal_set`](../../api/element/combination.md#dstz.element.combination.focal_set) |
| [부분집합 구성원이 이중으로 감싸지는 문제 점검하기][usage-dstz.element.combination._raw_atoms] | [`_raw_atoms`](../../api/element/combination.md#dstz.element.combination._raw_atoms) |
| [판별 대기 중인 후보와 동시에 성립하는 사건 구분하기][usage-dstz.element.combination.ternary_features] | [`ternary_features`](../../api/element/combination.md#dstz.element.combination.ternary_features) |
| [완전한 삼값 진리표 구성하기][usage-dstz.element.combination.ternary_codes] | [`ternary_codes`](../../api/element/combination.md#dstz.element.combination.ternary_codes) |
| [최대 엔트로피 분포에서 각 초점 요소가 몇 가지 상태를 담는지 확인하기][usage-dstz.element.combination.max_deng_codes] | [`max_deng_codes`](../../api/element/combination.md#dstz.element.combination.max_deng_codes) |
| [소규모 손계산용 문자 레이블 준비하기][usage-dstz.element.combination.simple_space] | [`simple_space`](../../api/element/combination.md#dstz.element.combination.simple_space) |
| [공집합을 포함한 후보 사건 나열하기][usage-dstz.element.combination.powerset] | [`powerset`](../../api/element/combination.md#dstz.element.combination.powerset) |

## 방향 그래프 생성 및 병합

| 하고 싶은 일 | API |
| --- | --- |
| [방향 간선으로 후보 사이의 관계 기록하기][usage-dstz.element.graph.Graph] | [`Graph`](../../api/element/graph.md#dstz.element.graph.Graph) |
| [간선이 없는 꼭짓점이 보존되는지 확인하기][usage-dstz.element.graph.Graph.__init__] | [`Graph.__init__`](../../api/element/graph.md#dstz.element.graph.Graph.__init__) |
| [작업 단계를 인접 의존 관계로 바꾸기][usage-dstz.element.graph.Graph.from_order] | [`Graph.from_order`](../../api/element/graph.md#dstz.element.graph.Graph.from_order) |
| [두 그래프가 같은 꼭짓점에 내리는 다른 판단 확인하기][usage-dstz.element.graph.Graph._merge_features] | [`Graph._merge_features`](../../api/element/graph.md#dstz.element.graph.Graph._merge_features) |
| [두 절차에서 일치하는 방향 찾기][usage-dstz.element.graph.Graph.intersection] | [`Graph.intersection`](../../api/element/graph.md#dstz.element.graph.Graph.intersection) |
| [여러 기록에 나타나는 단계 모으기][usage-dstz.element.graph.Graph.union] | [`Graph.union`](../../api/element/graph.md#dstz.element.graph.Graph.union) |

## 후보 순서 유지

| 하고 싶은 일 | API |
| --- | --- |
| [순열 전개의 레이블 순서 확인하기][usage-dstz.element.permutation._raw_atoms] | [`_raw_atoms`](../../api/element/permutation.md#dstz.element.permutation._raw_atoms) |
| [두 후보의 모든 비어 있지 않은 순위 나열하기][usage-dstz.element.permutation.permutation_set] | [`permutation_set`](../../api/element/permutation.md#dstz.element.permutation.permutation_set) |
| [기준 명단 순서대로 공통 후보 거르기][usage-dstz.element.permutation.left_intersection] | [`left_intersection`](../../api/element/permutation.md#dstz.element.permutation.left_intersection) |
| [두 순위를 합치고 동점 항목 식별하기][usage-dstz.element.permutation.order_code_intersection] | [`order_code_intersection`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection) |
| [동점 위치에서 생기는 여러 결과 추적하기][usage-dstz.element.permutation.order_code_intersection.swap_key_value] | [`order_code_intersection.swap_key_value`](../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value) |

## 프로토타입 거리로 질량 계산

| 하고 싶은 일 | API |
| --- | --- |
| [원형의 의견이 엇갈릴 때 전체 집합 질량 살펴보기][usage-dstz.enn.prototype_masses] | [`prototype_masses`](../../api/enn.md#dstz.enn.prototype_masses) |

## 믿음 규칙 기반으로 등급 분포 추론

| 하고 싶은 일 | API |
| --- | --- |
| [측정값을 각 단계의 일치도로 변환하기][usage-dstz.evpiece.brb.reference_matching] | [`reference_matching`](../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching) |
| [현재 입력이 어떤 규칙을 활성화하는지 확인하기][usage-dstz.evpiece.brb.rule_activation] | [`rule_activation`](../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation) |
| [여러 믿음 규칙에서 등급 분포 추론하기][usage-dstz.evpiece.brb.brb_inference] | [`brb_inference`](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) |

## 구간으로 연속 증거 표현 및 융합

| 하고 싶은 일 | API |
| --- | --- |
| [구간 데이터의 형식 확인][usage-dstz.evpiece.continuous._finite] | [`_finite`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite) |
| [끝점 분포로 측정 범위 기술하기][usage-dstz.evpiece.continuous.IntervalEvidence] | [`IntervalEvidence`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence) |
| [매끄러운 밀도의 적분 정밀도 조정하기][usage-dstz.evpiece.continuous.IntervalEvidence.__init__] | [`IntervalEvidence.__init__`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__) |
| [단일 끝점에 대해 적분하기][usage-dstz.evpiece.continuous.IntervalEvidence._integrate] | [`IntervalEvidence._integrate`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate) |
| [밀도와 구간 질량 구분하기][usage-dstz.evpiece.continuous.IntervalEvidence.density] | [`IntervalEvidence.density`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density) |
| [적분 절점에서 밀도 확인하기][usage-dstz.evpiece.continuous.IntervalEvidence._value] | [`IntervalEvidence._value`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value) |
| [0에서 멀리 떨어진 작은 구간 다루기][usage-dstz.evpiece.continuous.IntervalEvidence._sample] | [`IntervalEvidence._sample`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample) |
| [목표 범위 안에 완전히 드는 질량 계산하기][usage-dstz.evpiece.continuous.IntervalEvidence.bel] | [`IntervalEvidence.bel`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel) |
| [질의와 적어도 한 점을 공유하는 질량 계산하기][usage-dstz.evpiece.continuous.IntervalEvidence.pl] | [`IntervalEvidence.pl`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl) |
| [대상 구간 전체를 포함하는 질량 질의하기][usage-dstz.evpiece.continuous.IntervalEvidence.q] | [`IntervalEvidence.q`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q) |
| [교집합의 왼쪽 끝점에 대해 적분하기][usage-dstz.evpiece.continuous.IntervalEvidence._left_mass] | [`IntervalEvidence._left_mass`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass) |
| [좁은 질의 구간의 질량 확인하기][usage-dstz.evpiece.continuous.IntervalEvidence._slice] | [`IntervalEvidence._slice`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice) |
| [반복 융합 뒤의 국소 밀도 확인하기][usage-dstz.evpiece.continuous.IntervalEvidence._terms] | [`IntervalEvidence._terms`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms) |
| [융합 뒤의 충돌 비율 확인하기][usage-dstz.evpiece.continuous.IntervalEvidence.combine] | [`IntervalEvidence.combine`](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine) |
| [단일점 질의 확인하기][usage-dstz.evpiece.continuous._interval] | [`_interval`](../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval) |

## 증거로 의사 결정

| 하고 싶은 일 | API |
| --- | --- |
| [동점 후보 가운데 거부할지 판단하기][usage-dstz.evpiece.decision.decide] | [`decide`](../../api/evpiece/decision.md#dstz.evpiece.decision.decide) |
| [분류 확률에서 포함 관계에 있는 집합 증거 복원하기][usage-dstz.evpiece.decision.inverse_pignistic] | [`inverse_pignistic`](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |

## 중복 정보원 처리

| 하고 싶은 일 | API |
| --- | --- |
| [단일 증거에서 단순 지지 인자 추출하기][usage-dstz.evpiece.decomposition.canonical_weights] | [`canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights) |
| [저장한 가중치에서 원래 질량 할당 복원하기][usage-dstz.evpiece.decomposition.from_canonical_weights] | [`from_canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights) |
| [같은 관측을 여러 번 인용했을 수 있는 보고 결합하기][usage-dstz.evpiece.decomposition.cautious_rule] | [`cautious_rule`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) |

## 집합·순열·그래프 증거 결합

| 하고 싶은 일 | API |
| --- | --- |
| [사용자 정의 집합 연산으로 두 보고를 결합한다][usage-dstz.evpiece.dual.combine_focals] | [`combine_focals`](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) |
| [결합 결과에서 충돌을 덜어 내고 다시 분배한다][usage-dstz.evpiece.dual._drop_empty_and_renormalize] | [`_drop_empty_and_renormalize`](../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize) |
| [두 독립 보고가 양립하는 부분에서 판단한다][usage-dstz.evpiece.dual.ds_rule] | [`ds_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) |
| [적어도 한 정보원이 지지하는 가능한 클래스를 보존한다][usage-dstz.evpiece.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule) |
| [보고를 결합할 때 모순이 차지하는 몫을 보존한다][usage-dstz.evpiece.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) |
| [두 관계 그래프가 공통으로 지지하는 구조를 추출한다][usage-dstz.evpiece.dual.graph_rule] | [`graph_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) |
| [첫 번째 순위로 양쪽에 공통인 선택지를 걸러 낸다][usage-dstz.evpiece.dual.rps_left_rule] | [`rps_left_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule) |
| [옛 목록으로 선택지를 거르고 새 순위를 유지한다][usage-dstz.evpiece.dual.rps_right_rule] | [`rps_right_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule) |
| [두 순위에서 순서가 서로 모순되는 선택지를 다룬다][usage-dstz.evpiece.dual.wang_orthogonal_rule] | [`wang_orthogonal_rule`](../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule) |

## 패턴 연산자로 증거 융합 및 순위 추론

| 하고 싶은 일 | API |
| --- | --- |
| [간선이 없는 그래프와 빈 그래프를 구별한다][usage-dstz.evpiece.eprm._empty_pattern] | [`_empty_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern) |
| [융합이나 결정 전에 질량이 0인 사건을 제외한다][usage-dstz.evpiece.eprm._pattern_source] | [`_pattern_source`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source) |
| [보고 묶음을 출처 순서대로 융합한다][usage-dstz.evpiece.eprm.pattern_fusion] | [`pattern_fusion`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion) |
| [같은 융합 결과에 결정 규칙을 고른다][usage-dstz.evpiece.eprm.eprm] | [`eprm`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm) |
| [관측값이 어떤 후보 항목들을 구별할 수 있는지 찾는다][usage-dstz.evpiece.eprm.score_interval_counts] | [`score_interval_counts`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts) |
| [여러 점수 묶음을 질량이 있는 부분 순서로 바꾼다][usage-dstz.evpiece.eprm.score_evidence] | [`score_evidence`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence) |
| [동률 최장 경로의 마지막 단계를 찾는다][usage-dstz.evpiece.eprm._longest_predecessors] | [`_longest_predecessors`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors) |
| [중간 항목을 건너뛰는 지름길을 제거한다][usage-dstz.evpiece.eprm._longest_edges] | [`_longest_edges`](../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges) |
| [방향이 갈리는 순위를 합친다][usage-dstz.evpiece.eprm.ranking_pattern] | [`ranking_pattern`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) |
| [증거가 지지하는 국소 순서를 추출한다][usage-dstz.evpiece.eprm.ranking_decision] | [`ranking_decision`](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision) |

## 틀 간 변환

| 하고 싶은 일 | API |
| --- | --- |
| [변환 전에 단일점 초점 요소의 표기 통일하기][usage-dstz.evpiece.frame._transform] | [`_transform`](../../api/evpiece/frame.md#dstz.evpiece.frame._transform) |
| [가는 클래스가 단 하나의 소속만 갖는지 확인하기][usage-dstz.evpiece.frame._owners] | [`_owners`](../../api/evpiece/frame.md#dstz.evpiece.frame._owners) |
| [굵은 분류 보고를 가는 분류 목록으로 사상하기][usage-dstz.evpiece.frame.refinement] | [`refinement`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement) |
| [굵은 초점 요소를 전개했을 때 어떤 하위 클래스가 포함되는지 확인하기][usage-dstz.evpiece.frame.refinement.expand] | [`refinement.expand`](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand) |
| [가는 분류 예측을 큰 클래스 증거로 모으기][usage-dstz.evpiece.frame.coarsening] | [`coarsening`](../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening) |
| [단변량 보고에 알려지지 않은 다른 차원 채우기][usage-dstz.evpiece.frame.vacuous_extension] | [`vacuous_extension`](../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension) |
| [두 열로 된 결합 기록에서 한 열의 증거 추출하기][usage-dstz.evpiece.frame.marginalization] | [`marginalization`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization) |
| [여러 행을 사영했을 때 중복이 올바르게 제거되는지 판단하기][usage-dstz.evpiece.frame.marginalization.project] | [`marginalization.project`](../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project) |

## 충돌 비교 및 처리

| 하고 싶은 일 | API |
| --- | --- |
| [융합 전에 폐세계 증거의 형식을 확인한다][usage-dstz.evpiece.fusion._closed] | [`_closed`](../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed) |
| [두 정보원이 완전히 상호 배타적인지 확인한다][usage-dstz.evpiece.fusion.conflict_mass] | [`conflict_mass`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass) |
| [조화할 수 없는 판단을 모든 후보로 되돌린다][usage-dstz.evpiece.fusion.yager_rule] | [`yager_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule) |
| [의견 차이를 충돌이 발생한 후보들 사이로 제한한다][usage-dstz.evpiece.fusion.dubois_prade_rule] | [`dubois_prade_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule) |
| [두 보고의 충돌을 원래 지지도에 따라 되돌린다][usage-dstz.evpiece.fusion.pcr5_rule] | [`pcr5_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [서로 충돌하는 여러 분류 보고를 한꺼번에 처리한다][usage-dstz.evpiece.fusion.pcr6_rule] | [`pcr6_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule) |
| [충돌 정도에 따라 교집합과 합집합의 가중치를 조절한다][usage-dstz.evpiece.fusion.florea_rule] | [`florea_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule) |
| [여러 분류 보고에 대해 등가중 평균 기준선을 만든다][usage-dstz.evpiece.fusion.mean_rule] | [`mean_rule`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule) |
| [복합 클래스를 포함하는 두 보고의 차이를 측정한다][usage-dstz.evpiece.fusion.jousselme_distance] | [`jousselme_distance`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance) |
| [확정된 조건으로 후보 집합을 좁힌다][usage-dstz.evpiece.fusion.conditioning] | [`conditioning`](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) |

## 다음 시점 예측

| 하고 싶은 일 | API |
| --- | --- |
| [현재 상태가 불확실할 때 다음 단계 예측하기][usage-dstz.evpiece.markov.markov_predict] | [`markov_predict`](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) |

## 다변수 간 관계로 주변 분포 추론

| 하고 싶은 일 | API |
| --- | --- |
| [표를 조인하기 전에 변수 열 이름 확인하기][usage-dstz.evpiece.network._check_scope] | [`_check_scope`](../../api/evpiece/network.md#dstz.evpiece.network._check_scope) |
| [같은 관계로 이어지는 여러 경로 합치기][usage-dstz.evpiece.network._accumulate] | [`_accumulate`](../../api/evpiece/network.md#dstz.evpiece.network._accumulate) |
| [두 센서 보고의 공유 열 맞추기][usage-dstz.evpiece.network._join] | [`_join`](../../api/evpiece/network.md#dstz.evpiece.network._join) |
| [동명 열에 일치하는 행이 없는 이유 찾기][usage-dstz.evpiece.network._join.connect] | [`_join.connect`](../../api/evpiece/network.md#dstz.evpiece.network._join.connect) |
| [마지막 열을 소거한 뒤 일관성 질량 확인하기][usage-dstz.evpiece.network._project] | [`_project`](../../api/evpiece/network.md#dstz.evpiece.network._project) |
| [날씨와 노면 관계에서 노면 상태 추론하기][usage-dstz.evpiece.network.infer_marginal] | [`infer_marginal`](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) |

## 순열 증거의 지지도와 순위 계산

| 하고 싶은 일 | API |
| --- | --- |
| [분포를 확률 계산에 쓸 수 있는지 확인한다][usage-dstz.evpiece.rps._check_rps] | [`_check_rps`](../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps) |
| [순서를 무시하고 후보 그룹의 질량을 합산한다][usage-dstz.evpiece.rps.rps_support_mass] | [`rps_support_mass`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass) |
| [역순이 하나의 순위에 미치는 영향을 정량화한다][usage-dstz.evpiece.rps.rps_measures] | [`rps_measures`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures) |
| [양쪽 순서를 비교하고 충돌 질량을 확인한다][usage-dstz.evpiece.rps.adjacency_rule] | [`adjacency_rule`](../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule) |
| [여러 번의 점수 매기기에서 순위 분포를 추정한다][usage-dstz.evpiece.rps.sample_rankings] | [`sample_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings) |
| [커버리지가 다른 점수 정보원을 합친다][usage-dstz.evpiece.rps.fuse_rankings] | [`fuse_rankings`](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings) |
| [각 순위에 배정되는 비율을 확인한다][usage-dstz.evpiece.rps._meowa_weights] | [`_meowa_weights`](../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights) |
| [반대 순위에서 후보 확률을 얻는다][usage-dstz.evpiece.rps.rps_marginal] | [`rps_marginal`](../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal) |

## 관측으로 증거 생성 또는 샘플링

| 하고 싶은 일 | API |
| --- | --- |
| [외부 표의 우도 값을 확인한다][usage-dstz.evpiece.sampling._probability] | [`_probability`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability) |
| [어떤 가설을 무작위로 추출해야 하는지 찾는다][usage-dstz.evpiece.sampling._split_likelihoods] | [`_split_likelihoods`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods) |
| [관측의 조건부 우도로 각 집합의 질량을 구한다][usage-dstz.evpiece.sampling.generalized_bayes] | [`generalized_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) |
| [추출 후보와 가중치가 대응하는지 확인한다][usage-dstz.evpiece.sampling._population] | [`_population`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._population) |
| [한 번의 추출 실험에 독립 난수원을 준비한다][usage-dstz.evpiece.sampling._generator] | [`_generator`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator) |
| [비어 있지 않은 사건이 드물 때 유효한 표본을 직접 추출한다][usage-dstz.evpiece.sampling.monte_carlo_bayes] | [`monte_carlo_bayes`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes) |
| [목표 비율로 초점 요소 표본 묶음을 만든다][usage-dstz.evpiece.sampling.sample_focals] | [`sample_focals`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals) |
| [조건부 추출에서 각 적중의 기여를 확인한다][usage-dstz.evpiece.sampling._conditional_hits] | [`_conditional_hits`](../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits) |
| [유한 번의 추출로 두 보고의 교집합을 추정한다][usage-dstz.evpiece.sampling.monte_carlo_conjunctive] | [`monte_carlo_conjunctive`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) |
| [적은 관측에서 아직 정해지지 않은 질량을 남긴다][usage-dstz.evpiece.sampling.from_histogram] | [`from_histogram`](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) |

## 할인과 확률 변환

| 하고 싶은 일 | API |
| --- | --- |
| [복합 사건의 지지를 개별 클래스에 배분하기][usage-dstz.evpiece.single.pignistic_probability_transformation] | [`pignistic_probability_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) |
| [기존 보고에 나타난 클래스 정리하기][usage-dstz.evpiece.single.get_fod] | [`get_fod`](../../api/evpiece/single.md#dstz.evpiece.single.get_fod) |
| [정보원의 신뢰 정도에 따라 단일점 지지 낮추기][usage-dstz.evpiece.single.shafer_discounting] | [`shafer_discounting`](../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting) |
| [각 클래스가 얼마나 많은 양립 지지를 받는지 보기][usage-dstz.evpiece.single.contour_transformation] | [`contour_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation) |
| [각 클래스의 양립 지지 비율에 따라 확률 분배하기][usage-dstz.evpiece.single.plausibility_transformation] | [`plausibility_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation) |
| [크기가 다른 초점 요소의 변환 후 가중치 비교하기][usage-dstz.evpiece.single.temperature_transformation] | [`temperature_transformation`](../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation) |
| [삼값 기록에서 명제의 개연성 계산하기][usage-dstz.evpiece.single.ternary_mass] | [`ternary_mass`](../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass) |

## 배열 백엔드 전환

| 하고 싶은 일 | API |
| --- | --- |
| [다음 계산이 어떤 라이브러리를 사용할지 확인한다][usage-dstz.math.backend.get_backend] | [`get_backend`](../../api/math/backend.md#dstz.math.backend.get_backend) |
| [한 계산에만 백엔드를 전환한다][usage-dstz.math.backend.use_backend] | [`use_backend`](../../api/math/backend.md#dstz.math.backend.use_backend) |
| [여러 백엔드에 같은 배열 연산을 작성한다][usage-dstz.math.backend.array_namespace] | [`array_namespace`](../../api/math/backend.md#dstz.math.backend.array_namespace) |
| [입력 데이터를 모델이 있는 장치에 둔다][usage-dstz.math.backend.as_array] | [`as_array`](../../api/math/backend.md#dstz.math.backend.as_array) |
| [변환 규칙용 고정 기저 행렬을 준비한다][usage-dstz.math.backend.constant] | [`constant`](../../api/math/backend.md#dstz.math.backend.constant) |
| [증거 손실에서 로그 감마 함수를 계산한다][usage-dstz.math.backend.special_functions] | [`special_functions`](../../api/math/backend.md#dstz.math.backend.special_functions) |
| [로그를 취하기 전에 양수가 아닌 수를 점검한다][usage-dstz.math.backend.checked] | [`checked`](../../api/math/backend.md#dstz.math.backend.checked) |

## 믿음과 개연성의 상한과 하한 계산

| 하고 싶은 일 | API |
| --- | --- |
| [후보 클래스가 받을 수 있는 지지의 상한 추정하기][usage-dstz.math.func.pl] | [`pl`](../../api/math/func.md#dstz.math.func.pl) |
| [여러 후보 클래스를 동시에 남기는 증거 찾기][usage-dstz.math.func.q] | [`q`](../../api/math/func.md#dstz.math.func.q) |
| [단일 클래스가 이미 받은 명시적 지지 확인하기][usage-dstz.math.func.bel] | [`bel`](../../api/math/func.md#dstz.math.func.bel) |

## 변환 행렬 구성

| 하고 싶은 일 | API |
| --- | --- |
| [원자 하나의 변환을 틀 전체로 확장한다][usage-dstz.math.matrix.const.matrix_self_kron] | [`matrix_self_kron`](../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron) |
| [접속 결합할 때 어떤 질량이 함께 더해지는지 확인한다][usage-dstz.math.matrix.const.get_qfrm] | [`get_qfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm) |
| [이접 결합에 쓰는 부분집합 합이 빈 집합을 포함하는지 확인한다][usage-dstz.math.matrix.const.get_bfrm] | [`get_bfrm`](../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm) |

## 행렬로 증거 결합 및 철회

| 하고 싶은 일 | API |
| --- | --- |
| [역결합의 영 성분 진단][usage-dstz.math.matrix.dual._combine] | [`_combine`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine) |
| [반전 결과가 유효한 질량 할당인지 판단하기][usage-dstz.math.matrix.dual._positive_masses] | [`_positive_masses`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses) |
| [결합 규칙이 선택하는 변환 확인하기][usage-dstz.math.matrix.dual._standard_rule] | [`_standard_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule) |
| [사용자 행렬로 결합 규칙 검증하기][usage-dstz.math.matrix.dual.matrix_rule] | [`matrix_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule) |
| [두 장치의 의견 차이 유지하기][usage-dstz.math.matrix.dual.conjunctive_rule] | [`conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) |
| [접속 결합 결과에서 장치 철회하기][usage-dstz.math.matrix.dual.de_conjunctive_rule] | [`de_conjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) |
| [적어도 한 장치가 지지하는 후보 모으기][usage-dstz.math.matrix.dual.disjunctive_rule] | [`disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule) |
| [후보 합집합에서 다른 증거 복원하기][usage-dstz.math.matrix.dual.de_disjunctive_rule] | [`de_disjunctive_rule`](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule) |

## 인덱스로 원자 찾기

| 하고 싶은 일 | API |
| --- | --- |
| [벡터 인덱스를 후보 항목으로 되돌리기][usage-dstz.math.matrix.func.get_ones_indices] | [`get_ones_indices`](../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices) |

## 푸리에 및 Walsh–Hadamard 스펙트럼 계산 및 역변환

| 하고 싶은 일 | API |
| --- | --- |
| [한 증거가 여러 주파수점에서 보이는 응답 살펴보기][usage-dstz.math.matrix.spectral.fourier_transform] | [`fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform) |
| [복소 샘플 값에서 각 초점 요소의 질량 복원하기][usage-dstz.math.matrix.spectral.inverse_fourier_transform] | [`inverse_fourier_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform) |
| [0과 π로 이루어진 주파수점을 한 번에 모두 계산하기][usage-dstz.math.matrix.spectral.walsh_hadamard_transform] | [`walsh_hadamard_transform`](../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform) |

## 질량 벡터 배치 처리

| 하고 싶은 일 | API |
| --- | --- |
| [초점 요소 사전을 배치 계산할 수 있는 벡터로 변환하기][usage-dstz.math.matrix.transforms.mass_vector] | [`mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector) |
| [배치 연산에서 한 표본의 초점 요소 읽기][usage-dstz.math.matrix.transforms.from_mass_vector] | [`from_mass_vector`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector) |
| [한 후보의 지지 하한과 상한 계산하기][usage-dstz.math.matrix.transforms.belief_transform] | [`belief_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) |
| [큰 행렬을 만들지 않고 배치로 합 구하기][usage-dstz.math.matrix.transforms.powerset_transform] | [`powerset_transform`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) |
| [두 모델 묶음이 주는 질량 벡터를 한 번에 결합하기][usage-dstz.math.matrix.transforms.combine_vectors] | [`combine_vectors`](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) |

## 최대 엔트로피 분포 구성

| 하고 싶은 일 | API |
| --- | --- |
| [사용자 정의 사건 규칙으로 최대 엔트로피 기준을 만든다][usage-dstz.math.stat.distribution.max_entropy_distribution] | [`max_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) |
| [소규모 식별 틀의 Deng 엔트로피 상한을 계산한다][usage-dstz.math.stat.distribution.max_deng_entropy_distribution] | [`max_deng_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution) |
| [순서가 있는 사건에 최대 엔트로피 참조를 만든다][usage-dstz.math.stat.distribution.max_rps_entropy_distribution] | [`max_rps_entropy_distribution`](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) |

## 엔트로피, 정보량, 모멘트 계산

| 하고 싶은 일 | API |
| --- | --- |
| [정보량 제곱의 가중 평균 계산하기][usage-dstz.math.stat.moment.high_order_moment] | [`high_order_moment`](../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment) |
| [후보 클래스가 아직 구별되지 않을 때의 불확실성 측정하기][usage-dstz.math.stat.moment.deng_entropy] | [`deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) |
| [최대 엔트로피의 입력 범위 확인하기][usage-dstz.math.stat.moment._check_frame_size] | [`_check_frame_size`](../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size) |
| [원자 수로 최대 Deng 엔트로피를 직접 계산하기][usage-dstz.math.stat.moment.max_deng_entropy] | [`max_deng_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) |
| [엔트로피 계산에서 건너뛰는 질량 0 항목 조사하기][usage-dstz.math.stat.moment._positive_items] | [`_positive_items`](../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items) |
| [질량이 서로 다른 초점 요소 사이에 얼마나 분산되었는지 비교하기][usage-dstz.math.stat.moment.shannon_entropy] | [`shannon_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy) |
| [각 증거가 남기는 선택지 수를 정량화하기][usage-dstz.math.stat.moment.nonspecificity] | [`nonspecificity`](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [순열 초점 요소의 내부 상태 수 확인하기][usage-dstz.math.stat.moment._rps_state_count] | [`_rps_state_count`](../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count) |
| [순서가 있는 증거의 불확실성 평가하기][usage-dstz.math.stat.moment.rps_entropy] | [`rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [순서를 보존할 때의 엔트로피 상한 계산하기][usage-dstz.math.stat.moment.max_rps_entropy] | [`max_rps_entropy`](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) |
| [서로 다른 초점 요소의 정보량 차이가 얼마나 큰지 확인하기][usage-dstz.math.stat.moment.information_var] | [`information_var`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var) |
| [단일 클래스 사건과 순서가 있는 사건의 정보량 비교하기][usage-dstz.math.stat.moment.information_content] | [`information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.information_content) |
| [정보량이 분포 평균보다 큰 초점 요소 찾기][usage-dstz.math.stat.moment.central_information_content] | [`central_information_content`](../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content) |

## 증거 저장 및 불러오기

| 하고 싶은 일 | API |
| --- | --- |
| [사전 키로 쓸 수 있는 복합 레이블 복원하기][usage-dstz.serialization._label] | [`_label`](../../api/serialization.md#dstz.serialization._label) |
| [쓰기 전에 순서 없는 초점 요소의 표현 확인하기][usage-dstz.serialization._encode] | [`_encode`](../../api/serialization.md#dstz.serialization._encode) |
| [빈 분포를 읽을 수 있는 텍스트로 저장하기][usage-dstz.serialization.dumps] | [`dumps`](../../api/serialization.md#dstz.serialization.dumps) |
| [파싱할 때 중복 필드 이름 찾기][usage-dstz.serialization._object] | [`_object`](../../api/serialization.md#dstz.serialization._object) |
| [중첩 배열을 집합 구성원으로 복원하기][usage-dstz.serialization._members] | [`_members`](../../api/serialization.md#dstz.serialization._members) |
| [외부 증거를 읽고 개별 가중치 확인하기][usage-dstz.serialization.loads] | [`loads`](../../api/serialization.md#dstz.serialization.loads) |

## 증거 분포 그리기

| 하고 싶은 일 | API |
| --- | --- |
| [그래프의 순위 방향과 연결 확인하기][usage-dstz.visualization.plot_focals] | [`plot_focals`](../../api/visualization.md#dstz.visualization.plot_focals) |
| [날씨 판단의 구간과 결정 확률 비교하기][usage-dstz.visualization.plot_evidence] | [`plot_evidence`](../../api/visualization.md#dstz.visualization.plot_evidence) |
