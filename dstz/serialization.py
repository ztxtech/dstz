"""稀疏证据的版本化 JSON 文本。"""

import json
import math
from typing import Any

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph


def _label(value: Any, *, decoding: bool = False) -> Any:
    """校验标签，将 JSON 数组还原成可哈希的元组。

    Usage:
        恢复可用作字典键的组合标签

        从 JSON 读出由地区和编号构成的标签时，开启解码选项以接收数组。
        示例保留了甲和数字 2 的先后顺序，得到的元组可以直接放进集合。
        反向写出时应传元组并保留默认选项。

    Args:
        value (Any): UTF-8 可编码字符串、整数、有限浮点数或这些标签的嵌套序列。
            只接受内置类型，不接受布尔值。
        decoding (bool): True 时读取 JSON 数组，默认 False 只接受 Python 元组作为序列。

    Returns:
        Any: 原标量或按原顺序构造的元组。

    Raises:
        ValueError: 标签类型或数值无效。

    References:
        `dstz/serialization.py @ v0.0.8` 的版本 1 标签规则，供 `_encode` 和 `_members` 使用。

    Examples:
        >>> from dstz.serialization import _label
        >>> _label(['甲', 2], decoding=True)
        ('甲', 2)
    """
    if type(value) is str:
        value.encode('utf-8')
        return value
    if type(value) is int or (type(value) is float and math.isfinite(value)):
        return value
    if type(value) is (list if decoding else tuple):
        return tuple(_label(item, decoding=decoding) for item in value)
    raise ValueError('标签必须是字符串、整数、有限浮点数或元组')


def _encode(value: Any) -> Any:
    """编码焦元并对无序成员排序。

    Usage:
        检查无序焦元写入前的表示

        比较两次导出的记录时，可先检查集合如何转成带类型标记的对象。
        例中输入的两个数字出现在 set 字段下，按编码文本排成 1、2。
        多位数字的文本排序可能与数值排序不同。

    Args:
        value (Any): `_label` 支持的标量或元组，以及由合法标签组成的 `set`、
            `frozenset` 或 `Graph`。无序成员按 `json.dumps` 生成的文本排序。

    Returns:
        Any: 标量和元组保持原类型，集合转为含 `set` 的字典，图转为含
            `vertices`、`edges` 和可选的 `features` 的字典。

    Raises:
        TypeError: 不支持的焦元类型。
        ValueError: 标签类型或数值无效。

    References:
        `dstz/serialization.py @ v0.0.8` 的 `dumps` 记录格式与 Python `json.dumps`。

    Examples:
        >>> from dstz.serialization import _encode
        >>> _encode({2, 1})
        {'set': [1, 2]}
    """
    if type(value) in (set, frozenset):
        return {'set': sorted((_label(item) for item in value), key=json.dumps)}
    if type(value) is Graph:
        record = {
            'vertices': sorted((_label(node) for node in value.vertices), key=json.dumps),
            'edges': sorted((_label(edge) for edge in value.edges), key=json.dumps),
        }
        if value.features:
            record['features'] = sorted((_label(pair) for pair in value.features), key=json.dumps)
        return record
    if type(value) not in (str, int, float, tuple):
        raise TypeError('不支持的焦元类型')
    return _label(value)


def dumps(ev: Evidence) -> str:
    """将证据写成稳定的 JSON 文本，保留有限浮点权重，不归一化。

    带特征的图另存 `features` 键值对数组。普通图只保存顶点与边。

    Usage:
        将空分布保存为可读取的文本

        尚未收到观测时，可以先保存空分布，供下次读取后继续添加记录。
        例中版本号为 1，记录数组为空，说明没有写入任何焦元。
        保存到文件时用 UTF-8 写入返回的字符串。

    Args:
        ev (Evidence): 以 `Element` 为键的稀疏证据。焦元须符合 `_encode` 的类型约束。
            权重为有限浮点数，允许零、负值和大于 1 的值。

    Returns:
        str: 含版本号与焦元权重记录的 JSON 文本。

    Raises:
        TypeError: 证据、键、焦元或权重类型无效。
        ValueError: 标签无效或权重非有限。

    References:
        `docs/guides/serialization.md @ v0.0.8` 的版本 1 格式与 Python `json.dumps`。

    Examples:
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.serialization import dumps
        >>> dumps(Evidence())
        '{"version":1,"records":[]}'
    """
    if not isinstance(ev, Evidence):
        raise TypeError('需要 Evidence')
    records = []
    for element, mass in ev.items():
        if type(element) is not Element or not isinstance(mass, float):
            raise TypeError('记录需要 Element 和浮点权重')
        records.append([_encode(element.value), float(mass)])
    records.sort(key=json.dumps)
    return json.dumps({'version': 1, 'records': records}, ensure_ascii=False,
                      allow_nan=False, separators=(',', ':'))


