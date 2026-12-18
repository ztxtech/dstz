# プロトタイプとの距離から質量を計算する

[`dstz.enn` の API](../../api/enn.md)

## 原型の意見が対立したときの全体集合質量を見る {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · 仕組みと引数を見る](../../api/enn.md#dstz.enn.prototype_masses)

まず標本と原型の特徴尺度を揃え、次に原型の行順に従って帰属度、信頼性、精度を入れる。
例では標本が最初の原型と一致するが信頼性は 0.5 しかないので、質量の半分が全体集合に残る。
同じく信頼できて別のクラスを支持する原型を加えると、二つのクラスと全体集合がそれぞれ約三分の一を占め、最後の項は二つのクラスをまだ区別できない質量を表す。

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
