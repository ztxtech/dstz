"""离线验证按 DOI 获取论文的信任边界。"""

import json
from datetime import date
from typing import Optional
from unittest.mock import MagicMock, patch

import pytest

from scripts import paper_library, paper_source as source

_ARXIV = '10.48550/arxiv.2402.13058'
_DOI = '10.1234/paper'
_PDF = b'%PDF-1.7'
_URL = 'https://arxiv.org/pdf/2402.13058'
_ERROR = '^未能从可信的开放来源获取论文 PDF。$'


def _response(data: bytes, redirect: str = '') -> MagicMock:
    """模拟长度未知的 HTTP 响应。

    Args:
        data: 正文字节。
        redirect: 非空时返回重定向，默认为普通响应。

    Returns:
        MagicMock: 支持上下文管理的响应。

    Examples:
        >>> _response(b'').status
        200
    """
    response = MagicMock(status=302 if redirect else 200, length=None)
    response.__enter__.return_value = response
    response.getheader.return_value = redirect
    response.read.return_value = data
    return response


@pytest.mark.parametrize('delay', ['0', '37', '60'])
def test_openalex_scan_retry(delay: str) -> None:
    """验证限流后按指定秒数重试同一页。

    Args:
        delay: 服务端指定的等待秒数。

    Returns:
        None: 检查请求次数、目标及响应解析。

    Examples:
        >>> test_openalex_scan_retry('37')
    """
    limited = _response(b'')
    limited.status = 429
    limited.getheader.return_value = delay
    success = _response(b'{"meta":{"count":0},"results":[]}')
    with patch.object(source, '_PublicHTTPS') as client, patch('time.sleep') as sleep:
        client.return_value.getresponse.side_effect = [limited, success]
        assert paper_library.openalex(date.today()) == []
        sleep.assert_called_once_with(int(delay))
        first, second = client.return_value.request.call_args_list
        assert first == second
        limited.getheader.assert_called_once_with('Retry-After')
        limited.read.assert_not_called()


@pytest.mark.parametrize('delay', [None, '', '-1', '1.5', '61', '9' * 5000, '37'])
def test_openalex_scan_retry_limit(delay: Optional[str]) -> None:
    """验证无效等待值和重复限流都触发原有失败回退。

    Args:
        delay: 等待秒数，None 表示缺少响应头。

    Returns:
        None: 检查请求及等待次数。

    Examples:
        >>> test_openalex_scan_retry_limit(None)
    """
    limited = _response(b'')
    limited.status = 429
    limited.getheader.return_value = delay
    with patch.object(source, '_PublicHTTPS') as client, patch('time.sleep') as sleep:
        client.return_value.getresponse.side_effect = [limited, limited]
        with pytest.raises(ValueError, match=_ERROR):
            paper_library.openalex(date.today())
        assert client.call_count == (2 if delay == '37' else 1)
        assert sleep.call_count == (1 if delay == '37' else 0)


@pytest.mark.parametrize('doi', ['https://arxiv.org/pdf/1234', '10.1234/../x',
                                 '10.48550/arxiv.2402.13058?token=secret',
                                 '10.48550/arxiv.hep-th/1234567v0'])
def test_invalid_doi(doi: str) -> None:
    """拒绝无效 DOI 且不发起请求。

    Args:
        doi: 非法输入。

    Returns:
        None: 核查固定错误信息。

    Examples:
        >>> test_invalid_doi('bad')
    """
    with patch.object(source, '_PublicHTTPS') as client:
        with pytest.raises(ValueError, match=_ERROR):
            source.download_paper(doi)
        client.assert_not_called()


@pytest.mark.parametrize('target', [
    'http://arxiv.org/a', 'https://127.0.0.1/a', 'https://[::1]/a',
    'https://arxiv.org.example.com/a', 'https://user:secret@arxiv.org/a',
    'https://arxiv.org:8443/a', '//localhost/a', 'https://[bad',
])
def test_redirect_rejected(target: str) -> None:
    """重定向目标必须重新校验。

    Args:
        target: 不可信的 Location 值。

    Returns:
        None: 确认只建立一次连接。

    Examples:
        >>> test_redirect_rejected('http://arxiv.org/a')
    """
    with patch.object(source, '_PublicHTTPS') as client:
        client.return_value.getresponse.return_value = _response(b'', target)
        with pytest.raises(ValueError, match=_ERROR):
            source.download_paper(_ARXIV)
        client.assert_called_once_with('arxiv.org', timeout=12)


def test_private_dns() -> None:
    """可信主机解析至私网时禁止连接。

    Returns:
        None: 确认套接字未连接。

    Examples:
        >>> test_private_dns()
    """
    addresses = [(2, 1, 6, '', ('10.0.0.1', 443)), (30, 1, 6, '', ('::1', 443))]
    with patch.object(source.socket, 'getaddrinfo', return_value=addresses), patch.object(
        source.socket, 'create_connection'
    ) as connect:
        with pytest.raises(ValueError, match=_ERROR):
            source.download_paper(_ARXIV)
        connect.assert_not_called()


