"""离线验证学者快照的聚合、筛选、排序、校验与原子写盘。"""

from __future__ import annotations

import json
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit

import pytest

from scripts import scholars

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = ROOT / 'data' / 'scholars.json'


def _work(
    work_id: str,
    authors: list[tuple[str, str]],
    citations: int,
    year: int | None,
) -> dict:
    """构造原始 OpenAlex 形状的作品记录。

    Args:
        work_id: 作品短标识，例如 ``W1``。
        authors: ``(短 author ID, display_name)`` 列表。
        citations: 作品的 ``cited_by_count``。
        year: 作品的 ``publication_year``，可为 ``None``。

    Returns:
        dict: 带 OpenAlex 地址前缀的原始作品字典。

    Examples:
        >>> _work('W1', [('A1', 'Ada')], 3, 2020)['id']
        'https://openalex.org/W1'
    """
    return {
        'id': f'https://openalex.org/{work_id}',
        'authorships': [
            {
                'author': {
                    'id': f'https://openalex.org/{author_id}',
                    'display_name': name,
                }
            }
            for author_id, name in authors
        ],
        'cited_by_count': citations,
        'publication_year': year,
    }


def _record(
    author_id: str, name: str, works: int, citations: int, year: int = 2020
) -> dict:
    """构造聚合后的作者记录。

    Args:
        author_id: 短 OpenAlex author ID。
        name: 作者显示名。
        works: 去重作品数量。
        citations: 累计引用量。
        year: 最近发表年份，默认 2020。

    Returns:
        dict: 与 ``aggregate_works`` 输出结构一致的记录。

    Examples:
        >>> _record('A1', 'Ada', 2, 10)['works']
        2
    """
    return {
        'id': author_id,
        'name': name,
        'works': works,
        'citations': citations,
        'last_active_year': year,
    }


def test_name_sort_key_ignores_case_accents_and_whitespace() -> None:
    """姓名排序键忽略大小写、常见重音和多余空白。

    Returns:
        None: 断言排序键及非法输入处理。

    Examples:
        >>> test_name_sort_key_ignores_case_accents_and_whitespace()
    """
    assert scholars.name_sort_key('Émile Zola') == ('emile zola', 'Émile Zola')
    assert scholars.name_sort_key('émile   zola') == ('emile zola', 'émile   zola')
    assert scholars.name_sort_key('Ångström')[0] == 'angstrom'
    assert scholars.name_sort_key('Søren')[0] == 'soren'
    assert scholars.name_sort_key('Łukasz')[0] == 'lukasz'
    with pytest.raises(ValueError):
        scholars.name_sort_key('   ')


def test_aggregate_works_deduplicates_and_never_merges_names() -> None:
    """作品按 ID 去重，作者只按 ID 合并且同名作者保持独立。

    Returns:
        None: 核查作品数、引用量、最近年份和同名作者分离。

    Examples:
        >>> test_aggregate_works_deduplicates_and_never_merges_names()
    """
    works = [
        {
            'id': 'https://openalex.org/W1',
            'authorships': [
                {
                    'author': {
                        'id': 'https://openalex.org/A1',
                        'display_name': 'Alice',
                    }
                },
                {
                    'author': {
                        'id': 'https://openalex.org/A1',
                        'display_name': 'Alice',
                    }
                },
                {
                    'author': {
                        'id': 'https://openalex.org/A2',
                        'display_name': 'Alice',
                    }
                },
            ],
            'cited_by_count': 10,
            'publication_year': 2020,
        },
        _work('W2', [('A1', 'Alice'), ('A3', 'Bob')], 5, 2024),
        _work('W3', [('A1', 'A. Smith')], 0, None),
        _work('W1', [('A1', 'Alice')], 999, 2030),
    ]
    stats = scholars.aggregate_works(works)
    assert set(stats) == {'A1', 'A2', 'A3'}
    assert stats['A1'] == {
        'id': 'A1',
        'name': 'Alice',
        'works': 3,
        'citations': 15,
        'last_active_year': 2024,
    }
    assert stats['A2']['works'] == 1
    assert stats['A2']['citations'] == 10
    assert stats['A2']['name'] == 'Alice'
    assert stats['A3']['works'] == 1
    assert stats['A3']['citations'] == 5
    assert stats['A3']['last_active_year'] == 2024


