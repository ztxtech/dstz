# 증거 분포 그리기

[`dstz.visualization` API](../../api/visualization.md)

## 그래프의 순위 방향과 연결 확인하기 {#usage-dstz.visualization.plot_focals}

[`plot_focals` · 원리와 인자 보기](../../api/visualization.md#dstz.visualization.plot_focals)

저장소 루트에서 `python -m pip install -e '.[plot]'`을 실행하여 Matplotlib를 설치한다.
순위 방향을 확인할 때는 튜플로 순서를 기록하고, 일반적인 연결을 확인할 때는 별도의 그래프 증거를 사용한다.
예시에서 양의 질량을 가진 유일한 순열은 B에서 A로 향하므로 서브플롯은 하나뿐이다.
반환된 그림을 이미지로 저장하여 방향이 원래 기록과 일치하는지 확인할 수 있다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## 날씨 판단의 구간과 결정 확률 비교하기 {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · 원리와 인자 보기](../../api/visualization.md#dstz.visualization.plot_evidence)

저장소 루트에서 `python -m pip install -e '.[plot]'`을 실행하여 Matplotlib를 설치한다.
비가 확실한 질량과 현재 맑음과 비를 구별할 수 없는 질량을 따로 기록한다.
예시는 위와 아래 두 서브플롯을 만들며, 아래 패널의 세 레이블은 구간의 하한, 상한, 피그니스틱 확률에 해당한다.
공집합 질량이 양수인 입력으로 바꾸면 두 끝점만 남으므로 해석하기 전에 충돌을 먼저 확인한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_evidence
>>> ev = Evidence({Element('rain'): 0.6, Element({'dry', 'rain'}): 0.4})
>>> fig = plot_evidence(ev, title='Forecast')
>>> len(fig.axes)
2
>>> [line.get_label() for line in fig.axes[1].lines]
['Bel', 'Pl', 'BetP']
>>> conflict = Evidence({Element(set()): 0.2, Element('rain'): 0.8})
>>> [line.get_label() for line in plot_evidence(conflict).axes[1].lines]
['Bel', 'Pl']

```
