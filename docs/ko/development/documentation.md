# 문서 유지 관리와 배포

## 변경 내용을 작성할 위치

| 내용 | 편집 위치 | 동기화 방법 |
| --- | --- | --- |
| 자습서 | `docs/guides/tutorial/` | `tutorial_navigation`에서 강좌별로 장을 구성하고 첫 항목을 강좌 입구로 둡니다 |
| 사용 문서 | `docs/guides/` 아래의 작업 안내서 | 실제 문제에서 시작해 완전한 단계를 제시합니다. 새 페이지는 `guide_navigation`에 추가합니다 |
| 함수 사용 안내 | `dstz/`의 `Usage:`와 `Examples:` | `docs/guides/functions/`를 자동 생성합니다. 모듈의 중국어 제목은 `usage_titles`에서 설정합니다 |
| API | `dstz/`의 모듈 및 함수 docstring | Google 스타일을 사용하고 형식, 선택지, 반환값, 예외, `Examples`를 시그니처와 일치시킵니다. `docs/api/`는 생성기가 유지 관리합니다 |
| 개발 문서 | `docs/development/` | 모듈 경계, 알고리즘 출처, 검증 방법, 엔지니어링 워크플로를 기록합니다. 새 페이지는 `development_navigation`에 추가합니다 |

`docs/index.md`는 안내만 담당합니다. 저장소와 배포 패키지에는 `README.md`를 사용합니다. 사이트 테마, 탐색, 문서 의존성의 원본은 `mkgenerate/mkinfo.json`이며, 생성 결과는 `mkdocs.yml`, `docs/requirements.txt`, 함수 사용 안내, API 페이지입니다.

## 함수 문서

각 클래스, 함수, 메서드는 비공개 함수와 지역 함수를 포함해 사용 항목 하나에 대응합니다. 다시 내보낸 같은 객체는 정의 위치의 항목을 공유합니다. 같은 함수의 [사용법](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule)과 [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)를 비교할 수 있습니다.

Google 스타일 docstring에서는 용도와 원리를 설명한 뒤 매개변수 표 앞에 `Usage:`를 둡니다. 첫 줄에는 독립적으로 읽을 수 있는 작업 제목을 쓰고, 빈 줄 뒤에 언제 사용하는지, 입력을 어떻게 준비하는지, 예제의 실제 출력을 어떻게 읽는지 설명합니다. 예제 코드는 `Examples:`에만 쓰며 두 곳에서 공유합니다.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

사용 페이지는 `Usage:`에서 작업 설명을 추출하고 `Examples:`의 대화 기록을 덧붙입니다. API 페이지는 `docs/templates/`의 템플릿으로 `Usage:`를 해당 항목의 링크로 바꿉니다. 두 페이지 모두 정의 모듈과 객체 이름으로 항목을 찾으므로 중국어 제목을 바꿔도 링크는 바뀌지 않습니다.

1. 첫 문장에서 용도를 설명합니다. 알고리즘 전에 기호를 정의하고 구현과 일치하는 공식을 제시합니다. LaTeX를 포함하는 docstring은 `r"""`로 시작합니다. 인라인 공식에는 `$...$`를 쓰고, 별도 공식은 `$$`를 각각 단독 줄에 두어 시작하고 끝내며, 앞뒤에 빈 줄을 넣고 본문 왼쪽에 맞춥니다. 네 칸을 더 들여쓰면 코드 블록이 됩니다.
2. `Args:`는 각 매개변수의 의미, 값 범위, 기본 동작, 유한한 모든 선택지를 설명합니다. 형식은 시그니처나 매개변수 이름 뒤의 괄호에 쓸 수 있습니다. `self`만 있거나 매개변수가 없으면 본문에 `**Args:** 无需传参。`라고 쓰고 사용하는 객체나 문맥을 설명합니다.
3. `Returns:`에는 반환 형식과 각 부분의 의미를 씁니다. 제자리에서 고치는 연산도 `None`을 반환한다고 밝힙니다. 필요에 따라 모양, 축 순서, 공집합 질량, 정규화, 단위, 장치, 부작용을 설명합니다. `Yields:`는 생성기가 채우고 예외는 `Raises:`에 나열합니다.
4. `References:`에는 찾을 수 있는 논문, 수식 번호, 문서 링크 또는 버전이 있는 소스 위치를 씁니다. 이 패키지가 원래 방법에 가한 조정을 설명합니다. 일반 유틸리티 함수에는 의존하는 인터페이스와 이 패키지의 규약을 설명합니다.
5. `Examples:`에는 `>>>`를 사용해 완전한 가져오기, 구체적인 입력, 호출, 검증할 수 있는 출력을 씁니다. 부동소수점 결과는 적절히 반올림할 수 있습니다. 지역 함수는 바깥 진입점을 통해 보여 주며, 생성기가 해당 설명을 모듈 페이지 끝에 덧붙입니다.

