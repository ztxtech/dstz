"""读取并合并 DSTZ 项目站的多语言界面与内容字符串。"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Callable, Mapping

import yaml


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LOCALE = "zh-CN"
LOCALES = {
    "zh-CN": {
        "path": "",
        "hreflang": "zh-CN",
        "name": "简体中文",
        "docs": "",
        "og_locale": "zh_CN",
    },
    "en": {
        "path": "en/",
        "hreflang": "en",
        "name": "English",
        "docs": "en/",
        "og_locale": "en_US",
    },
    "ja": {
        "path": "ja/",
        "hreflang": "ja",
        "name": "日本語",
        "docs": "ja/",
        "og_locale": "ja_JP",
    },
    "ko": {
        "path": "ko/",
        "hreflang": "ko",
        "name": "한국어",
        "docs": "ko/",
        "og_locale": "ko_KR",
    },
    "fr": {
        "path": "fr/",
        "hreflang": "fr",
        "name": "Français",
        "docs": "fr/",
        "og_locale": "fr_FR",
    },
    "es": {
        "path": "es/",
        "hreflang": "es",
        "name": "Español",
        "docs": "es/",
        "og_locale": "es_ES",
    },
    "de": {
        "path": "de/",
        "hreflang": "de",
        "name": "Deutsch",
        "docs": "de/",
        "og_locale": "de_DE",
    },
    "pt": {
        "path": "pt/",
        "hreflang": "pt",
        "name": "Português",
        "docs": "pt/",
        "og_locale": "pt_PT",
    },
    "ru": {
        "path": "ru/",
        "hreflang": "ru",
        "name": "Русский",
        "docs": "ru/",
        "og_locale": "ru_RU",
    },
    "it": {
        "path": "it/",
        "hreflang": "it",
        "name": "Italiano",
        "docs": "it/",
        "og_locale": "it_IT",
    },
}
RESOURCE_DOMAINS = (
    "methods", "paper_methods", "labels", "tags", "relations", "visuals", "figures",
    "template", "gallery", "graph",
)
_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def _resource_path(locale: str, domain: str, root: Path) -> Path:
    """返回一种语言和一个资源域对应的 YAML 文件路径。

    Args:
        locale: 语言代码。
        domain: 资源域名。
        root: 仓库根目录。

    Returns:
        Path: 该资源的约定路径。

    Raises:
        ValueError: 语言代码或资源域未知。

    Examples:
        >>> _resource_path("en", "labels", Path(".")).as_posix()
        'data/i18n/gallery/en/labels.yml'
    """
    if locale not in LOCALES or domain not in RESOURCE_DOMAINS:
        raise ValueError(f"未知项目站语言或资源域：{locale} {domain}")
    return root / "data/i18n/gallery" / locale / f"{domain}.yml"


def _load_yaml(path: Path) -> Any:
    """读取 UTF-8 YAML 文件并在缺少文件时给出明确错误。

    Args:
        path: 待读取的文件路径。

    Returns:
        Any: ``yaml.safe_load`` 解析出的数据。

    Raises:
        FileNotFoundError: 文件不存在。
        yaml.YAMLError: YAML 内容无法解析。

    Examples:
        >>> _load_yaml(Path("data/labels.yml"))
        ... # doctest: +ELLIPSIS
        {'shannon': ...
    """
    if not path.exists():
        raise FileNotFoundError(f"缺少项目站翻译资源：{path}")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_ui_catalog(locale: str, domain: str, root: Path = ROOT) -> dict[str, str]:
    """读取一个界面域的源文到译文映射。

    简体中文直接使用源文件里的中文，不维护一份恒等映射。其他语言缺少资源、
    键不是字符串或译文为空时立即报错，避免站点悄悄回退为中文。

    Args:
        locale: 语言代码，见 ``LOCALES``。
        domain: 界面资源域，可取 ``template``、``gallery`` 或 ``graph``。
        root: 仓库根目录；默认取本模块所在仓库。

    Returns:
        dict[str, str]: 源文到译文的映射；简体中文返回空映射。

    Raises:
        ValueError: 资源域不是界面域，或加载结果不是字符串映射。
        FileNotFoundError: 非默认语言缺少对应资源文件。
        yaml.YAMLError: YAML 无法解析。

    Examples:
        >>> load_ui_catalog("zh-CN", "template") == {}
        True
    """
    if domain not in {"template", "gallery", "graph"}:
        raise ValueError(f"不是界面资源域：{domain}")
    if locale == DEFAULT_LOCALE:
        return {}
    data = _load_yaml(_resource_path(locale, domain, root))
    if not isinstance(data, dict):
        raise ValueError(f"{locale}/{domain} 必须是字符串映射")
    output: dict[str, str] = {}
    for source, translated in data.items():
        if not isinstance(source, str) or not isinstance(translated, str) or not translated.strip():
            raise ValueError(f"{locale}/{domain} 含有无效字符串：{source!r}")
        output[source] = translated
    return output


def merge_ui_catalogs(
    catalogs: list[Mapping[str, str]], locale: str, root: Path = ROOT,
) -> dict[str, str]:
    """合并多个界面映射并检查同源文的不同译文冲突。

    Args:
        catalogs: 待合并的源文到译文映射，顺序不影响结果。
        locale: 当前语言，仅用于错误信息。
        root: 仓库根目录；保留此参数使调用方式与资源加载函数一致。

    Returns:
        dict[str, str]: 合并后的完整映射。

    Raises:
        ValueError: 同一个源文在同一语言中对应了两个不同译文。

    Examples:
        >>> merge_ui_catalogs([{"甲": "A"}, {"乙": "B"}], "en") == {"甲": "A", "乙": "B"}
        True
    """
    merged: dict[str, str] = {}
    for catalog in catalogs:
        for source, translated in catalog.items():
            if source in merged and merged[source] != translated:
                raise ValueError(
                    f"{locale} 的界面译文对同一源文存在冲突：{source!r} → "
                    f"{merged[source]!r} / {translated!r}"
                )
            merged[source] = translated
    return merged


def make_translator(
    messages: Mapping[str, str], locale: str,
) -> Callable[..., str]:
    """根据源文映射生成支持命名占位符的翻译函数。

    默认语言直接返回源文并填入占位符。其他语言对未登记的源文抛出异常，
    使模板实际调用到的缺译在构建时暴露，而不是生成中英混杂页面。

    Args:
        messages: 源文到译文的映射。
        locale: 当前语言，用来判断是否允许回退到中文源文。

    Returns:
        Callable[..., str]: 接受源文和关键字占位符值的 ``translate`` 函数。

    Raises:
        ValueError: 语言代码不在站点语言表中。

    Examples:
        >>> translate = make_translator({"{count} 篇论文": "{count} papers"}, "en")
        >>> translate("{count} 篇论文", count=3)
        '3 papers'
    """
    if locale not in LOCALES:
        raise ValueError(f"未知项目站语言：{locale}")
    strict = locale != DEFAULT_LOCALE

    def translate(source: str, /, **values: object) -> str:
        """翻译一条源文并替换其中已提供的命名占位符。

        Args:
            source: 模板中写出的中文或技术源文。
            **values: 占位符名称到显示值的映射。

        Returns:
            str: 当前语言文本，命名占位符已替换。

        Raises:
            KeyError: 非默认语言缺少该源文的译文。

        Examples:
            >>> make_translator({"甲": "A"}, "en")("甲")
            'A'
            >>> make_translator({"甲": "{source}"}, "en")("甲", source="文献")
            '文献'
        """
        if source in messages:
            text = messages[source]
        elif strict:
            raise KeyError(f"缺少 {locale} 界面译文：{source}")
        else:
            text = source
        return _PLACEHOLDER.sub(
            lambda match: str(values.get(match.group(1), match.group(0))),
            text,
        )

    return translate


def load_gallery_resources(locale: str, root: Path = ROOT) -> dict[str, Any]:
    """读取一个语言版本的全套论文墙资源。

    Args:
        locale: 语言代码，见 ``LOCALES``。
        root: 仓库根目录。

    Returns:
        dict[str, Any]: 以资源域名索引的内容；简体中文的内容域为空容器，
        界面域为空映射，调用方保留仓库内中文源数据。

    Raises:
        ValueError: 语言未知，或某个资源文件不是约定的映射或列表。
        FileNotFoundError: 非默认语言缺少任一资源文件。
        yaml.YAMLError: 任一 YAML 文件无法解析。

    Examples:
        >>> resources = load_gallery_resources("zh-CN")
        >>> resources["methods"], resources["relations"]
        ({}, [])
    """
    if locale not in LOCALES:
        raise ValueError(f"未知项目站语言：{locale}")
    empty: dict[str, Any] = {
        "methods": {}, "paper_methods": {}, "labels": {}, "tags": {},
        "relations": [], "visuals": {}, "figures": {},
        "template": {}, "gallery": {}, "graph": {},
    }
    if locale == DEFAULT_LOCALE:
        return empty
    for domain in RESOURCE_DOMAINS:
        if domain in {"template", "gallery", "graph"}:
            empty[domain] = load_ui_catalog(locale, domain, root)
            continue
        value = _load_yaml(_resource_path(locale, domain, root))
        expected = list if domain == "relations" else dict
        if not isinstance(value, expected) or not value:
            raise ValueError(f"{locale}/{domain} 必须是非空 {expected.__name__}")
        empty[domain] = value
    return empty