def test_select_authors_union_and_selected_by_tags() -> None:
    """两套榜单取并集，重复入选者保留两个来源标记。

    Returns:
        None: 断言并集成员、标记与页面姓名顺序。

    Examples:
        >>> test_select_authors_union_and_selected_by_tags()
    """
    aggregated = {
        'A1': _record('A1', 'Ada', 3, 100),
        'A2': _record('A2', 'Bob', 1, 90),
        'A3': _record('A3', 'Cara', 4, 1),
        'A4': _record('A4', 'Dan', 1, 2),
    }
    authors = scholars.select_authors(aggregated, top_n=2)
    assert [author['id'] for author in authors] == ['A1', 'A2', 'A3']
    assert authors[0]['selected_by'] == ['citations', 'works']
    assert authors[1]['selected_by'] == ['citations']
    assert authors[2]['selected_by'] == ['works']
    assert authors[0]['profile_url'] == 'https://openalex.org/A1'


def test_select_authors_tie_break_rules_at_boundary() -> None:
    """边界同分依次按另一指标、显示名、原始名和 OpenAlex ID 排序。

    Returns:
        None: 验证引用量、发文量和姓名边界选择结果。

    Examples:
        >>> test_select_authors_tie_break_rules_at_boundary()
    """
    citation_tie = {
        'A1': _record('A1', 'Alice', 1, 10),
        'A2': _record('A2', 'Zara', 2, 10),
    }
    selected = scholars.select_authors(citation_tie, top_n=1)
    assert [author['id'] for author in selected] == ['A2']

    works_tie = {
        'A1': _record('A1', 'Alice', 2, 5),
        'A2': _record('A2', 'Zara', 2, 9),
    }
    selected = scholars.select_authors(works_tie, top_n=1)
    assert [author['id'] for author in selected] == ['A2']

    name_tie = {
        'A9': _record('A9', 'Member', 2, 5),
        'A1': _record('A1', 'Member', 2, 5),
    }
    selected = scholars.select_authors(name_tie, top_n=1)
    assert [author['id'] for author in selected] == ['A1']


def test_select_authors_name_order_and_stable_disambiguation() -> None:
    """页面姓名排序忽略重音和大小写，同键时用原始姓名与 ID 消歧。

    Returns:
        None: 断言输出作者顺序。

    Examples:
        >>> test_select_authors_name_order_and_stable_disambiguation()
    """
    aggregated = {
        'A1': _record('A1', 'Zed', 1, 1),
        'A2': _record('A2', 'Ábel', 1, 1),
        'A3': _record('A3', 'emile', 1, 1),
        'A4': _record('A4', 'Émile', 1, 1),
        'A5': _record('A5', 'Émile', 1, 1),
        'A6': _record('A6', 'Anna', 1, 1),
    }
    authors = scholars.select_authors(aggregated, top_n=10)
    assert [author['id'] for author in authors] == [
        'A2', 'A6', 'A3', 'A4', 'A5', 'A1',
    ]


