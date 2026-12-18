# JSON으로 증거 저장하고 복원하기

## 판단을 한 번 저장하기

날씨에 대한 두 판단을 다른 프로그램에 넘긴다고 하자. `dumps`는 문자열을 반환하고 받는 쪽은 `loads`로 증거를 복원한다. 중국어 레이블도 그대로 읽을 수 있다.

```pycon
>>> import json
>>> from dstz import Element, Evidence
>>> from dstz.serialization import dumps, loads
>>> weather = Evidence({Element({'晴'}): 0.6, Element({'晴', '雨'}): 0.3, Element(set()): 0.0})
>>> text = dumps(weather)
>>> json.loads(text)['version']
1
>>> restored = loads(text)
>>> restored[Element({'晴', '雨'})]
0.3
>>> restored[Element(set())]
0.0
>>> restored == weather
True

```

각 기록은 이미 주어진 초점 요소와 유한한 부동소수점 가중치만 저장한다. 0, 음수, 1보다 큰 가중치는 그대로 보존하고, 빠진 항목을 채우지 않으며 정규화도 하지 않는다. 확률 할당으로 쓰기 전에 응용 요구에 따라 범위와 합을 확인하라.

## 파일에 쓴 뒤 다시 읽기

텍스트는 UTF-8로 저장한다. 아래 임시 디렉터리는 `with`를 빠져나갈 때 자동으로 삭제된다.

```pycon
>>> from pathlib import Path
>>> from tempfile import TemporaryDirectory
>>> with TemporaryDirectory() as folder:
...     path = Path(folder) / 'weather.json'
...     written = path.write_text(text, encoding='utf-8')
...     saved = loads(path.read_text(encoding='utf-8'))
>>> saved == weather
True

```

## 스칼라, 집합, 순열, 그래프 구별하기

버전 1의 `records`는 `[초점 요소, 가중치]` 기록의 배열이다. 스칼라는 문자열, 정수, 유한한 부동소수점 수가 될 수 있다. 배열은 순서 있는 튜플을 나타내고, `set` 필드를 가진 객체는 집합을 나타내며, 집합 안의 배열은 곱 틀의 튜플 원자를 나타낸다. `set`과 `frozenset`은 읽을 때 모두 `set`으로 통일된다. 그래프는 정점 `vertices`와 유향 변 `edges`를 따로 저장하므로 고립 정점도 보존된다. 특징이 있는 그래프는 `features` 배열도 저장하며 각 항목은 `[정점, 값]`이다. 삼값 정수와 연속 측정값도 함께 읽을 수 있다.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

읽을 때 알 수 없는 버전, 중복 초점 요소, 유한하지 않은 값, 잘못된 그래프를 만나면 `ValueError`를 던진다. 문자열 레이블은 UTF-8로 부호화할 수 있어야 한다. JSON을 손으로 쓸 때는 가중치를 `1.0` 같은 부동소수점 수로 적는다. 형식 세부는 [serialization](../api/serialization.md)을 참고하라.
