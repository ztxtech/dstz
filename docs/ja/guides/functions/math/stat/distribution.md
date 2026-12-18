# 最大エントロピー分布を構成する

[`dstz.math.stat.distribution` の API](../../../../api/math/stat/distribution.md)

## 独自の事象規則で最大エントロピーの基準を構成する {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · 仕組みと引数を見る](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

まず原子空間を選び、次に事象が順序を区別するかを決める。例ではべき集合で 2 つの単一要素と
1 つの複合要素を生成し、候補事象は全部で 3 つである。2 つの単一要素はそれぞれ内部に
1 つの状態をもち、複合要素は 3 つもつので、質量は順に 0.2、0.2、0.6 になる。
内部状態の数え上げ範囲だけを制限したい場合は絞り込み関数を渡せるが、
候補事象は保持される。

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## 小規模な識別枠の Deng エントロピー上限を計算する {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · 仕組みと引数を見る](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

分布の Deng エントロピーが上限からどれだけ離れているか判断するには、同じ原子数で基準を
構成し、次に deng_entropy で基準のエントロピーを計算する。
原子が 2 つのとき、全体集合は 3 つの非空部分集合を含むので質量 0.6 を得て、
2 つの単一要素が残り 0.4 を分ける。原子数が 0 のときは空の写像を返すので、
比較の前に枠に選択可能なクラスがあるか確認する。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## 順序をもつ事象の最大エントロピー基準を用意する {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · 仕組みと引数を見る](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

順位付け結果の置換エントロピーを比較するときは、順位付けに参加できる原子の数に従って
基準分布を生成する。例では A が B より前の場合と B が A より前の場合がそれぞれ 0.4、
2 つの単一要素置換がそれぞれ 0.1 を占める。置換エントロピーを計算する前にタプル内の
順序を保持し、集合に変換すると逆順が統合される。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
