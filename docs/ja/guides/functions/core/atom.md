# 焦点要素を定義して比較する

[`dstz.core.atom` の API](../../../api/core/atom.md)

## カスタム焦点要素の同一性フィールドを選ぶ {#usage-dstz.core.atom.Item}

[`Item` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Item)

カスタム焦点要素を辞書のキーとして使う必要があるときは、2 つの要素が同じかどうかを決める属性を先に選び、その名前をサブクラスで宣言します。
例では具体サブクラスから同じ名前の要素を 2 つ作りますが、集合には 1 つだけが残り、同じキーとみなされることが分かります。

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## サブクラスが基底クラスの初期化を完了したか確認する {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

カスタム要素で内部属性が欠けている問題を調べるときは、まずサブクラスのコンストラクターが基底クラスの初期化メソッドを呼んでいることを確認します。
例の True は予約属性が空になったことを示し、実際のラベル A は公開された value 属性から読むべきです。

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## サブクラスが宣言した識別フィールドを確認する {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

新しい型を設計するときは、比較とハッシュの両方に必要な属性を列挙し、表示名のように変化しうる情報を入れないでください。
例では抽象プロパティの既定実装を直接読むと空のタプルが得られ、具体要素は value を含むリストを返すため、サブクラスが比較の根拠を指定していることが分かります。

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## 2 つの記録が同じ焦点要素を共有できるか判断する {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

異なる出所の記録を統合する前に、両側のラベルを同じ値の形にそろえます。
例では独立に作った 2 つの集合焦点要素が等しいと判定されるため、一方を使って他方で記録した値を探せます。
一方が文字列 A、他方が A だけを含む集合なら、先に表現をそろえる必要があります。

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## 入力順が異なる辞書キーを確認する {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

2 つの記録が同じ候補を異なる順で並べることがあります。索引を作るときはそれらを集合焦点要素として包みます。
例は True を返し、入力順を逆にしてもハッシュ値が同じであることを示します。
ハッシュが同じでも衝突は起こりうるため、焦点要素が等しいかは等価比較で判定します。

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## 候補集合と順序付き候補リストを区別する {#usage-dstz.core.atom.Element}

[`Element` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element)

答えが A と B の間にあるとだけ分かっているときは集合を使い、どちらが先かを記録する必要があるときはタプルを使います。
例ではメンバーの順を入れ替えると集合焦点要素は等しいままで、順列焦点要素は異なります。
分布を作る前に、タスクが順序を保つ必要があるか決めます。

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## 既存の順位を順列焦点要素として保存する {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

順位を先頭から順にタプルへ整えてからコンストラクターに渡し、集合で順位が失われないようにします。
読み戻したタプルでは B が A の前にあります。
可変集合を使う場合は、要素をキーとして使った後に集合をその場で変更しないでください。

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## 付加情報が重複除去に影響しない理由を調べる {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

要素に注記を付けても 2 つの記録が同じキーに統合される場合、比較に使うフィールドを確認します。
例のリストには value だけがあり、注記が異なっても同じ型で同じ値を持つ 2 つの要素は等しいことが分かります。

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## 1 つの天気ラベルを凡例に表示する {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

予測クラスを表示するときは、要素をテキストに変換してから凡例に渡せます。
例ではラッパークラス名を省いて rain が得られます。
同じ名前のテキストが異なる型から得られることもあるため、後で重みを調べるときは元の要素を保ちます。

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## デバッグ出力で順列の順序を見分ける {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

順列のまとまりを確認するときは、まず 1 つの要素がコンテナーの中でどう表示されるかを見ます。
例の括弧とカンマは、下層のタプルが 2 を 1 より前に置いていることを示します。
記録からオブジェクトを復元するには、証拠のシリアライズ用インターフェースで型情報を別に保存してください。

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## 集合焦点要素に候補がいくつ含まれるか数える {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

質量を候補へ均等に分ける前に、候補を集合で表して要素の長さを確認します。
例の 2 は赤と青がそれぞれ 1 つの位置を占めることを示します。
空集合の長さはゼロなので、均等に分ける前に衝突を処理します。

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## 順列ラベルを元の順序で 1 つずつ読む {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

色の順位を順に処理するときは、色をタプルに入れて要素を反復します。
例では red と blue を元の順に読み出し、文字列と整数からは空のリストが得られます。
1 つのラベルを読むときは value に直接アクセスし、スカラーを空の焦点要素と誤らないようにします。

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## ラベルが覆う異なる原子を数える {#usage-dstz.core.atom.atom_set}

[`atom_set` · 仕組みと引数を見る](../../../api/core/atom.md#dstz.core.atom.atom_set)

複数の記録が全体でどのクラスに関わるか知るときは、各値の原子を取り出してから和集合を取ります。
例は True を返し、red が 1 つの完全なラベルとして集計されることを示します。
順位も比較する必要があるなら、変換で順序が失われるため元の順列を保ちます。

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