사이트는 Arithmatex로 수식 표기를 분석합니다. MathJax는 `unpkg.com`에서 불러오고 수식을 SVG로 조판합니다. 스크립트 캐시 없이 오프라인으로 보면 페이지에 TeX 원문이 남습니다. `tests/test_documentation.py`는 매개변수와 시그니처, 반환값, 참고 문헌, 예제, 내보낸 페이지를 검사합니다. 예제의 계산 결과는 별도로 doctest가 검증합니다.

## 다국어 문서

사이트는 중국어 간체, 영어, 일본어, 한국어를 제공합니다. 중국어 간체가 기본 언어이며 원문 페이지는 `docs/` 바로 아래에 있습니다. 나머지 언어는 같은 상대 경로를 유지해 `docs/en/`, `docs/ja/`, `docs/ko/`에 둡니다. 언어 이름, 사이트 정보, 인터페이스 문구는 `mkgenerate/mkinfo.json`의 `localization`에 함께 작성합니다.

직접 작성한 본문의 세 언어 번역은 원문과 함께 관리합니다. 제목, 설명, 표의 문구를 번역할 때는 코드 블록, 수식, 링크 대상, 이미지 경로, 명시적 앵커, 템플릿 지시문, 문헌 식별자를 보존합니다. Python 문서 문자열 번역은 모듈별로 `docs/i18n/<locale>/docstrings/<module>.json`에 두며, 키에는 모듈, 클래스, 메서드, 함수의 전체 객체 경로를 씁니다. Google 스타일의 섹션 이름은 영어로 유지하고, 테스트가 그 안의 예제를 실행하므로 `Examples`는 소스와 한 글자도 다르지 않게 둡니다.

비기본 언어에서는 전체 페이지 폴백을 끕니다. 페이지, 모듈 목록, 객체 번역 또는 인터페이스 리소스가 빠지면 엄격한 빌드와 테스트가 바로 실패하며, 중국어가 섞인 번역 페이지를 배포하지 않습니다. 빌드는 각 언어 페이지에 공유 이미지와 미디어의 검증 별칭을 보충하여 번역이 원래 상대 경로를 유지하면서도 엄격한 링크 검사를 통과하게 합니다. 빌드가 끝나면 Material 검색 인덱스도 언어별로 나눕니다. 기본 언어는 `search/search_index.json`을 쓰고 `en`, `ja`, `ko`는 각각 `<locale>/search/search_index.json`을 쓰며, 페이지의 XHR 및 fetch 요청은 해당 언어의 인덱스만 조회합니다. 언어별 404 페이지도 따로 생성합니다. 루트 404 페이지는 중국어 내용을 유지하면서 실패한 URL의 언어 접두사에 따라 해당 페이지로 이동합니다.

API 페이지와 함수 사용 가이드는 생성기가 언어별로 `docs/{en,ja,ko}/api/`와 `docs/{en,ja,ko}/guides/functions/`에 쓰므로 직접 수정하지 않습니다. 문서 문자열이 있는 객체를 추가하거나 삭제한 뒤에는 세 언어의 목록과 해당 모듈 페이지를 함께 갱신한 다음 실행하세요.

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

논문 월, 논문 라이브러리, 지식 그래프는 사이트 루트에 중국어 간체 페이지를, `en/`, `ja/`, `ko/` 아래에 각 언어 페이지를 생성합니다. 인터페이스 문구와 논문, 레이블, 관계, 그림 설명의 표시용 번역은 `data/i18n/gallery/<locale>/`에 둡니다. 안정적인 식별자, 검색용 별칭, 수식, 코드, 검색 용어는 중국어 원본 파일에 남깁니다. 각 언어 페이지에는 정규 링크, 다른 언어로 가는 링크, 해당 언어 문서의 입구가 있어야 합니다. 언어를 바꿀 때는 조회 매개변수와 현재 사이트 내 위치를 유지합니다. 방법 상세와 논문 상세를 열면 해당 내용을 조회 매개변수에 기록하므로, 언어를 바꾼 뒤에도 같은 내용을 다시 엽니다. 표시용 문구를 추가할 때는 세 언어 번역을 모두 채우고 `python -m pytest tests/test_gallery.py`를 실행하세요.

