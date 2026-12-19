"""从 Python 文档字符串生成用法和 API 页面，保留手写的首页、教程与开发文档。"""

from __future__ import annotations

import argparse
import ast
import doctest
import json
import os
import re
import shutil
import sys
import textwrap
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml

DEFAULT_LOCALE = "zh"


def load_or_create_config(config_path: Path) -> dict | None:
    """读取 JSON 配置，首次使用时在指定路径写入模板。

    Args:
        config_path: 配置文件路径。

    Returns:
        dict | None: 已有配置的内容。首次创建模板时返回 None。

    References:
        `mkgenerate/mkinfo.json @ v0.0.8` 定义站点名称、导航、主题和文档依赖。

    Examples:
        >>> from pathlib import Path
        >>> from mkgenerate.generate_docs import load_or_create_config
        >>> isinstance(load_or_create_config(Path("mkgenerate/mkinfo.json")), dict)
        从 'mkgenerate/mkinfo.json' 加载配置...
        True
    """
    if config_path.exists():
        print(f"从 '{config_path}' 加载配置...")
        with config_path.open(encoding='utf-8') as stream:
            return json.load(stream)
    else:
        print(f"配置文件 '{config_path}' 未找到。正在为您创建一个模板...")
        default_config = {
            "site_name": "My Project Docs",
            "site_description": "Documentation for the project.",
            "repo_url": "https://github.com/your_username/your_repo",
            "repo_name": "your_username/your_repo",
            "theme": {
                "name": "material",
                "palette": {"scheme": "default", "primary": "indigo", "accent": "indigo"},
                "font": {"text": "Roboto", "code": "Roboto Mono"},
                "features": [
                    "navigation.tabs", "navigation.sections", "toc.integrate",
                    "navigation.top", "search.suggest", "search.highlight",
                    "content.tabs.link"
                ]
            },
            "docs_requirements": [
                "mkdocs",
                "mkdocs-material",
                "mkdocstrings[python]",
                "pyyaml"
            ]
        }
        config_path.parent.mkdir(parents=True, exist_ok=True)
        with config_path.open('w', encoding='utf-8') as stream:
            json.dump(default_config, stream, indent=2, ensure_ascii=False)
        print(f"模板已创建。请填写 '{config_path}' 中的信息后重新运行脚本。")
        return None


_DEFAULT_STRINGS = {
    "nav": {
        "home": "首页",
        "tutorial": "教程",
        "guides": "使用文档",
        "functions": "函数使用指南",
        "api": "API",
        "scholars": "学者",
        "development": "开发文档",
        "overview": "概览",
    },
    "docs": {
        "api_index": "API 索引",
        "package": "{name} 包",
        "subpackage": "子包",
        "module": "模块",
        "module_nav": "模块",
        "purpose": "用途",
        "direct_members": "直属成员",
        "kind": "类型",
        "members": "成员",
        "attributes": "属性",
        "type_aliases": "类型别名",
        "classes": "类",
        "functions": "函数",
        "member_overview": "成员概览",
        "direct_imports": "可从 {module} 直接导入的成员（{count}）",
        "local_functions": "局部函数",
        "local_functions_note": "这些函数仅在外层函数内可用。示例通过外层函数调用。",
        "internal": "内部实现",
        "internal_note": "这些辅助函数供阅读源码和调试时参考。",
        "api_more": "查看原理和参数",
        "usage_link": "查看用法",
        "api_reference": "的 API",
        "task_table": "想做的事",
        "task_api": "API",
        "usage_home": "按任务查用法",
        "usage_intro_1": (
            "在表格左列找到想做的事，点进去看数据怎么准备、选项怎么选、结果怎么读。"
            "如果已有函数名，查右列可直接打开它的 API。"
        ),
        "usage_intro_2": (
            "每个示例都可以单独运行。`>>>` 和 `...` 是 Python 的输入提示符，"
            "不带提示符的行是预期输出。要在脚本中运行，只复制提示符后面的代码，保留续行缩进。"
        ),
        "usage_intro_3": (
            "在 API 中，先看函数签名和参数表 `Parameters`。`required` 表示必须传入，"
            "其余参数可以省略，省略时使用 `Default` 列的值。`Returns` 解释返回的各项，"
            "`Raises` 列出出错条件，`References` 指向原文或源码。点击“查看用法”可以回到示例。"
        ),
        "section_args": "参数",
        "section_returns": "返回值",
        "section_yields": "生成的值",
        "section_raises": "异常",
        "section_references": "参考资料",
        "section_examples": "示例",
        "section_usage": "用法",
    },
    "page": {
        "report_issue": "报告此页问题",
        "aria_report": "报告此页问题（在新标签页打开 GitHub Issue）",
        "issue_title_prefix": "[文档] ",
        "issue_page": "页面：",
        "issue_source": "源文件：",
        "issue_location": "### 问题位置",
        "issue_location_hint": "请注明小节标题、公式或代码行。",
        "issue_description": "### 问题描述",
        "issue_description_hint": "请说明哪里有误或难以理解。如果是代码问题，请附上实际输出和预期结果。",
        "api_index_description": (
            "按模块查找 DSTZ 的 Python API，查看证据表示、融合、推理与证据深度学习的"
            "函数签名、参数和示例。"
        ),
        "api_title": "{module} API · {task}",
        "api_description": (
            "{task}。查阅 dstz.{module} 的 Python 接口、参数、返回值与调用示例。"
        ),
        "guide_title": "{topic} · Python 用法",
        "guide_description": "{topic}。按任务查找 DSTZ 函数、Python 示例和预期输出。",
        "description_contents": "{topic}。内容包括{sections}。",
    },
}


def _languages(config: dict) -> list[dict]:
    """读取站点配置中的语言列表，旧配置默认只有中文。

    Args:
        config: 已解析的站点配置。

    Returns:
        list[dict]: 每项至少包含 `locale`，默认语言带 `default: True`。

    Examples:
        >>> _languages({})[0]["locale"]
        'zh'
    """
    languages = config.get("localization", {}).get("languages")
    if languages:
        return languages
    return [{"locale": DEFAULT_LOCALE, "name": "简体中文", "default": True}]


