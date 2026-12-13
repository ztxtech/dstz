# 用 JSON 保存和恢复证据

## 保存一次判断

假设要把两种天气的判断交给另一个程序。`dumps` 返回字符串，接收方用 `loads` 恢复证据。中文标签可以直接阅读。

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

每条记录只保存已经给出的焦元和有限浮点权重。零值、负值和大于 1 的权重原样保留，不补齐缺项，也不归一化。用作概率分配前，请按应用要求检查范围和总和。

## 写入文件后再读取

用 UTF-8 保存文本。下面的临时目录会在退出 `with` 时自动删除。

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

## 区分标量、集合、排列和图

版本 1 的 `records` 是 `[焦元, 权重]` 记录的数组。标量可以是字符串、整数或有限浮点数。数组表示有序元组，带 `set` 字段的对象表示集合，集合中的数组表示积框架的元组原子。`set` 和 `frozenset` 读回时统一为 `set`。图分别保存顶点 `vertices` 和有向边 `edges`，因此孤立点也能保留。带特征的图还保存 `features` 数组，每项是 `[顶点, 数值]`。三值整数和连续测量值可以一同读回。

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

读取时遇到未知版本、重复焦元、非有限数值或非法图会抛出 `ValueError`。字符串标签需要能编码成 UTF-8。手写 JSON 时，权重请用 `1.0` 这样的浮点数。格式细节见 [serialization](../api/serialization.md)。
