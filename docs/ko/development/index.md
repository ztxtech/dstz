# 개발 환경과 워크플로

저장소 루트에서 다음 명령을 실행한다. 기본 테스트에는 NumPy와 pytest만 필요하다. 세 백엔드, 플롯, 문서, 독립 참조 라이브러리를 함께 쓰는 테스트에는 Python 3.12를 권장한다.

```bash
python -m pip install -e . pytest
python -m pytest
```

## 전체 검증

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs`는 건너뛴 테스트와 이유를 나열한다. 기본 패키지만 설치하면 선택 백엔드와 참조 라이브러리 테스트를 건너뛴다. 이 모듈과 관련된 변경을 제출하기 전에 해당 의존성을 설치한 환경에서 다시 실행한다.

## 논문에서 연구 갈래 확장하기 {#research-branches}

논문 라이브러리에 수록된 문헌을 읽거나 재현 요청을 처리하거나 다른 논문을 찾아볼 때는 먼저 논문이 답할 질문을 한 문장으로 쓰고 [실습 학습의 연구 갈래](../guides/tutorial/index.md#branches)와 비교한다. 원문 하나만으로도 새 갈래가 생길 수 있다. 고전 선집, 방법 라이브러리, 기존 API는 모두 관련 내용을 찾는 입구일 뿐이다.

위치를 특정할 수 있는 공식, 알고리즘, 명제를 읽을 때마다 [원문 표기 방법](documentation.md#paper-methods)에 따라 기록하고 현재 구현과 튜토리얼이 어디까지 다루는지 확인한다.

예를 들어 기존 과정은 집합에 어떤 원소가 들어 있는지 논한다. 논문이 다시 “같은 구성원의 순서가 지지를 어떻게 바꾸는가?”라고 묻는다면 기존 집합 표현은 질문에 답하는 데 필요한 정보를 잃는다. 그래서 [무작위 순열 집합](../guides/tutorial/ranking.md)을 도입해야 한다. 같은 표현에서 순서 융합 규칙을 바꾸면 그 절에 대조 실험을 바로 추가할 수 있다.

새 갈래를 확인하면 같은 갱신에서 다음 작업을 마친다.

1. 적절한 단원에 소절을 추가하거나 독립 설명이 필요한 방향에는 새 단원을 만든다. 새 질문, 핵심 가정, 원문 출처를 쓰고 다시 계산할 수 있는 [대조 연습](../guides/tutorial/papers.md#extend)을 제시한다. 순수 이론 작업은 정의, 명제, 반례로 설명할 수 있으며 기존 인터페이스가 부족하면 먼저 손 계산이나 기초 Python으로 시연한다.
2. `docs/guides/tutorial/index.md`의 연구 갈래 표에 방향을 넣고 연습으로 바로 연결한다. `papers.md`에 대표 논문과 대응 연습을 적는다. 새 단원을 추가할 때는 자습 순서와 `mkgenerate/mkinfo.json`의 `tutorial_navigation`도 함께 갱신한다.
3. [문서 유지보수 절차](documentation.md)에 따라 내비게이션을 맞추고 튜토리얼 예제와 엄격한 빌드를 실행하여 독자가 갈래 표와 논문 항목 양쪽에서 연습을 찾을 수 있는지 확인한다.

## 알고리즘 추가하기

Issue에서 DOI를 받으면 먼저 [논문 재현 절차](paper.md)에 따라 원문, 후보 패치, 격리 테스트 결과를 확인한다.

1. 먼저 최소의 손 계산 예를 써서 식별 틀, 공집합의 의미, 질량이 정규화되었는지 밝힌다. 충돌, 경계, 잘못된 입력에 테스트를 추가한다.
2. [아키텍처와 확장](architecture.md)에 따라 모듈을 고른다. 초점 요소 연산과 수치 백엔드를 재사용하고 기존 호출 방식을 유지한다.
3. 함수 문서에 입력, 반환값, 예외, 예제, 공식 출처를 적는다. 다른 라이브러리와 비교할 때는 버전, 다른 관례, [실제 검증 범위](validation.md)를 기록한다.
4. 사용 문서에서 완전한 작업을 시연한다. 새 모듈이나 내비게이션 변경은 [문서 유지보수 절차](documentation.md)에 따라 동기화하고 생성 차이를 확인한 뒤 전체 검증을 실행한다.

지속적 통합 설정은 `.github/workflows/ci.yml`에 있다. 기본 테스트는 Python 3.9, 3.11, 3.13을 다룬다. Python 3.9에서 Ubuntu 24.04를 쓰는 이유는 `actions/setup-python`에 Ubuntu 26.04용 x64 설치 패키지가 없기 때문이다. 수치 작업은 Python 3.12, 문서 작업은 3.13을 쓴다. 배포 패키지 빌드와 PyPI 게시에는 서로 다른 워크플로를 쓴다.
