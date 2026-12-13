# 保存和读取证据

[`dstz.serialization` 的 API](../../api/serialization.md)

## 将空分布保存为可读取的文本 {#usage-dstz.serialization.dumps}

[`dumps` · 查看原理和参数](../../api/serialization.md#dstz.serialization.dumps)

尚未收到观测时，可以先保存空分布，供下次读取后继续添加记录。
例中版本号为 1，记录数组为空，说明没有写入任何焦元。
保存到文件时用 UTF-8 写入返回的字符串。

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## 读取外部证据并核对单项权重 {#usage-dstz.serialization.loads}

[`loads` · 查看原理和参数](../../api/serialization.md#dstz.serialization.loads)

收到证据文件后，先按 UTF-8 读取全文，再把文本交给解析器。
示例按字符串标签甲查得 0.5，说明原权重得到保留。
若要作为完整概率分配使用，还需核对缺少的另一半质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 恢复可用作字典键的组合标签 {#usage-dstz.serialization._label}

[`_label` · 查看原理和参数](../../api/serialization.md#dstz.serialization._label)

从 JSON 读出由地区和编号构成的标签时，开启解码选项以接收数组。
示例保留了甲和数字 2 的先后顺序，得到的元组可以直接放进集合。
反向写出时应传元组并保留默认选项。

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### 检查无序焦元写入前的表示 {#usage-dstz.serialization._encode}

[`_encode` · 查看原理和参数](../../api/serialization.md#dstz.serialization._encode)

比较两次导出的记录时，可先检查集合如何转成带类型标记的对象。
例中输入的两个数字出现在 set 字段下，按编码文本排成 1、2。
多位数字的文本排序可能与数值排序不同。

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### 在解析时识别重复的字段名 {#usage-dstz.serialization._object}

[`_object` · 查看原理和参数](../../api/serialization.md#dstz.serialization._object)

检查外部 JSON 时，先让解析器保留原始字段对，避免同名字段被后一个值覆盖。
例中版本字段只有一份，所以能还原成字典。
若重复出现，即使两次都填 1 也会报错。

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### 把嵌套数组还原为集合成员 {#usage-dstz.serialization._members}

[`_members` · 查看原理和参数](../../api/serialization.md#dstz.serialization._members)

读取积空间标签时，外层数组列出成员，内层数组表示一个组合标签。
示例只还原出一个由 1 和 2 组成的元组。
若希望表示两个独立原子，应将它们并排放在外层数组中。

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