def _strings(config: dict, locale: str) -> dict:
    """返回某语言的完整界面字符串。

    Args:
        config: 已解析的站点配置。
        locale: ISO 639-1 语言代码。

    Returns:
        dict: 含 `nav`、`docs` 和 `page` 三组的完整界面字符串。

    Raises:
        ValueError: 目标语言未配置，或非默认语言缺少界面文案。

    Examples:
        >>> _strings({}, "zh")["nav"]["api"]
        'API'
    """
    strings = {key: dict(value) for key, value in _DEFAULT_STRINGS.items()}
    language = next(
        (item for item in _languages(config) if item["locale"] == locale),
        None,
    )
    if language is None:
        if locale != DEFAULT_LOCALE:
            raise ValueError(f"未知站点语言：{locale}")
        return strings
    for group, defaults in strings.items():
        values = language.get("strings", {}).get(group, {})
        if not isinstance(values, dict):
            raise ValueError(f"{locale} 的界面文案组不是映射：{group}")
        if locale != DEFAULT_LOCALE:
            missing = sorted(set(defaults) - set(values))
            if missing:
                raise ValueError(
                    f"{locale} 缺少界面文案 {group}：{', '.join(missing)}"
                )
            for key, value in values.items():
                if not isinstance(value, str) or not value.strip():
                    raise ValueError(
                        f"{locale} 的界面文案为空或不是字符串：{group}.{key}"
                    )
        defaults.update(values)
    return strings


def _docstring_catalogs(
    source_docs: Path, locale: str, modules: list[str],
) -> dict[str, str] | None:
    """加载某语言全部模块的文档字符串译文。

    Args:
        source_docs: 项目手写文档和译文目录所在的 `docs` 目录。
        locale: 目标语言代码。默认语言直接读取源码，不保存译文。
        modules: 需要覆盖的完整 Python 模块名。

    Returns:
        dict[str, str] | None: 非默认语言返回完整对象路径到译文的映射；默认语言返回 None。

    Raises:
        ValueError: 非默认语言缺少某个模块目录，或目录内容不是字符串映射。

    Examples:
        >>> _docstring_catalogs(Path("docs"), "zh", [])
        >>> _docstring_catalogs(Path("docs"), "zh", []) is None
        True
    """
    if locale == DEFAULT_LOCALE:
        return None
    translations: dict[str, str] = {}
    catalog_dir = source_docs / "i18n" / locale / "docstrings"
    for module in sorted(modules):
        path = catalog_dir / f"{module}.json"
        if not path.is_file():
            raise ValueError(f"缺少 {locale} 文档字符串目录 {path}")
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not all(
            isinstance(key, str) and isinstance(value, str) for key, value in data.items()
        ):
            raise ValueError(f"{path} 必须是从对象路径到译文的字符串映射")
        translations.update(data)
    return translations


def _docstring(
    node: ast.AST, identifier: str, translations: dict[str, str] | None,
) -> str:
    r"""优先返回字典中的译文，缺省时读取源码文档字符串。

    Args:
        node: 函数、类或模块的 AST 节点。
        identifier: 包含模块名的完整对象路径。
        translations: 非默认语言的文档字符串映射；`None` 表示读取源码。

    Returns:
        str: 当前语言可用的文档字符串；没有文档时返回空字符串。

    Raises:
        ValueError: 非默认语言的目录缺少该对象的译文。

    Examples:
        >>> node = ast.parse("def demo():\n    '说明。'\n").body[0]
        >>> _docstring(node, "demo.mod", None)
        '说明。'
    """
    original = ast.get_docstring(node) or ""
    if not original:
        return ""
    if translations is None:
        return original
    translated = translations.get(identifier)
    if translated is None:
        raise ValueError(f"缺少文档字符串译文：{identifier}")
    return translated


def _page_title(path: Path, fallback: str) -> str:
    """读取 Markdown 页面的一级标题，用于按当前语言生成导航。

    Args:
        path: 当前语言目录中的 Markdown 文件。
        fallback: 文件缺页时保留的默认导航名。

    Returns:
        str: 文件的一级标题；没有标题或文件时返回 `fallback`。

    Examples:
        >>> _page_title(Path("missing.md"), "概览")
        '概览'
    """
    if not path.is_file():
        return fallback
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def _definitions(py_path: Path) -> list[tuple[str, ast.AST, bool]]:
    """按源码顺序定位模块中的类、函数、方法和局部定义。

    Args:
        py_path: 含 Google 风格文档字符串的 UTF-8 Python 源文件。

    Returns:
        list[tuple[str, ast.AST, bool]]: 每项包含模块内限定名、定义节点和是否位于函数内部。

    References:
        Python [ast](https://docs.python.org/3/library/ast.html) 的函数和类定义节点。

    Examples:
        >>> from pathlib import Path
        >>> from mkgenerate.generate_docs import _definitions
        >>> names = [name for name, node, local in _definitions(Path("dstz/evpiece/frame.py")) if local]
        >>> "refinement.expand" in names
        True
    """
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    functions = (ast.FunctionDef, ast.AsyncFunctionDef)
    definitions = []
    for node in ast.walk(tree):
        if not isinstance(node, (*functions, ast.ClassDef)):
            continue
        names = [node.name]
        local = False
        scope = parents[node]
        while not isinstance(scope, ast.Module):
            if isinstance(scope, (*functions, ast.ClassDef)):
                names.append(scope.name)
                local |= isinstance(scope, functions)
            scope = parents[scope]
        definitions.append((".".join(reversed(names)), node, local))
    return sorted(definitions, key=lambda item: item[1].lineno)


