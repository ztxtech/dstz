"""按 DOI 从 arXiv 或 OpenAlex 标记的开放来源下载论文。"""

import http.client
import ipaddress
import json
import re
import socket
import ssl
import time
from urllib.parse import quote, urljoin, urlsplit

_PDF_LIMIT = 32 * 1024 * 1024
_API = 'api.openalex.org'
_HOSTS = frozenset({
    'arxiv.org', 'www.arxiv.org', 'export.arxiv.org', 'openreview.net',
    'proceedings.mlr.press', 'papers.nips.cc', 'proceedings.neurips.cc',
    'openaccess.thecvf.com', 'aclanthology.org', 'www.nature.com',
    'link.springer.com', 'www.mdpi.com', 'journals.plos.org',
    'pmc.ncbi.nlm.nih.gov', 'europepmc.org', 'hal.science', 'zenodo.org',
})
_ERROR = '未能从可信的开放来源获取论文 PDF。'


class _PublicHTTPS(http.client.HTTPSConnection):
    """只连接已检查的公网地址，保留原主机名用于 TLS 认证。"""

    def connect(self) -> None:
        """解析主机并建立经过证书验证的 TLS 连接。

        Returns:
            None: 将连接保存到当前实例。

        Examples:
            >>> _PublicHTTPS('arxiv.org', timeout=10).connect()  # doctest: +SKIP
        """
        for _, _, _, _, address in socket.getaddrinfo(
            self.host, 443, type=socket.SOCK_STREAM
        ):
            ip = ipaddress.ip_address(address[0])
            if not ip.is_global or ip.is_multicast or ip.is_reserved:
                continue
            try:
                connection = socket.create_connection((str(ip), 443), self.timeout)
            except OSError:
                continue
            with connection as raw:
                context = ssl.create_default_context()
                context.minimum_version = ssl.TLSVersion.TLSv1_2
                self.sock = context.wrap_socket(raw, server_hostname=self.host)
            return
        raise ValueError(_ERROR)


def _fetch(
    url: str, limit: int, hosts: frozenset[str], *, retry_openalex: bool = False
) -> tuple[bytes, str]:
    """逐跳校验目标，最多跟随三次重定向。

    Args:
        url: 初始 HTTPS 地址。
        limit: 最大响应字节数。
        hosts: 允许访问的完整域名集合。
        retry_openalex: 默认 False，直接返回失败。True 时仅对 OpenAlex 的 429 响应按
            Retry-After 指定的 0 至 60 秒等待并重试一次。

    Returns:
        tuple[bytes, str]: 响应正文与最终地址。

    Raises:
        ValueError: 地址不安全、下载失败或响应过大。

    Examples:
        >>> _fetch('https://arxiv.org/pdf/2402.13058', _PDF_LIMIT, _HOSTS)  # doctest: +SKIP
    """
    try:
        redirects = 0
        wait = None
        while redirects <= 3:
            if wait is not None:
                time.sleep(wait)
                wait = None
            parts = urlsplit(url)
            host = parts.hostname
            if (parts.scheme != 'https' or host not in hosts
                    or parts.netloc.lower() not in (host, f'{host}:443')
                    or len(url) > 4096 or not url.isprintable() or '\\' in url):
                break
            client = _PublicHTTPS(host, timeout=12)
            try:
                target = parts.path or '/'
                if parts.query:
                    target += '?' + parts.query
                client.request('GET', target)
                with client.getresponse() as response:
                    if response.status in (301, 302, 303, 307, 308):
                        location = response.getheader('Location')
                        if not location:
                            break
                        url = urljoin(url, location)
                        redirects += 1
                        continue
                    if response.status == 429 and retry_openalex and host == _API:
                        delay = response.getheader('Retry-After') or ''
                        if not re.fullmatch(r'0*[0-9]{1,2}', delay) or int(delay) > 60:
                            break
                        retry_openalex = False
                        wait = int(delay)
                        continue
                    if response.status != 200:
                        break
                    length = response.length
                    if length is not None and length > limit:
                        break
                    data = response.read(limit + 1)
                    if len(data) <= limit and length in (None, len(data)):
                        return data, url
                    break
            finally:
                client.close()
    except (OSError, http.client.HTTPException, ValueError, OverflowError):
        pass
    raise ValueError(_ERROR)


def _candidates(doi: str) -> list[str]:
    """构造 arXiv 地址或查询 OpenAlex 的开放副本。

    Args:
        doi: 小写 DOI。

    Returns:
        list[str]: 最多三个不同的候选 PDF 地址。

    Examples:
        >>> _candidates('10.48550/arxiv.hep-th/9901001v2')
        ['https://arxiv.org/pdf/hep-th/9901001v2']
    """
    if doi.startswith('10.48550/arxiv.'):
        identifier = doi.removeprefix('10.48550/arxiv.')
        if re.fullmatch(r'(?:[0-9]{4}\.[0-9]{4,5}|[a-z][a-z-]*/[0-9]{7})(?:v[1-9][0-9]*)?', identifier):
            return [f'https://arxiv.org/pdf/{identifier}']
        return []
    url = f'https://{_API}/works/https://doi.org/{quote(doi)}?select=doi,locations'
    data, _ = _fetch(url, 2 * 1024 * 1024, frozenset({_API}))
    try:
        work = json.loads(data)
    except (ValueError, RecursionError):
        return []
    if not isinstance(work, dict) or not isinstance(work.get('locations'), list):
        return []
    canonical = work.get('doi')
    if not isinstance(canonical, str) or canonical.lower() != f'https://doi.org/{doi}':
        return []
    urls = []
    for location in work['locations']:
        if isinstance(location, dict) and location.get('is_oa') is True:
            pdf = location.get('pdf_url')
            if not isinstance(pdf, str) or pdf in urls:
                continue
            try:
                target = urlsplit(pdf)
            except ValueError:
                continue
            if target.scheme == 'https' and target.hostname in _HOSTS:
                urls.append(pdf)
                if len(urls) == 3:
                    break
    if urls and len(urls) < 3 and re.fullmatch(r'10\.1371/journal\.pone\.[0-9]+', doi):
        publisher = f'https://journals.plos.org/plosone/article/file?id={doi}&type=printable'
        if publisher not in urls:
            urls.append(publisher)
    return urls


def download_paper(doi: str) -> tuple[bytes, str]:
    """按 DOI 下载公开论文，单份 PDF 最大 32 MiB。

    Args:
        doi: 规范化的小写 DOI，不包含网址前缀。

    Returns:
        tuple[bytes, str]: PDF 字节和最终来源 HTTPS 地址。

    Raises:
        ValueError: DOI 无效或没有可安全下载的公开 PDF。

    Examples:
        >>> data, source = download_paper('10.48550/arxiv.2402.13058')  # doctest: +SKIP
    """
    if (not isinstance(doi, str) or len(doi) > 512 or doi != doi.lower()
            or not re.fullmatch(r'10\.[0-9]{4,9}/[-._;()/:a-z0-9]+', doi)
            or '..' in doi.split('/')):
        raise ValueError(_ERROR)
    for url in _candidates(doi):
        try:
            data, source = _fetch(url, _PDF_LIMIT, _HOSTS)
        except ValueError:
            continue
        if data.startswith(b'%PDF-'):
            return data, source
    raise ValueError(_ERROR)
