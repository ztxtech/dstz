::: dstz.element.permutation

## 로컬 함수

이 함수들은 바깥 함수 안에서만 사용할 수 있습니다. 예제에서는 바깥 함수를 통해 호출합니다.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

“요소 -> 위치 코드” 사전을 “위치 코드 -> 요소 목록”으로 뒤집는다.

같은 위치 코드에 여러 요소가 대응하면, 이 요소들을 원래 사전에 삽입된 순서대로 목록에 덧붙여 호출자가 그에 따라 묶을 수 있게 한다.

[사용법 보기 · 동점 위치에서 생기는 여러 결과 추적하기][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**인수**

- input_dict (dict): 공통 요소에서 음이 아닌 정수 위치 코드로의 사상. 비어 있어도 된다.

**반환값**

dict: 새 사전. 키는 원래 사전의 값이고, 값은 원래 사전의 키로 이루어진 목록이다.

**예외**

- TypeError: 위치 코드가 해시 가능하지 않다.

**참고 문헌**

`dstz/element/permutation.py @ v0.0.8`에 있는 `order_code_intersection`의 묶기 단계.
바깥 함수를 통해 두 요소가 위치 코드 1을 공유할 때의 후보 순서를 관찰한다.

**예제**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