def _local_function_docs(
    py_path: Path,
    module: str,
    *,
    link_usage: bool = False,
    translations: dict[str, str] | None = None,
    strings: dict | None = None,
) -> str:
    """为 mkdocstrings 无法直接收集的局部函数生成 API 说明。

    Args:
        py_path: UTF-8 Python 模块路径。
        module: 包含顶层包名的完整模块名，用于生成唯一锚点。
        link_usage: 默认 `False` 将用法写在原处。`True` 链接到同步生成的用法页。
        translations: 当前语言的文档字符串映射。缺省时读取 Python 源码。
        strings: 当前语言的界面字符串。缺省时使用中文。

    Returns:
        str: 追加到模块页面的 Markdown。没有局部函数时返回空字符串。

    References:
        `mkgenerate/generate_docs.py @ v0.0.8` 中的 `_definitions` 和生成页面的锚点约定。

    Examples:
        >>> from pathlib import Path
        >>> from mkgenerate.generate_docs import _local_function_docs
        >>> "refinement.expand" in _local_function_docs(Path("dstz/evpiece/frame.py"), "dstz.evpiece.frame")
        True
    """
    ui = (strings or _DEFAULT_STRINGS)["docs"]
    section_labels = {
        "Usage": ui["section_usage"],
        "Args": ui["section_args"],
        "Returns": ui["section_returns"],
        "Yields": ui["section_yields"],
        "Raises": ui["section_raises"],
        "References": ui["section_references"],
        "Examples": ui["section_examples"],
    }
    blocks = []
    for name, node, local in _definitions(py_path):
        if not local:
            continue
        signature = f"{name}({ast.unparse(node.args)})" if hasattr(node, "args") else name
        anchor = f"{module}.{name}".replace("__", r"\_\_")
        if link_usage:
            # 局部定义由这里直接生成，沿用 mkdocstrings 的标题与目录标记。
            kind = "class" if isinstance(node, ast.ClassDef) else "function"
            symbol = f'<code class="doc-symbol doc-symbol-heading doc-symbol-{kind}"></code>'
            label = f'<code class="doc-symbol doc-symbol-toc doc-symbol-{kind}"></code>&nbsp;{name}'
            blocks.append(f"### {symbol} `{signature}` {{#{anchor} data-toc-label='{label}'}}")
        else:
            blocks.append(f"### `{signature}`")
        doc = _docstring(node, f"{module}.{name}", translations)
        sections = re.split(r"(?m)^(Usage|Args|Returns|Yields|Raises|References|Examples):\n", doc)
        blocks.append(sections[0].strip())
        for index in range(1, len(sections), 2):
            title, content = sections[index:index + 2]
            body = textwrap.dedent(content).strip()
            if title == "Usage" and link_usage and body:
                blocks.append(f"[{ui['usage_link']} · {body.splitlines()[0]}][usage-{module}.{name}]")
                continue
            if title == "Examples":
                body = f"```pycon\n{body}\n```"
            elif title in {"Args", "Raises"}:
                body = re.sub(r"(?m)^(?=\S)", "- ", body)
            blocks.append(f"**{section_labels[title]}**\n\n{body}")
    if not blocks:
        return ""
    heading = f"\n## {ui['local_functions']}\n\n{ui['local_functions_note']}"
    return "\n\n".join([heading, *blocks]) + "\n"


def create_md_file(md_path: Path, package_name: str, py_path: Path, src_root: Path,
                   *, link_usage: bool = False,
                   translations: dict[str, str] | None = None,
                   strings: dict | None = None) -> None:
    """写入一个指向 Python 模块的 mkdocstrings 页面。

    Args:
        md_path: 输出页面的路径。
        package_name: 可导入的顶层包名。
        py_path: 要导出文档的模块文件。
        src_root: 顶层包目录。
        link_usage: `True` 使用配套模板在包简介下显示目录，并让局部函数链接到用法页。
            默认 `False` 将目录和局部函数用法直接写入 Markdown。
        translations: 当前语言的文档字符串映射。缺省时读取 Python 源码。
        strings: 当前语言的界面字符串。缺省时使用中文。

    Returns:
        None: 写入带下一级目录的包页或模块页，局部函数附在模块说明之后。

    References:
        [mkdocstrings 对象收集语法](https://mkdocstrings.github.io/usage/)。
        局部函数由本包 `_local_function_docs` 直接从源码读取。

    Examples:
        >>> from pathlib import Path
        >>> from tempfile import TemporaryDirectory
        >>> from mkgenerate.generate_docs import create_md_file
        >>> with TemporaryDirectory() as folder:
        ...     create_md_file(Path(folder) / 'edl.md', 'dstz', Path('dstz/edl.py'), Path('dstz'))
        ...     print((Path(folder) / 'edl.md').read_text(encoding='utf-8').strip().endswith('dstz.edl'))
        True
    """
    ui = (strings or _DEFAULT_STRINGS)["docs"]
    relative = py_path.relative_to(src_root)
    is_package = py_path.name == "__init__.py"
    module = relative.parent if is_package else relative.with_suffix("")
    reference = ".".join((package_name, *module.parts))
    content = f"::: {reference}\n"
    if is_package:
        rows = []
        for child in sorted(py_path.parent.iterdir()):
            if (child / "__init__.py").is_file():
                kind = ui["subpackage"]
                source, link = child / "__init__.py", f"{child.name}/index.md"
            elif child.suffix == ".py" and child != py_path:
                kind, source, link = ui["module"], child, f"{child.stem}.md"
            else:
                continue
            target = f"{reference}.{child.stem}"
            tree = ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
            doc = _docstring(tree, target, translations)
            purpose = doc.splitlines()[0].replace("|", r"\|") if doc else "—"
            rows.append(f"| [`{target}`]({link}) | {kind} | {purpose} |")
        if rows:
            title = ui["api_index"] if not module.parts else ui["package"].format(name=f"`{reference}`")
            table = "\n".join([
                f"| {ui['direct_members']} | {ui['kind']} | {ui['purpose']} |",
                "| --- | --- | --- |",
                *rows,
            ])
            content += "    options:\n      show_source: false\n"
            if link_usage:
                content += "      extra:\n        submodules: |\n" + textwrap.indent(table, "          ") + "\n"
            else:
                content = table + "\n\n" + content
            content = f"# {title}\n\n" + content
    md_path.parent.mkdir(parents=True, exist_ok=True)
    content += _local_function_docs(
        py_path, reference, link_usage=link_usage,
        translations=translations, strings=strings,
    )
    md_path.write_text(content, encoding="utf-8")