## 동기화와 검사

저장소 루트에서 실행합니다. 모듈, `Usage:`, `Examples:`, 지역 함수 설명을 바꾼 뒤에는 두 항목을 동기화하고 검사합니다.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync`는 손으로 쓴 페이지를 보존합니다. 객체에 사용 안내나 예상 출력이 없거나, 생성 페이지가 대응 모듈을 잃으면 생성기가 위치를 알리고 쓰기를 멈춥니다. `--check`는 저장소에 있는 생성 파일을 읽기 전용으로 검사합니다. 엄격한 빌드는 탐색에 빠진 Markdown 페이지, 깨진 페이지 링크, 해석할 수 없는 Python 객체도 검사합니다.

함수 동작을 바꾸면 그것을 사용하는 자습서와 예제도 함께 업데이트합니다. [전체 검증](index.md)에 따라 API와 Markdown 예제를 실행해 문서는 빌드되지만 예제가 실행되지 않는 상태를 피하세요.

## 독립 내보내기

`-o`는 설정, 홈, 자습서, 사용 문서, API, 개발 문서, 그림을 독립 디렉터리로 내보냅니다. 빌드에는 설치된 현재 패키지를 사용합니다. 아래 명령은 저장소의 `site/`를 바꾸지 않고 임시 디렉터리에 미리보기를 만듭니다.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

`--config`로 다른 설정을 지정하면서 이 저장소의 자습서나 사용 문서를 재사용하면, 생성기가 `mkgenerate/mkinfo.json`에서 빠진 `usage_titles`, `markdown_extensions`, `extra_css`, `extra_javascript`를 채웁니다. 오래된 설정이 여전히 《손으로 배우는 증거 이론》을 `guide_navigation`에 나열한다면 강좌 항목 전체를 `tutorial_navigation`으로 옮기고 기존 페이지 주소를 유지하세요.

데스크톱에서는 긴 목차가 왼쪽 사이드바 안에서 스크롤됩니다. `docs/stylesheets/sidebar.css`는 뷰포트 높이에서 상단 막대의 `2.4rem`과 사이드바 위아래의 `1.2rem` 여백을 뺍니다. 테마를 업그레이드한 뒤 [집합, 순열, 그래프 결합](../guides/functions/evpiece/dual.md)으로 페이지 맨 아래까지 스크롤해 마지막 목차 항목에 닿는지 확인하고, 모바일에서 서랍 메뉴가 열리는지도 확인하세요.

## 프로젝트 사이트 유지 관리

[방법 라이브러리](https://ztxtech.github.io/dstz/ko/)와 API 문서는 같은 커밋에서 빌드됩니다. `example/gallery.yml`에 방법별 문헌 정보, 인터페이스, 변수 정의, LaTeX 수식과 유도를 기록합니다. 예제와 테스트는 각각 필요한 함수를 가져오고 기본 패키지에만 의존합니다. 테스트는 `assert`로 독립적인 계산 예제 하나를 검증하고, 두 코드 블록이 각각 예상 결과를 출력합니다. 빌드할 때 같은 커밋에서 함수 구현을 추출하고 수식을 MathML로 바꿉니다.

`assets/gallery/figures/index.yml`에는 검증한 그림 번호, 버전, 쪽 번호, 출처, 해석을 기록합니다. 원본 그림을 표시할 수 있으면 `image`를 넣고, 그림 제목이나 쪽 번호만 있으면 원문으로 가는 입구를 남깁니다. 그림 출처가 없는 방법 카드는 수식을 표시합니다.

첫 화면인 논문 월은 현재 검색 문헌 가운데 피인용수 상위 200편, MkDocs 문서와 `data/paper_methods.yml`, `example/gallery.yml`에서 실제로 인용한 논문, 그리고 규칙 논문을 포함합니다. 세 집합의 합집합을 취하고 피인용수 순으로 정렬합니다. 카드와 필터는 피인용수 등급만 표시합니다. Top 10, Top 20, Top 50, Top 200 등급은 누적되므로 Top 10 논문은 Top 20, Top 50, Top 200에도 속합니다. 카드 시각 자료는 방법 라이브러리 원본 그림, 논문 그림, 논문 수식 순으로 선택합니다. 모두 없으면 빌드 시 재현 가능한 SVG 표지를 생성합니다. 원본 그림을 불러오지 못하면 브라우저에서 수식으로, 수식도 없으면 표지로 되돌아갑니다. 논문 수식은 `data/paper_visuals.yml`에 쓰며, 키는 주 레코드의 `citation`(DOI 또는 arXiv 번호)입니다. 각 레코드에는 `formula`(전체 LaTeX), 선택적인 `preview_formula`(카드용 간결한 수식), 원문 위치를 나타내는 `note`, 검증 출처인 `source`를 씁니다. 재배포할 수 있는 원본 그림이 있으면 `image`, `label`, `caption`, `source_url`, `credit`도 채웁니다. 빌드에서는 키, LaTeX에서 MathML로의 변환, HTTPS 링크, 로컬 그림 경로를 검증합니다.

### 연구 태그와 논문 연결 유지 관리

[논문 연결](https://ztxtech.github.io/dstz/ko/#map)은 기본적으로 전체 연구 지식 그래프를 표시합니다. 모든 연구 태그(현재 27개)와 논문 월의 논문 노드가 함께 나타나며, 아직 방향에 배정되지 않은 논문은 “미분류 논문” 그룹에 모입니다. 태그끼리는 선후 관계와 유사 관계로 연결되고, 논문 노드는 소속 방향으로 연결됩니다. 먼저 논문이나 방향을 선택하지 않아도 끌기, 확대·축소, 검색, 논문 출처별 필터링, 연결선 유형 전환, 배치 전환이 가능합니다. 태그를 선택하면 대표 논문, 라이브러리의 최신 논문, 같은 방향의 다른 논문을 볼 수 있고, 논문을 선택하면 시각 미리보기, 연구 방향, 관련 논문을 보고 방법 세부 정보나 논문 세부 정보를 열 수 있습니다. 태그 연표 보기에서는 연도별로 모든 방향을 탐색합니다. 그래프의 태그 데이터는 `data/labels.yml`, 논문 노드는 논문 월, 인용 설명은 `data/relations.yml`에서 가져오며 구현은 `assets/gallery/graph.js`에 있고, 빌드 시 `#graph-index`로 데이터를 삽입합니다.

