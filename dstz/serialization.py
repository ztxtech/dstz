"""稀疏证据的版本化 JSON 文本。"""

import json
import math
from typing import Any

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph


def _label(value: Any, *, decoding: bool = False) -> Any:
    """校验标签，将 JSON 数组还原成可哈希的元组。

    Args:
        value (Any): 字符串、整数、有限浮点数或嵌套数组。
        decoding (bool): True 时读取 JSON 数组，默认 False 只接受 Python 元组作为序列。

    Returns:
        Any: 原标量或按原顺序构造的元组。

    Raises:
        ValueError: 标签类型或数值无效。

    Examples:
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

    Args:
        value (Any): 原始焦元取值。

    Returns:
        Any: 可交给 JSON 编码器的取值。

    Raises:
        TypeError: 不支持的焦元类型。
        ValueError: 标签类型或数值无效。

    Examples:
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

    Args:
        ev (Evidence): 以 Element 为键的稀疏证据。字符串标签须可编码为 UTF-8。

    Returns:
        str: 含版本号与焦元权重记录的 JSON 文本。

    Raises:
        TypeError: 证据、键、焦元或权重类型无效。
        ValueError: 标签无效或权重非有限。

    Examples:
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

    Args:
        pairs (list): 保留重复项的键值对列表。

    Returns:
        dict: 字段唯一的对象。

    Raises:
        ValueError: 存在重名字段。

    Examples:
        >>> _object([('version', 1)])
        {'version': 1}
    """
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('JSON 字段重复')
    return result


def _members(items: list) -> set:
    """解析无序成员并检查重复。

    Args:
        items (list): 集合成员、顶点或边数组。

    Returns:
        set: 已还原标签的集合。

    Raises:
        ValueError: 标签无效或成员重复。

    Examples:
        >>> _members([[1, 2]])
        {(1, 2)}
    """
    members = {_label(item, decoding=True) for item in items}
    if len(members) != len(items):
        raise ValueError('成员重复')
    return members


def loads(text: str) -> Evidence:
    """从版本 1 的 JSON 文本恢复证据，集合统一恢复为 set。

    Args:
        text (str): 包含 version 和 records 的 JSON 文本。

    Returns:
        Evidence: 保留显式零权重的独立证据对象。

    Raises:
        TypeError: 输入不是字符串。
        ValueError: 格式、版本、图或数值无效，或存在重复记录。

    Examples:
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