def _usage_page(
    py_path: Path,
    module: str,
    guide: Path,
    api: Path,
    titles: dict,
    *,
    translations: dict[str, str] | None = None,
    strings: dict | None = None,
) -> list[tuple[str, str]]:
    """用同一份函数文档生成任务说明、交互示例和对应的 API 链接。

    Args:
        py_path: 模块源码路径。只读取语法树，不导入模块。
        module: 用于匹配 API 锚点的完整模块名。
        guide: 待写入的使用文档路径。
        api: 同一模块的 API 页面路径。
        titles: 模块名到中文标题的映射，未配置时显示模块名。
        translations: 当前语言的文档字符串映射。缺省时读取 Python 源码。
        strings: 当前语言的界面字符串。缺省时使用中文。

    Returns:
        list[tuple[str, str]]: 写入一页 Markdown 后返回各任务的标题和模块内限定名，供总索引使用。

    Raises:
        ValueError: 某个定义缺少任务标题、使用说明、示例代码或预期输出。

    References:
        `docs/development/documentation.md @ v0.0.8` 的 `Usage` 与 `Examples` 格式。

    Examples:
        >>> from pathlib import Path
        >>> from tempfile import TemporaryDirectory
        >>> from mkgenerate.generate_docs import _usage_page
        >>> with TemporaryDirectory() as folder:
        ...     page = Path(folder) / "backend.md"
        ...     tasks = _usage_page(Path("dstz/math/backend.py"), "dstz.math.backend", page, page, {})
        ...     print(tasks[0][1])
        get_backend
    """
    ui = (strings or _DEFAULT_STRINGS)["docs"]
    api_path = Path(os.path.relpath(api, guide.parent)).as_posix()
    page_title = titles.get(module) or (ui["usage_home"] if "." not in module else module)
    blocks = [f"# {page_title}", f"[`{module}` {ui['api_reference']}]({api_path})"]
    if py_path.name == "__init__.py":
        links = []
        for child in sorted(py_path.parent.iterdir()):
            if (child / "__init__.py").is_file():
                link = f"{child.name}/index.md"
            elif child.suffix == ".py" and child != py_path:
                link = f"{child.stem}.md"
            else:
                continue
            target = f"{module}.{child.stem}"
            links.append(f"- [{titles.get(target, target)}]({link}) · `{target}`")
        if "." not in module:
            blocks.extend([ui["usage_intro_1"], ui["usage_intro_2"], ui["usage_intro_3"]])
        blocks.append("\n".join(links))

    internal = []
    tasks = []
    for name, node, local in _definitions(py_path):
        identifier = f"{module}.{name}"
        doc = _docstring(node, identifier, translations)
        sections = {key: textwrap.dedent(body).strip() for key, body in
                    re.findall(r"(?m)^(\w+):\n((?:    .*\n|\n)+)", doc + "\n")}
        title, _, usage = sections.get("Usage", "").partition("\n")
        examples = sections.get("Examples", "")
        if not title or not usage.strip():
            raise ValueError(f"{identifier} 的 Usage 需要任务标题和具体用法")
        if not any(example.want.strip() for example in doctest.DocTestParser().get_examples(examples)):
            raise ValueError(f"{identifier} 的 Examples 需要可执行的示例和预期输出")
        private = local or (node.name.startswith("_") and not node.name.startswith("__"))
        tasks.append((title, name))
        destination = internal if private else blocks
        level = "###" if private else "##"
        anchor = identifier.replace("__", r"\_\_")
        destination.extend([
            f"{level} {title} {{#usage-{anchor}}}",
            f"[`{name}` · {ui['api_more']}]({api_path}#{identifier})",
            usage.strip(),
            f"```pycon\n{examples}\n\n```",
        ])
    if internal:
        blocks.extend([f"## {ui['internal']}", ui["internal_note"], *internal])
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("\n\n".join(blocks).rstrip() + "\n", encoding="utf-8")
    return tasks


def build_nav_recursive(current_dir: Path, docs_root: Path, strings: dict | None = None) -> list:
    """为用法和 API 页面构建导航，优先展示各级索引。

    Args:
        current_dir: API 或使用指南的当前目录。使用指南以页面首行的标题作为导航名。
        docs_root: 页面路径的起点。
        strings: 当前语言的界面字符串。缺省时使用中文。

    Returns:
        list: MkDocs 使用的嵌套导航列表。

    References:
        [MkDocs 的 nav 配置](https://www.mkdocs.org/user-guide/configuration/#nav)。
        索引顺序和标题大小写遵循本项目的 API 导航约定。

    Examples:
        >>> from pathlib import Path
        >>> from mkgenerate.generate_docs import build_nav_recursive
        >>> build_nav_recursive(Path("docs/api"), Path("docs"))[0]
        {'API 索引': 'api/index.md'}
    """
    ui = (strings or _DEFAULT_STRINGS)["docs"]
    nav = []
    usage = current_dir.is_relative_to(docs_root / "guides/functions")
    items = sorted(current_dir.iterdir())
    index_file = current_dir / 'index.md'
    if index_file in items:
        title = (ui["api_index"] if current_dir == docs_root / "api"
                 else f"{current_dir.name} {ui['module_nav']}")
        if usage:
            title = index_file.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
        path = index_file.relative_to(docs_root).as_posix()
        nav.append({title: path})
        items.remove(index_file)
    for item in items:
        if item.is_dir():
            sub_nav = build_nav_recursive(item, docs_root, strings)
            if sub_nav:
                label = next(iter(sub_nav[0])) if usage else item.name
                if usage:
                    sub_nav[0] = {
                        (strings or _DEFAULT_STRINGS)["nav"]["overview"]: sub_nav[0][label]
                    }
                nav.append({label: sub_nav})
        elif item.is_file() and item.suffix == '.md':
            title = item.stem.upper() if item.stem in {'edl', 'enn'} else item.stem
            if usage:
                title = item.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
            path = item.relative_to(docs_root).as_posix()
            nav.append({title: path})
    return nav


