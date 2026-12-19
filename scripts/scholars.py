"""从 OpenAlex 抓取概念范围内的作品，汇总并维护 DSTZ 学者快照。"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import sys
import tempfile
import time
import unicodedata
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any, Callable, Optional
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = ROOT / 'data' / 'scholars.json'

API_BASE = 'https://api.openalex.org'
CONCEPT_ID = 'C178011137'
CONCEPT_NAME = 'Dempster–Shafer theory'
CONCEPT_URL = f'https://openalex.org/{CONCEPT_ID}'

TOP_N = 50
PER_PAGE = 200
AUTHOR_BATCH_SIZE = 50
TIMEOUT = 20
MAX_ATTEMPTS = 3
MAX_RESPONSE_BYTES = 32 * 1024 * 1024
MAX_PAGES = 1000
RETRY_STATUS = frozenset({429, 500, 502, 503, 504})

_WORK_ID = re.compile(r'(?:https?://openalex\.org/)?(W[0-9]+)')
_AUTHOR_ID = re.compile(r'(?:https?://openalex\.org/)?(A[0-9]+)')
_CONCEPT_PATTERN = re.compile(r'C[0-9]+')
_ORCID_PATTERN = re.compile(
    r'https://orcid\.org/[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]'
)
_DATE_PATTERN = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')
_ACCENT_MAP = str.maketrans({
    'ø': 'o', 'ł': 'l', 'đ': 'd', 'ð': 'd', 'þ': 'th',
    'æ': 'ae', 'œ': 'oe', 'ı': 'i',
})
_SELECTED_BY = frozenset({'citations', 'works'})


def name_sort_key(name: str) -> tuple[str, str]:
    """生成忽略大小写和常见重音符号的姓名排序键。

    Args:
        name: 作者显示名，保留原始大小写和重音符号。

    Returns:
        tuple[str, str]: 第一个元素是去除重音并折叠大小写、空白后的名称，
            第二个元素是用于稳定消歧的原始名称。

    Raises:
        ValueError: ``name`` 不是非空字符串。

    Examples:
        >>> name_sort_key('Émile Zola')
        ('emile zola', 'Émile Zola')
        >>> name_sort_key('émile zola')
        ('emile zola', 'émile zola')
    """
    if not isinstance(name, str) or not name.strip():
        raise ValueError('作者姓名必须是非空字符串。')
    decomposed = unicodedata.normalize('NFKD', name)
    without_marks = ''.join(
        char for char in decomposed if not unicodedata.combining(char)
    )
    folded = ' '.join(without_marks.casefold().translate(_ACCENT_MAP).split())
    return folded, name


def _short_id(raw: Any, prefix: str) -> str:
    """把 OpenAlex 地址或短标识规范化为短标识。

    Args:
        raw: 可能带有 ``https://openalex.org/`` 前缀的标识字符串。
        prefix: 实体类型前缀，仅支持 ``W`` 或 ``A``。

    Returns:
        str: 形如 ``W123`` 或 ``A123`` 的短标识。

    Raises:
        ValueError: 标识缺失、类型错误或不属于指定实体类型。

    Examples:
        >>> _short_id('https://openalex.org/A5072431554', 'A')
        'A5072431554'
    """
    pattern = _WORK_ID if prefix == 'W' else _AUTHOR_ID
    if not isinstance(raw, str):
        raise ValueError(f'缺少有效的 OpenAlex {prefix} 标识。')
    match = pattern.fullmatch(raw.strip())
    if match is None:
        raise ValueError(f'无效的 OpenAlex {prefix} 标识：{raw!r}')
    return match.group(1)


def _normalize_work(work: Any) -> dict[str, Any]:
    """校验并提取单篇作品参与聚合所需的字段。

    Args:
        work: OpenAlex works 接口返回的作品字典，或已规范化的作品字典。

    Returns:
        dict[str, Any]: 包含 ``id``、``authorships``、``cited_by_count`` 和
            ``publication_year`` 的规范化作品；作者列表每项包含 ``id`` 与
            ``display_name``。

    Raises:
        ValueError: 作品缺少必要字段、引用量或年份类型错误、作者列表结构无效。

    Examples:
        >>> _normalize_work({
        ...     'id': 'https://openalex.org/W1',
        ...     'authorships': [{
        ...         'author': {
        ...             'id': 'https://openalex.org/A1',
        ...             'display_name': 'Ada Lovelace',
        ...         }
        ...     }],
        ...     'cited_by_count': 7,
        ...     'publication_year': 1843,
        ... })['id']
        'W1'
    """
    if not isinstance(work, dict):
        raise ValueError('作品记录必须是对象。')
    work_id = _short_id(work.get('id'), 'W')
    citations = work.get('cited_by_count')
    if not isinstance(citations, int) or isinstance(citations, bool) or citations < 0:
        raise ValueError(f'作品 {work_id} 的 cited_by_count 无效。')
    year = work.get('publication_year')
    if year is not None and (
        not isinstance(year, int) or isinstance(year, bool) or year < 1000 or year > 3000
    ):
        raise ValueError(f'作品 {work_id} 的 publication_year 无效。')
    raw_authorships = work.get('authorships')
    if not isinstance(raw_authorships, list):
        raise ValueError(f'作品 {work_id} 的 authorships 不是数组。')
    authorships: list[dict[str, str]] = []
    for entry in raw_authorships:
        if not isinstance(entry, dict):
            raise ValueError(f'作品 {work_id} 包含无效的作者条目。')
        author = entry.get('author', entry)
        if not isinstance(author, dict):
            raise ValueError(f'作品 {work_id} 的作者字段无效。')
        try:
            author_id = _short_id(author.get('id'), 'A')
        except ValueError:
            continue
        display_name = author.get('display_name')
        if not isinstance(display_name, str) or not display_name.strip():
            continue
        authorships.append({'id': author_id, 'display_name': display_name.strip()})
    return {
        'id': work_id,
        'authorships': authorships,
        'cited_by_count': citations,
        'publication_year': year,
    }


def aggregate_works(works: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """按 OpenAlex author ID 聚合概念范围内的作品指标。

    作品按 OpenAlex work ID 去重；同一作品内重复出现的同一作者只计一次。
    作者身份只按 OpenAlex author ID 合并，不按姓名猜测合并。作者显示名取
    出现次数最多的非空值，同频时按姓名排序键和原始名称确定。

    Args:
        works: OpenAlex 作品字典列表。

    Returns:
        dict[str, dict[str, Any]]: 以短 OpenAlex author ID 为键的字典，每项包含
            ``id``、``name``、``works``（去重作品数）、``citations``
            （这些作品的 ``cited_by_count`` 之和）和 ``last_active_year``
            （最近发表年份，缺失时为 ``None``）。

    Raises:
        ValueError: 任一作品记录结构无效。

    Examples:
        >>> stats = aggregate_works([{
        ...     'id': 'W1',
        ...     'authorships': [{
        ...         'author': {'id': 'A1', 'display_name': 'Ada Lovelace'},
        ...     }],
        ...     'cited_by_count': 3,
        ...     'publication_year': 1843,
        ... }])
        >>> stats['A1']['works'], stats['A1']['citations']
        (1, 3)
    """
    records: dict[str, dict[str, Any]] = {}
    seen_works: set[str] = set()
    for raw_work in works:
        work = _normalize_work(raw_work)
        work_id = work['id']
        if work_id in seen_works:
            continue
        seen_works.add(work_id)
        seen_authors: set[str] = set()
        for author in work['authorships']:
            author_id = author['id']
            if author_id in seen_authors:
                continue
            seen_authors.add(author_id)
            record = records.get(author_id)
            if record is None:
                record = {
                    'id': author_id,
                    'work_ids': set(), 'citations': 0,
                    'last_active_year': None, 'names': Counter(),
                }
                records[author_id] = record
            record['work_ids'].add(work_id)
            record['citations'] += work['cited_by_count']
            year = work['publication_year']
            if year is not None and (
                record['last_active_year'] is None or year > record['last_active_year']
            ):
                record['last_active_year'] = year
            record['names'][author['display_name']] += 1
    aggregated: dict[str, dict[str, Any]] = {}
    for author_id in sorted(records):
        record = records[author_id]
        name = min(
            record['names'].items(),
            key=lambda item: (-item[1], name_sort_key(item[0]), item[0]),
        )[0]
        aggregated[author_id] = {
            'id': author_id,
            'name': name,
            'works': len(record['work_ids']),
            'citations': record['citations'],
            'last_active_year': record['last_active_year'],
        }
    return aggregated


def _rank_key(record: dict[str, Any], metric: str) -> tuple[Any, ...]:
    """构造按指定指标降序排列、并按固定规则消歧的排序键。

    Args:
        record: 聚合后的作者记录，包含 ``citations``、``works``、``name`` 和 ``id``。
        metric: 主排序指标，仅支持 ``'citations'`` 或 ``'works'``。

    Returns:
        tuple[Any, ...]: 供 ``sorted`` 使用的排序键；同分时依次比较另一指标、归一化
            显示名、原始显示名和 OpenAlex ID。

    Raises:
        ValueError: ``metric`` 不是受支持的指标。

    Examples:
        >>> record = {'id': 'A1', 'name': 'Ada', 'works': 2, 'citations': 5}
        >>> _rank_key(record, 'citations')[:2]
        (-5, -2)
        >>> _rank_key(record, 'works')[:2]
        (-2, -5)
    """
    if metric not in _SELECTED_BY:
        raise ValueError(f'不支持的排序指标：{metric!r}')
    folded, raw_name = name_sort_key(record['name'])
    primary, secondary = (
        (record['citations'], record['works'])
        if metric == 'citations'
        else (record['works'], record['citations'])
    )
    return (-primary, -secondary, folded, raw_name, record['id'])


def select_authors(
    aggregated: dict[str, dict[str, Any]], *, top_n: int = TOP_N
) -> list[dict[str, Any]]:
    """分别按累计引用量和作品数取前若干名，合并后按姓名排序。

    Args:
        aggregated: ``aggregate_works`` 返回的作者指标字典。
        top_n: 每个榜单选取的作者数量，默认为 50，必须为正整数。

    Returns:
        list[dict[str, Any]]: 两套榜单的并集，按页面姓名顺序（忽略大小写和重音）排序；
            每项在聚合字段之外包含 ``selected_by`` 列表，取值来自
            ``'citations'`` 和 ``'works'``。

    Raises:
        ValueError: ``top_n`` 不是正整数，或聚合记录缺少必要字段。

    Examples:
        >>> authors = select_authors({
        ...     'A1': {'id': 'A1', 'name': 'Ada', 'works': 1, 'citations': 9,
        ...            'last_active_year': 1843},
        ... }, top_n=1)
        >>> authors[0]['selected_by']
        ['citations', 'works']
    """
    if not isinstance(top_n, int) or isinstance(top_n, bool) or top_n < 1:
        raise ValueError('top_n 必须是正整数。')
    citation_ids = {
        record['id']
        for record in sorted(
            aggregated.values(), key=lambda record: _rank_key(record, 'citations')
        )[:top_n]
    }
    works_ids = {
        record['id']
        for record in sorted(
            aggregated.values(), key=lambda record: _rank_key(record, 'works')
        )[:top_n]
    }
    selected: list[dict[str, Any]] = []
    for record in aggregated.values():
        selected_by = [
            metric for metric in ('citations', 'works') if record['id'] in (
                citation_ids if metric == 'citations' else works_ids
            )
        ]
        if not selected_by:
            continue
        item = {
            'id': record['id'],
            'name': record['name'],
            'works': record['works'],
            'citations': record['citations'],
            'profile_url': f'https://openalex.org/{record["id"]}',
            'selected_by': selected_by,
        }
        if record.get('last_active_year') is not None:
            item['last_active_year'] = record['last_active_year']
        selected.append(item)
    selected.sort(key=lambda item: (*name_sort_key(item['name']), item['id']))
    return selected


def _decode_json_object(payload: bytes) -> dict[str, Any]:
    """把响应字节解码为 JSON 对象。

    Args:
        payload: UTF-8 编码的响应正文。

    Returns:
        dict[str, Any]: 解码得到的 JSON 对象。

    Raises:
        ValueError: 正文不是 UTF-8、不是合法 JSON 或顶层不是对象。

    Examples:
        >>> _decode_json_object(b'{"meta": {"count": 0}}')
        {'meta': {'count': 0}}
    """
    try:
        data = json.loads(payload.decode('utf-8'))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError('OpenAlex 返回了无法解析的 JSON 响应。') from exc
    if not isinstance(data, dict):
        raise ValueError('OpenAlex 响应的顶层必须是 JSON 对象。')
    return data


def _retry_delay(error: HTTPError, attempt: int) -> int:
    """根据 Retry-After 或指数退避计算下一次重试的等待秒数。

    Args:
        error: 触发重试的 HTTP 响应异常。
        attempt: 从 0 开始的当前尝试序号。

    Returns:
        int: 0 至 60 秒之间的等待秒数，默认按指数退避且最多 8 秒。

    Examples:
        >>> from email.message import Message
        >>> err = HTTPError('https://example.test', 503, 'busy', Message(), None)
        >>> _retry_delay(err, 0)
        1
    """
    headers = getattr(error, 'headers', None)
    value = headers.get('Retry-After') if headers is not None else None
    if isinstance(value, str) and value.strip().isdigit():
        delay = int(value.strip())
        if delay <= 60:
            return delay
    return min(2 ** attempt, 8)


def _open_url(url: str, timeout: float) -> bytes:
    """发起单次 HTTPS GET 请求并读取有大小上限的响应正文。

    当环境变量 ``OPENALEX_API_KEY`` 非空时以 Bearer 令牌发送，密钥不会写入
    错误信息或快照。

    Args:
        url: 完整的 OpenAlex API 地址。
        timeout: 连接与读取的总超时秒数。

    Returns:
        bytes: 响应正文，最大 32 MiB。

    Raises:
        HTTPError: 服务端返回非 2xx 状态码。
        URLError, OSError: 网络连接或超时错误。
        ValueError: 响应状态或长度不符合要求。

    Examples:
        >>> _open_url('https://api.openalex.org/concepts/C178011137', 20)  # doctest: +SKIP
        b'{"id": ...}'
    """
    headers = {
        'Accept': 'application/json',
        'User-Agent': 'dstz-scholars/0.0.8',
    }
    token = os.environ.get('OPENALEX_API_KEY', '').strip()
    if token:
        headers['Authorization'] = f'Bearer {token}'
    request = Request(url, headers=headers)
    with urlopen(request, timeout=timeout) as response:
        status = getattr(response, 'status', None)
        if status != 200:
            raise ValueError(f'OpenAlex 返回了非 200 状态码：{status!r}')
        headers = getattr(response, 'headers', None)
        length = headers.get('Content-Length') if headers is not None else None
        if length is not None:
            try:
                declared = int(length)
            except (TypeError, ValueError):
                declared = None
            if declared is not None and declared > MAX_RESPONSE_BYTES:
                raise ValueError('OpenAlex 响应超过大小上限。')
        body = response.read(MAX_RESPONSE_BYTES + 1)
    if len(body) > MAX_RESPONSE_BYTES:
        raise ValueError('OpenAlex 响应超过大小上限。')
    return body


def _request_json(
    url: str,
    *,
    timeout: float = TIMEOUT,
    attempts: int = MAX_ATTEMPTS,
    opener: Optional[Callable[[str, float], bytes]] = None,
    sleeper: Optional[Callable[[float], None]] = None,
) -> dict[str, Any]:
    """带明确超时和有限重试的 OpenAlex JSON 请求。

    仅对 429、5xx 和瞬时网络错误重试，最多尝试 ``attempts`` 次；无效 JSON
    不重试。等待时间由 ``_retry_delay`` 或指数退避给出。

    Args:
        url: 完整的 OpenAlex API 地址。
        timeout: 单次请求的超时秒数，默认为 20。
        attempts: 最大尝试次数，默认为 3。
        opener: 可替换的请求函数，接收 ``(url, timeout)`` 并返回正文字节。
        sleeper: 可替换的等待函数，默认使用 ``time.sleep``。

    Returns:
        dict[str, Any]: 解析后的 JSON 对象。

    Raises:
        ValueError: 参数无效、多次重试后仍失败或响应解析失败。

    Examples:
        >>> payload = _request_json(  # doctest: +SKIP
        ...     f'{API_BASE}/concepts/{CONCEPT_ID}')
    """
    if not isinstance(attempts, int) or isinstance(attempts, bool) or attempts < 1:
        raise ValueError('attempts 必须是正整数。')
    if timeout <= 0:
        raise ValueError('timeout 必须大于 0。')
    read = _open_url if opener is None else opener
    wait = time.sleep if sleeper is None else sleeper
    last_error: Optional[BaseException] = None
    for attempt in range(attempts):
        try:
            return _decode_json_object(read(url, timeout))
        except HTTPError as exc:
            last_error = exc
            if exc.code not in RETRY_STATUS or attempt == attempts - 1:
                raise ValueError(
                    f'OpenAlex 请求失败（HTTP {exc.code}）：{url}'
                ) from exc
            wait(_retry_delay(exc, attempt))
        except (URLError, TimeoutError, OSError, http.client.HTTPException) as exc:
            last_error = exc
            if attempt == attempts - 1:
                raise ValueError(f'OpenAlex 请求失败（网络错误）：{url}') from exc
            wait(min(2 ** attempt, 8))
        except ValueError:
            raise
    raise ValueError(f'OpenAlex 请求失败：{url}') from last_error


def _works_url(concept_id: str, page: int, per_page: int) -> str:
    """构造 OpenAlex works 分页查询地址。

    Args:
        concept_id: OpenAlex 概念短标识，例如 ``C178011137``。
        page: 从 1 开始的页码。
        per_page: 每页返回的作品数量。

    Returns:
        str: 带过滤、页码和字段选择的完整 HTTPS 地址。

    Raises:
        ValueError: 概念标识、页码或每页数量无效。

    Examples:
        >>> url = _works_url('C178011137', 1, 200)
        >>> 'filter=concepts.id%3AC178011137' in url
        True
        >>> 'page=1' in url
        True
    """
    if not isinstance(concept_id, str) or _CONCEPT_PATTERN.fullmatch(concept_id) is None:
        raise ValueError(f'无效的 OpenAlex 概念标识：{concept_id!r}')
    if not isinstance(page, int) or isinstance(page, bool) or page < 1:
        raise ValueError('page 必须是正整数。')
    if not isinstance(per_page, int) or isinstance(per_page, bool) or not 1 <= per_page <= 200:
        raise ValueError('per_page 必须是 1 至 200 的整数。')
    query = urlencode({
        'filter': f'concepts.id:{concept_id}',
        'per-page': str(per_page),
        'page': str(page),
        'select': 'id,authorships,cited_by_count,publication_year',
    })
    return f'{API_BASE}/works?{query}'


def fetch_works(
    concept_id: str = CONCEPT_ID,
    *,
    per_page: int = PER_PAGE,
    requester: Optional[Callable[[str], dict[str, Any]]] = None,
) -> tuple[list[dict[str, Any]], int]:
    """分页获取概念下的全部作品并检查分页完整性。

    使用页码分页计算总页数；第一页确定 ``meta.count`` 后，后续页面必须
    保持相同总数。抓取结束时实际去重作品数必须等于报告总数。

    Args:
        concept_id: OpenAlex 概念短标识，默认为 ``C178011137``。
        per_page: 每页作品数量，默认 200，最大 200。
        requester: 可替换的 JSON 请求函数，默认使用带超时和重试的
            ``_request_json``。

    Returns:
        tuple[list[dict[str, Any]], int]: 规范化后的去重作品列表和 API 报告的匹配总数。

    Raises:
        ValueError: 响应结构无效、总数变化、出现重复作品、返回数量与页码
            不符，或抓取结束时作品数与报告总数不一致。

    Examples:
        >>> fetch_works(requester=lambda url: {
        ...     'meta': {'count': 0, 'page': 1}, 'results': []})
        ([], 0)
    """
    if per_page < 1 or per_page > 200:
        raise ValueError('per_page 必须是 1 至 200 的整数。')
    request = (
        (lambda url: _request_json(url))
        if requester is None
        else requester
    )
    works: list[dict[str, Any]] = []
    seen_works: set[str] = set()
    total: Optional[int] = None
    total_pages = 0
    page = 1
    while True:
        data = request(_works_url(concept_id, page, per_page))
        if not isinstance(data, dict):
            raise ValueError('OpenAlex works 响应必须是对象。')
        meta = data.get('meta')
        results = data.get('results')
        if not isinstance(meta, dict) or not isinstance(results, list):
            raise ValueError('OpenAlex works 响应缺少有效的 meta 或 results。')
        count = meta.get('count')
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            raise ValueError('OpenAlex works 响应的 meta.count 无效。')
        declared_page = meta.get('page')
        if declared_page is not None and declared_page != page:
            raise ValueError('OpenAlex works 响应页码与请求不一致。')
        if total is None:
            total = count
            total_pages = (total + per_page - 1) // per_page
            if total_pages > MAX_PAGES:
                raise ValueError('OpenAlex 分页超过安全上限，已中止。')
        elif count != total:
            raise ValueError('抓取过程中 OpenAlex 报告的作品总数发生变化。')
        if len(results) > per_page:
            raise ValueError('OpenAlex works 响应超过了请求的每页数量。')
        if not results and page < total_pages:
            raise ValueError(f'OpenAlex 分页第 {page} 页为空，无法完成全部抓取。')
        for raw_work in results:
            work = _normalize_work(raw_work)
            if work['id'] in seen_works:
                raise ValueError(f'OpenAlex 分页返回重复作品：{work["id"]}')
            seen_works.add(work['id'])
            works.append(work)
            if len(works) > total:
                raise ValueError('OpenAlex 返回的作品数量超过报告总数。')
        if page >= total_pages:
            break
        page += 1
    if total is None:
        raise ValueError('OpenAlex works 响应缺少总数。')
    if len(works) != total:
        raise ValueError(
            f'OpenAlex 分页不完整：报告 {total} 篇，实际获取 {len(works)} 篇。'
        )
    return works, total


def _authors_url(author_ids: list[str]) -> str:
    """构造批量查询作者资料的 OpenAlex 地址。

    Args:
        author_ids: 短 OpenAlex author ID 列表，长度 1 至 50。

    Returns:
        str: 带 ``ids.openalex`` 过滤条件的完整 HTTPS 地址。

    Raises:
        ValueError: 作者数量超出范围或包含无效标识。

    Examples:
        >>> 'ids.openalex%3AA1' in _authors_url(['A1'])
        True
    """
    if not author_ids or len(author_ids) > AUTHOR_BATCH_SIZE:
        raise ValueError('作者批量查询数量必须在 1 至 50 之间。')
    for author_id in author_ids:
        if _AUTHOR_ID.fullmatch(author_id) is None:
            raise ValueError(f'无效的 OpenAlex 作者标识：{author_id!r}')
    query = urlencode({
        'filter': 'ids.openalex:' + '|'.join(author_ids),
        'per-page': str(len(author_ids)),
        'select': 'id,display_name,orcid,last_known_institutions',
    })
    return f'{API_BASE}/authors?{query}'


def fetch_author_profiles(
    author_ids: list[str],
    *,
    requester: Optional[Callable[[str], dict[str, Any]]] = None,
) -> dict[str, dict[str, str]]:
    """批量获取入选作者的 ORCID 与当前机构。

    OpenAlex 作者对象不提供作者主页地址，因此这里只读取 ORCID 和
    ``last_known_institutions``。缺失或格式无效的字段直接省略，不做推断。

    Args:
        author_ids: 需要补充资料的短 OpenAlex author ID 列表。
        requester: 可替换的 JSON 请求函数，默认使用带超时和重试的
            ``_request_json``。

    Returns:
        dict[str, dict[str, str]]: 以短 author ID 为键的资料字典，仅包含
            实际取得的 ``orcid`` 和 ``affiliation`` 字段。

    Raises:
        ValueError: 响应结构无效或作者标识无效。

    Examples:
        >>> profiles = fetch_author_profiles(
        ...     ['A1'],
        ...     requester=lambda url: {'results': [{
        ...         'id': 'https://openalex.org/A1',
        ...         'orcid': 'https://orcid.org/0000-0002-1825-0097',
        ...         'last_known_institutions': [{'display_name': 'Example Univ'}],
        ...     }]},
        ... )
        >>> profiles['A1']
        {'orcid': 'https://orcid.org/0000-0002-1825-0097', 'affiliation': 'Example Univ'}
    """
    request = (
        (lambda url: _request_json(url))
        if requester is None
        else requester
    )
    profiles: dict[str, dict[str, str]] = {}
    unique_ids = []
    for author_id in author_ids:
        if _AUTHOR_ID.fullmatch(author_id) is None:
            raise ValueError(f'无效的 OpenAlex 作者标识：{author_id!r}')
        if author_id not in unique_ids:
            unique_ids.append(author_id)
    for start in range(0, len(unique_ids), AUTHOR_BATCH_SIZE):
        batch = unique_ids[start:start + AUTHOR_BATCH_SIZE]
        data = request(_authors_url(batch))
        results = data.get('results') if isinstance(data, dict) else None
        if not isinstance(results, list):
            raise ValueError('OpenAlex authors 响应缺少有效的 results。')
        for item in results:
            if not isinstance(item, dict):
                raise ValueError('OpenAlex authors 响应包含无效的作者记录。')
            try:
                author_id = _short_id(item.get('id'), 'A')
            except ValueError:
                continue
            profile: dict[str, str] = {}
            orcid = item.get('orcid')
            if isinstance(orcid, str) and _ORCID_PATTERN.fullmatch(orcid):
                profile['orcid'] = orcid
            institutions = item.get('last_known_institutions')
            if isinstance(institutions, list):
                for institution in institutions:
                    if not isinstance(institution, dict):
                        continue
                    name = institution.get('display_name')
                    if isinstance(name, str) and name.strip():
                        profile['affiliation'] = name.strip()
                        break
            if profile:
                profiles[author_id] = profile
    return profiles


def _validate_iso_date(value: Any) -> str:
    """校验并返回 ISO 日期字符串。

    Args:
        value: 形如 ``YYYY-MM-DD`` 的日期字符串。

    Returns:
        str: 原样返回通过校验的日期字符串。

    Raises:
        ValueError: 格式不是 ISO 日期或日期不存在。

    Examples:
        >>> _validate_iso_date('2026-12-19')
        '2026-12-19'
    """
    if not isinstance(value, str) or _DATE_PATTERN.fullmatch(value) is None:
        raise ValueError('retrieved_at 必须是 ISO 日期（YYYY-MM-DD）。')
    try:
        date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError('retrieved_at 不是有效日期。') from exc
    return value


def build_snapshot(
    works: list[dict[str, Any]],
    *,
    author_profiles: Optional[dict[str, dict[str, str]]] = None,
    retrieved_at: Optional[str] = None,
    concept_id: str = CONCEPT_ID,
    concept_name: str = CONCEPT_NAME,
    top_n: int = TOP_N,
) -> dict[str, Any]:
    """由作品列表、作者补充资料和检索日期构建完整快照。

    Args:
        works: OpenAlex 作品字典列表。
        author_profiles: 以短 author ID 为键的可选资料，包含 ``orcid`` 或
            ``affiliation``；缺失字段直接省略。
        retrieved_at: ISO 日期字符串；默认取当天日期。
        concept_id: OpenAlex 概念短标识，默认为 ``C178011137``。
        concept_name: 概念显示名称，默认为 OpenAlex 概念名称。
        top_n: 两套榜单各取前多少名，默认 50。

    Returns:
        dict[str, Any]: 包含 ``metadata`` 和按姓名排序的 ``authors`` 的快照对象。

    Raises:
        ValueError: 输入作品无效、没有可用作者、作者资料格式错误或日期无效。

    Examples:
        >>> snapshot = build_snapshot(
        ...     [{
        ...         'id': 'W1',
        ...         'authorships': [{
        ...             'author': {'id': 'A1', 'display_name': 'Ada Lovelace'},
        ...         }],
        ...         'cited_by_count': 3,
        ...         'publication_year': 1843,
        ...     }],
        ...     retrieved_at='2026-12-19',
        ...     top_n=1,
        ... )
        >>> snapshot['authors'][0]['name']
        'Ada Lovelace'
    """
    if _CONCEPT_PATTERN.fullmatch(concept_id) is None:
        raise ValueError(f'无效的 OpenAlex 概念标识：{concept_id!r}')
    if not isinstance(concept_name, str) or not concept_name.strip():
        raise ValueError('concept_name 必须是非空字符串。')
    if not isinstance(top_n, int) or isinstance(top_n, bool) or top_n < 1:
        raise ValueError('top_n 必须是正整数。')
    day = date.today().isoformat() if retrieved_at is None else _validate_iso_date(retrieved_at)
    normalized_works = [_normalize_work(work) for work in works]
    work_ids = {work['id'] for work in normalized_works}
    aggregated = aggregate_works(normalized_works)
    if not aggregated:
        raise ValueError('概念范围内没有可用作者。')
    authors = select_authors(aggregated, top_n=top_n)
    profiles = author_profiles or {}
    if not isinstance(profiles, dict):
        raise ValueError('author_profiles 必须是字典。')
    for author in authors:
        profile = profiles.get(author['id'])
        if profile is None:
            continue
        if not isinstance(profile, dict):
            raise ValueError(f'作者 {author["id"]} 的补充资料格式无效。')
        orcid = profile.get('orcid')
        if isinstance(orcid, str) and _ORCID_PATTERN.fullmatch(orcid):
            author['orcid'] = orcid
        affiliation = profile.get('affiliation')
        if isinstance(affiliation, str) and affiliation.strip():
            author['affiliation'] = affiliation.strip()
    metadata = {
        'source': 'OpenAlex REST API',
        'concept_id': concept_id,
        'concept_name': concept_name.strip(),
        'concept_url': f'https://openalex.org/{concept_id}',
        'retrieved_at': day,
        'selection_rules': (
            f'在概念范围内按 OpenAlex author ID 聚合去重作品；分别按累计引用量'
            f'和去重作品数降序取前 {top_n} 名，同分时依次比较另一指标、'
            '作者显示名和 OpenAlex ID，最后取并集。'
        ),
        'sort_rules': (
            '按 OpenAlex display_name 做 A 到 Z 的字典序排列，忽略大小写和'
            '常见重音符号，再以原始姓名和 OpenAlex ID 稳定消歧。'
        ),
        'top_n': top_n,
        'works_total': len(work_ids),
    }
    return {'metadata': metadata, 'authors': authors}


def validate_snapshot(snapshot: Any, *, top_n: int = TOP_N) -> None:
    """校验学者快照的结构、数量、排序和字段取值。

    Args:
        snapshot: 待校验的快照对象。
        top_n: 期望的每套榜单人数，默认为 50；若 ``metadata.top_n`` 存在则
            必须与之一致。

    Returns:
        None: 校验通过时不返回内容。

    Raises:
        ValueError: 快照缺少字段、数量不一致、作者未按规则排序、标识重复
            或字段类型无效。

    Examples:
        >>> validate_snapshot(build_snapshot(
        ...     [{
        ...         'id': 'W1',
        ...         'authorships': [{
        ...             'author': {'id': 'A1', 'display_name': 'Ada Lovelace'},
        ...         }],
        ...         'cited_by_count': 3,
        ...         'publication_year': 1843,
        ...     }],
        ...     retrieved_at='2026-12-19',
        ...     top_n=1,
        ... ), top_n=1)
    """
    if not isinstance(snapshot, dict):
        raise ValueError('快照顶层必须是 JSON 对象。')
    metadata = snapshot.get('metadata')
    authors = snapshot.get('authors')
    if not isinstance(metadata, dict):
        raise ValueError('快照缺少 metadata 对象。')
    if not isinstance(authors, list) or not authors:
        raise ValueError('快照 authors 必须是非空数组。')
    required_metadata = (
        'source', 'concept_id', 'concept_name', 'concept_url',
        'retrieved_at', 'selection_rules', 'sort_rules',
    )
    for key in required_metadata:
        value = metadata.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f'metadata.{key} 必须是非空字符串。')
    concept_id = metadata['concept_id']
    if _CONCEPT_PATTERN.fullmatch(concept_id) is None:
        raise ValueError('metadata.concept_id 格式无效。')
    if metadata['concept_url'] != f'https://openalex.org/{concept_id}':
        raise ValueError('metadata.concept_url 与 concept_id 不一致。')
    _validate_iso_date(metadata['retrieved_at'])
    if not isinstance(top_n, int) or isinstance(top_n, bool) or top_n < 1:
        raise ValueError('top_n 必须是正整数。')
    declared_top_n = metadata.get('top_n', top_n)
    if (
        not isinstance(declared_top_n, int) or isinstance(declared_top_n, bool)
        or declared_top_n != top_n
    ):
        raise ValueError('metadata.top_n 与校验参数不一致。')
    works_total = metadata.get('works_total')
    if works_total is not None and (
        not isinstance(works_total, int) or isinstance(works_total, bool)
        or works_total < 1
    ):
        raise ValueError('metadata.works_total 必须是正整数。')
    if len(authors) > 2 * top_n:
        raise ValueError('快照作者数量超过两套榜单并集上限。')
    required_author = ('id', 'name', 'works', 'citations', 'profile_url', 'selected_by')
    seen_ids: set[str] = set()
    sort_keys: list[tuple[Any, ...]] = []
    citation_count = 0
    works_count = 0
    for index, author in enumerate(authors):
        if not isinstance(author, dict):
            raise ValueError(f'authors[{index}] 必须是对象。')
        for key in required_author:
            if key not in author:
                raise ValueError(f'authors[{index}] 缺少字段 {key}。')
        author_id = author['id']
        if not isinstance(author_id, str) or _AUTHOR_ID.fullmatch(author_id) is None:
            raise ValueError(f'authors[{index}].id 格式无效。')
        if author_id in seen_ids:
            raise ValueError(f'作者标识重复：{author_id}')
        seen_ids.add(author_id)
        name = author['name']
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f'authors[{index}].name 必须是非空字符串。')
        works_value = author['works']
        if (
            not isinstance(works_value, int) or isinstance(works_value, bool)
            or works_value < 1
        ):
            raise ValueError(f'authors[{index}].works 必须是正整数。')
        citations_value = author['citations']
        if (
            not isinstance(citations_value, int) or isinstance(citations_value, bool)
            or citations_value < 0
        ):
            raise ValueError(f'authors[{index}].citations 必须是非负整数。')
        if author['profile_url'] != f'https://openalex.org/{author_id}':
            raise ValueError(f'authors[{index}].profile_url 与 id 不一致。')
        selected_by = author['selected_by']
        if (
            not isinstance(selected_by, list) or not selected_by
            or any(tag not in _SELECTED_BY for tag in selected_by)
            or len(set(selected_by)) != len(selected_by)
        ):
            raise ValueError(f'authors[{index}].selected_by 无效。')
        if 'citations' in selected_by:
            citation_count += 1
        if 'works' in selected_by:
            works_count += 1
        if 'orcid' in author:
            orcid = author['orcid']
            if not isinstance(orcid, str) or _ORCID_PATTERN.fullmatch(orcid) is None:
                raise ValueError(f'authors[{index}].orcid 格式无效。')
        if 'affiliation' in author:
            affiliation = author['affiliation']
            if not isinstance(affiliation, str) or not affiliation.strip():
                raise ValueError(f'authors[{index}].affiliation 必须是非空字符串。')
        if 'last_active_year' in author:
            year = author['last_active_year']
            if (
                not isinstance(year, int) or isinstance(year, bool)
                or year < 1000 or year > 3000
            ):
                raise ValueError(f'authors[{index}].last_active_year 无效。')
        sort_keys.append((*name_sort_key(name), author_id))
    if sort_keys != sorted(sort_keys):
        raise ValueError('authors 未按姓名排序规则排列。')
    expected_tag_count = min(top_n, len(authors))
    if citation_count != expected_tag_count or works_count != expected_tag_count:
        raise ValueError('selected_by 标记数量与榜单人数不一致。')


def write_snapshot(snapshot: dict[str, Any], path: Path = SNAPSHOT_PATH) -> None:
    """校验快照并以原子替换方式写入 JSON 文件。

    Args:
        snapshot: 要写入的完整快照对象。
        path: 目标文件路径，默认为 ``data/scholars.json``。

    Returns:
        None: 成功写入后不返回内容。

    Raises:
        ValueError: 快照未通过结构校验。
        OSError: 目录创建、临时文件写入或替换失败。

    Examples:
        >>> write_snapshot(snapshot, Path('data/scholars.json'))  # doctest: +SKIP
    """
    metadata = snapshot.get('metadata') if isinstance(snapshot, dict) else None
    declared_top_n = metadata.get('top_n', TOP_N) if isinstance(metadata, dict) else TOP_N
    if (
        not isinstance(declared_top_n, int) or isinstance(declared_top_n, bool)
        or declared_top_n < 1
    ):
        raise ValueError('metadata.top_n 必须是正整数。')
    validate_snapshot(snapshot, top_n=declared_top_n)
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n'
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f'.{target.name}.', suffix='.tmp', dir=str(target.parent)
    )
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary_name, 0o644)
        os.replace(temporary_name, target)
    except BaseException:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise


def refresh_snapshot(
    path: Path = SNAPSHOT_PATH,
    *,
    works_requester: Optional[Callable[[str], dict[str, Any]]] = None,
    author_requester: Optional[Callable[[str], dict[str, Any]]] = None,
    retrieved_at: Optional[str] = None,
    concept_id: str = CONCEPT_ID,
    concept_name: str = CONCEPT_NAME,
    top_n: int = TOP_N,
) -> dict[str, Any]:
    """从 OpenAlex 完整抓取、聚合、筛选并写入学者快照。

    抓取或校验任一步失败都会在写盘前抛出异常，因此不会用不完整或无效
    响应覆盖现有快照。

    Args:
        path: 目标快照文件路径，默认为 ``data/scholars.json``。
        works_requester: 可替换的 works JSON 请求函数；默认访问网络。
        author_requester: 可替换的 authors JSON 请求函数；默认访问网络。
        retrieved_at: ISO 检索日期；默认取当天日期。
        concept_id: OpenAlex 概念短标识，默认为 ``C178011137``。
        concept_name: 概念显示名称。
        top_n: 两套榜单各自的人数，默认为 50。

    Returns:
        dict[str, Any]: 已写入并通过校验的快照对象。

    Raises:
        ValueError: 抓取数据不完整、响应无效或快照校验失败。
        OSError: 写入快照文件失败。

    Examples:
        >>> refresh_snapshot(Path('data/scholars.json'))  # doctest: +SKIP
    """
    works, total = fetch_works(concept_id, requester=works_requester)
    aggregated = aggregate_works(works)
    if not aggregated:
        raise ValueError('概念范围内没有可用作者。')
    selected_ids = [author['id'] for author in select_authors(aggregated, top_n=top_n)]
    profiles = fetch_author_profiles(selected_ids, requester=author_requester)
    snapshot = build_snapshot(
        works,
        author_profiles=profiles,
        retrieved_at=retrieved_at,
        concept_id=concept_id,
        concept_name=concept_name,
        top_n=top_n,
    )
    if snapshot['metadata']['works_total'] != total:
        raise ValueError('规范化后的作品数与 OpenAlex 报告总数不一致。')
    write_snapshot(snapshot, path)
    return snapshot


def check_snapshot(path: Path = SNAPSHOT_PATH, *, top_n: int = TOP_N) -> dict[str, Any]:
    """读取并校验现有学者快照，不访问网络。

    Args:
        path: 快照文件路径，默认为 ``data/scholars.json``。
        top_n: 期望的每套榜单人数，默认为 50。

    Returns:
        dict[str, Any]: 通过校验的快照对象。

    Raises:
        OSError: 无法读取文件。
        ValueError: JSON 无法解析或快照格式、数量、排序不符合要求。

    Examples:
        >>> snapshot = check_snapshot(Path('data/scholars.json'))  # doctest: +SKIP
    """
    target = Path(path)
    raw = target.read_text(encoding='utf-8')
    try:
        snapshot = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f'快照不是合法 JSON：{exc}') from exc
    validate_snapshot(snapshot, top_n=top_n)
    return snapshot


def main(argv: Optional[list[str]] = None) -> int:
    """运行学者快照命令行入口。

    Args:
        argv: 命令行参数列表；``None`` 时读取 ``sys.argv``。

    Returns:
        int: 成功返回 0，失败返回 1。

    Examples:
        >>> main(['--check'])  # doctest: +SKIP
        0
    """
    parser = argparse.ArgumentParser(
        description='刷新或校验 DSTZ 学者快照。'
    )
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument(
        '--refresh', action='store_true',
        help='从 OpenAlex 抓取数据并刷新快照。',
    )
    action.add_argument(
        '--check', action='store_true',
        help='离线校验快照结构、数量与排序。',
    )
    parser.add_argument(
        '--path', type=Path, default=SNAPSHOT_PATH,
        help='快照文件路径，默认为 data/scholars.json。',
    )
    args = parser.parse_args(argv)
    try:
        if args.refresh:
            snapshot = refresh_snapshot(args.path)
            verb = '已刷新'
        else:
            snapshot = check_snapshot(args.path)
            verb = '校验通过'
    except (OSError, ValueError) as exc:
        print(f'错误：{exc}', file=sys.stderr)
        return 1
    authors = snapshot['authors']
    top_n = snapshot['metadata'].get('top_n', TOP_N)
    citation_count = sum('citations' in author['selected_by'] for author in authors)
    works_count = sum('works' in author['selected_by'] for author in authors)
    both_count = sum(
        'citations' in author['selected_by'] and 'works' in author['selected_by']
        for author in authors
    )
    print(
        f'{verb} {args.path}：作品 {snapshot["metadata"].get("works_total", "未知")} 篇，'
        f'收录作者 {len(authors)} 位；引用量前 {top_n} 入选 {citation_count} 位，'
        f'发文量前 {top_n} 入选 {works_count} 位，交集 {both_count} 位。'
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
