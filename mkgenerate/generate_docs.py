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


def _local_function_docs(py_path: Path, module: str, *, link_usage: bool = False) -> str:
    """为 mkdocstrings 无法直接收集的局部函数生成 API 说明。

    Args:
        py_path: UTF-8 Python 模块路径。
        module: 包含顶层包名的完整模块名，用于生成唯一锚点。
        link_usage: 默认 `False` 将用法写在原处。`True` 链接到同步生成的用法页。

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
        doc = ast.get_docstring(node) or ""
        sections = re.split(r"(?m)^(Usage|Args|Returns|Yields|Raises|References|Examples):\n", doc)
        blocks.append(sections[0].strip())
        for index in range(1, len(sections), 2):
            title, content = sections[index:index + 2]
            body = textwrap.dedent(content).strip()
            if title == "Usage" and link_usage and body:
                blocks.append(f"[查看用法 · {body.splitlines()[0]}][usage-{module}.{name}]")
                continue
            if title == "Examples":
                body = f"```pycon\n{body}\n```"
            elif title in {"Args", "Raises"}:
                body = re.sub(r"(?m)^(?=\S)", "- ", body)
            blocks.append(f"**{title}**\n\n{body}")
    if not blocks:
        return ""
    heading = "\n## 局部函数\n\n这些函数仅在外层函数内可用。示例通过外层函数调用。"
    return "\n\n".join([heading, *blocks]) + "\n"


def create_md_file(md_path: Path, package_name: str, py_path: Path, src_root: Path,
                   *, link_usage: bool = False) -> None:
    """写入一个指向 Python 模块的 mkdocstrings 页面。

    Args:
        md_path: 输出页面的路径。
        package_name: 可导入的顶层包名。
        py_path: 要导出文档的模块文件。
        src_root: 顶层包目录。
        link_usage: `True` 使用配套模板在包简介下显示目录，并让局部函数链接到用法页。
            默认 `False` 将目录和局部函数用法直接写入 Markdown。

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
    relative = py_path.relative_to(src_root)
    is_package = py_path.name == "__init__.py"
    module = relative.parent if is_package else relative.with_suffix("")
    reference = ".".join((package_name, *module.parts))
    content = f"::: {reference}\n"
    if is_package:
        rows = []
        for child in sorted(py_path.parent.iterdir()):
            if (child / "__init__.py").is_file():
                kind, source, link = "子包", child / "__init__.py", f"{child.name}/index.md"
            elif child.suffix == ".py" and child != py_path:
                kind, source, link = "模块", child, f"{child.stem}.md"
            else:
                continue
            target = f"{reference}.{child.stem}"
            doc = ast.get_docstring(ast.parse(source.read_text(encoding="utf-8"), filename=str(source)))
            purpose = doc.splitlines()[0].replace("|", r"\|") if doc else "暂无说明"
            rows.append(f"| [`{target}`]({link}) | {kind} | {purpose} |")
        if rows:
            title = "API 索引" if not module.parts else f"`{reference}` 包"
            table = "\n".join(["| 直属成员 | 类型 | 用途 |", "| --- | --- | --- |", *rows])
            content += "    options:\n      show_source: false\n"
            if link_usage:
                content += "      extra:\n        submodules: |\n" + textwrap.indent(table, "          ") + "\n"
            else:
                content = table + "\n\n" + content
            content = f"# {title}\n\n" + content
    md_path.parent.mkdir(parents=True, exist_ok=True)
    content += _local_function_docs(py_path, reference, link_usage=link_usage)
    md_path.write_text(content, encoding="utf-8")