def test_build_snapshot_fields_and_optional_metadata() -> None:
    """构建的快照包含必需字段，可选资料缺失时省略对应键。

    Returns:
        None: 断言元数据、作者字段、可选字段和校验结果。

    Examples:
        >>> test_build_snapshot_fields_and_optional_metadata()
    """
    works = [
        _work('W1', [('A1', 'Ada'), ('A2', 'Bob')], 7, 2021),
        _work('W2', [('A1', 'Ada')], 3, 2024),
    ]
    snapshot = scholars.build_snapshot(
        works,
        author_profiles={
            'A1': {
                'orcid': 'https://orcid.org/0000-0002-1825-0097',
                'affiliation': 'Example University',
            },
            'A2': {'orcid': 'invalid'},
        },
        retrieved_at='2026-12-19',
        top_n=1,
    )
    assert snapshot['metadata']['source'] == 'OpenAlex REST API'
    assert snapshot['metadata']['concept_id'] == 'C178011137'
    assert snapshot['metadata']['concept_name'] == scholars.CONCEPT_NAME
    assert snapshot['metadata']['concept_url'] == 'https://openalex.org/C178011137'
    assert snapshot['metadata']['retrieved_at'] == '2026-12-19'
    assert snapshot['metadata']['works_total'] == 2
    assert snapshot['metadata']['selection_rules']
    assert snapshot['metadata']['sort_rules']
    authors = snapshot['authors']
    assert len(authors) == 1
    author = authors[0]
    assert author['id'] == 'A1'
    assert author['name'] == 'Ada'
    assert author['works'] == 2
    assert author['citations'] == 10
    assert author['last_active_year'] == 2024
    assert author['orcid'] == 'https://orcid.org/0000-0002-1825-0097'
    assert author['affiliation'] == 'Example University'
    assert author['selected_by'] == ['citations', 'works']
    assert author['profile_url'] == 'https://openalex.org/A1'
    assert 'homepage' not in author
    scholars.validate_snapshot(snapshot, top_n=1)

    missing = scholars.build_snapshot(
        works, retrieved_at='2026-12-19', top_n=1
    )
    assert 'orcid' not in missing['authors'][0]
    assert 'affiliation' not in missing['authors'][0]


def test_fetch_works_paginates_and_checks_count() -> None:
    """分页请求覆盖所有页并核对总数与作品标识。

    Returns:
        None: 断言返回作品数量、顺序和总页数。

    Examples:
        >>> test_fetch_works_paginates_and_checks_count()
    """
    requested_pages: list[int] = []
    pages = {
        1: {
            'meta': {'count': 3, 'page': 1},
            'results': [
                _work('W1', [('A1', 'Ada')], 1, 2020),
                _work('W2', [('A2', 'Bob')], 2, 2021),
            ],
        },
        2: {
            'meta': {'count': 3, 'page': 2},
            'results': [_work('W3', [('A3', 'Cara')], 3, 2022)],
        },
    }

    def requester(url: str) -> dict:
        """按 URL 中的页码返回伪造响应。

        Args:
            url: 构造出的 OpenAlex works 请求地址。

        Returns:
            dict: 对应页码的伪造响应。

        Examples:
            >>> requester('https://example.test/?page=1')  # doctest: +SKIP
        """
        page = int(parse_qs(urlsplit(url).query)['page'][0])
        requested_pages.append(page)
        return pages[page]

    works, total = scholars.fetch_works('C178011137', per_page=2, requester=requester)
    assert total == 3
    assert requested_pages == [1, 2]
    assert [work['id'] for work in works] == ['W1', 'W2', 'W3']


@pytest.mark.parametrize('case', ['empty_page', 'duplicate', 'count_change', 'bad_meta'])
def test_fetch_works_rejects_incomplete_or_invalid_responses(case: str) -> None:
    """不完整分页、重复作品、总数变化和无效响应都会抛出异常。

    Args:
        case: 待模拟的异常响应类型。

    Returns:
        None: 断言异常被抛出。

    Examples:
        >>> test_fetch_works_rejects_incomplete_or_invalid_responses('empty_page')
    """
    work1 = _work('W1', [('A1', 'Ada')], 1, 2020)
    work2 = _work('W2', [('A2', 'Bob')], 2, 2021)

    def requester(url: str) -> dict:
        """按异常场景返回分页响应。

        Args:
            url: 构造出的 OpenAlex works 请求地址。

        Returns:
            dict: 第 1 或第 2 页的伪造响应。

        Examples:
            >>> requester('https://example.test/?page=1')  # doctest: +SKIP
        """
        page = int(parse_qs(urlsplit(url).query)['page'][0])
        if page == 1:
            if case == 'bad_meta':
                return {'results': [work1]}
            return {'meta': {'count': 2, 'page': 1}, 'results': [work1]}
        if case == 'empty_page':
            return {'meta': {'count': 2, 'page': 2}, 'results': []}
        if case == 'duplicate':
            return {'meta': {'count': 2, 'page': 2}, 'results': [work1]}
        return {'meta': {'count': 3, 'page': 2}, 'results': [work2]}

    with pytest.raises(ValueError):
        scholars.fetch_works('C178011137', per_page=1, requester=requester)


