# 証拠分布を描画する

[`dstz.visualization` の API](../../api/visualization.md)

## 順位の向きとグラフ内の結線を確認する {#usage-dstz.visualization.plot_focals}

[`plot_focals` · 仕組みと引数を見る](../../api/visualization.md#dstz.visualization.plot_focals)

リポジトリのルートで `python -m pip install -e '.[plot]'` を実行して Matplotlib をインストールする。
順位の向きを見るときはタプルで前後関係を記録し、一般的な接続関係を見るときは別にグラフ証拠を使う。
例で唯一の正質量の順列は B から A へ向かうので、図にはサブプロットが一つだけできる。
返された図を画像として保存し、向きが元の記録と一致するか確認できる。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## 天気の判断について区間と意思決定確率を比べる {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · 仕組みと引数を見る](../../api/visualization.md#dstz.visualization.plot_evidence)

リポジトリのルートで `python -m pip install -e '.[plot]'` を実行して Matplotlib をインストールする。
雨と確定している質量と、当面晴れと雨を区別できない質量を分けて記録する。
例は上下二つのサブプロットを作り、下の図の三つのラベルは区間の下界、上界、ピグニスティック確率に対応する。
正の空集合質量を含む入力に替えると端点だけが二つ残るので、解釈の前にコンフリクトを確認する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_evidence
>>> ev = Evidence({Element('rain'): 0.6, Element({'dry', 'rain'}): 0.4})
>>> fig = plot_evidence(ev, title='Forecast')
>>> len(fig.axes)
2
>>> [line.get_label() for line in fig.axes[1].lines]
['Bel', 'Pl', 'BetP']
>>> conflict = Evidence({Element(set()): 0.2, Element('rain'): 0.8})
>>> [line.get_label() for line in plot_evidence(conflict).axes[1].lines]
['Bel', 'Pl']

```
