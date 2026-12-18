# 다른 증거 라이브러리에서 마이그레이션

먼저 식별 프레임, 공집합의 의미, 정규화 방식을 맞춘 다음 두 출력을 비교하세요. 라이브러리가 벡터를 반환한다면 원자를 어떤 순서로 배열하는지도 확인해야 합니다.

## 대응 기능 선택

| 프로젝트 및 확인한 버전 | DSTZ에서 할 수 있는 일 | 마이그레이션 시 별도로 처리해야 할 일 |
| --- | --- | --- |
| [reineking/pyds 0.7, 커밋 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q 및 역변환, 접속 결합, 이접 결합, 신중한 접속 결합, 조건화, 정준 분해, 일반화 베이즈 추론 및 직접 샘플링, 독립 샘플링 및 횟수별 샘플링, 조건부 중요도 샘플링, BetP 및 역 BetP, IDM 횟수 추정, [정확한 Markov 예측](network.md) | 무작위 전이 콜백, 신뢰 구간 기반 히스토그램 추정, 양립 가능한 확률 분포에서의 샘플링 |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | 희소 질량, 비트마스크 벡터, 질의, 접속 결합, Dempster, Yager, 충돌, 할인, 조건화, BetP, 정규화 Pl, 비특이성, Deng 엔트로피 | 객체 메서드와 가지치기 임곗값. 외부 JSON은 [DSTZ 형식](serialization.md)으로 변환해야 합니다 |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | 질량과 Bel, Pl, Q, 부분집합 합, 접속 결합 가중치 간 변환, PCR6, 산술 평균, 할인 및 여섯 가지 결정 기준 | 이접 결합 분해 가중치 `v`, 전체 결합 인덱스 매핑, 무작위 질량 생성. Florea 가중치 선택은 아래 표 참조 |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | 이진 곱 프레임에서의 공허 확장과 주변화, 세분화와 거칠게 만들기, 공통도와 Möbius 역변환, [다변수 국소 소거](network.md) | 관계표와 열 이름을 변수명 튜플과 집합 초점 요소로 변환해야 합니다. 현재 소거는 첫 등장 순서를 따릅니다 |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) 및 [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | 초기 중심이 주어진 [전체 멱집합 ECM](learning.md), 각 표본의 클러스터 부분집합 질량과 목적 함수값 출력 | RECM, 제약 클러스터링, KEVCLUS, BPEC, 클러스터링 평가, 모델 예측 등의 기능은 버전마다 별도로 확인해야 합니다 |

## 비트마스크 질량을 초점 요소로 변환

`["雨", "晴"]`에서 비트마스크 1은 비, 2는 맑음, 3은 둘로 이루어진 전체 집합을 뜻합니다. 나타나지 않는 인덱스에는 0을 채웁니다. 원자의 순서를 바꾸면 각 인덱스의 의미가 달라집니다.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## 이름은 같지만 규약이 다른 항목

| 항목 | 맞추는 방법 |
| --- | --- |
| 접속 결합 | `conjunctive_rule`은 충돌을 보존합니다. `ds_rule`은 비어 있지 않은 항을 실제 합으로 정규화하며, `pyds.combine_conjunctive`의 기본 동작에 해당합니다. 완전 충돌이면 `ds_rule`은 `ValueError`를 발생시킵니다 |
| 충돌 | `conflict_mass`는 폐쇄 세계에서 두 정보원의 공집합 질량 K를 반환합니다. `pyds.conflict`는 충돌 가중치 `−ln(1−K)`를 반환하며, 완전 충돌에서는 양의 무한대입니다 |
| 할인 | `shafer_discounting(ev, 0.8)`은 지지의 80%를 보존하며 `pybelief`의 `discount(0.2)`에 해당합니다 |
| 공통도 | 희소 질의 `q(∅)`는 공집합 질량을 제외합니다. 빠른 상위집합 합은 공집합을 포함하며, 0번째 항목이 총질량입니다. 정준 분해에는 후자를 사용합니다 |
| 결합 규칙 | `florea_rule`은 대칭 가중치를 사용하고 완전 충돌에서는 이접 결합 결과를 반환합니다. `ibelief`의 규칙 7은 로그 가중치를 사용합니다 |
| 결정 | BetP는 기본적으로 빈 초점 요소를 거부합니다. `normalize_conflict=True`는 먼저 충돌을 제거합니다. `decide`는 동점인 결과를 모두 보존하고, `bel_reject`는 거부를 뜻하는 공집합을 반환할 수 있습니다 |
| 정보량 | `pybelief.specificity()`는 `nonspecificity`에 대응합니다. 정보량은 bit 단위이며, EDL 손실은 자연로그를 사용합니다 |

각 버전의 수치 비교, 알려진 차이, 논문 출처는 [알고리즘 검증 및 재현](../development/validation.md)을 참고하세요.