def test_fetch_works_rejects_invalid_work_fields() -> None:
    """作品字段类型无效时拒绝整个响应。

    Returns:
        None: 断言 ``cited_by_count`` 非整数触发异常。

    Examples:
        >>> test_fetch_works_rejects_invalid_work_fields()
    """
    bad_work = _work('W1', [('A1', 'Ada')], 1, 2020)
    bad_work['cited_by_count'] = '1'

    def requester(url: str) -> dict:
        """返回包含无效作品字段的单页响应。

        Args:
            url: 构造出的 OpenAlex works 请求地址。

        Returns:
            dict: 包含无效作品的响应。

        Examples:
            >>> requester('https://example.test/?page=1')  # doctest: +SKIP
        """
        return {'meta': {'count': 1, 'page': 1}, 'results': [bad_work]}

    with pytest.raises(ValueError):
        scholars.fetch_works('C178011137', per_page=200, requester=requester)


def test_request_json_retries_with_limit_and_skips_invalid_json() -> None:
    """瞬态 HTTP 错误按上限重试，无效 JSON 不重试。

    Returns:
        None: 验证重试次数、等待秒数和异常类型。

    Examples:
        >>> test_request_json_retries_with_limit_and_skips_invalid_json()
    """
    attempts: list[int] = []
    waits: list[float] = []

    def flaky_opener(url: str, timeout: float) -> bytes:
        """首次返回 503，之后返回有效 JSON。

        Args:
            url: 请求地址。
            timeout: 传入的超时秒数。

        Returns:
            bytes: 成功时的 JSON 字节。

        Raises:
            HTTPError: 第一次调用模拟 503 响应。

        Examples:
            >>> flaky_opener('https://example.test', 5)  # doctest: +SKIP
        """
        attempts.append(1)
        if len(attempts) == 1:
            headers = Message()
            headers['Retry-After'] = '7'
            raise HTTPError(url, 503, 'busy', headers, None)
        assert timeout == 5
        return b'{"ok": true}'

    result = scholars._request_json(
        'https://example.test',
        timeout=5,
        attempts=3,
        opener=flaky_opener,
        sleeper=waits.append,
    )
    assert result == {'ok': True}
    assert waits == [7]
    assert len(attempts) == 2

    always_attempts: list[int] = []
    always_waits: list[float] = []

    def failing_opener(url: str, timeout: float) -> bytes:
        """始终返回 503 以验证重试上限。

        Args:
            url: 请求地址。
            timeout: 传入的超时秒数。

        Returns:
            bytes: 不会返回内容。

        Raises:
            HTTPError: 每次调用都模拟 503 响应。

        Examples:
            >>> failing_opener('https://example.test', 5)  # doctest: +SKIP
        """
        always_attempts.append(1)
        raise HTTPError(url, 503, 'busy', Message(), None)

    with pytest.raises(ValueError):
        scholars._request_json(
            'https://example.test',
            timeout=5,
            attempts=3,
            opener=failing_opener,
            sleeper=always_waits.append,
        )
    assert len(always_attempts) == 3
    assert len(always_waits) == 2

    invalid_attempts: list[int] = []

    def invalid_opener(url: str, timeout: float) -> bytes:
        """返回无法解析的正文。

        Args:
            url: 请求地址。
            timeout: 传入的超时秒数。

        Returns:
            bytes: 非 JSON 字节。

        Examples:
            >>> invalid_opener('https://example.test', 5)
            b'not-json'
        """
        invalid_attempts.append(1)
        return b'not-json'

    with pytest.raises(ValueError):
        scholars._request_json(
            'https://example.test',
            attempts=3,
            opener=invalid_opener,
            sleeper=always_waits.append,
        )
    assert len(invalid_attempts) == 1


