# アーキテクチャと拡張

## 一つの証拠が通るモジュール

二つの天気予報を例にする。`Element({"雨"})` が事象の意味を決め、`Evidence` がそれに与えられた質量を記録する。`ds_rule` は焦点要素の交わりを取り、質量の積を累積し、非空質量の和で正規化する。順列に変えるなら、どちらの順序を残すかは順列の交わりで決まる。質量を組み合わせる段階はなお再利用できる。

| 責務 | モジュール | 拡張時に保つ約束 |
| --- | --- | --- |
| 事象と分布 | [atom](../api/core/atom.md)、[distribution](../api/core/distribution.md) | キーの値が等価性を決める。辞書へ挿入した後にキーを変更しない。重みは浮動小数点数を使い、各アルゴリズムが正規化の要件を別に確認する |
| 焦点要素の構造 | [combination](../api/element/combination.md)、[permutation](../api/element/permutation.md)、[graph](../api/element/graph.md) | 集合、順列、グラフは空値と交わり演算が異なる。積の枠のタプル原子は集合の内側に置く |
| 証拠の演算 | [evpiece](../api/evpiece/index.md) | 単一値の二項演算は `combine_focals` を再利用する。衝突を残すか、正規化するか、再配分するかは規則が決める |
| 数値表現 | [transforms](../api/math/matrix/transforms.md)、[backend](../api/math/backend.md) | 配列の最終軸は同じ原子順で部分集合を符号化し、先頭の次元をバッチに使う。数値ライブラリの差はバックエンドに集める |
| 学習 | [EDL](../api/edl.md)、[ENN](../api/enn.md)、[ECM](../api/clustering.md) | カテゴリ証拠、単一クラスと全体集合の質量、完全な冪集合質量の三つの出力を区別する |
| 保存と作図 | [serialization](../api/serialization.md)、[visualization](../api/visualization.md) | JSON は焦点要素の型と重みを記録する。作図は必要時に Matplotlib を読み込む |

## 数値バックエンドを追加する方法

配列アルゴリズムは `dstz.math.backend` を通じて配列名前空間、倍精度変換、特殊関数を得る。現在のバックエンドは `ContextVar` に置かれ、`use_backend` を抜けると直前の選択へ戻る。コードブロック内で例外が出ても、外側の設定は有効なままである。

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

バックエンドを追加するときは `dstz/math/backend.py` で名前を登録し、同じモジュールでデバイス、精度、ブロードキャスト、特殊関数の差を扱う。共通演算子を使う上位アルゴリズムは変更しなくてよい。`tests/test_backend.py` はパッケージ内の数値ライブラリの読み込み位置、文脈の回復、疎な結果と配列結果の一致を確認する。新しいバックエンドには対応する勾配とバッチのテストも加える。

疎な `Evidence` は Python の浮動小数点数を保存する。`mass_vector` はそれを配列に符号化し、`from_mass_vector` と `edl.to_evidence` は単一の結果をオブジェクトへ戻す。訓練損失にはテンソルを直接使うべきで、オブジェクトへ戻すとその経路で逆伝播できない。

## 局所消去は衝突をどう保つか

[ネットワーク推論](../api/evpiece/network.md)は多変量焦点要素を許される割り当ての集合として表す。変数を消去するときは、まずその変数を含む因子を結合し、同じ名前の列がすべて等しいことを要求し、次にその列を削除して、射影が同じ焦点要素を統合する。変数は最初に現れた順に処理し、戻り値は問い合わせの順に並べる。

列が残らない独立成分にも二つの結果がある。`{()}` は両立する割り当てが存在することを示し、空集合は存在しないことを示す。成分を捨てると衝突を過小評価する。元の質量を求めるなら、結合は質量の積を使う。正規化を求めるなら、空集合は再び非空にはならないので、先に捨てられる。非空の経路は対数域で累積し、最後に最大の対数質量を引いてから指数を取る。これにより極小の両立質量をゼロと誤認しない。
