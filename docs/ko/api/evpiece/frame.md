::: dstz.evpiece.frame

## 로컬 함수

이 함수들은 바깥 함수 안에서만 사용할 수 있습니다. 예제에서는 바깥 함수를 통해 호출합니다.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

굵은 초점 요소가 선택한 세분화 블록을 합친다.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[사용법 보기 · 굵은 초점 요소를 전개했을 때 어떤 하위 클래스가 포함되는지 확인하기][usage-dstz.evpiece.frame.refinement.expand]

**인수**

- atoms (set): 굵은 원자의 집합. 비어 있어도 됩니다. 각 원자는 바깥쪽 `mapping`의 키여야 합니다.

**반환값**

set: 가는 원자의 집합.

**예외**

- ValueError: 매핑이 굵은 초점 요소를 모두 포함하지 않습니다.

**참고 문헌**

Shafer(1976), DOI 10.1515/9780691214696-008.
이 패키지 `dstz/evpiece/frame.py @ v0.0.8`의 `refinement`는 `expand`를 `_transform`에 넘긴다.

**예제**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

쌍에서 바깥쪽 `axis`가 가리키는 성분을 추출한다.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[사용법 보기 · 여러 행을 사영했을 때 중복이 올바르게 제거되는지 판단하기][usage-dstz.evpiece.frame.marginalization.project]

**인수**

- atoms (set): 곱 틀의 두 원소 쌍 집합. 공집합을 허용한다.

**반환값**

set: 중복을 제거한 좌표값 집합.

**예외**

- TypeError: 두 원소 쌍이 아닌 원자가 있다.

**참고 문헌**

이 패키지 `dstz/evpiece/frame.py @ v0.0.8`의 `marginalization`은 `project`로
행 너비를 검사한 뒤 `_transform`으로 사영 질량을 누적한다.

**예제**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
