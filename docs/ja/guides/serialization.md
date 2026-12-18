# JSON で証拠を保存し復元する

## 判断を一度保存する

天気についての二つの判断を別のプログラムへ渡すとしよう。`dumps` は文字列を返し、受け取る側は `loads` で証拠を復元する。中国語のラベルもそのまま読める。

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

各記録は、すでに与えられた焦点要素と有限の浮動小数点数重みだけを保存する。ゼロ、負、1 を超える重みはそのまま残し、欠けた項目の補完も正規化もしない。確率割当として使う前に、用途に応じて範囲と合計を確認せよ。

## ファイルへ書いてから読み戻す

テキストは UTF-8 で保存する。以下の一時ディレクトリは `with` を抜けるときに自動的に削除される。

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

## スカラー、集合、順列、グラフを見分ける

バージョン 1 の `records` は `[焦点要素, 重み]` の記録の配列である。スカラーは文字列、整数、有限の浮動小数点数になりうる。配列は順序付きタプルを表し、`set` フィールドを持つオブジェクトは集合を表し、集合の中の配列は積枠組みのタプル原子を表す。`set` と `frozenset` は読み戻すとどちらも `set` に統一される。グラフは頂点 `vertices` と有向辺 `edges` を別々に保存するので、孤立点も保たれる。特徴を持つグラフは `features` 配列も保存し、各項は `[頂点, 値]` である。三値整数と連続した測定値も一緒に読み戻せる。

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

読み込み時に未知のバージョン、重複する焦点要素、非有限の値、不正なグラフに出会うと `ValueError` を送出する。文字列ラベルは UTF-8 に符号化できる必要がある。手で JSON を書くときは、重みを `1.0` のような浮動小数点数にする。形式の詳細は [serialization](../api/serialization.md)を参照せよ。