def _object(pairs: list) -> dict:
    """在 JSON 解析时检查对象重名字段。

    Usage:
        在解析时识别重复的字段名

        检查外部 JSON 时，先让解析器保留原始字段对，避免同名字段被后一个值覆盖。
        例中版本字段只有一份，所以能还原成字典。
        若重复出现，即使两次都填 1 也会报错。

    Args:
        pairs (list): 保留重复项的键值对列表。

    Returns:
        dict: 字段唯一的对象。

    Raises:
        ValueError: 存在重名字段。

    References:
        Python `json.loads` 的 `object_pairs_hook`，见 `dstz/serialization.py @ v0.0.8` 的 `loads`。

    Examples:
        >>> from dstz.serialization import _object
        >>> _object([('version', 1)])
        {'version': 1}
    """
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('JSON 字段重复')
    return result


def _members(items: list) -> set:
    """解析无序成员并检查重复。

    Usage:
        把嵌套数组还原为集合成员

        读取积空间标签时，外层数组列出成员，内层数组表示一个组合标签。
        示例只还原出一个由 1 和 2 组成的元组。
        若希望表示两个独立原子，应将它们并排放在外层数组中。

    Args:
        items (list): 集合成员、顶点、边或顶点特征数组，允许为空。嵌套数组解码为元组，
            按 Python 集合相等规则检查重复。

    Returns:
        set: 已还原标签的集合。

    Raises:
        ValueError: 标签无效或成员重复。

    References:
        `dstz/serialization.py @ v0.0.8` 的 `loads` 与 `_label` 共同约定无序成员表示。

    Examples:
        >>> from dstz.serialization import _members
        >>> _members([[1, 2]])
        {(1, 2)}
    """
    members = {_label(item, decoding=True) for item in items}
    if len(members) != len(items):
        raise ValueError('成员重复')
    return members


def loads(text: str) -> Evidence:
    """从版本 1 的 JSON 文本恢复证据，集合统一恢复为 set。

    Usage:
        读取外部证据并核对单项权重

        收到证据文件后，先按 UTF-8 读取全文，再把文本交给解析器。
        示例按字符串标签甲查得 0.5，说明原权重得到保留。
        若要作为完整概率分配使用，还需核对缺少的另一半质量。

    Args:
        text (str): 仅含整数 `version`（必须为 1）和数组 `records` 的 JSON 对象文本。
            每条记录依次给出焦元和有限浮点权重，整数权重无效。焦元可为标签、
            排列数组、`set` 对象或带 `vertices`、`edges` 和可选 `features` 的图对象。

    Returns:
        Evidence: 保留显式零权重的独立证据对象。

    Raises:
        TypeError: 输入不是字符串。
        ValueError: 格式、版本、图或数值无效，或存在重复记录。

    References:
        `docs/guides/serialization.md @ v0.0.8` 的版本 1 格式与本包 `dumps`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.serialization import loads
        >>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
        0.5
    """
    if not isinstance(text, str):
        raise TypeError('需要 JSON 字符串')
    data = json.loads(text, object_pairs_hook=_object)
    if (not isinstance(data, dict) or data.keys() != {'version', 'records'}
            or type(data['version']) is not int or data['version'] != 1
            or not isinstance(data['records'], list)):
        raise ValueError('证据格式或版本无效')
    result = Evidence()
    for record in data['records']:
        if not isinstance(record, list) or len(record) != 2:
            raise ValueError('每条记录需要焦元和权重')
        value, mass = record
        if type(mass) is not float or not math.isfinite(mass):
            raise ValueError('权重必须是有限浮点数')
        if isinstance(value, dict) and not all(isinstance(items, list) for items in value.values()):
            raise ValueError('集合、顶点和边必须用数组表示')
        if isinstance(value, dict) and value.keys() == {'set'}:
            value = _members(value['set'])
        elif isinstance(value, dict) and value.keys() in (
                {'vertices', 'edges'}, {'vertices', 'edges', 'features'}):
            edges = _members(value['edges'])
            if any(not isinstance(edge, tuple) or len(edge) != 2 for edge in edges):
                raise ValueError('边必须是两个端点组成的数组')
            features = _members(value.get('features', []))
            if any(not isinstance(pair, tuple) or len(pair) != 2 or type(pair[1]) not in (int, float)
                   for pair in features):
                raise ValueError('图特征必须是顶点与数值组成的数组')
            value = Graph(_members(value['vertices']), edges, features=features)
        else:
            value = _label(value, decoding=True)
        element = Element(value)
        if element in result:
            raise ValueError('焦元重复')
        result[element] = mass
    return result