def _first_navigation_path(entries: list) -> str | None:
    """返回导航分组中第一个页面路径。

    Args:
        entries: MkDocs 导航列表，可能包含嵌套分组。

    Returns:
        str | None: 第一个以字符串保存的页面路径；空列表返回 None。

    Examples:
        >>> _first_navigation_path([{"课程": [{"首页": "guides/index.md"}]}])
        'guides/index.md'
    """
    for item in entries:
        value = next(iter(item.values()))
        if isinstance(value, str):
            return value
        if isinstance(value, list):
            found = _first_navigation_path(value)
            if found:
                return found
    return None


def _localized_navigation(
    entries: list, docs_root: Path, title_root: Path | None = None,
) -> list:
    """用当前语言页面的一级标题替换导航文字。

    Args:
        entries: 配置文件中的导航列表。
        docs_root: 当前语言的文档根目录。
        title_root: 读取译文一级标题的目录；缺省时使用 `docs_root`。

    Returns:
        list: 叶子名称来自译文标题、分组名称来自首个子页面标题的导航。

    Examples:
        >>> _localized_navigation([{"首页": "index.md"}], Path("/missing"))
        [{'首页': 'index.md'}]
    """
    localized = []
    title_root = title_root or docs_root
    for item in entries:
        (label, value) = next(iter(item.items()))
        if isinstance(value, str):
            localized.append({_page_title(title_root / value, label): value})
            continue
        first_path = _first_navigation_path(value)
        group = _page_title(title_root / first_path, label) if first_path else label
        localized.append({group: _localized_navigation(value, docs_root, title_root)})
    return localized


def _locale_navigation(
    config: dict,
    docs_root: Path,
    locale: str,
    strings: dict,
    title_root: Path | None = None,
) -> list:
    """为一种语言生成完整导航。

    Args:
        config: 已解析的站点配置。
        docs_root: 当前语言的文档根目录。
        locale: ISO 639-1 语言代码。
        strings: 当前语言的界面字符串。
        title_root: 读取手写译文标题的目录；缺省时使用 `docs_root`。

    Returns:
        list: 可直接写入 MkDocs 语言配置的导航树。

    Examples:
        >>> config = {"usage_titles": {}, "guide_navigation": []}
        >>> _locale_navigation(config, Path("docs"), "zh", _DEFAULT_STRINGS)[0]
        {'首页': 'index.md'}
    """
    nav_strings = strings["nav"]
    api_root = docs_root / "api"
    usage_root = docs_root / "guides/functions"
    scholars_entry = _scholars_entry(config, locale, strings)
    if locale == DEFAULT_LOCALE:
        nav: list[dict] = [{nav_strings["home"]: "index.md"}]
        if config.get("tutorial_navigation"):
            nav.append({nav_strings["tutorial"]: config["tutorial_navigation"]})
        guides = list(config.get("guide_navigation", []))
        if usage_root.is_dir():
            guides.insert(1, {nav_strings["functions"]: build_nav_recursive(
                usage_root, docs_root, strings,
            )})
        if guides:
            nav.append({nav_strings["guides"]: guides})
        nav.append({nav_strings["api"]: build_nav_recursive(api_root, docs_root, strings)})
        if scholars_entry:
            nav.append(scholars_entry)
        if config.get("development_navigation"):
            nav.append({nav_strings["development"]: config["development_navigation"]})
        return nav

    nav = [{nav_strings["home"]: "index.md"}]
    if config.get("tutorial_navigation"):
        nav.append({
            nav_strings["tutorial"]: _localized_navigation(
                config["tutorial_navigation"], docs_root, title_root,
            ),
        })
    guides = _localized_navigation(
        config.get("guide_navigation", []), docs_root, title_root,
    )
    if usage_root.is_dir():
        guides.insert(1, {nav_strings["functions"]: build_nav_recursive(
            usage_root, docs_root, strings,
        )})
    if guides:
        nav.append({nav_strings["guides"]: guides})
    nav.append({nav_strings["api"]: build_nav_recursive(api_root, docs_root, strings)})
    if scholars_entry:
        nav.append(scholars_entry)
    if config.get("development_navigation"):
        nav.append({
            nav_strings["development"]: _localized_navigation(
                config["development_navigation"], docs_root, title_root,
            ),
        })
    return nav


def _scholars_entry(
    config: dict,
    locale: str,
    strings: dict,
) -> dict | None:
    """构造跳转到项目站学者面板的多语言导航项。

    Args:
        config: 已解析的站点配置；``scholars_url`` 指向项目站根地址。
        locale: ISO 639-1 语言代码，用来选择项目站的同语言入口。
        strings: 当前语言的完整界面字符串。

    Returns:
        dict | None: 配置了 ``scholars_url`` 时返回单个导航项，否则返回
        ``None``。

    Examples:
        >>> _scholars_entry(
        ...     {"scholars_url": "https://example.test/dstz/"},
        ...     "en",
        ...     {"nav": {"scholars": "Scholars"}},
        ... )
        {'Scholars': 'https://example.test/dstz/en/#scholars'}
    """
    base = config.get("scholars_url")
    if not isinstance(base, str) or not base.strip():
        return None
    language_path = "" if locale == DEFAULT_LOCALE else f"{locale}/"
    url = f"{base.rstrip('/')}/{language_path}#scholars"
    return {strings["nav"].get("scholars", _DEFAULT_STRINGS["nav"]["scholars"]): url}