def _usage_page(py_path: Path, module: str, guide: Path, api: Path, titles: dict) -> list[tuple[str, str]]:
    """用同一份函数文档生成任务说明、交互示例和对应的 API 链接。

    Args:
        py_path: 模块源码路径。只读取语法树，不导入模块。
        module: 用于匹配 API 锚点的完整模块名。
        guide: 待写入的使用文档路径。
        api: 同一模块的 API 页面路径。
        titles: 模块名到中文标题的映射，未配置时显示模块名。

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
    api_path = Path(os.path.relpath(api, guide.parent)).as_posix()
    blocks = [f"# {titles.get(module, module)}", f"[`{module}` 的 API]({api_path})"]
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
            blocks.append("在表格左列找到想做的事，点进去看数据怎么准备、选项怎么选、结果怎么读。"
                          "如果已有函数名，查右列可直接打开它的 API。")
            blocks.append("每个示例都可以单独运行。`>>>` 和 `...` 是 Python 的输入提示符，"
                          "不带提示符的行是预期输出。要在脚本中运行，只复制提示符后面的代码，保留续行缩进。")
            blocks.append("在 API 中，先看函数签名和参数表 `Parameters`。`required` 表示必须传入，"
                          "其余参数可以省略，省略时使用 `Default` 列的值。`Returns` 解释返回的各项，"
                          "`Raises` 列出出错条件，`References` 指向原文或源码。点击“查看用法”可以回到示例。")
        blocks.append("\n".join(links))

    internal = []
    tasks = []
    for name, node, local in _definitions(py_path):
        doc = ast.get_docstring(node) or ""
        sections = {key: textwrap.dedent(body).strip() for key, body in
                    re.findall(r"(?m)^(\w+):\n((?:    .*\n|\n)+)", doc + "\n")}
        title, _, usage = sections.get("Usage", "").partition("\n")
        examples = sections.get("Examples", "")
        identifier = f"{module}.{name}"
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
            f"[`{name}` · 查看原理和参数]({api_path}#{identifier})",
            usage.strip(),
            f"```pycon\n{examples}\n\n```",
        ])
    if internal:
        blocks.extend(["## 内部实现", "这些辅助函数供阅读源码和调试时参考。", *internal])
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("\n\n".join(blocks).rstrip() + "\n", encoding="utf-8")
    return tasks


def build_nav_recursive(current_dir: Path, docs_root: Path) -> list:
    """为用法和 API 页面构建导航，优先展示各级索引。

    Args:
        current_dir: API 或使用指南的当前目录。使用指南以页面首行的标题作为导航名。
        docs_root: 页面路径的起点。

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
    nav = []
    usage = current_dir.is_relative_to(docs_root / "guides/functions")
    items = sorted(current_dir.iterdir())
    index_file = current_dir / 'index.md'
    if index_file in items:
        title = "API 索引" if current_dir == docs_root / "api" else current_dir.name + " 模块"
        if usage:
            title = index_file.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
        path = index_file.relative_to(docs_root).as_posix()
        nav.append({title: path})
        items.remove(index_file)
    for item in items:
        if item.is_dir():
            sub_nav = build_nav_recursive(item, docs_root)
            if sub_nav:
                label = next(iter(sub_nav[0])) if usage else item.name
                if usage:
                    sub_nav[0] = {"概览": sub_nav[0][label]}
                nav.append({label: sub_nav})
        elif item.is_file() and item.suffix == '.md':
            title = item.stem.upper() if item.stem in {'edl', 'enn'} else item.stem
            if usage:
                title = item.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ")
            path = item.relative_to(docs_root).as_posix()
            nav.append({title: path})
    return nav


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
    api_docs_path = docs_path / "api"
    usage_path = docs_path / "guides/functions"
    package_name = src_path.name
    api_docs_path.mkdir(parents=True)
    requirements_list = config.get('docs_requirements', [])
    if requirements_list:
        requirements_path = docs_path / 'requirements.txt'
        requirements_path.write_text('\n'.join(requirements_list) + '\n', encoding="utf-8")

    titles = config.get("usage_titles", {})
    task_index = []
    for py_file in sorted(src_path.rglob("*.py")):
        if "__pycache__" in py_file.parts:
            continue
        relative_path = py_file.relative_to(src_path)
        md_file = relative_path.with_suffix(
            '.md') if py_file.name != '__init__.py' else relative_path.parent / 'index.md'
        md_path = api_docs_path / md_file
        create_md_file(md_path, package_name, py_file, src_path, link_usage=bool(titles))
        if titles:
            parts = relative_path.parent.parts if py_file.name == "__init__.py" else relative_path.with_suffix("").parts
            module = ".".join((package_name, *parts))
            tasks = _usage_page(py_file, module, usage_path / md_file, md_path, titles)
            if tasks:
                task_index.extend(["", f"## {titles.get(module, module)}", "",
                                   "| 想做的事 | API |", "| --- | --- |"])
                for title, name in tasks:
                    identifier = f"{module}.{name}"
                    page = md_file.as_posix()
                    task_index.append(f"| [{title}][usage-{identifier}] "
                                      f"| [`{name}`](../../api/{page}#{identifier}) |")
    nav_structure: list[dict] = [{'首页': 'index.md'}]
    if config.get("tutorial_navigation"):
        nav_structure.append({"教程": config["tutorial_navigation"]})
    guides = list(config.get("guide_navigation", []))
    if usage_path.is_dir():
        with (usage_path / "index.md").open("a", encoding="utf-8") as index:
            index.write("\n".join(task_index) + "\n")
        guides.insert(1, {"函数使用指南": build_nav_recursive(usage_path, docs_path)})
    if guides:
        nav_structure.append({'使用文档': guides})
    nav_structure.append({'API': build_nav_recursive(api_docs_path, docs_path)})
    if config.get('development_navigation'):
        nav_structure.append({'开发文档': config['development_navigation']})

    mkdocs_config = {
        'site_name': config['site_name'], 'site_description': config['site_description'],
        'repo_url': config['repo_url'], 'repo_name': config['repo_name'],
        'theme': config['theme'], 'nav': nav_structure,
        'markdown_extensions': config.get('markdown_extensions', []),
        'extra_css': config.get('extra_css', []),
        'extra_javascript': config.get('extra_javascript', []),
        'validation': {'nav': {'omitted_files': 'warn'}},
        'plugins': [
            'search',
            {'mkdocstrings': {
                'handlers': {'python': {
                    'options': {
                        'show_root_heading': True, 'show_source': True,
                        'show_symbol_type_heading': True,
                        'show_symbol_type_toc': True,
                        'filters': [],
                        'docstring_style': 'google',
                        'docstring_options': {
                            'returns_named_value': False,
                            'returns_multiple_items': False,
                        },
                    }
                }}
            }}
        ],
    }

    if usage_path.is_dir():
        if config.get("site_templates"):
            mkdocs_config["theme"] = {**config["theme"], "custom_dir": config["site_templates"]}
        mkdocs_config["exclude_docs"] = "templates/"
        mkdocs_config["plugins"][-1]["mkdocstrings"]["custom_templates"] = "docs/templates"
        mkdocs_config["plugins"].insert(1, "autorefs")
    text = yaml.safe_dump(mkdocs_config, sort_keys=False, allow_unicode=True)
    # MkDocs 用 !!python/name: 引用回调；JSON 不能直接表示标签，输出时去掉引号。
    text = re.sub(r"(['\"])(!!python/name:[^'\"]+)\1", r"\2", text)
    if config.get("site_url"):
        # 由 MkDocs 在部署时解析当前版本的网址，保持本地生成结果可复现。
        default_url = json.dumps(config["site_url"])
        text += f"site_url: !ENV [READTHEDOCS_CANONICAL_URL, {default_url}]\n"
    (output_path / 'mkdocs.yml').write_text(text, encoding="utf-8")


def _synchronize(generated: Path, target: Path, *, check: bool, export: bool = False) -> None:
    """逐一核对或更新生成文件，保留调用者维护的页面。

    Args:
        generated: 当前源码和配置对应的生成目录。
        target: 保存 `mkdocs.yml` 与 `docs` 的目标目录。
        check: `True` 只报告差异，`False` 写入缺失或过期的生成文件。
        export: 默认 False，同步项目生成文件。True 为独立导出，拒绝覆盖不同内容。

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
    existing = {path.relative_to(target) for section in ("docs/api", "docs/guides/functions")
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
            _synchronize(generated, project, check=args.check)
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
        _synchronize(generated, target, check=False, export=True)
        print(f"文档已导出到 {target}")


if __name__ == "__main__":
    main()
