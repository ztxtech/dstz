"""验证 JSON 文本的稳定性与输入约束。"""

import json

import numpy as np
import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.serialization import dumps, loads


def test_round_trip() -> None:
    """检查混合焦元、稀疏权重、图方向和多次往返。

    Returns:
        None: 全部断言通过后结束。

    Examples:
        >>> test_round_trip()
    """
    graph = Graph(['甲', 2, '孤立'], [('甲', 2)])
    evidence = Evidence({
        Element('甲'): 0.0, Element({'甲'}): 0.2, Element(set()): -0.1,
        Element(()): 1.5, Element(('甲', 2)): 0.3, Element((2, '甲')): 0.4,
        Element({('甲', 2), (1.5, '乙')}): 0.7, Element(graph): 0.8,
        Element(Graph([])): 0.9, Element(2): 0.1, Element('2'): 0.5,
    })
    text = dumps(evidence)
    data = json.loads(text)
    assert data['version'] == 1 and '甲' in text
    assert [{'vertices': ['孤立', '甲', 2], 'edges': [['甲', 2]]}, 0.8] in data['records']
    assert dumps(Evidence(reversed(list(evidence.items())))) == text
    assert loads(text) == evidence
    assert dumps(loads(dumps(loads(text)))) == text
    assert loads(dumps(Evidence())) == Evidence()
    weighted = Evidence({Element(frozenset({'甲'})): np.float64(0.375)})
    assert loads(dumps(weighted)) == weighted
    weather = Evidence({Element('🌧'): 1.0})
    assert loads(dumps(weather).encode('utf-8').decode('utf-8')) == weather


def test_invalid_text() -> None:
    """拒绝错误版本、重复记录、非法图和无效数值。

    Returns:
        None: 全部断言通过后结束。

    Examples:
        >>> test_invalid_text()
    """
    for text in ('{', 'null', '{"version":true,"records":[]}',
                 '{"version":1,"version":1,"records":[]}', '{"version":2,"records":[]}'):
        with pytest.raises(ValueError):
            loads(text)
    for records in (
        '{}', '[[]]', '[[true,0.5]]', '[[null,0.5]]', '[[1,NaN]]', '[[1,true]]',
        r'[[{"set":["\ud800"]},1.0]]', '[[1,1]]',
        '[[1,1e999]]', '[[Infinity,0.0]]', '[[{"other":[]},0.0]]',
        '[[{"set":"ab"},1.0]]', '[[{"vertices":{},"edges":[]},1.0]]',
        '[[{"set":[1,2]},0.1],[{"set":[2,1]},0.2]]', '[[{"set":[1,1]},0.1]]',
        '[[{"vertices":[1],"edges":[[1,2]]},0.1]]',
        '[[{"vertices":[1],"edges":[[1,1]]},0.1]]',
        '[[{"vertices":[1,2],"edges":[[1,2],[1,2]]},0.1]]',
        '[[{"vertices":[1,2],"edges":["12"]},0.1]]',
    ):
        with pytest.raises(ValueError):
            loads('{"version":1,"records":' + records + '}')
    with pytest.raises(TypeError):
        loads(b'{}')


def test_invalid_evidence() -> None:
    """拒绝不支持的对象和非有限浮点数。

    Returns:
        None: 全部断言通过后结束。

    Examples:
        >>> test_invalid_evidence()
    """
    with pytest.raises(TypeError):
        dumps({})
    for value in (None, True, b'a', ['a']):
        with pytest.raises(TypeError):
            dumps(Evidence({Element(value): 1.0}))
    for label in ('\ud800', ('\ud83d\ude00',), Graph(['\udfff'])):
        with pytest.raises(ValueError):
            dumps(Evidence({Element(label): 1.0}))
    for number in (float('nan'), float('inf'), -float('inf')):
        with pytest.raises(ValueError):
            dumps(Evidence({Element('甲'): number}))
        with pytest.raises(ValueError):
            dumps(Evidence({Element({number}): 1.0}))