def _generate(src_path: Path, config: dict, output_path: Path) -> None:
    """在独立目录生成配置、依赖清单以及相互链接的用法和 API 页面。

    Args:
        src_path: Python 包所在目录。
        config: 已解析的站点配置。`tutorial_navigation` 指定教程栏的课程和章节。
            提供非空 `usage_titles` 时同时生成用法与任务索引，`site_templates`
            指定配套主题模板。`site_url` 是 Read the Docs 环境之外的默认文档地址。
        output_path: 本次生成所用的空目录。

    Returns:
        None: 写入生成文件，手写 Markdown 由调用方单独处理。

    Raises:
        ValueError: 使用指南需要的任务说明或交互示例不完整。

    References:
        [MkDocs 配置项](https://www.mkdocs.org/user-guide/configuration/)。
        本项目在 `mkgenerate/mkinfo.json` 中指定 Markdown 扩展与数学渲染脚本。

    Examples:
        >>> import json
        >>> from pathlib import Path
        >>> from tempfile import TemporaryDirectory
        >>> from mkgenerate.generate_docs import _generate
        >>> config = json.loads(Path("mkgenerate/mkinfo.json").read_text(encoding="utf-8"))
        >>> with TemporaryDirectory() as folder:
        ...     _generate(Path("dstz"), config, Path(folder))
        ...     print((Path(folder) / "docs/api/edl.md").is_file())
        True
    """
    docs_path = output_path / "docs"
    package_name = src_path.name
    source_docs = src_path.parent / "docs"
    languages = _languages(config)
    default_locale = next(
        language["locale"] for language in languages if language.get("default", False)
    )
    docs_path.mkdir(parents=True, exist_ok=True)
    requirements_list = config.get('docs_requirements', [])
    if requirements_list:
        requirements_path = docs_path / 'requirements.txt'
        requirements_path.write_text('\n'.join(requirements_list) + '\n', encoding="utf-8")

    module_files = []
    for py_file in sorted(src_path.rglob("*.py")):
        if "__pycache__" in py_file.parts:
            continue
        relative_path = py_file.relative_to(src_path)
        md_file = relative_path.with_suffix(
            '.md') if py_file.name != '__init__.py' else relative_path.parent / 'index.md'
        parts = (relative_path.parent.parts if py_file.name == "__init__.py"
                 else relative_path.with_suffix("").parts)
        module = ".".join((package_name, *parts))
        module_files.append((py_file, module, md_file))
    module_names = [module for _, module, _ in module_files]
    use_usage = bool(config.get("usage_titles"))
    nav_by_locale: dict[str, list] = {}

    for language in languages:
        locale = language["locale"]
        strings = _strings(config, locale)
        docs_root = docs_path if locale == default_locale else docs_path / locale
        api_docs_path = docs_root / "api"
        usage_path = docs_root / "guides/functions"
        api_docs_path.mkdir(parents=True, exist_ok=True)
        translations = _docstring_catalogs(source_docs, locale, module_names)
        titles = (config.get("usage_titles", {}) if locale == default_locale
                  else language.get("usage_titles", {}))
        ui = strings["docs"]
        task_index = []
        for py_file, module, md_file in module_files:
            md_path = api_docs_path / md_file
            create_md_file(
                md_path, package_name, py_file, src_path,
                link_usage=use_usage,
                translations=translations, strings=strings,
            )
            if not use_usage:
                continue
            tasks = _usage_page(
                py_file, module, usage_path / md_file, md_path, titles,
                translations=translations, strings=strings,
            )
            if tasks:
                guide_title = _page_title(usage_path / md_file, titles.get(module, module))
                task_index.extend([
                    "", f"## {guide_title}", "",
                    f"| {ui['task_table']} | {ui['task_api']} |",
                    "| --- | --- |",
                ])
                for title, name in tasks:
                    identifier = f"{module}.{name}"
                    page = md_file.as_posix()
                    task_index.append(f"| [{title}][usage-{identifier}] "
                                      f"| [`{name}`](../../api/{page}#{identifier}) |")
        if usage_path.is_dir():
            with (usage_path / "index.md").open("a", encoding="utf-8") as index:
                index.write("\n".join(task_index) + "\n")
        localized_titles = (
            source_docs if locale == default_locale else source_docs / locale
        )
        nav_by_locale[locale] = _locale_navigation(
            config, docs_root, locale, strings, localized_titles,
        )

    nav_structure = nav_by_locale[default_locale]
    default_usage = docs_path / "guides/functions"
    multiple_languages = len(languages) > 1
    plugins: list = ["search"]
    if multiple_languages:
        language_configs = []
        for language in languages:
            locale = language["locale"]
            language_config = {
                "locale": locale,
                "name": language.get("name", locale),
                "default": locale == default_locale,
                "site_name": language.get("site_name", config["site_name"]),
                "site_description": language.get(
                    "site_description", config["site_description"],
                ),
            }
            if locale != default_locale:
                language_config["nav"] = nav_by_locale[locale]
            language_configs.append(language_config)
        plugins.append({
            "i18n": {
                "docs_structure": "folder",
                "fallback_to_default": False,
                "reconfigure_material": True,
                "reconfigure_search": True,
                "languages": language_configs,
            },
        })
        runtime = source_docs / "templates/site/i18n_runtime.py"
        if not runtime.is_file():
            raise ValueError(f"找不到多语言构建脚本 {runtime}")
        shutil.copyfile(runtime, docs_path / "i18n_runtime.py")
    if default_usage.is_dir():
        plugins.append("autorefs")
    plugins.append({
        "mkdocstrings": {
            "handlers": {"python": {
                "options": {
                    "show_root_heading": True, "show_source": True,
                    "show_symbol_type_heading": True,
                    "show_symbol_type_toc": True,
                    "filters": [],
                    "docstring_style": "google",
                    "docstring_options": {
                        "returns_named_value": False,
                        "returns_multiple_items": False,
                    },
                    "extra": {
                        "dstz_strings": _strings(config, default_locale)["docs"],
                    },
                },
            }},
        },
    })
    if multiple_languages:
        plugins[-1]["mkdocstrings"]["handlers"]["python"]["options"]["extensions"] = [
            "docs/i18n_runtime.py:DstzLocaleExtension",
        ]

    mkdocs_config = {
        'site_name': config['site_name'], 'site_description': config['site_description'],
        'repo_url': config['repo_url'], 'repo_name': config['repo_name'],
        'theme': config['theme'], 'nav': nav_structure,
        'markdown_extensions': config.get('markdown_extensions', []),
        'extra_css': config.get('extra_css', []),
        'extra_javascript': config.get('extra_javascript', []),
        'extra': {
            'site_strings': {
                language["locale"]: _strings(config, language["locale"])
                for language in languages
            },
        },
        'validation': {'nav': {'omitted_files': 'warn'}},
        'plugins': plugins,
    }

    if default_usage.is_dir():
        if config.get("site_templates"):
            mkdocs_config["theme"] = {**config["theme"], "custom_dir": config["site_templates"]}
        excluded = ["templates/"]
        if multiple_languages:
            excluded.extend(["i18n/", "i18n_runtime.py"])
            mkdocs_config["hooks"] = ["docs/i18n_runtime.py"]
        mkdocs_config["exclude_docs"] = "\n".join(excluded)
        mkdocs_config["plugins"][-1]["mkdocstrings"]["custom_templates"] = "docs/templates"
    text = yaml.safe_dump(mkdocs_config, sort_keys=False, allow_unicode=True)
    # MkDocs 用 !!python/name: 引用回调；JSON 不能直接表示标签，输出时去掉引号。
    text = re.sub(r"(['\"])(!!python/name:[^'\"]+)\1", r"\2", text)
    if config.get("site_url"):
        # 由 MkDocs 在部署时解析当前版本的网址，保持本地生成结果可复现。
        default_url = json.dumps(config["site_url"])
        text += f"site_url: !ENV [READTHEDOCS_CANONICAL_URL, {default_url}]\n"
    (output_path / 'mkdocs.yml').write_text(text, encoding="utf-8")