`data/labels.yml`을 수정하면 그래프가 업데이트됩니다. 각 항목의 영문 식별자는 링크에 쓰고 `name`은 표시 이름입니다.

| 필드 | 유지 관리 방법 |
| --- | --- |
| `classic` | 해당 방향의 핵심 방법을 설명하는 대표 논문을 고릅니다. 방법 식별자나 `data/papers.jsonl`의 DOI를 입력합니다. 그래프의 연도는 방법 페이지에 적힌 발표 연도를 우선하고, 그 밖에는 문헌 연도를 사용합니다. |
| `methods` | 이 방향에 분명히 속하는 방법 식별자입니다. 한 방법이 여러 방향에 속할 수 있으며, 대표 논문으로 쓰는 방법도 여기에 씁니다. |
| `include` | 선택 사항. 제목만으로 정확히 분류하기 어려운 논문은 검증한 뒤 시드 라이브러리의 DOI 목록을 입력합니다. |
| `aliases` | 같은 기술의 중국어 및 영문 이름과 약어로, `EDL`과 `evidential deep learning` 등입니다. 전체 별칭은 검색과 레이블링에 사용합니다. |
| `terms` | 제목과 일치시킬 구입니다. 빌드에서는 대소문자, 악센트, 하이픈을 무시하고 쉼표나 세미콜론으로 구분한 구만 고려합니다. 어느 구든 일치하면 추가합니다. 매일 들어오는 새 문헌에도 같은 규칙을 적용합니다. |
| `previous` | 직접 선행 태그로, 이 방향을 읽기 전에 알아야 할 이전 작업을 나타냅니다. 선행 대표 논문의 연도는 더 이른 연도여야 하며, 후속 태그는 빌드 스크립트가 역방향으로 채웁니다. |
| `similar` | 관련 방향입니다. 한쪽만 입력하면 빌드 시 양방향 링크를 생성합니다. |

