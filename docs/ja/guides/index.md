---
title: DSTZ をインストールし、Python で二つの証拠を融合する
description: pip で DSTZ をインストールし、最初の証拠融合の例を実行します。必要に応じて、可視化、PyTorch による訓練、JAX の自動微分の拡張機能をインストールします。
---

# インストールとクイックスタート

解決したい問題がすでに決まっている場合は、[タスク別の使い方](functions/index.md)へ直接進めます。
たとえば、二つの機器がどれだけ食い違っているかを知りたいときは、まず[衝突の計算方法](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule)を見て、例から対応する API へ移動し、数式・引数・戻り値を確認してください。

## インストール

リリース済みの版は `python -m pip install dstz` でインストールできます。このガイドはリポジトリのソースと同期しています。新しい機能をすべて試すには、リポジトリのルートで現在の版をインストールしてください。

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

基本パッケージには Python 3.9 以上と NumPy が必要です。`plot`、`edl`、`torch` 拡張も Python 3.9 以上に対応しています。`jax` 拡張は JAX 0.8.1 以上をインストールし、Python 3.11 以上が必要です。すべてのチュートリアルを実行するには Python 3.12 を推奨します。拡張機能は必要に応じてインストールしてください。

| 用途 | 最低 Python | インストールコマンド |
| --- | --- | --- |
| 証拠の図を描いて書き出す | 3.9 | `python -m pip install -e '.[plot]'` |
| NumPy で特殊関数を含む損失を計算する | 3.9 | `python -m pip install -e '.[edl]'` |
| PyTorch で訓練し、6 ビューの MAT データを読み込む | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| JAX の配列と自動微分 | 3.11 | `python -m pip install -e '.[jax]'` |
| この欄のすべての例を実行する | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## 最初の融合

レーダーは雨に 0.6 の質量を与え、残りの 0.4 を二つの天候に残しました。地上局は雨でないことに 0.3 の質量で支持を与えています。まず、二つの予報にどれだけの衝突があるかを見ます。

[![レーダーと地上局の報告は四通りに重なる。雨と雨でないことは質量 0.18 で衝突する。](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

二つの情報源が独立であれば、Dempster の規則で空でない質量を `1 − 0.18` で割ります。融合後、雨を明確に支持する質量は 0.5122 です。雨を排除できていない場合も数えると、上界は 0.8537 になります。

## 例と対応させて API を読む

[二つの独立した報告の使い方](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule)から [`ds_rule` の API](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) へ進むと、先ほどの `forecast = ds_rule(radar, station)` を項目ごとに確認できます。

| 確認したいこと | 見る欄 | この呼び出しの読み方 |
| --- | --- | --- |
| なぜ引数は二つだけなのか？ | `Parameters` | `ev1` と `ev2` がそれぞれ `radar` と `station` を受け取ります。`curItem` は既定で `Element` を使って焦点要素を作るので省略できます。 |
| 結果はそのまま降雨確率として使えるか？ | `Returns` | `forecast` は新しい `Evidence` です。単一の焦点要素の質量は `forecast[rain]` で読み、ある事象の支持の範囲は `bel` と `pl` で確認します。 |
| なぜ分母は 0.82 なのか？ | 数式と `References` | 衝突質量 `K = 0.18` を `1 − K` に代入します。ここでは二つの入力の総質量がそれぞれ 1 です。 |
| 二つの機器が完全に相反する場合は？ | `Raises` | 完全に衝突するとき分母が 0 になり、`ds_rule` は `ValueError` を送出します。先に `conflict_mass` で衝突を確認できます。 |

自分のデータに置き換えるときは、まず `Examples` だけを実行して、プロンプトの下にある期待される出力と照合してから入力を置き換えてください。「使い方を見る」をクリックすると、同じ関数の操作の説明に戻ります。

## タスク別に続ける

数式がなぜこのように定義されているのかを知りたい場合は、[手を動かして学ぶ証拠理論](tutorial/index.md)を読んでください。[二つのメッセージをどう統合するか](tutorial/combination.md)では、上記の四つの質量の積がどこから来るかを見られます。続けて[衝突と情報源の依存](tutorial/conflict.md)で、同じ予報が二回転送された場合を試してみてください。

| やりたいこと | 例 |
| --- | --- |
| Bel・Pl・BetP を読み解き、衝突の扱いを比較し、区間を描く | [一つの予報から証拠を読む](evidence.md) |
| 交差表から要素ごとの積へ導き、複数の報告をまとめて統合する | [Smets の行列法と高速な統合](matrix.md) |
| 順序とつながりを表現し、配列ライブラリを切り替え、情報量を計算する | [集合・順列・グラフと数値バックエンド](structure.md) |
| 天候から路面状態を推論する、または次の時刻を予測する | [多変数推論と状態予測](network.md) |
| ネットワークの出力から証拠を構成し、分類・回帰・マルチビューモデルを訓練する | [証拠に基づく分類・回帰モデルの訓練](learning.md) |
| 集合・順列・グラフと明示的なゼロ質量を保存する | [JSON で証拠を保存・復元する](serialization.md) |
| 他のライブラリの衝突・割引・変換の規約に合わせる | [他の証拠ライブラリからの移行](coverage.md) |
| 論文の DOI を提出し、候補関数と数値例を見る | [論文アルゴリズムの再現を申請する](paper.md) |
