# 開発環境とワークフロー

リポジトリのルートで次のコマンドを実行する。基本テストに必要なのは NumPy と pytest だけである。三つのバックエンド、作図、ドキュメント、独立した参照ライブラリを合わせたテストには Python 3.12 を推奨する。

```bash
python -m pip install -e . pytest
python -m pytest
```

## 完全検証

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` は飛ばしたテストと理由を列挙する。基本パッケージだけを入れた場合、任意バックエンドと参照ライブラリのテストは飛ばされる。これらのモジュールに関わる変更を提出する前に、対応する依存を入れた環境で再実行する。

## 論文から研究ブランチを拡張する {#research-branches}

論文ライブラリに収録された文献を読むとき、再現依頼を処理するとき、または別の論文を調べるときは、まず論文が答える問いを一文で書き、[実践学習の研究ブランチ](../guides/tutorial/index.md#branches)と照合する。一つの原文から新しいブランチを作れる。古典選集、手法ライブラリ、既存 API は、関連内容を探す入口にすぎない。

位置を特定できる公式、アルゴリズム、命題を読んだら、そのたびに[原文の注記方法](documentation.md#paper-methods)に従って記録し、現在の実装と教程がどこまで覆えるか確認する。

たとえば既存の課程は、集合にどんな要素が入っているかを論じる。論文がさらに「同じ構成員の順序が支持にどう影響するか」と問えば、元の集合表現は問いに答えるための情報を落としてしまう。そこで[無作為順列集合](../guides/tutorial/ranking.md)を導入する必要がある。同じ表現の下で順序融合規則を変えれば、その節に比較実験を直接加えられる。

新しいブランチを確認したら、同じ更新の中で次の作業を終える。

1. 適切な単元に小節を加えるか、独立した説明が必要な方向には新しい単元を作る。新しい問い、主要な仮定、原文の出典を書き、再計算できる[比較演習](../guides/tutorial/papers.md#extend)を示す。純粋な理論作業は定義、命題、反例で説明でき、既存のインターフェースが足りなければまず手計算か基本的な Python で示す。
2. `docs/guides/tutorial/index.md` の研究ブランチ表に方向を加え、演習へ直接リンクする。`papers.md` に代表論文と対応する演習を挙げる。新しい単元を加えるときは、自学の順序と `mkgenerate/mkinfo.json` の `tutorial_navigation` も合わせて更新する。
3. [ドキュメント保守手順](documentation.md)に従ってナビゲーションを同期し、教程の例を実行して厳格なビルドを行い、読者がブランチ表と論文の項目のどちらからも演習を見つけられることを確認する。

## アルゴリズムを追加する

Issue から DOI を受け取ったら、まず[論文再現手順](paper.md)に従って原文、候補パッチ、隔離テストの結果を確認する。

1. まず最小の手計算例を書き、識別の枠、空集合の意味、質量が正規化されているかを明らかにする。衝突、境界、無効な入力のテストを加える。
2. [アーキテクチャと拡張](architecture.md)に従ってモジュールを選ぶ。焦点要素の演算と数値バックエンドを再利用し、既存の呼び出し方を保つ。
3. 関数ドキュメントに入力、戻り値、例外、例、公式の出典を書く。他のライブラリと照合するときは、バージョン、異なる約束、[実際に検証した範囲](validation.md)を記録する。
4. 使用ドキュメントで完全なタスクを示す。新しいモジュールやナビゲーションの変更は[ドキュメント保守手順](documentation.md)に従って同期し、生成差分を確認してから完全検証を実行する。

継続的インテグレーションの設定は `.github/workflows/ci.yml` にある。基本テストは Python 3.9、3.11、3.13 を対象とする。Python 3.9 で Ubuntu 24.04 を使うのは、`actions/setup-python` に Ubuntu 26.04 向けの x64 インストールパッケージがないためである。数値タスクは Python 3.12、ドキュメントタスクは 3.13 を使う。配布パッケージのビルドと PyPI への公開は別のワークフローを使う。