라이브러리의 최신 논문은 `published` 내림차순으로 고르고 날짜 정밀도는 데이터 출처에서 가져옵니다. 사전 인쇄본은 정식 발표일보다 앞설 수 있습니다. 같은 태그를 가진 논문은 선택한 논문과 태그를 더 많이 공유하는 문헌을 먼저 표시하고, 다음으로 날짜순으로 정렬합니다. 방향을 추가한 뒤에는 일치 결과, 특히 여러 분야에서 함께 쓰는 구를 확인하세요.

실제 인용과 방법 대응은 `data/relations.yml`에 저장합니다. 인용은 피인용 논문에서 인용 논문으로 향하며 `reference`와 `url`을 가집니다. 방법 대응에는 `note`를 씁니다. 방법 페이지에서 “인용 및 방법 대응”을 펼치면 원문 출처를 확인할 수 있습니다. 아직 태그와 일치하지 않은 문헌은 “분류 대기”로 표시되며 논문 라이브러리에서 검색할 수 있습니다.

### 기술과 연구 문제로 논문 찾기

[논문 라이브러리](https://ztxtech.github.io/dstz/ko/#papers)에서는 기술, 연구 문제, 연도를 동시에 필터링할 수 있습니다. 예를 들어 [증거 심층 학습과 고장 진단](https://ztxtech.github.io/dstz/ko/#papers/edl/faults)을 선택하고, 파란 연구 방향 태그를 누르면 연결 그래프로 들어가고, 초록 문제 태그를 누르면 같은 종류의 작업을 볼 수 있습니다. `EDL`, `deep evidential learning`, 또는 “证据深度学习”을 검색하면 같은 식별자 `edl`에 도달합니다.

기존 연구 방향은 `data/labels.yml`의 식별자를 재사용합니다. 다른 기술과 문제는 `data/tags.yml`에 쓰며, 각 줄은 식별자, 범주(`technique` 또는 `problem`), 표시 이름, 일치시킬 구 순입니다. 추가하기 전에 기존 이름과 별칭을 확인하고 동의어는 원래 항목에 덧붙입니다. 빌드에서는 중복 식별자와 태그 사이의 이름 충돌을 검사하며, 비교할 때 대소문자, 악센트, 공백, 구두점을 무시합니다. 빌드할 때마다 전체 라이브러리에 다시 레이블을 붙이므로 용어집을 고치면 오래된 논문도 업데이트됩니다.

레이블링 근거에는 검증된 방법, 지정된 논문, 제목 구, 출처 키워드, 초록 용어가 포함됩니다. 연구 문제의 근거가 없으면 비워 둘 수 있습니다. 내려받은 `papers.json`에서 최상위 `tags`는 용어집이고, 각 논문의 `tags`는 식별자를 레이블링 근거에 대응시킵니다. `labels`에는 연결 그래프에 들어갈 수 있는 기술 식별자를 저장합니다.

증분 검색은 arXiv, OpenAlex, Crossref가 제공한 초록에서 용어집의 여러 단어 구를 추출합니다. `abstract_terms`는 일치한 구를 저장하고, `abstract:`는 초록이 그 개념을 언급했다는 뜻이며 배경이나 비교 실험에 나올 수도 있습니다. 논문이 어떤 알고리즘을 제안하거나 채택했는지 확인하려면 `paper:`가 가리키는 원문 위치를 보세요.

저자가 논문이나 프로젝트 페이지에서 제공한 코드 링크를 확인한 뒤 GitHub 저장소 홈페이지를 문헌 레코드의 `repository` 필드에 적습니다. 논문 라이브러리는 저장소 이름으로 검색할 수 있습니다. 아직 연결하지 않은 항목은 SQLite에서 `WHERE repository IS NULL`로 찾을 수 있습니다.

`papers.sqlite`는 `citation`으로 문헌과 태그를 연결합니다. `paper_tags`의 복합 기본 키가 논문 하나에 같은 태그가 한 번만 나타나게 합니다. `tags`에는 표시 이름과 범주를, `tag_aliases`에는 검색 별칭을, `sources`에는 최근 성공한 검색 날짜를 저장합니다. 아래 질의는 고장 진단에 EDL을 사용하는 논문과 판정 근거를 보여 줍니다.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

문헌 레코드는 출처가 제공한 문헌 유형, 출판사, 언어, 권호, 쪽, 논문 번호, OpenAlex 식별자, 방법 입구를 보존합니다. `keywords`, `issn`, `isbn`, `authors`는 JSON 배열을 사용합니다. `keywords`는 출처가 준 분류나 키워드를 유지하고, 정규화한 태그는 `paper_tags`로 조회합니다.

### 원문에서 방법에 주석 달기 {#paper-methods}

제목과 키워드는 논문을 고르는 데 도움이 됩니다. 원문에서 다시 계산할 수 있는 단계를 찾으면 방법을 `data/paper_methods.yml`에 씁니다. 예를 들어 Yang 등의 2007년 논문은 규칙 활성화를 사용하면서 여러 학습 목표도 논합니다. `brb-activation`을 검색하면 이 단계를 공유하는 두 논문을 찾고, `brb-numerical-training`을 검색하면 수치 출력을 위한 최적화 모델을 찾습니다.

1. `data/papers.jsonl`의 DOI 또는 arXiv 번호와 버전을 확인합니다. 새 논문이면 먼저 문헌 레코드를 추가하고 같은 작업의 두 번호를 모두 남깁니다. 장과 원 출판물에 각각 DOI가 있으면 실제로 읽은 버전을 인용합니다.
2. `data/paper_methods.yml`에서 기존 방법의 `id`를 재사용하고 `sources`에 `[문헌 번호, 원문 위치와 계산 내용]`을 덧붙입니다. 사전 인쇄본은 `1806.01768v3`처럼 씁니다. 새 방법은 별도 항목으로 만들고 고유한 `id`, `name`, `data/labels.yml`의 `branch`를 채웁니다. 한 논문이 여러 방법을 뒷받침할 수 있습니다. 순수 이론 연구는 정의, 명제, 반례를 기록할 수 있습니다. 새 방향을 찾으면 [분기와 연습 문제 추가](index.md#research-branches)도 함께 하세요.
3. `api`에는 이 단계를 구현하는 전체 함수 이름을 씁니다. `tutorial`은 손으로 배우는 증거 이론에서 그 방법을 보여 주는 절, 예를 들어 `reasoning.md#activation`을 가리킵니다. 특별한 경우나 일부 단계만 보여 주면 `exercise`를 씁니다. 대응 진입점이 없으면 해당 필드를 생략합니다. `python -m pytest tests/test_gallery.py tests/test_documentation.py`로 주석과 예제를 검사합니다.

`python -m scripts.paper_coverage`를 실행하면 인용과 방법 입구를 로컬에서 확인할 수 있습니다. `--site`는 `papers.json`이 있는 미리보기 디렉터리를 지정할 수 있고, `--resume-pages`는 게시된 스냅샷을 읽을 수 있습니다. 문헌과 주석은 식별자로 병합합니다. 사전 인쇄본 버전이 바뀌면 해당 단락을 다시 읽은 뒤 번호를 갱신합니다. 프로젝트 사이트를 빌드할 때 `papers.json`과 SQLite의 `paper_tags.evidence`는 `paper:`로 시작하는 원문 위치를 유지하며 방법 식별자로 필터링할 수 있습니다. 각 주석은 열거한 단계의 출처만 밝힙니다.

### 빌드와 매일 검색

저장소 루트에서 다음 명령을 실행합니다. 임시 디렉터리의 `index.html`을 열면 홈을 미리 볼 수 있습니다. `--refresh`를 생략하면 방법 라이브러리를 오프라인으로 빌드합니다.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml`은 `main`이 업데이트되거나, 매일 UTC 02:17에, 또는 `main`에서 수동으로 실행할 때 게시합니다. 워크플로는 페이지의 모든 예제와 테스트를 실행하고 출력과 API 링크를 확인합니다. `--resume-pages`는 게시된 `papers.json`을 읽고, 로컬 실행은 기본적으로 미리보기 디렉터리의 스냅샷을 읽습니다. 둘 다 `data/papers.jsonl`과 병합한 뒤 출처별 최근 성공일보다 앞선 7일을 다시 검색합니다.

arXiv는 개정일을 우선하고 서비스가 바쁠 때는 최초 제출일로 나누어 보충합니다. Crossref는 새로 등록된 DOI를, OpenAlex는 발표일로 제목 구를 검색합니다. 검색어는 `scripts/paper_library.py`에 있습니다. DOI, arXiv 번호, 원문 링크, 제목과 제1저자 성으로 중복을 제거합니다. 정식 출판본을 주 레코드로 두고, 책 장의 재수록과 사전 인쇄본의 다른 번호는 `versions`에 씁니다. 제목이 고쳐지고 저자와 용어 집합이 크게 겹치는 사전 인쇄본은 `library.consolidate`가 다시 병합합니다. `published`는 원래 날짜 정밀도를 유지합니다.

Semantic Scholar로 피인용수를 묶어서 채우고, 빠진 번호는 Crossref에서 하나씩 조회하며, `citation_source`와 `cited_at`에 출처와 집계 날짜를 기록합니다. DOI가 없거나 아직 색인되지 않은 회의 논문은 일시적으로 수치가 없을 수 있으며, 그런 항목은 게재지 이름만 표시합니다. 논문 라이브러리는 기본적으로 피인용수 내림차순으로 정렬하고 발표 시각순으로 바꿀 수 있습니다. API에 속도 제한이 걸리면 다시 실행할 수 있으며, `.agents/local/citation-cache.json`은 이미 조회한 DOI를 기록합니다.

`ccf`, `ccf_type`, `venue_short`는 `data/venues.yml`에서 가져오며, 이 파일은 [CCF 2026 추천 목록](https://ccf.atom.im/)에서 생성합니다.

```bash
python -m scripts.paper_venues --update
```

저널은 전체 저널 이름, 회의 이름, 약어, 별칭으로 일치시킵니다. 저널은 정확한 이름과 별칭만 일치시켜 “Journal of Advanced Computational Intelligence and Intelligent Informatics”를 “Computational Intelligence”로 잘못 분류하지 않게 합니다. 회의 이름은 “Proceedings of”와 연도 접두사를 허용합니다. 등급은 목록 버전에 따라 달라지므로 업데이트 후 다시 빌드하면 됩니다.

DOI가 없는 회의록(NeurIPS, ICML, ICLR, UAI 등)은 매일 빌드에서 Semantic Scholar의 회의 필터로 보충합니다. PMLR이 출판하는 UAI와 AISTATS는 웹 페이지만 제공하므로 문헌 레코드의 `link`에 원문 페이지를 저장하고 사이트에서는 이를 “원문” 입구로 씁니다. 나머지 회의에는 Crossref DOI가 있어 새 DOI와 함께 데이터베이스에 들어갑니다. 한 번에 보충하고 정리하려면 다음을 씁니다.

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

이 명령은 CCF A, B 등급 회의를 검색하고 인용을 채우며 같은 제목을 병합하고 등급을 붙인 뒤 `data/papers.jsonl`에 다시 쓰고 `.agents/local/paper-duplicates.md`를 업데이트합니다. `--enrich`는 Semantic Scholar를 묶음으로 조회하고, 속도 제한이 걸린 묶음은 건너뛰며, 나머지는 Crossref에서 하나씩 보충합니다.

출처 하나가 실패하면 그 오래된 레코드와 검색 날짜를 유지합니다. 모든 출처가 실패하거나 과거 스냅샷 검증에 실패하면 게시를 멈춥니다. 가장 최근 성공한 Pages 워크플로에서 사이트 아카이브를 내려받아 `papers.json`을 꺼내 미리보기 디렉터리에 넣고 위 빌드 명령을 다시 실행하면 복구할 수 있습니다. 새 문헌은 [재현 양식](../guides/paper.md)으로 구현을 신청할 수 있습니다.

## 배포 전 검사

Read the Docs는 `.readthedocs.yaml`이 지정한 Python 환경, `docs/requirements.txt`, 커밋된 `mkdocs.yml`을 사용합니다. 생성 파일은 소스와 함께 커밋합니다. Python 패키지를 배포하기 전에 `pyproject.toml`의 버전, 배포물 내용, 깨끗한 환경에서의 설치 결과를 확인합니다.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

위 명령은 로컬 빌드와 검증만 수행합니다. 태그 배포와 TestPyPI 연습은 `.github/workflows/publish.yml`이 담당합니다. 자세한 내용은 저장소의 [README 배포 안내](https://github.com/ztxtech/dstz#发布)를 참고하세요.