def _synchronize(
    generated: Path,
    target: Path,
    *,
    check: bool,
    export: bool = False,
    locales: tuple[str, ...] = (),
) -> None:
    """逐一核对或更新生成文件，保留调用者维护的页面。

    Args:
        generated: 当前源码和配置对应的生成目录。
        target: 保存 `mkdocs.yml` 与 `docs` 的目标目录。
        check: `True` 只报告差异，`False` 写入缺失或过期的生成文件。
        export: 默认 False，同步项目生成文件。True 为独立导出，拒绝覆盖不同内容。
        locales: 除默认中文外需要检查生成页面的语言代码。缺省时不检查其他语言。

    Returns:
        None: 不删除目标目录中的任何文件。

    Raises:
        SystemExit: 只读检查发现差异、存在孤立 API 或用法页面，或目标路径有冲突。

    References:
        同步与独立导出的文件保留规则见 `docs/development/documentation.md @ v0.0.8`。

    Examples:
        >>> from pathlib import Path
        >>> from tempfile import TemporaryDirectory
        >>> from mkgenerate.generate_docs import _synchronize
        >>> with TemporaryDirectory() as folder:
        ...     root = Path(folder)
        ...     print(_synchronize(root, root, check=True))
        None
    """
    expected = {path.relative_to(generated) for path in generated.rglob("*") if path.is_file()}
    sections = [Path("docs/api"), Path("docs/guides/functions")]
    for locale in locales:
        sections.extend([Path("docs") / locale / "api",
                         Path("docs") / locale / "guides/functions"])
    existing = {path.relative_to(target) for section in sections
                for path in (target / section).rglob("*.md")}
    orphaned = existing - expected
    changed = []
    conflicts = []
    for relative in sorted(expected):
        current = target / relative
        source = generated / relative
        if not current.resolve().is_relative_to(target.resolve()):
            conflicts.append(relative)
            continue
        if current.is_file() and current.read_bytes() == source.read_bytes():
            continue
        if (export and current.exists()) or current.is_symlink() or current.is_dir():
            conflicts.append(relative)
        changed.append(relative)
    if check and changed:
        print("待同步文件（运行生成器的 --sync）", *changed, sep="\n", file=sys.stderr)
    if orphaned:
        print("没有对应模块的生成页面，请核对", *sorted(orphaned), sep="\n", file=sys.stderr)
    if conflicts:
        print("目标路径冲突，未写入", *conflicts, sep="\n", file=sys.stderr)
    if (check and changed) or orphaned or conflicts:
        raise SystemExit(1)
    for relative in changed:
        current = target / relative
        current.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(generated / relative, current)


def _check_localized_pages(docs_root: Path, locales: tuple[str, ...]) -> None:
    """核对手写页面在不同语言目录中保持一一对应。

    Args:
        docs_root: 文档源目录。
        locales: 除默认语言外，需要核对的页面语言代码。

    Returns:
        None: 所有语言的手写页面均与默认语言同路径时正常返回。

    Raises:
        SystemExit: 任一语言缺少页面，或出现默认语言没有的额外页面。

    Examples:
        >>> from pathlib import Path
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     root = Path(folder)
        ...     (root / "en").mkdir()
        ...     _ = (root / "index.md").write_text("首页", encoding="utf-8")
        ...     _ = (root / "en/index.md").write_text("Home", encoding="utf-8")
        ...     _ = _check_localized_pages(root, ("en",))
    """
    authored = set()
    for path in docs_root.rglob("*.md"):
        relative = path.relative_to(docs_root)
        if relative.parts[0] in (*locales, "i18n"):
            continue
        if relative.parts[0] == "api" or relative.parts[:2] == ("guides", "functions"):
            continue
        authored.add(relative)
    problems: list[str] = []
    for locale in locales:
        localized_root = docs_root / locale
        localized = set()
        if localized_root.is_dir():
            for path in localized_root.rglob("*.md"):
                relative = path.relative_to(localized_root)
                if relative.parts[0] == "api" or relative.parts[:2] == ("guides", "functions"):
                    continue
                localized.add(relative)
        problems.extend(f"缺少 {locale} 页面：{path.as_posix()}" for path in sorted(authored - localized))
        problems.extend(f"{locale} 多出页面：{path.as_posix()}" for path in sorted(localized - authored))
    if problems:
        print("手写页面语言目录不一致，请补齐或移除", *problems, sep="\n", file=sys.stderr)
        raise SystemExit(1)


