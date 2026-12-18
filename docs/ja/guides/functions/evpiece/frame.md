# 枠組み間で変換する

[`dstz.evpiece.frame` の API](../../../api/evpiece/frame.md)

## 粗カテゴリの報告を細カテゴリのカタログに写す {#usage-dstz.evpiece.frame.refinement}

[`refinement` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

古い報告が大分類 a だけを与え、新しいカタログがそれを 1 と 2 に分けるとき、a にはこの二つの下位カテゴリからなるブロックを与える。
例では 1.0 がブロック全体に残り、二つのうち一方だけが成り立つと分かっている状態を表す。
後で細カテゴリの証拠と結合でき、二つの下位カテゴリに手動で 0.5 ずつ分ける必要はない。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## 細カテゴリの予測を大分類の証拠にまとめる {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

大分類の結果を報告するときは、細分化のときのカタログをそのまま使う。大分類をキー、下位カテゴリの集合を値と書く。
例では細カテゴリ 1 が既に a に属すると分かっているので、大分類 a は 1.0 を得る。
焦点要素が二つの大分類にまたがる場合、質量はその二つの大分類からなる集合に残る。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## 単変量の報告に未知のもう一次元を補う {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

単変量の報告を同時報告と結合したいときは、まずもう一方の次元のすべての可能な値を列挙し、列の順序を揃える。
例では既知の値 a が左側にあり、右側には 1 しかないので、組からなる単点集合が 1.0 を得る。
右側に他の値があるなら、それらもすべて全体集合に含める。可能な組全体が元の質量を共有する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## 二列の同時記録から一列の証拠を取り出す {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

同時記録では組を集合に入れ、保持したい列を指定する。
例では左列を保持するので、a を含む単点集合が 1.0 を得る。右列に興味があるなら座標 1 を選び、右列の値で結果を引く。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 変換の前に単点焦点要素の記法を統一する {#usage-dstz.evpiece.frame._transform}

[`_transform` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

スカラーと集合が混在するデータを扱うときは、まず集合コンストラクタを写像として使えばよい。
例ではスカラー 1 が 1 だけを含む集合になり、引いた質量は依然として 1.0 である。
独自の写像を使うときはすべてのキーを覆う必要があり、質量零の項目も写像の検査を通る。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### 細カテゴリがただ一つの所属先を持つか確認する {#usage-dstz.evpiece.frame._owners}

[`_owners` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

細カテゴリをまとめる前に、粗カテゴリごとに含まれる細カテゴリを列挙する。
例では逆引き表が細カテゴリ 1 を粗カテゴリ a に戻すので、その後の分類にそのまま使える。
二つの粗カテゴリがともに 1 を含むなら、粗化の前に分割を修正する。

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### 粗い焦点要素を展開したときにどの下位クラスが含まれるか確認する {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

細分化結果の漏れを調べるときは、a だけを含む焦点要素とそのブロックを外側の細分化関数に渡す。
例は True を返し、展開後の同じ集合に 1 と 2 の両方が含まれることを示す。
元の焦点要素に複数の大分類が含まれる場合、期待する結果は対応する全ブロックの和集合である。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### 複数行の射影で重複を正しく除けるか判断する {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · 仕組みと引数を見る](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

左列が同じで右列が異なる二行を外側の周辺化関数に渡し、左列を残す。
例は比較結果が True となり、二行を射影すると a だけが一つ残ることを示す。
二行はもともと同じ焦点要素に属するため、その焦点要素の質量は一度だけ数えるべきである。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
