# 多変数間の関係から周辺分布を推定する

[`dstz.evpiece.network` の API](../../../api/evpiece/network.md)

## 天気と路面の関係から路面状態を推論する {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · 仕組みと引数を見る](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

天気と路面を列名の順に行に組み、区別できない複数行を同じ焦点要素に入れます。例では雨でも雪でも路面は濡れるので、路面だけを問い合わせると濡れに質量 1.0 が得られます。他の報告を加えた後に矛盾する割合を見たい場合は、正規化を無効にして空集合質量を確認してください。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 表を結合する前に変数の列名を確認する {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · 仕組みと引数を見る](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

関係表を読み込むときは、列名を元の順序のままタプルに入れ、まず重複名と空白だけの列を調べます。例では天気と路面状況が二つの有効な名前なので、戻り値は None で判定結果は True です。次に、実際のデータ行について列数と順序も確認してください。

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### 同じ関係に至る複数の経路を統合する {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · 仕組みと引数を見る](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

推論結果の総質量を調べるときは、まず表に通常の質量と自然対数質量のどちらが格納されているか確認してください。例では空の表に通常の経路を一つ書き込み、その後の読み取り結果は 0.5 です。対数モードに切り替えるなら、すべての経路を先に対数へ変換する必要があります。表の値をそのまま足しても総質量を表しません。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### 二つのセンサー報告の共通列を合わせる {#usage-dstz.evpiece.network._join}

[`_join` · 仕組みと引数を見る](../../../api/evpiece/network.md#dstz.evpiece.network._join)

二つの表で同じ物理量を一致させるには、同じ列名と同じ単位を使う必要があります。例では両側とも温度 30 だけを支持し、結合後も同じ一列、同じ一行、単位質量のままなので比較は True です。二つの列名が異なれば、結合は別の変数として扱います。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### 同名の列に一致する行がない原因を調べる {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · 仕組みと引数を見る](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

外側の結合関数に、温度列だけを含む二つの報告を渡し、衝突を見るために元の質量を保持します。例では一方が 30 だけ、他方が 31 だけなので、両方の記録を満たす行はなく、結果は空集合です。まず単位と測定精度を確認してから、二つの観測が本当に両立しないかを判断してください。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### 最後の列を消去した後の整合質量を確認する {#usage-dstz.evpiece.network._project}

[`_project` · 仕組みと引数を見る](../../../api/evpiece/network.md#dstz.evpiece.network._project)

ある変数群が問い合わせと無関係なときは、空のタプルを目標列として、その部分に整合する質量がどれだけ残るかを確認できます。例では温度 30 の行が射影後に空タプルになり、それを含む集合の質量は 1.0 のままです。一行を含む零列の表と、行をまったく含まない空の関係を区別してください。後者は衝突を表します。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