def _copy_localized_files(source: Path, destination: Path) -> None:
    """复制一种语言目录中的手写页面和非生成资源。

    Args:
        source: 项目中的 `docs/<locale>` 源目录。
        destination: 独立导出目录中的对应语言目录。

    Returns:
        None: 保留相对路径复制页面、图片、样式和其他附件，跳过生成目录。

    Examples:
        >>> from pathlib import Path
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     root = Path(folder)
        ...     (root / "source/illustrations").mkdir(parents=True)
        ...     _ = (root / "source/illustrations/demo.png").write_bytes(b"png")
        ...     _ = _copy_localized_files(root / "source", root / "target")
        ...     (root / "target/illustrations/demo.png").read_bytes()
        b'png'
    """
    for path in sorted(source.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(source)
        if relative.parts[0] == "api" or relative.parts[:2] == ("guides", "functions"):
            continue
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)


def main() -> None:
    """从命令行导出独立站点，或同步、检查当前项目的生成文件。

    **Args:** 无函数参数。从命令行读取包路径、配置 `--config`、可选首页 `--readme`
    及互斥的 `--sync`、`--check`、`-o`（`--output_dir`）模式。

    Returns:
        None: `--sync` 更新本项目生成文件，`--check` 只检查。
            默认输出到脚本旁的 `out` 目录，`-o` 可另选路径。

    Raises:
        SystemExit: 参数冲突、输入缺失、文档过期或存在孤立 API 或用法页。

    References:
        `docs/development/documentation.md @ v0.0.8` 中的文档维护流程。

    Examples:
        >>> import subprocess, sys
        >>> command = [sys.executable, 'mkgenerate/generate_docs.py', 'dstz', '--check']
        >>> subprocess.run(command, capture_output=True, check=True).returncode
        0
    """
    script_dir = Path(__file__).resolve().parent
    project = script_dir.parent
    site_config = script_dir / "mkinfo.json"
    parser = argparse.ArgumentParser(description="生成、同步或检查 MkDocs 文档。")
    parser.add_argument("package_path", type=Path, help="Python 包目录")
    parser.add_argument("--config", type=Path, default=site_config, help="站点配置")
    parser.add_argument("--readme", type=Path, help="为独立导出指定首页")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("-o", "--output_dir", type=Path, help="独立导出的目标目录")
    mode.add_argument("--check", action="store_true", help="只检查项目中的文档是否同步")
    mode.add_argument("--sync", action="store_true", help="更新项目导航、依赖、函数用法和 API 页面")
    args = parser.parse_args()
    if not args.package_path.is_dir():
        parser.error(f"找不到包目录 {args.package_path}")
    if (args.sync or args.check) and args.readme:
        parser.error("--readme 仅用于导出独立站点")
    if args.check and not args.config.is_file():
        parser.error(f"找不到配置 {args.config}")
    config = load_or_create_config(args.config)
    if config is None:
        raise SystemExit(1)
    languages = _languages(config)
    default_locale = next(
        language["locale"] for language in languages if language.get("default", False)
    )
    locales = tuple(
        language["locale"] for language in languages if language["locale"] != default_locale
    )
    package = args.package_path.resolve()
    if (args.config.resolve() != site_config and site_config.is_file()
            and (config.get("guide_navigation") or config.get("tutorial_navigation"))
            and package.parent == project):
        defaults = json.loads(site_config.read_text(encoding="utf-8"))
        if package.name in defaults.get("usage_titles", {}):
            for key in ("usage_titles", "markdown_extensions", "extra_css", "extra_javascript"):
                if key in defaults:
                    config.setdefault(key, defaults[key])
    homepage = args.readme or project / config.get("homepage", "README.md")
    if not homepage.is_file():
        parser.error(f"找不到文档首页 {homepage}")
    with TemporaryDirectory() as folder:
        generated = Path(folder)
        try:
            _generate(package, config, generated)
        except ValueError as error:
            parser.error(str(error))
        if args.check or args.sync:
            if args.check:
                _check_localized_pages(project / "docs", locales)
            _synchronize(generated, project, check=args.check, locales=locales)
            return
        target = (args.output_dir or script_dir / "out").resolve()
        if (target == project or target.is_relative_to(project / "docs")
                or target.is_relative_to(package)):
            parser.error("独立导出请使用单独的目录。更新当前项目请用 --sync")
        shutil.copyfile(homepage, generated / "docs/index.md")
        assets = project / "docs/assets"
        if assets.is_dir():
            shutil.copytree(assets, generated / "docs/assets")
        # 旧配置随使用文档复制课程，配置独立教程栏后只在导出该栏时复制。
        excluded_guides = {"functions"}
        if "tutorial_navigation" in config:
            excluded_guides.add("tutorial")
        for section, directory in (("usage_titles", "templates"), ("extra_css", "stylesheets"),
                                   ("guide_navigation", "guides"), ("tutorial_navigation", "guides/tutorial"),
                                   ("development_navigation", "development")):
            if config.get(section):
                shutil.copytree(
                    project / "docs" / directory, generated / "docs" / directory, dirs_exist_ok=True,
                    ignore=lambda path, names: excluded_guides if Path(path) == project / "docs/guides" else set(),
                )
        catalogs = project / "docs/i18n"
        if locales and catalogs.is_dir():
            shutil.copytree(catalogs, generated / "docs/i18n", dirs_exist_ok=True)
        for locale in locales:
            source = project / "docs" / locale
            if source.is_dir():
                _copy_localized_files(source, generated / "docs" / locale)
        _synchronize(generated, target, check=False, export=True, locales=locales)
        print(f"文档已导出到 {target}")


if __name__ == "__main__":
    main()