def test_refresh_does_not_overwrite_on_incomplete_pagination(tmp_path: Path) -> None:
    """分页不完整时保留原有快照内容。

    Args:
        tmp_path: pytest 提供的临时目录。

    Returns:
        None: 断言原文件字节不变。

    Examples:
        >>> test_refresh_does_not_overwrite_on_incomplete_pagination(tmp_path)
    """
    target = tmp_path / 'scholars.json'
    sentinel = '{"sentinel": true}\n'
    target.write_text(sentinel, encoding='utf-8')

    def works_requester(url: str) -> dict:
        """第一页声明两篇作品，但后续页为空。

        Args:
            url: 构造出的 OpenAlex works 请求地址。

        Returns:
            dict: 第 1 页有数据、第 2 页为空的响应。

        Examples:
            >>> works_requester('https://example.test/?page=1')  # doctest: +SKIP
        """
        page = int(parse_qs(urlsplit(url).query)['page'][0])
        if page == 1:
            return {
                'meta': {'count': 2, 'page': 1},
                'results': [_work('W1', [('A1', 'Ada')], 3, 2020)],
            }
        return {'meta': {'count': 2, 'page': 2}, 'results': []}

    def author_requester(url: str) -> dict:
        """作者资料请求不应在分页失败后发生。

        Args:
            url: 构造出的 OpenAlex authors 请求地址。

        Returns:
            dict: 不会返回内容。

        Raises:
            AssertionError: 一旦被调用说明流程顺序错误。

        Examples:
            >>> author_requester('https://example.test')  # doctest: +SKIP
        """
        raise AssertionError('分页失败后不应请求作者资料。')

    with pytest.raises(ValueError):
        scholars.refresh_snapshot(
            target,
            works_requester=works_requester,
            author_requester=author_requester,
            retrieved_at='2026-12-19',
        )
    assert target.read_text(encoding='utf-8') == sentinel


@pytest.mark.parametrize('stage', ['works', 'authors'])
def test_refresh_does_not_overwrite_on_invalid_response(
    tmp_path: Path, stage: str
) -> None:
    """无效响应在写盘前失败，不覆盖现有快照。

    Args:
        tmp_path: pytest 提供的临时目录。
        stage: 模拟无效响应的阶段，``'works'`` 或 ``'authors'``。

    Returns:
        None: 断言原文件保持原样。

    Examples:
        >>> test_refresh_does_not_overwrite_on_invalid_response(tmp_path, 'works')
    """
    target = tmp_path / 'scholars.json'
    sentinel = '{"sentinel": true}\n'
    target.write_text(sentinel, encoding='utf-8')

    def works_requester(url: str) -> dict:
        """按阶段返回无效 works 响应或有效单页响应。

        Args:
            url: 构造出的 OpenAlex works 请求地址。

        Returns:
            dict: 包含无效结构或一篇有效作品的响应。

        Examples:
            >>> works_requester('https://example.test/?page=1')  # doctest: +SKIP
        """
        if stage == 'works':
            return {'meta': {'count': 1, 'page': 1}, 'results': 'bad'}
        return {
            'meta': {'count': 1, 'page': 1},
            'results': [_work('W1', [('A1', 'Ada')], 3, 2020)],
        }

    def author_requester(url: str) -> dict:
        """仅在作者阶段返回无效结构。

        Args:
            url: 构造出的 OpenAlex authors 请求地址。

        Returns:
            dict: 缺少有效 results 的响应。

        Examples:
            >>> author_requester('https://example.test')  # doctest: +SKIP
        """
        return {'results': 'bad'}

    with pytest.raises(ValueError):
        scholars.refresh_snapshot(
            target,
            works_requester=works_requester,
            author_requester=author_requester,
            retrieved_at='2026-12-19',
        )
    assert target.read_text(encoding='utf-8') == sentinel


