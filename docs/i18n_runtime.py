"""为 MkDocs 多语言构建加载对应语言的 Python 文档字符串。"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

from griffe import Docstring, Extension
from mkdocs.plugins import event_priority
from mkdocs.structure.files import File, get_files

DEFAULT_LOCALE = "zh"
NOT_FOUND_CACHE = ".dstz-404-zh.html"


@event_priority(100)
def on_config(config) -> None:
    """记录当前构建语言和项目根目录。

    Args:
        config: MkDocs 正在构建的配置。

    Returns:
        None: 设置 Griffe 扩展读取的进程环境变量。

    Examples:
        >>> callable(on_config)
        True
    """
    i18n_plugin = config.plugins.get("i18n")
    locale = (
        getattr(i18n_plugin, "current_language", None)
        or config.theme.get("language")
        or config.theme.get("locale")
        or DEFAULT_LOCALE
    )
    os.environ["DSTZ_DOCS_LANGUAGE"] = str(locale)
    config_path = getattr(config, "config_file_path", None) or "mkdocs.yml"
    os.environ["DSTZ_DOCS_ROOT"] = str(Path(config_path).resolve().parent)
    mkdocstrings = config.plugins.get("mkdocstrings")
    if mkdocstrings is not None:
        mkdocstrings.config.locale = str(locale)
        handler = mkdocstrings.config.handlers.setdefault("python", {})
        options = handler.setdefault("options", {})
        extra = options.setdefault("extra", {})
        extra["dstz_strings"] = (
            config.extra.get("site_strings", {})
            .get(str(locale), {})
            .get("docs", {})
        )
    if "autorefs" in config.plugins:
        autorefs = config.plugins["autorefs"]
        for attribute in (
            "_primary_url_map", "_secondary_url_map", "_title_map", "_breadcrumbs_map",
            "_abs_url_map", "_backlinks", "_url_to_page",
        ):
            value = getattr(autorefs, attribute, None)
            if hasattr(value, "clear"):
                value.clear()
        autorefs.current_page = None


@event_priority(-110)
def on_files(files, config):
    """为本地化页面提供经 MkDocs 筛选的共享资源别名。

    Args:
        files: MkDocs 已按当前语言筛选的文件集合。
        config: 当前构建配置。

    Returns:
        files: 追加当前语言资源别名后的文件集合。

    Examples:
        >>> callable(on_files)
        True
    """
    i18n = config.plugins.get("i18n")
    if i18n is None:
        return files
    locale = str(getattr(i18n, "current_language", DEFAULT_LOCALE))
    default_locale = str(
        getattr(i18n, "default_language", DEFAULT_LOCALE) or DEFAULT_LOCALE
    )
    if locale == default_locale:
        return files
    docs_dir = Path(config["docs_dir"])
    locales = set(i18n.build_languages)
    for source in list(get_files(config)):
        if not source.inclusion.is_included():
            continue
        source_path = Path(source.abs_src_path)
        try:
            relative = source_path.relative_to(docs_dir)
        except ValueError:
            continue
        if source.is_documentation_page() or relative.parts[0] in locales:
            continue
        alias = f"{locale}/{relative.as_posix()}"
        if alias not in files.src_uris:
            files.append(File.generated(config, alias, abs_src_path=str(source_path)))
    return files


def _site_base(site_url: str) -> str:
    """取得带首尾斜杠的部署子路径。

    Args:
        site_url: 站点完整地址。

    Returns:
        str: 站点路径部分，根路径为 `/`。

    Examples:
        >>> _site_base("https://example.test/dstz/docs/")
        '/dstz/docs/'
    """
    base = urlsplit(site_url).path or "/"
    if not base.startswith("/"):
        base = "/" + base
    if not base.endswith("/"):
        base += "/"
    return base


def _remember_not_found(
    site_dir: Path,
    locales: list[str],
    site_url: str,
    default_locale: str = DEFAULT_LOCALE,
) -> None:
    """保存各语言构建刚生成的 404 页面。

    Args:
        site_dir: 构建输出根目录。
        locales: 站点配置中的语言代码。
        site_url: 站点完整地址，用于修正 404 页上的语言首页链接。
        default_locale: 默认语言代码，决定首页链接是否带语言前缀。

    Returns:
        None: 默认语言页面存入临时缓存，其他语言页面写入各自目录。

    Examples:
        >>> callable(_remember_not_found)
        True
    """
    source = site_dir / "404.html"
    if not source.is_file():
        return
    text = source.read_text(encoding="utf-8")
    match = re.search(r'<html\b[^>]*\blang="([^"]+)"', text)
    if match is None:
        return
    tag = match.group(1)
    locale = next(
        (item for item in locales if item.casefold() == tag.casefold()),
        None,
    )
    if locale is None:
        return
    base = _site_base(site_url)
    for language in locales:
        home = base + ("" if language == default_locale else f"{language}/")
        pattern = re.compile(rf"<[^>]+\bhreflang=\"{re.escape(language)}\"[^>]*>")
        text = pattern.sub(
            lambda item, href=home: re.sub(
                r'\bhref="[^"]*"', f'href="{href}"', item.group(0), count=1
            ),
            text,
        )
    if locale == default_locale:
        (site_dir / NOT_FOUND_CACHE).write_text(text, encoding="utf-8")
        return
    destination = site_dir / locale / "404.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


@event_priority(100)
def on_pre_build(config) -> None:
    """在下一语言覆盖根 404 前保留上一语言的页面。

    Args:
        config: 当前构建配置。

    Returns:
        None: 保存构建输出目录中已有的 404 页面。

    Examples:
        >>> callable(on_pre_build)
        True
    """
    i18n = config.plugins.get("i18n")
    if i18n is None:
        return
    default_locale = str(
        getattr(i18n, "default_language", DEFAULT_LOCALE) or DEFAULT_LOCALE
    )
    _remember_not_found(
        Path(config["site_dir"]),
        list(i18n.build_languages),
        str(config.get("site_url") or "/"),
        default_locale,
    )


def _not_found_dispatcher(page: str, locales: list[str], site_url: str) -> str:
    """给默认语言 404 页面加入按路径选择语言的跳转。

    Args:
        page: 默认语言的完整 404 HTML。
        locales: 除默认语言外，已生成独立 404 页面的语言代码。
        site_url: 站点根地址，用于确定部署子路径。

    Returns:
        str: 在页头加入语言跳转脚本后的 HTML。

    Examples:
        >>> 'var locales=["en"]' in _not_found_dispatcher(
        ...     "<head></head>", ["en"], "https://example.test/docs/"
        ... )
        True
    """
    page = re.sub(
        r"<script(?: data-dstz-404-dispatcher)?>\(function\(\)\{var base=.*?</script>\n?",
        "",
        page,
        flags=re.DOTALL,
    )
    base = _site_base(site_url)
    script = (
        "<script data-dstz-404-dispatcher>(function(){"
        f"var base={json.dumps(base)};"
        f"var locales={json.dumps(locales)};"
        "var path=location.pathname;"
        "if(path.indexOf(base)!==0)return;"
        "var locale=path.slice(base.length).split('/')[0];"
        "if(locales.indexOf(locale)<0)return;"
        "location.replace(base+locale+'/404.html'+location.search+location.hash);"
        "})();</script>\n"
    )
    return page.replace("</head>", script + "</head>", 1)


@event_priority(-1000)
def on_post_build(config, **kwargs) -> None:
    """拆分搜索索引，并完成按语言选择的 404 页面。

    Args:
        config: MkDocs 完成构建后的配置。
        **kwargs: MkDocs 后续事件参数。

    Returns:
        None: 搜索索引写入对应语言目录，根 404 保留中文并识别目标语言。

    Examples:
        >>> callable(on_post_build)
        True
    """
    i18n = config.plugins.get("i18n")
    if i18n is None:
        return
    site_dir = Path(config["site_dir"])
    locales = list(i18n.build_languages)
    default_locale = str(
        getattr(i18n, "default_language", DEFAULT_LOCALE) or DEFAULT_LOCALE
    )
    index_path = site_dir / "search" / "search_index.json"
    if index_path.is_file():
        data = json.loads(index_path.read_text(encoding="utf-8"))
        localized = [locale for locale in locales if locale != default_locale]
        groups = {locale: [] for locale in localized}
        default_docs = []
        for doc in data.get("docs", []):
            location = str(doc.get("location", ""))
            locale, separator, _ = location.partition("/")
            if separator and locale in groups:
                groups[locale].append(doc)
            else:
                default_docs.append(doc)
        if all(groups.values()):
            for locale, docs in groups.items():
                language_config = {**data["config"], "lang": [locale]}
                path = site_dir / locale / "search" / "search_index.json"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(
                    json.dumps(
                        {"config": language_config, "docs": docs},
                        ensure_ascii=False,
                        separators=(",", ":"),
                    ),
                    encoding="utf-8",
                )
            default_config = {**data["config"], "lang": [default_locale]}
            index_path.write_text(
                json.dumps(
                    {"config": default_config, "docs": default_docs},
                    ensure_ascii=False,
                    separators=(",", ":"),
                ),
                encoding="utf-8",
            )
    _remember_not_found(
        site_dir,
        locales,
        str(config.get("site_url") or "/"),
        default_locale,
    )
    cache = site_dir / NOT_FOUND_CACHE
    localized = [locale for locale in locales if locale != default_locale]
    if cache.is_file() and all((site_dir / locale / "404.html").is_file() for locale in localized):
        page = cache.read_text(encoding="utf-8")
        (site_dir / "404.html").write_text(
            _not_found_dispatcher(page, localized, str(config.get("site_url") or "/")),
            encoding="utf-8",
        )
        cache.unlink()


class DstzLocaleExtension(Extension):
    """在 Griffe 解析对象前替换当前语言的文档字符串。

    Args:
        无显式参数。译文从项目中的 `docs/i18n/<locale>/docstrings` 读取。

    Returns:
        None: 创建由 mkdocstrings 加载的 Griffe 扩展。

    Examples:
        >>> DstzLocaleExtension().translations == {}
        True
    """

    def __init__(self) -> None:
        """初始化当前语言和译文缓存。

        Args:
            无。

        Returns:
            None: 创建一个尚未读取译文的扩展实例。

        Examples:
            >>> isinstance(DstzLocaleExtension().translations, dict)
            True
        """
        self._locale = None
        self._translations: dict[str, str] = {}

    @property
    def translations(self) -> dict[str, str]:
        """读取当前构建语言的文档字符串映射。

        Args:
            无。

        Returns:
            dict[str, str]: 完整对象路径到翻译后文档字符串的映射。

        Examples:
            >>> DstzLocaleExtension().translations
            {}
        """
        locale = os.environ.get("DSTZ_DOCS_LANGUAGE", DEFAULT_LOCALE)
        if self._locale == locale:
            return self._translations
        self._locale = locale
        self._translations = {}
        if locale == DEFAULT_LOCALE:
            return self._translations
        root = Path(os.environ.get("DSTZ_DOCS_ROOT", Path.cwd()))
        catalog_dir = root / "docs" / "i18n" / locale / "docstrings"
        if not catalog_dir.is_dir():
            raise ValueError(f"缺少 {locale} 文档字符串目录 {catalog_dir}")
        for path in sorted(catalog_dir.glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError(f"{path} 必须是对象路径到译文的映射")
            self._translations.update(data)
        return self._translations

    def _replace(self, obj, loader) -> None:
        """替换一个 Griffe 对象的文档字符串。

        Args:
            obj: Griffe 已创建的模块、类或函数对象。
            loader: 当前 Griffe 加载器，提供文档字符串解析设置。

        Returns:
            None: 替换对象的文档字符串。

        Examples:
            >>> hasattr(DstzLocaleExtension, "_replace")
            True
        """
        if obj.docstring is None:
            return
        translations = self.translations
        if self._locale == DEFAULT_LOCALE:
            return
        translated = translations.get(obj.path)
        if translated is None:
            raise ValueError(f"缺少 {self._locale} 文档字符串译文：{obj.path}")
        original = obj.docstring
        obj.docstring = Docstring(
            translated,
            lineno=original.lineno,
            endlineno=original.endlineno,
            parent=obj,
            parser=loader.docstring_parser,
            parser_options=loader.docstring_options,
        )

    def on_module(self, *, mod, loader, **kwargs) -> None:
        """替换模块文档字符串。

        Args:
            mod: Griffe 模块对象。
            loader: 当前 Griffe 加载器。
            **kwargs: Griffe 为兼容后续事件参数保留的输入。

        Returns:
            None: 存在译文时替换模块文档字符串。

        Examples:
            >>> hasattr(DstzLocaleExtension, "on_module")
            True
        """
        self._replace(mod, loader)

    def on_object(self, *, obj, loader, **kwargs) -> None:
        """替换类、函数等 Griffe 对象的文档字符串。

        Args:
            obj: Griffe 已创建的类或函数对象。
            loader: 当前 Griffe 加载器。
            **kwargs: Griffe 为兼容后续事件参数保留的输入。

        Returns:
            None: 存在译文时替换对象文档字符串。

        Examples:
            >>> hasattr(DstzLocaleExtension, "on_object")
            True
        """
        self._replace(obj, loader)
