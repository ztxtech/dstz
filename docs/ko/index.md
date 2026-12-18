---
title: Python 라이브러리 문서 및 튜토리얼
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ 증거 이론 {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![PyPI 패키지](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT 라이선스](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![GitHub 소스](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

기상 관측소에는 비를 지지하는 증거가 0.42, 비가 오지 않음을 지지하는 증거가 0.18 있으며, 나머지 0.40으로는 아직 둘을 구분할 수 없습니다. 이 정보를 어떻게 보존해야 할까요? 다른 장치가 반대 판단을 내놓을 때 충돌은 어떻게 계산해야 할까요?

[![비에 0.42, 둘 중 어느 쪽이든 0.40, 비 없음에 0.18을 부여한 기상 관측소](assets/weather.png){ .lesson-figure }](assets/weather.png)

[날씨 예보](guides/evidence.md)부터 시작해 DSTZ로 Python에서 믿음–개연성 구간을 계산하고, [Dempster–Shafer 증거 결합 규칙](guides/tutorial/combination.md)을 비교한 다음 결과를 그려 보세요. [무작위 순열 집합과 무작위 그래프 집합](guides/tutorial/graphset.md)을 사용해 순서와 연결 관계를 보존하거나, [증거 심층 학습](guides/tutorial/deep.md)으로 예측 불확실성을 추정할 수도 있습니다.

체계적으로 학습하려면 [직접 해 보며 배우는 증거 이론](guides/tutorial/index.md)부터 시작하세요. 먼저 강수 확률이 모두 50%인 두 기록이 어떻게 다를 수 있는지 설명한 다음, 예제를 따라가며 함수 구현까지 읽습니다. 마지막으로 [배송 실험](guides/tutorial/lab.md)에서 결정을 바꾸는 중복 메시지를 찾아보세요.

[증거 이론 방법 라이브러리](https://ztxtech.github.io/dstz/ko/)에서 논문명이나 함수명으로 알고리즘을 찾아 원문의 그림과 표, 수학적 유도, 함수 구현을 살펴보고 Python 예제와 테스트를 복사할 수 있습니다. [증거 심층 학습 분류](https://ztxtech.github.io/dstz/ko/#method/edl)부터 읽고 [논문 계보도](https://ztxtech.github.io/dstz/ko/#map/edl)에서 선행 연구, 후속 연구, 유사 태그를 선택해 각 방향의 고전과 최신 논문을 비교해 보세요. [태그별 연대기](https://ztxtech.github.io/dstz/ko/#map/all)를 훑어보거나 [매일 갱신되는 논문 라이브러리](https://ztxtech.github.io/dstz/ko/#papers)를 검색할 수도 있습니다.

| 입구 | 여기서 찾을 수 있는 내용 |
| --- | --- |
| [튜토리얼](guides/tutorial/index.md) | 《직접 해 보며 배우는 증거 이론》의 연습을 따라가고, [연구 계보](guides/tutorial/traditions.md)를 정리하며, [고전 선집의 30장](guides/tutorial/classics.md)과 [주제별 논문](guides/tutorial/papers.md)을 참고합니다 |
| [사용 문서](guides/index.md) | 설치와 빠른 시작, 또는 [작업별 함수 찾기](guides/functions/index.md)에서 입력 준비, 옵션 선택, 출력 해석 방법을 확인합니다 |
| [API](api/index.md) | 모듈별로 함수 서명, 인수, 반환값, 예외, 호출 예제를 조회합니다 |
| [개발 문서](development/index.md) | 코드 계층, 백엔드 확장, 알고리즘 출처, 재현 실험, 테스트, 문서 유지 관리 |
