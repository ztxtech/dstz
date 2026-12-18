---
title: Pythonライブラリのドキュメントとチュートリアル
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ 証拠理論 {#dstz .dstz-title}

[![Python 3.9以降](assets/python.png)](guides/index.md)
[![PyPIのパッケージ](assets/package.png)](https://pypi.org/project/dstz/)
[![MITライセンス](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![GitHubのソース](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

気象観測所には、雨を支持する証拠が 0.42、雨でないことを支持する証拠が 0.18 あり、残りの 0.40 ではまだ両者を区別できません。この情報をどう保てばよいでしょうか。別の装置が逆の判断を示したとき、衝突はどう計算すればよいでしょうか。

[![雨に 0.42、雨か晴れのいずれかに 0.40、雨なしに 0.18 を割り当てた気象観測所](assets/weather.png){ .lesson-figure }](assets/weather.png)

[天気予報](guides/evidence.md)から始めて、DSTZ を使い Python で信念区間を計算し、[Dempster–Shafer 証拠結合規則](guides/tutorial/combination.md)を比較してから、結果を図にします。[ランダム順列集合とランダムグラフ集合](guides/tutorial/graphset.md)を使って順序と連結関係を保つことも、[証拠深層学習](guides/tutorial/deep.md)で予測の不確実性を推定することもできます。

体系的に学ぶには、[手を動かして学ぶ証拠理論](guides/tutorial/index.md)から始めてください。まず、どちらも降雨確率を 50% と報告する二つの記録がなぜ異なるのかを説明し、次に例を追って関数の実装まで読み進めます。最後に[配送実験](guides/tutorial/lab.md)で、判断を変える重複メッセージを見つけてください。

[証拠理論の手法ライブラリ](https://ztxtech.github.io/dstz/ja/)では、論文名や関数名からアルゴリズムを探し、原論文の図表、数式の導出、関数の実装を確認し、Python の例とテストをコピーできます。[証拠深層学習による分類](https://ztxtech.github.io/dstz/ja/#method/edl)から読み始め、[論文の系譜図](https://ztxtech.github.io/dstz/ja/#map/edl)で先行研究、後続研究、類似タグを選び、各方向の古典と最新論文を比較してみてください。[タグ別年表](https://ztxtech.github.io/dstz/ja/#map/all)をたどることも、[毎日更新される論文ライブラリ](https://ztxtech.github.io/dstz/ja/#papers)を検索することもできます。

| 入口 | ここで見られるもの |
| --- | --- |
| [チュートリアル](guides/tutorial/index.md) | 『手を動かして学ぶ証拠理論』の演習を進め、[研究の系譜](guides/tutorial/traditions.md)を整理し、[古典選集の 30 章](guides/tutorial/classics.md)と[テーマ別論文](guides/tutorial/papers.md)を参照する |
| [利用ドキュメント](guides/index.md) | インストールとクイックスタート、または[目的から関数を探す](guides/functions/index.md)で、入力の準備、オプションの選び方、出力の読み方を確認する |
| [API](api/index.md) | モジュール別に、関数のシグネチャ、引数、戻り値、例外、使用例を調べる |
| [開発ドキュメント](development/index.md) | コードの階層、バックエンドの拡張、アルゴリズムの出典、再現実験、テスト、ドキュメントの保守 |
