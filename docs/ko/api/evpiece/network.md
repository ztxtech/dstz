::: dstz.evpiece.network

## 로컬 함수

이 함수들은 바깥 함수 안에서만 사용할 수 있습니다. 예제에서는 바깥 함수를 통해 호출합니다.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

공유 열의 값이 일치하는 행 쌍을 유지합니다.

$S$를 공유 열, $E$를 오른쪽에만 있는 열, $\Vert$를 연결이라 합시다. 오른쪽 표를 공유 열로 인덱싱합니다.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[사용법 보기 · 동명 열에 일치하는 행이 없는 이유 찾기][usage-dstz.evpiece.network._join.connect]

**인수**

- rows (set): 왼쪽 초점 요소의 튜플 집합입니다. 각 행은 왼쪽 표의 열 순서를 따릅니다.
- candidates (set): 오른쪽 초점 요소의 튜플 집합입니다. 각 행은 오른쪽 표의 열 순서를 따릅니다.

**반환값**

set: 합쳐진 행 집합이며, 일치하는 행이 없으면 공집합입니다.

**예외**

- IndexError: 행에 공유 열 또는 덧붙여야 할 열이 없습니다.

**참고 문헌**

이 패키지 `dstz/evpiece/network.py @ v0.0.8`의 `_join`은 양쪽 열 위치를 전달하고, `connect`는 오른쪽에만 있는 열만 덧붙여 동명 열을 복제하지 않습니다.

**예제**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