def test_refresh_writes_valid_snapshot_with_mocked_responses(tmp_path: Path) -> None:
    """完整模拟响应下刷新会写入通过校验的快照并清理临时文件。

    Args:
        tmp_path: pytest 提供的临时目录。

    Returns:
        None: 断言写入内容、可选字段和目录文件列表。

    Examples:
        >>> test_refresh_writes_valid_snapshot_with_mocked_responses(tmp_path)
    """
    target = tmp_path / 'scholars.json'
    works = [
        _work('W1', [('A1', 'Ada'), ('A2', 'Bob')], 10, 2020),
        _work('W2', [('A1', 'Ada')], 5, 2022),
    ]

    def works_requester(url: str) -> dict:
        """返回包含两篇作品的单页响应。

        Args:
            url: 构造出的 OpenAlex works 请求地址。

        Returns:
            dict: 伪造的 works 响应。

        Examples:
            >>> works_requester('https://example.test/?page=1')  # doctest: +SKIP
        """
        return {'meta': {'count': 2, 'page': 1}, 'results': works}

    def author_requester(url: str) -> dict:
        """返回入选作者的 ORCID 与机构。

        Args:
            url: 构造出的 OpenAlex authors 请求地址。

        Returns:
            dict: 伪造的 authors 响应。

        Examples:
            >>> author_requester('https://example.test')  # doctest: +SKIP
        """
        return {
            'results': [{
                'id': 'https://openalex.org/A1',
                'display_name': 'Ada',
                'orcid': 'https://orcid.org/0000-0002-1825-0097',
                'last_known_institutions': [{'display_name': 'Example University'}],
            }]
        }

    snapshot = scholars.refresh_snapshot(
        target,
        works_requester=works_requester,
        author_requester=author_requester,
        retrieved_at='2026-12-19',
        top_n=1,
    )
    assert target.exists()
    assert sorted(path.name for path in tmp_path.iterdir()) == ['scholars.json']
    loaded = json.loads(target.read_text(encoding='utf-8'))
    assert loaded == snapshot
    scholars.validate_snapshot(loaded, top_n=1)
    assert [author['id'] for author in loaded['authors']] == ['A1']
    assert loaded['authors'][0]['orcid'] == 'https://orcid.org/0000-0002-1825-0097'
    assert loaded['authors'][0]['affiliation'] == 'Example University'


def test_snapshot_structure_and_page_fields() -> None:
    """现有快照满足结构、数量、排序和页面字段要求。

    Returns:
        None: 断言快照元数据、作者字段、榜单标记数量和排序。

    Examples:
        >>> test_snapshot_structure_and_page_fields()
    """
    snapshot = scholars.check_snapshot(SNAPSHOT_PATH)
    metadata = snapshot['metadata']
    assert metadata['source'] == 'OpenAlex REST API'
    assert metadata['concept_id'] == 'C178011137'
    assert metadata['concept_name'] == scholars.CONCEPT_NAME
    assert metadata['concept_url'] == 'https://openalex.org/C178011137'
    assert metadata['retrieved_at']
    assert metadata['selection_rules']
    assert metadata['sort_rules']
    assert isinstance(metadata['works_total'], int)
    assert metadata['works_total'] > 0
    authors = snapshot['authors']
    assert 50 <= len(authors) <= 100
    top_n = metadata['top_n']
    assert top_n == 50
    assert sum('citations' in author['selected_by'] for author in authors) == 50
    assert sum('works' in author['selected_by'] for author in authors) == 50
    ids = [author['id'] for author in authors]
    assert len(ids) == len(set(ids))
    keys = [
        (*scholars.name_sort_key(author['name']), author['id'])
        for author in authors
    ]
    assert keys == sorted(keys)
    for author in authors:
        assert author['id'].startswith('A')
        assert author['name']
        assert isinstance(author['works'], int) and author['works'] >= 1
        assert isinstance(author['citations'], int) and author['citations'] >= 0
        assert author['profile_url'] == f'https://openalex.org/{author["id"]}'
        assert author['selected_by']
        assert set(author['selected_by']) <= {'citations', 'works'}
        if 'orcid' in author:
            assert author['orcid'].startswith('https://orcid.org/')
        if 'affiliation' in author:
            assert author['affiliation']
        if 'last_active_year' in author:
            assert isinstance(author['last_active_year'], int)
    assert scholars.main(['--check', '--path', str(SNAPSHOT_PATH)]) == 0