def test_unreachable_address() -> None:
    """首个地址不可达时尝试下一个公网地址，仍使用原主机验证证书。

    Returns:
        None: 跳过中间的私网地址并检查 TLS 主机名。

    Examples:
        >>> test_unreachable_address()
    """
    addresses = [(0, 0, 0, "", (host, 443)) for host in (
        "2606:4700:4700::1111", "127.0.0.1", "1.1.1.1",
    )]
    client = source._PublicHTTPS("arxiv.org", timeout=12)
    with patch.object(source.socket, "getaddrinfo", return_value=addresses), patch.object(
        source.socket, "create_connection", side_effect=[OSError, MagicMock()]
    ) as connect, patch.object(source.ssl, "create_default_context") as context:
        client.connect()
        assert [call.args[0][0] for call in connect.call_args_list] == [
            "2606:4700:4700::1111", "1.1.1.1",
        ]
        assert context.return_value.wrap_socket.call_args.kwargs["server_hostname"] == "arxiv.org"


def test_tls_minimum_version() -> None:
    """验证 TLS 握手至少要求 TLS 1.2，包括仍运行 Python 3.9 的环境。

    Returns:
        None: 检查传给包装套接字的 SSLContext 最低版本。

    Examples:
        >>> test_tls_minimum_version()
    """
    addresses = [(0, 0, 0, "", ("1.1.1.1", 443))]
    client = source._PublicHTTPS("arxiv.org", timeout=12)
    with patch.object(source.socket, "getaddrinfo", return_value=addresses), patch.object(
        source.socket, "create_connection", return_value=MagicMock()
    ), patch.object(source.ssl, "create_default_context") as context:
        client.connect()
        assert context.return_value.minimum_version == source.ssl.TLSVersion.TLSv1_2


def test_arxiv_redirect_and_limit() -> None:
    """旧编号保留版本，接受刚好达到上限的 PDF。

    Returns:
        None: 核对请求路径、读取上限与最终地址。

    Examples:
        >>> test_arxiv_redirect_and_limit()
    """
    response = _response(_PDF)
    with patch.object(source, '_PublicHTTPS') as client, patch.object(source, '_PDF_LIMIT', len(_PDF)):
        http = client.return_value
        http.getresponse.side_effect = [_response(b'', '/pdf/final'), response]
        assert source.download_paper('10.48550/arxiv.hep-th/9901001v2') == (
            _PDF, 'https://arxiv.org/pdf/final'
        )
        http.request.assert_any_call('GET', '/pdf/hep-th/9901001v2')
        response.read.assert_called_once_with(len(_PDF) + 1)


@pytest.mark.parametrize('data', [_PDF + b'x', b'<html>', b''])
def test_invalid_pdf(data: bytes) -> None:
    """拒绝超限或缺少 PDF 标记的内容。

    Args:
        data: 模拟响应字节。

    Returns:
        None: 确认下载失败。

    Examples:
        >>> test_invalid_pdf(b'')
    """
    with patch.object(source, '_PublicHTTPS') as client, patch.object(source, '_PDF_LIMIT', len(_PDF)):
        client.return_value.getresponse.return_value = _response(data)
        with pytest.raises(ValueError, match=_ERROR):
            source.download_paper(_ARXIV)


@pytest.mark.parametrize(('doi', 'oa'), [(_DOI, False), ('10.1234/other', True)])
def test_openalex_rejected(doi: str, oa: bool) -> None:
    """仅允许 DOI 一致且明确开放的记录。

    Args:
        doi: 元数据中的论文标识。
        oa: True 表示开放，False 表示未开放。

    Returns:
        None: 确认未请求 PDF。

    Examples:
        >>> test_openalex_rejected(_DOI, False)
    """
    work = {'doi': f'https://doi.org/{doi}', 'locations': [{'is_oa': oa, 'pdf_url': _URL}]}
    with patch.object(source, '_PublicHTTPS') as client:
        client.return_value.getresponse.return_value = _response(json.dumps(work).encode())
        with pytest.raises(ValueError, match=_ERROR):
            source.download_paper(_DOI)
        client.assert_called_once_with('api.openalex.org', timeout=12)


def test_openalex_fallback() -> None:
    """跳过不可信来源和无效内容，使用下一个开放副本。

    Returns:
        None: 核查查询路径、连接数量及论文来源。

    Examples:
        >>> test_openalex_fallback()
    """
    urls = ['https://localhost/secret', 'https://[bad', 'https://example.org/not-allowed',
            'https://openreview.net/pdf?id=x', _URL]
    work = {'doi': f'https://doi.org/{_DOI.upper()}',
            'locations': [{'is_oa': True, 'pdf_url': url} for url in urls]}
    with patch.object(source, '_PublicHTTPS') as client:
        http = client.return_value
        http.getresponse.side_effect = [
            _response(json.dumps(work).encode()), _response(b'HTML'), _response(_PDF)
        ]
        assert source.download_paper(_DOI) == (_PDF, _URL)
        http.request.assert_any_call('GET', '/works/https://doi.org/10.1234/paper?select=doi,locations')
        assert client.call_count == 3


def test_publisher_fallback() -> None:
    """已确认开放的 PLOS ONE 论文可回退至期刊 PDF。

    Returns:
        None: 核查最终地址和正文。

    Examples:
        >>> test_publisher_fallback()
    """
    doi = '10.1371/journal.pone.0000308'
    work = {'doi': f'https://doi.org/{doi}', 'locations': [
        {'is_oa': True, 'pdf_url': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1817752/pdf/'}
    ]}
    with patch.object(source, '_PublicHTTPS') as client:
        client.return_value.getresponse.side_effect = [
            _response(json.dumps(work).encode()), _response(b'HTML'), _response(_PDF)
        ]
        assert source.download_paper(doi) == (
            _PDF, f'https://journals.plos.org/plosone/article/file?id={doi}&type=printable'
        )
