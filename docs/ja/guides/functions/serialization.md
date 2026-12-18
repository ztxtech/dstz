# 証拠を保存して読み込む

[`dstz.serialization` の API](../../api/serialization.md)

## 空の分布を読み取れるテキストとして保存する {#usage-dstz.serialization.dumps}

[`dumps` · 仕組みと引数を見る](../../api/serialization.md#dstz.serialization.dumps)

まだ観測を受け取っていないときは、空の分布を保存し、後で読み戻してから記録を追加できます。例ではバージョンが 1 で、記録配列が空なので、焦点要素が一つも書き込まれていないことを示します。ファイルに保存するときは、返された文字列を UTF-8 で書き込んでください。

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## 外部の証拠を読み込み、個別の重みを確認する {#usage-dstz.serialization.loads}

[`loads` · 仕組みと引数を見る](../../api/serialization.md#dstz.serialization.loads)

証拠ファイルを受け取ったら、まずファイル全体を UTF-8 で読み込み、そのテキストをパーサーへ渡します。例では文字列ラベル甲を参照して 0.5 を得ており、元の重みが保持されたことが分かります。完全な確率割当として使うには、不足している残り半分の質量も確認する必要があります。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 辞書のキーに使える複合ラベルを復元する {#usage-dstz.serialization._label}

[`_label` · 仕組みと引数を見る](../../api/serialization.md#dstz.serialization._label)

JSON から地域と番号で構成されるラベルを読み取るときは、復号オプションを有効にして配列を受け取ります。例では甲と数値 2 の順序を保ち、得られたタプルをそのまま集合に入れられます。逆に書き出すときはタプルを渡し、既定のオプションのままにします。

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### 書き出す前の無順序焦点要素の表現を確認する {#usage-dstz.serialization._encode}

[`_encode` · 仕組みと引数を見る](../../api/serialization.md#dstz.serialization._encode)

二つのエクスポート記録を比較するときは、まず集合が型タグ付きのオブジェクトへどう変換されるか確認します。例では入力した二つの数が `set` フィールドの下に現れ、符号化テキストの順で 1、2 に並びます。複数桁の数のテキスト順は数値順と異なる場合があります。

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### 解析時に重複するフィールド名を見つける {#usage-dstz.serialization._object}

[`_object` · 仕組みと引数を見る](../../api/serialization.md#dstz.serialization._object)

外部 JSON を確認するときは、まず元のキーと値の対をパーサーに保持させ、重複フィールドの後の値が前の値を上書きしないようにします。例では version フィールドが一度だけ現れるので辞書へ戻せます。同じフィールドが繰り返されると、どちらも 1 であってもエラーになります。

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### 入れ子配列を集合のメンバーへ戻す {#usage-dstz.serialization._members}

[`_members` · 仕組みと引数を見る](../../api/serialization.md#dstz.serialization._members)

積空間のラベルを読み込むときは、外側の配列がメンバーを列挙し、内側の各配列が一つの複合ラベルを表します。例では 1 と 2 からなるタプルを一つだけ復元します。二つの独立した原子を表すには、外側の配列に並べて置きます。

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
