# 配列バックエンドを切り替える

[`dstz.math.backend` の API](../../../api/math/backend.md)

## 次の計算にどのライブラリを使うか確認する {#usage-dstz.math.backend.get_backend}

[`get_backend` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.get_backend)

配列の型が期待と異なるなら、計算が行われるコードブロックの中でバックエンドを照会できる。
例は `'numpy'` を返し、現在 NumPy を使っていることを示す。学習で PyTorch の勾配を保つ必要があるなら、
数値関数を呼ぶ前に `use_backend('torch')` で切り替える。

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## 1 つの計算だけバックエンドを切り替える {#usage-dstz.math.backend.use_backend}

[`use_backend` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.use_backend)

配列変換、モデル計算、損失計算を同じ `with` ブロックに入れる。例は `numpy` を出力し、
ブロック内で NumPy が使われることを示す。PyTorch テンソルを扱うときは `'torch'`、JAX 配列を扱うときは `'jax'` を渡す。
ブロックを出ると前の設定が復元され、すでに作った配列は元の型を保つ。

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## 複数のバックエンドに同じ配列演算を書く {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.array_namespace)

数値アルゴリズムを拡張するときは、`with` ブロックの中で `arrays` を通して現在のバックエンドの関数を呼ぶ。
例の `(1,)` は 1 要素だけのベクトルを作り、リストに変換すると `[1.0]` になる。
JAX を使うときは、倍精度を必要とする後続の演算もブロックの中に置く。

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## 入力データをモデルのあるデバイスへ置く {#usage-dstz.math.backend.as_array}

[`as_array` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.as_array)

リストから読んだ整数はそのまま渡せる。例の `[0, 1]` は倍精度の `[0.0, 1.0]` になる。
モデルが PyTorch の既定でないデバイスにあるときは `'torch'` に切り替え、`like=features` を渡して
新しい配列を特徴テンソルと同じデバイスに置く。

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## 変換規則用の固定基底行列を用意する {#usage-dstz.math.backend.constant}

[`constant` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.constant)

同じ長さの数値リストを行として渡す。例の外側には 1 行だけがあり、その行に 2 項目があるので、形は `(1, 2)` になる。
ここで得られるのは常に NumPy 配列である。モデルテンソルと一緒に計算するときは、`as_array` で現在のバックエンドへ変換する。

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## 証拠損失で対数ガンマ関数を計算する {#usage-dstz.math.backend.special_functions}

[`special_functions` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.special_functions)

分類または回帰の損失を書くときは、モデルと合うバックエンドを選んでから、そのモジュールの `gammaln` または `digamma` を取る。
例は `1.0` で自己確認する。ガンマ関数の値は 1 なので、その対数は `0.0` になる。
既定のバックエンドが SciPy がないと報告するなら、`dstz[edl]` をインストールする。

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## 対数を取る前に非正の数を調べる {#usage-dstz.math.backend.checked}

[`checked` · 仕組みと引数を見る](../../../api/math/backend.md#dstz.math.backend.checked)

入力自身から条件配列を作り、返り値を後続の計算へ渡す。例の唯一の値 `1.0` は 0 より大きいので、
元の値を保つ。即時実行で 0 に当たると指定のエラーを送出し、JAX のトレース中は結果の `NaN` を確認する。

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
