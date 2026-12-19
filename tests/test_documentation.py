"""从命令行验证文档分区、同步和独立导出，所有写入均在临时项目中。"""

import ast
import doctest
import json
import re
import runpy
import shutil
import subprocess
import sys
from html import unescape
from pathlib import Path
from types import FrameType, SimpleNamespace
from urllib.parse import parse_qs, urljoin, urlsplit

import pytest

yaml = pytest.importorskip("yaml")
ROOT = Path(__file__).resolve().parents[1]
LOCALIZED = ("en", "ja", "ko", "fr", "es", "de", "pt", "ru", "it")


def _run(project: Path, *arguments: str) -> subprocess.CompletedProcess:
    """在指定项目里调用正式文档生成器。

    Args:
        project: 含生成器和源码的仓库根目录。
        *arguments: 传给生成器的模式和可选参数。

    Returns:
        subprocess.CompletedProcess: 退出码与标准输出、错误输出。

    Examples:
        >>> _run(ROOT, "--check").returncode
        0
    """
    return subprocess.run(
        [sys.executable, "-B", "mkgenerate/generate_docs.py", "dstz", *arguments],
        cwd=project, capture_output=True, text=True, timeout=120, check=False,
    )


def _snapshot(folder: Path) -> dict[Path, bytes]:
    """读取目录中所有文件，便于检查内容与路径是否改变。

    Args:
        folder: 需要比较的目录。

    Returns:
        dict[Path, bytes]: 相对路径到文件内容的映射。

    Examples:
        >>> Path("index.md") in _snapshot(ROOT / "docs")
        True
    """
    return {path.relative_to(folder): path.read_bytes()
            for path in folder.rglob("*") if path.is_file()}


def _documented_strings(path: Path, module: str) -> dict[str, str]:
    r"""收集模块及其嵌套定义的完整文档字符串。

    Args:
        path: 待解析的 Python 源文件。
        module: 包含顶层包名的完整模块名。

    Returns:
        dict[str, str]: 词法限定对象路径到源码文档字符串的映射。

    Examples:
        >>> from ast import parse
        >>> node = parse("def f():\n    '说明。'\n")
        >>> _documented_strings_from_tree(node, "demo")["demo.f"]
        '说明。'
    """
    return _documented_strings_from_tree(ast.parse(path.read_text(encoding="utf-8")), module)


def _documented_strings_from_tree(tree: ast.Module, module: str) -> dict[str, str]:
    r"""从语法树收集文档字符串，保留函数和类中的词法嵌套。

    Args:
        tree: 已解析的 Python 模块。
        module: 包含顶层包名的完整模块名。

    Returns:
        dict[str, str]: 完整对象路径到文档字符串的映射。

    Examples:
        >>> from ast import parse
        >>> node = parse("def f():\n    '说明。'\n")
        >>> _documented_strings_from_tree(node, "demo")["demo.f"]
        '说明。'
    """
    found = {}

    def record_attributes(body: list[ast.stmt], names: tuple[str, ...]) -> None:
        r"""记录紧跟在赋值语句后的属性文档字符串。

        Args:
            body: 模块或类的主体语句。
            names: 当前外层类名。

        Returns:
            None: 将属性文档加入结果。

        Examples:
            >>> tree = ast.parse("value = 1\n'说明。'\n")
            >>> _documented_strings_from_tree(tree, "demo")["demo.value"]
            '说明。'
        """
        for assignment, following in zip(body, body[1:]):
            if not isinstance(assignment, (ast.Assign, ast.AnnAssign)):
                continue
            if not (
                isinstance(following, ast.Expr)
                and isinstance(following.value, ast.Constant)
                and isinstance(following.value.value, str)
            ):
                continue
            doc = ast.get_docstring(ast.Module(body=[following], type_ignores=[]))
            if not doc:
                continue
            targets = assignment.targets if isinstance(assignment, ast.Assign) else [assignment.target]
            for target in targets:
                if isinstance(target, ast.Name):
                    found[".".join((module, *names, target.id))] = doc

    def visit(node: ast.AST, names: tuple[str, ...]) -> None:
        """递归访问定义并沿用外层词法作用域。

        Args:
            node: 当前语法树节点。
            names: 当前外层类与函数名。

        Returns:
            None: 将带文档字符串的对象加入结果。

        Examples:
            >>> callable(visit)
            True
        """
        if isinstance(node, ast.Module):
            doc = ast.get_docstring(node)
            if doc:
                found[module] = doc
            record_attributes(node.body, ())
            for child in node.body:
                visit(child, ())
            return
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            qualified = ".".join((module, *names, node.name))
            doc = ast.get_docstring(node)
            if doc:
                found[qualified] = doc
            if isinstance(node, ast.ClassDef):
                record_attributes(node.body, (*names, node.name))
            for child in node.body:
                visit(child, (*names, node.name))
            return
        for child in ast.iter_child_nodes(node):
            visit(child, names)

    visit(tree, ())
    return found


def _docstring_section(doc: str, title: str) -> str:
    """提取 Google 风格文档字符串中的一个区块。

    Args:
        doc: 完整文档字符串。
        title: 需要提取的英文区块名。

    Returns:
        str: 去掉首尾空白后的区块正文；区块不存在时返回空字符串。

    Examples:
        >>> _docstring_section("正文。\\n\\nExamples:\\n    >>> 1 + 1\\n    2", "Examples")
        '>>> 1 + 1\\n    2'
    """
    match = re.search(rf"(?m)^{re.escape(title)}:\n", doc)
    if not match:
        return ""
    remaining = doc[match.end():]
    next_section = re.search(r"(?m)^[A-Z][A-Za-z]+:\n", remaining)
    return (remaining[:next_section.start()] if next_section else remaining).strip()


def _translation_skeleton(text: str) -> dict[str, list]:
    """提取翻译时必须保持一致的 Markdown 结构。

    数学公式可翻译 `\\text{}` 中显示给读者的文字，其余公式内容保持一致。

    Args:
        text: 中文源页面或对应译文的 Markdown。

    Returns:
        dict[str, list]: 代码块、公式、链接目标、锚点、指令和标题层级。

    Examples:
        >>> _translation_skeleton("# 标题\\n\\n```py\\nx = 1\\n```")["headings"]
        [1]
    """
    normalized = re.sub(r"\\text\{[^{}]*\}", r"\\text{...}", text)
    fences = re.findall(r"```[^\n]*\n.*?```", normalized, re.S)
    return {
        "fences": [fence for fence in fences if not fence.startswith("```mermaid\n")],
        "diagrams": [
            fence.splitlines()[0] for fence in fences if fence.startswith("```mermaid\n")
        ],
        "math": re.findall(r"\$\$.*?\$\$", normalized, re.S),
        "links": sorted(
            destination.strip().split()[0]
            for destination in re.findall(r"\]\(([^)]+)\)", normalized)
        ),
        "html_targets": sorted(re.findall(r'(?:href|src)="([^"]+)"', normalized)),
        "reference_targets": sorted(
            re.findall(r"(?m)^\[[^\]]+\]:\s*(\S+)", normalized)
        ),
        "anchors": re.findall(r"\{#([^}]+)\}", normalized),
        "directives": re.findall(
            r"(?m)^\s*(?:!{3}|\?{3}\+?)\s+([\w-]+)", normalized
        ),
        "headings": [
            len(marker) for marker in re.findall(r"(?m)^(#{1,6}) ", normalized)
        ],
    }


def test_markdown_front_matter_parses() -> None:
    """验证各语言 Markdown 页首的 YAML front matter 可以正常解析。

    Args:
        无。遍历仓库 `docs/` 下以 `---` 开头的 Markdown 文件。

    Returns:
        None: 所有 front matter 块均可由 YAML 解析。

    Examples:
        >>> callable(test_markdown_front_matter_parses)
        True
    """
    for path in sorted((ROOT / "docs").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            continue
        match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        assert match is not None, path
        try:
            yaml.safe_load(match.group(1))
        except yaml.YAMLError as error:
            pytest.fail(f"{path} front matter 无法解析：{error}")


def test_documentation_sections() -> None:
    """验证各栏的导航只包含本栏页面，每个页面恰好出现一次。

    **Args:** 无需传参。读取项目导航与文档目录。

    Returns:
        None: 栏目边界、页面集合和当前源码均与生成配置吻合。

    Examples:
        >>> test_documentation_sections()
    """
    # 只读取导航结构，保留 MkDocs 的 !ENV 标签参数，不读取部署环境。
    config = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    assert config["plugins"][1]["i18n"]["fallback_to_default"] == "false"
    home, tutorials, guides, api, papers, development = config["nav"]
    assert home == {"首页": "index.md"}
    assert papers == {"论文库": "https://ztxtech.github.io/dstz/#papers"}
    for language in config["plugins"][1]["i18n"]["languages"]:
        locale = language["locale"]
        if locale == "zh":
            continue
        template = ROOT / "data" / "i18n" / "gallery" / locale / "template.yml"
        label = yaml.safe_load(template.read_text(encoding="utf-8"))["论文库"]
        assert language["nav"][4] == {label: f"https://ztxtech.github.io/dstz/{locale}/#papers"}
    assert list(tutorials) == ["教程"]
    (course,) = tutorials["教程"]
    assert course["动手学证据理论"][0] == {"学习路线": "guides/tutorial/index.md"}
    for item in course["动手学证据理论"]:
        ((label, path),) = item.items()
        lesson = (ROOT / "docs" / path).read_text(encoding="utf-8")
        chapter = re.search(r"^# (\d+　.+)$", lesson, re.MULTILINE)
        if chapter:
            assert label == chapter.group(1), path
            number = label.split()[0]
            for section, heading in enumerate(re.findall(r"^## (.+)$", lesson, re.MULTILINE), 1):
                assert heading.startswith(f"{number}.{section}　"), (path, heading)
    for section, label, directory in (
        (course, "动手学证据理论", "guides/tutorial"),
        (guides, "使用文档", "guides"), (api, "API", "api"),
        (development, "开发文档", "development"),
    ):
        assert list(section) == [label]
        queue = list(section[label])
        pages = []
        while queue:
            (entry,) = queue.pop().values()
            if isinstance(entry, list):
                queue.extend(entry)
            else:
                pages.append(entry)
        expected = set((ROOT / "docs" / directory).rglob("*.md"))
        if directory == "guides":
            expected.difference_update((ROOT / "docs/guides/tutorial").rglob("*.md"))
        assert sorted(pages) == sorted(page.relative_to(ROOT / "docs").as_posix()
                                        for page in expected)
        assert list(section[label][0].values()) == [f"{directory}/index.md"]
    check = _run(ROOT, "--check")
    assert check.returncode == 0, check.stderr


def test_localized_documentation() -> None:
    """核对各语言的网页、界面文字和 Python 文档字符串译文完整。

    Args:
        无。读取站点配置、手写页面和 `dstz` 语法树。

    Returns:
        None: 每种目标语言都覆盖全部页面、对象和可执行示例。

    Examples:
        >>> callable(test_localized_documentation)
        True
    """
    config = json.loads((ROOT / "mkgenerate/mkinfo.json").read_text(encoding="utf-8"))
    languages = config["localization"]["languages"]
    assert [item["locale"] for item in languages] == ["zh", *LOCALIZED]
    assert [item["locale"] for item in languages if item.get("default")] == ["zh"]
    ui_strings = {
        group: set(values)
        for group, values in languages[0]["strings"].items()
    }
    usage_titles = set(config["usage_titles"])
    for language in languages[1:]:
        for group, keys in ui_strings.items():
            assert set(language["strings"][group]) == keys
        assert set(language["usage_titles"]) == usage_titles

    authored = []
    for path in (ROOT / "docs").rglob("*.md"):
        relative = path.relative_to(ROOT / "docs")
        if relative.parts[0] in (*LOCALIZED, "i18n"):
            continue
        if relative.as_posix().startswith(("api/", "guides/functions/")):
            continue
        authored.append(relative)

    patterns = {}
    for path in sorted((ROOT / "dstz").rglob("*.py")):
        relative = path.relative_to(ROOT / "dstz")
        parts = relative.parent.parts if path.name == "__init__.py" else relative.with_suffix("").parts
        module = ".".join(("dstz", *parts))
        patterns[module] = _documented_strings(path, module)

    for locale in LOCALIZED:
        for relative in authored:
            translated = ROOT / "docs" / locale / relative
            original = ROOT / "docs" / relative
            assert translated.is_file(), translated
            source_text = original.read_text(encoding="utf-8")
            translated_text = translated.read_text(encoding="utf-8")
            assert translated_text != source_text, translated
            localized_source = re.sub(
                r"https://ztxtech\.github\.io/dstz/(?=[#)\"'\s])",
                f"https://ztxtech.github.io/dstz/{locale}/",
                source_text,
            )
            assert (
                _translation_skeleton(translated_text)
                == _translation_skeleton(localized_source)
            ), translated
            for source_diagram, translated_diagram in zip(
                re.findall(r"```mermaid\n.*?```", source_text, re.DOTALL),
                re.findall(r"```mermaid\n.*?```", translated_text, re.DOTALL),
            ):
                if re.search(r"[\u3400-\u9fff]", source_diagram):
                    assert translated_diagram != source_diagram, translated
                    if locale == "en":
                        assert not re.search(
                            r"[\u3400-\u9fff]", translated_diagram
                        ), translated
        for module, originals in patterns.items():
            catalog_path = ROOT / "docs/i18n" / locale / "docstrings" / f"{module}.json"
            assert catalog_path.is_file(), catalog_path
            catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            assert set(catalog) == set(originals), catalog_path
            for identifier, original in originals.items():
                translated = catalog[identifier]
                assert translated.strip() and translated != original, (catalog_path, identifier)
                original_examples = _docstring_section(original, "Examples")
                if original_examples:
                    assert _docstring_section(translated, "Examples") == original_examples, (
                        catalog_path, identifier,
                    )


def test_tutorial_references() -> None:
    """核对教程各页的书目格式和正文引用，允许书目链接到指定的预印本版本。

    **Args:** 无需传参。读取教程 Markdown。

    Returns:
        None: 每页都有连续编号的书目，同一来源的著录一致。

    Examples:
        >>> test_tutorial_references()
    """
    source = re.compile(r"\]\((https://(?:doi\.org|arxiv\.org/abs|proceedings\.mlr\.press)/[^)]+)\)")
    records = {}
    for page in (ROOT / "docs/guides/tutorial").glob("*.md"):
        text = page.read_text(encoding="utf-8")
        body, references = text.split("参考文献（References） {#references}\n\n")
        assert "{#resources}" in body, page
        entries = references.split("\n\n", 1)[0].splitlines()
        assert entries, page
        links = set()
        for number, entry in enumerate(entries, 1):
            prefix, record = entry.split(". ", 1)
            assert prefix == str(number), (page, entry)
            assert re.fullmatch(r".+ \(\d{4}\)\. \[.+?\]\(https://\S+\)\. \*.+?\*.*\.", record), entry
            for url in re.findall(r"\]\((https://[^)]+)\)", record):
                assert url not in links, (page, url)
                assert records.setdefault(url, record) == record, (page, url)
                links.add(url)
                if url.startswith("https://arxiv.org/abs/"):
                    links.add(re.sub(r"v\d+$", "", url))
        assert set(source.findall(body)) <= links, page


def test_tutorial_coverage() -> None:
    """核对经典选集的练习入口。

    **Args:** 无需传参。读取课程 Markdown。

    Returns:
        None: 每章链接到的课程页面或指定小节都有练习。

    Examples:
        >>> test_tutorial_coverage()
    """
    course = ROOT / "docs/guides/tutorial"
    pages = {page.name: page.read_text(encoding="utf-8") for page in course.glob("*.md")}
    chapters = re.findall(r"^\| \[(\d+) · .*?\| ([^|]+) \|$", pages["classics.md"], re.MULTILINE)
    assert [int(number) for number, _ in chapters] == list(range(1, 31))
    for number, exercise in chapters:
        targets = re.findall(r"\]\(([\w-]+\.md)(?:#([\w-]+))?\)", exercise)
        assert targets, (number, exercise)
        for page, anchor in targets:
            lesson = pages[page]
            if anchor:
                heading = re.search(rf"^##+ .*\{{#{re.escape(anchor)}\}}$", lesson, re.MULTILINE)
                assert heading, (number, page, anchor)
                lesson = re.split(r"^##+ ", lesson[heading.end():], maxsplit=1, flags=re.MULTILINE)[0]
            assert doctest.DocTestParser().get_examples(lesson), (number, page, anchor)


def test_gallery_methods_in_tutorial() -> None:
    """运行各页示例，核对方法库里的函数是否由教程直接调用。

    **Args:** 无需传参。读取方法库和课程，退出时恢复原有的性能分析回调。

    Returns:
        None: 各页输出与预期相符，且所有方法都有示例。

    Examples:
        >>> test_gallery_methods_in_tutorial()
    """
    used = set()

    def record_call(frame: FrameType, event: str, arg: object) -> None:
        """记录交互式示例直接进入的函数，排除包内间接调用。

        Args:
            frame: 当前 Python 调用帧。
            event: 性能分析事件名，只处理 Python 函数调用事件 `call`。
            arg: 事件附带的对象，调用事件中为 None。

        Returns:
            None: 将函数所属模块与名称加入 used。

        Examples:
            >>> test_gallery_methods_in_tutorial()
        """
        if event == "call" and frame.f_back and frame.f_back.f_code.co_filename.startswith("<doctest "):
            used.add(f"{frame.f_globals.get('__name__')}.{frame.f_code.co_name}")

    previous = sys.getprofile()
    try:
        sys.setprofile(record_call)
        for page in sorted((ROOT / "docs/guides/tutorial").glob("*.md")):
            result = doctest.testfile(str(page), module_relative=False, encoding="utf-8")
            assert result.failed == 0, page
    finally:
        sys.setprofile(previous)
    gallery = yaml.safe_load((ROOT / "example/gallery.yml").read_text(encoding="utf-8"))
    missing = [item["api"] for item in gallery if item["api"] not in used]
    assert not missing, f"动手学缺少这些方法的示例：{missing}"


def test_api_docstrings() -> None:
    """按源码签名核对函数的参数、返回值、来源、任务说明和示例。

    **Args:** 无需传参。静态读取 `dstz`，包括方法和局部函数。

    Returns:
        None: 全部函数都有完整的说明，示例含导入语句和预期输出。

    References:
        `docs/development/documentation.md @ v0.0.8` 和 Python
        [doctest](https://docs.python.org/3/library/doctest.html)。

    Examples:
        >>> test_api_docstrings() is None
        True
    """
    griffe = pytest.importorskip("griffe")
    parser = doctest.DocTestParser()
    for path in (ROOT / "dstz").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            location = f"{path.name}:{node.lineno} {node.name}"
            doc = ast.get_docstring(node) or ""
            assert doc.count("\nUsage:\n") == 1, location
            assert "Examples:" in doc, location
            examples = parser.get_examples(doc.partition("Examples:")[2], name=location)
            assert any("from dstz" in example.source or "import dstz" in example.source
                       for example in examples), location
            assert any(example.want.strip() for example in examples), location
            sections = griffe.Docstring(doc).parse(
                "google", returns_named_value=False, returns_multiple_items=False,
            )
            assert any(section.title == "References" and section.value.contents.strip()
                       for section in sections), location
            if isinstance(node, ast.ClassDef):
                continue
            args = node.args
            inputs = [*args.posonlyargs, *args.args, args.vararg, *args.kwonlyargs, args.kwarg]
            expected = {arg.arg for arg in inputs if arg and arg.arg not in {"self", "cls"}}
            documented = {param.name.lstrip("*"): param.description for section in sections
                          if section.kind.value == "parameters" for param in section.value}
            assert "Args:" in doc and documented.keys() == expected, location
            assert all(documented.values()), location
            assert any(section.kind.value == "returns" and section.value for section in sections), location


def test_missing_docstring_translation_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """确认生成器与运行时缺少对象译文时立即报错。

    Args:
        tmp_path: pytest 提供的独立目录。
        monkeypatch: pytest 环境变量补丁。

    Returns:
        None: 空译文目录不会静默退回中文文档字符串。

    Examples:
        >>> callable(test_missing_docstring_translation_fails)
        True
    """
    catalog = tmp_path / "docs/i18n/en/docstrings"
    catalog.mkdir(parents=True)
    (catalog / "demo.json").write_text("{}\n", encoding="utf-8")
    monkeypatch.setenv("DSTZ_DOCS_LANGUAGE", "en")
    monkeypatch.setenv("DSTZ_DOCS_ROOT", str(tmp_path))
    runtime = runpy.run_path(str(ROOT / "docs/i18n_runtime.py"))
    extension = runtime["DstzLocaleExtension"]()
    obj = SimpleNamespace(path="demo.value", docstring=object())
    with pytest.raises(ValueError, match=r"demo\.value"):
        extension._replace(obj, None)
    from mkgenerate.generate_docs import _docstring

    node = ast.parse('def demo():\n    """说明。"""\n').body[0]
    assert _docstring(node, "demo.value", None) == "说明。"
    with pytest.raises(ValueError, match=r"demo\.value"):
        _docstring(node, "demo.value", {})


def test_localized_page_check_detects_missing_and_extra_pages(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    """确认生成器检查能发现手写页面缺失或语言目录多页。

    Args:
        tmp_path: pytest 提供的独立文档目录。
        capsys: 捕获生成器报告，检查问题路径。

    Returns:
        None: 完整时通过，缺页或多页都使检查失败。

    Examples:
        >>> callable(test_localized_page_check_detects_missing_and_extra_pages)
        True
    """
    from mkgenerate.generate_docs import _check_localized_pages

    docs = tmp_path / "docs"
    for locale in ("", *LOCALIZED):
        base = docs / locale
        (base / "guides").mkdir(parents=True, exist_ok=True)
        (base / "index.md").write_text("首页" if not locale else "Home", encoding="utf-8")
        (base / "guides/demo.md").write_text("示例" if not locale else "Demo", encoding="utf-8")
    _check_localized_pages(docs, LOCALIZED)
    (docs / "ja/guides/demo.md").unlink()
    with pytest.raises(SystemExit):
        _check_localized_pages(docs, LOCALIZED)
    assert "缺少 ja 页面：guides/demo.md" in capsys.readouterr().err
    (docs / "ko/guides/demo.md").write_text("Demo", encoding="utf-8")
    (docs / "ko/guides/extra.md").write_text("Extra", encoding="utf-8")
    with pytest.raises(SystemExit):
        _check_localized_pages(docs, LOCALIZED)
    assert "ko 多出页面：guides/extra.md" in capsys.readouterr().err


def test_missing_localized_interface_string_fails() -> None:
    """确认非默认语言缺少界面文案时不会回退为中文。

    Args:
        无。

    Returns:
        None: 缺失任一界面键时抛出带语言和键组的错误。

    Examples:
        >>> callable(test_missing_localized_interface_string_fails)
        True
    """
    from mkgenerate.generate_docs import _DEFAULT_STRINGS, _strings

    strings = {
        group: dict(values)
        for group, values in _DEFAULT_STRINGS.items()
    }
    strings["page"].pop("report_issue")
    config = {
        "localization": {
            "languages": [{"locale": "en", "strings": strings}],
        },
    }
    with pytest.raises(ValueError, match="en.*page"):
        _strings(config, "en")


def test_localized_export_copies_assets_but_not_generated_pages(tmp_path: Path) -> None:
    """确认独立导出保留语言目录中的图片等资源并跳过生成页面。

    Args:
        tmp_path: pytest 提供的独立语言目录。

    Returns:
        None: 手写页面和非 Markdown 文件保留，生成目录不进入导出。

    Examples:
        >>> callable(test_localized_export_copies_assets_but_not_generated_pages)
        True
    """
    from mkgenerate.generate_docs import _copy_localized_files

    source = tmp_path / "source"
    destination = tmp_path / "export"
    files = {
        "index.md": b"# Home",
        "illustrations/local.png": b"png",
        "styles/local.css": b"body {}",
        "api/edl.md": b"generated",
        "guides/functions/edl.md": b"generated",
    }
    for relative, content in files.items():
        path = source / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    _copy_localized_files(source, destination)
    for relative in ("index.md", "illustrations/local.png", "styles/local.css"):
        assert (destination / relative).read_bytes() == files[relative]
    assert not (destination / "api").exists()
    assert not (destination / "guides/functions").exists()


def test_localized_search_requests_use_current_language(tmp_path: Path) -> None:
    """确认 fetch 和 XHR 只读取本语言索引，且不会重复改写本地化路径。

    Args:
        tmp_path: pytest 提供的独立目录。

    Returns:
        None: 模板对两种浏览器请求方式的包装行为符合预期。

    Examples:
        >>> callable(test_localized_search_requests_use_current_language)
        True
    """
    node = shutil.which("node")
    if node is None:
        pytest.skip("需要 Node.js 运行搜索索引行为检查")
    template = (ROOT / "docs/templates/site/main.html").read_text(encoding="utf-8")
    marker = "/* 让搜索器按当前页面语言读取拆分后的索引。 */"
    script = template.partition(marker)[2].partition("</script>")[0]
    languages = '{{ config.extra.site_strings.keys() | reject("equalto", "zh") | list | tojson }}'
    site_url = '{{ (config.site_url or "/") | tojson }}'
    assert languages in script and site_url in script
    script = script.replace(languages, '["en", "ja", "ko"]')
    script = script.replace(site_url, '"__SITE_URL__"')
    script_path = tmp_path / "search-fetch.js"
    script_path.write_text(script, encoding="utf-8")
    runner = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const code = fs.readFileSync(process.argv[1], "utf8");
function requests(siteUrl, locale, page) {
  const fetchCalls = [];
  const xhrCalls = [];
  const window = {
    location: new URL(page),
    fetch(input) {
      const target = new URL(
        typeof input === "string" ? input : input instanceof Request ? input.url : input.href,
        page
      );
      fetchCalls.push({
        href: target.href,
        isRequest: input instanceof Request,
        method: input instanceof Request ? input.method : "",
        header: input instanceof Request ? input.headers.get("x-test") : "",
      });
    },
  };
  const document = {documentElement: {lang: locale}};
  class XMLHttpRequest {
    open(method, input) {
      const target = new URL(
        typeof input === "string" ? input : input.href,
        page
      );
      xhrCalls.push(target.href);
    }
  }
  vm.runInNewContext(code.replaceAll("__SITE_URL__", siteUrl), {
    window, document, URL, Request, XMLHttpRequest,
  });
  return {window, XMLHttpRequest, fetchCalls, xhrCalls};
}
const site = "https://example.test/dstz/docs/";
const page = "https://example.test/dstz/docs/en/guides/deep/";
const requestsFor = requests(site, "en", page);
requestsFor.window.fetch("/dstz/docs/search/search_index.json");
requestsFor.window.fetch(new URL("/dstz/docs/en/search/search_index.json", page));
requestsFor.window.fetch("/dstz/docs/ja/search/search_index.json");
requestsFor.window.fetch("https://cdn.example/search/search_index.json");
requestsFor.window.fetch("/dstz/docs/assets/search_index.json");
assert.deepEqual(
  requestsFor.fetchCalls.map(item => item.href),
  [
    "https://example.test/dstz/docs/en/search/search_index.json",
    "https://example.test/dstz/docs/en/search/search_index.json",
    "https://example.test/dstz/docs/ja/search/search_index.json",
    "https://cdn.example/search/search_index.json",
    "https://example.test/dstz/docs/assets/search_index.json",
  ]
);
const xhr = requests(site, "en", page);
new xhr.XMLHttpRequest().open("GET", "/dstz/docs/search/search_index.json");
assert.deepEqual(
  xhr.xhrCalls,
  ["https://example.test/dstz/docs/en/search/search_index.json"]
);
const requestCase = requests(site, "en", page);
const original = new Request(
  "https://example.test/dstz/docs/search/search_index.json",
  {method: "DELETE", headers: {"x-test": "keep"}}
);
requestCase.window.fetch(original);
assert.deepEqual(requestCase.fetchCalls, [{
  href: "https://example.test/dstz/docs/en/search/search_index.json",
  isRequest: true,
  method: "DELETE",
  header: "keep",
}]);
const endingInLocale = requests(
  "https://example.test/dstz/en/",
  "en",
  "https://example.test/dstz/en/en/guides/"
);
endingInLocale.window.fetch("/dstz/en/search/search_index.json");
assert.equal(
  endingInLocale.fetchCalls[0].href,
  "https://example.test/dstz/en/en/search/search_index.json"
);
const chinese = requests(site, "zh", "https://example.test/dstz/docs/guides/");
chinese.window.fetch("/dstz/docs/search/search_index.json");
assert.deepEqual(
  chinese.fetchCalls.map(item => item.href),
  ["https://example.test/dstz/docs/search/search_index.json"]
);
"""
    result = subprocess.run(
        [node, "-e", runner, str(script_path)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr


def test_localized_not_found_dispatcher_uses_site_subpath(tmp_path: Path) -> None:
    """确认根 404 只按部署子路径后的语言前缀跳转。

    Args:
        tmp_path: pytest 提供的脚本临时目录。

    Returns:
        None: 语言失效网址转到对应 404，中文路径保持中文页面。

    Examples:
        >>> callable(test_localized_not_found_dispatcher_uses_site_subpath)
        True
    """
    node = shutil.which("node")
    if node is None:
        pytest.skip("需要 Node.js 运行 404 跳转检查")
    runtime = runpy.run_path(str(ROOT / "docs/i18n_runtime.py"))
    html = runtime["_not_found_dispatcher"](
        "<head></head>", ["en", "ja", "ko"], "https://example.test/dstz/docs/"
    )
    html = runtime["_not_found_dispatcher"](
        html, ["en", "ja", "ko"], "https://example.test/dstz/docs/"
    )
    assert html.count("data-dstz-404-dispatcher") == 1
    script = re.search(
        r"<script data-dstz-404-dispatcher>(.*?)</script>", html, re.DOTALL
    )
    assert script is not None
    script_path = tmp_path / "not-found.js"
    script_path.write_text(script.group(1), encoding="utf-8")
    runner = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const code = fs.readFileSync(process.argv[1], "utf8");
function target(pathname) {
  const calls = [];
  const location = {
    pathname, search: "?next=1", hash: "#section",
    replace(value) { calls.push(value); },
  };
  vm.runInNewContext(code, {location});
  return calls;
}
assert.deepEqual(
  target("/dstz/docs/en/guides/missing/"),
  ["/dstz/docs/en/404.html?next=1#section"]
);
assert.deepEqual(target("/dstz/docs/guides/missing/"), []);
assert.deepEqual(target("/other/en/missing/"), []);
"""
    result = subprocess.run(
        [node, "-e", runner, str(script_path)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr


def test_localized_shared_assets_follow_mkdocs_filtering(tmp_path: Path) -> None:
    """确认语言资源别名只来自 MkDocs 已筛选的集合。

    Args:
        tmp_path: 存放模拟文档和资源的临时目录。

    Returns:
        None: 视频等共享资源生成语言别名，本地化文件和文档页不重复追加。

    Examples:
        >>> callable(test_localized_shared_assets_follow_mkdocs_filtering)
        True
    """
    runtime = runpy.run_path(str(ROOT / "docs/i18n_runtime.py"))
    docs = tmp_path / "docs"
    paths = {
        "assets/method.mp4": False,
        "assets/cover.png": False,
        "assets/notes.md": True,
        "en/local.png": False,
        "excluded.tmp": False,
    }
    for relative in paths:
        path = docs / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x")

    class FakeFile:
        def __init__(
            self,
            relative: str,
            documentation: bool,
            src_uri: str | None = None,
            included: bool = True,
        ) -> None:
            self.abs_src_path = str(docs / relative)
            self.documentation = documentation
            self.src_uri = src_uri or relative
            self.inclusion = SimpleNamespace(is_included=lambda: included)

        def is_documentation_page(self) -> bool:
            return self.documentation

    class GeneratedFile(FakeFile):
        @classmethod
        def generated(cls, config, alias: str, abs_src_path: str) -> "GeneratedFile":
            instance = cls(Path(abs_src_path).relative_to(docs).as_posix(), False, alias)
            instance.abs_src_path = abs_src_path
            return instance

    class FakeFiles:
        def __init__(self, entries: list[FakeFile]) -> None:
            self.entries = entries

        @property
        def src_uris(self) -> dict[str, FakeFile]:
            return {entry.src_uri: entry for entry in self.entries}

        def __iter__(self):
            return iter(list(self.entries))

        def append(self, entry: FakeFile) -> None:
            self.entries.append(entry)

    class LocalePlugin:
        current_language = "en"
        build_languages = ["zh", "en", "ja", "ko"]

    class FakeConfig(dict):
        @property
        def plugins(self) -> dict[str, LocalePlugin]:
            return self["plugins"]

    source_files = FakeFiles([
        FakeFile(relative, documentation, included=relative != "excluded.tmp")
        for relative, documentation in paths.items()
    ])
    target_files = FakeFiles([FakeFile("en/page.md", True)])

    def get_files(config) -> FakeFiles:
        """返回模拟的 MkDocs 原始筛选结果。

        Args:
            config: 当前构建配置。

        Returns:
            FakeFiles: 已排除禁止文件的源文件集合。

        Examples:
            >>> callable(get_files)
            True
        """
        return source_files

    runtime["on_files"].__globals__["File"] = GeneratedFile
    runtime["on_files"].__globals__["get_files"] = get_files
    result = runtime["on_files"](
        target_files,
        FakeConfig(docs_dir=str(docs), plugins={"i18n": LocalePlugin()}),
    )
    aliases = {
        entry.src_uri
        for entry in result
        if entry.src_uri.startswith("en/") and entry.src_uri.count("/") == 2
    }
    assert aliases == {"en/assets/method.mp4", "en/assets/cover.png"}
    assert "en/assets/notes.md" not in result.src_uris
    assert "en/en/local.png" not in result.src_uris
    assert "en/excluded.tmp" not in result.src_uris


def test_sync_and_check(tmp_path: Path) -> None:
    """模拟增加模块、遗留旧页和导航过期，检查失败时不写入项目。

    Args:
        tmp_path: pytest 提供的独立临时目录。

    Returns:
        None: 手写内容不变，重复同步结果一致。

    Examples:
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     test_sync_and_check(Path(folder))
    """
    for directory in ("dstz", "docs", "mkgenerate"):
        shutil.copytree(ROOT / directory, tmp_path / directory,
                        ignore=shutil.ignore_patterns("__pycache__", "out"))
    config = tmp_path / "mkdocs.yml"
    config.write_text("nav: []\n", encoding="utf-8")
    docs = tmp_path / "docs"
    (docs / "guides/index.md").write_text("# 手写的教程\n", encoding="utf-8")
    (tmp_path / "dstz/new_module.py").touch()
    for locale in LOCALIZED:
        catalog = docs / "i18n" / locale / "docstrings/dstz.new_module.json"
        catalog.parent.mkdir(parents=True, exist_ok=True)
        catalog.write_text("{}\n", encoding="utf-8")
    orphan = docs / "api/removed.md"
    orphan.write_text("保留待处理", encoding="utf-8")
    before = _snapshot(tmp_path)
    check = _run(tmp_path, "--check")
    assert check.returncode == 1
    assert "mkdocs.yml" in check.stderr and "new_module.md" in check.stderr
    assert _snapshot(tmp_path) == before
    sync = _run(tmp_path, "--sync")
    assert sync.returncode == 1 and "removed.md" in sync.stderr
    assert _snapshot(tmp_path) == before
    orphan.unlink()
    orphan_guide = docs / "guides/functions/removed_guide.md"
    orphan_guide.write_text("保留待核对的用法", encoding="utf-8")
    sync = _run(tmp_path, "--sync")
    assert sync.returncode == 1 and "removed_guide.md" in sync.stderr
    assert orphan_guide.read_text(encoding="utf-8") == "保留待核对的用法"
    orphan_guide.unlink()
    assert _run(tmp_path, "--sync").returncode == 0
    assert (docs / "api/new_module.md").read_text(encoding="utf-8") == "::: dstz.new_module\n"
    assert "new_module.md" in (docs / "api/index.md").read_text(encoding="utf-8")
    assert "new_module.md" in (docs / "guides/functions/index.md").read_text(encoding="utf-8")
    after = _snapshot(tmp_path)
    for path, content in before.items():
        if path == Path("docs/guides/functions/index.md"):
            original = [line for line in after[path].splitlines() if b"(new_module.md)" not in line]
            assert original == content.splitlines()
            continue
        if (path.parts[:2] in (("docs", "guides"), ("docs", "development"))
                or path == Path("docs/index.md")):
            assert after[path] == content
    assert _run(tmp_path, "--check").returncode == 0
    assert _run(tmp_path, "--sync").returncode == 0
    assert _snapshot(tmp_path) == after
    source = tmp_path / "dstz/math/matrix/dual.py"
    original = source.read_text(encoding="utf-8")
    for field in ("Usage", "Examples"):
        source.write_text(original.replace(f"{field}:", "Notes:", 1), encoding="utf-8")
        invalid = _snapshot(tmp_path)
        check = _run(tmp_path, "--check")
        assert check.returncode != 0 and field in check.stderr and "_combine" in check.stderr
        assert _snapshot(tmp_path) == invalid


def test_export_without_usage(tmp_path: Path) -> None:
    """旧配置保留局部函数的说明和教程中的同名目录，不生成悬空的用法链接。

    Args:
        tmp_path: pytest 提供的独立临时目录。

    Returns:
        None: 只保留手写的用法内容，局部函数的说明在 API 中可读。

    References:
        `mkgenerate/generate_docs.py @ v0.0.8` 的独立导出模式。

    Examples:
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     test_export_without_usage(Path(folder))
        ...     print((Path(folder) / "export/docs/guides/course/functions/index.md").is_file())
        True
    """
    generator = tmp_path / "mkgenerate"
    generator.mkdir()
    shutil.copyfile(ROOT / "mkgenerate/generate_docs.py", generator / "generate_docs.py")
    config = json.loads((ROOT / "mkgenerate/mkinfo.json").read_text(encoding="utf-8"))
    config.pop("usage_titles")
    config.pop("markdown_extensions")
    config.pop("extra_css")
    config.pop("development_navigation")
    config.pop("tutorial_navigation")
    config.pop("localization")
    lesson = Path("guides/course/functions/index.md")
    config["guide_navigation"] = [{"课程": lesson.as_posix()}]
    (generator / "mkinfo.json").write_text(json.dumps(config), encoding="utf-8")
    module = Path("dstz/evpiece/frame.py")
    (tmp_path / module).parent.mkdir(parents=True)
    shutil.copyfile(ROOT / module, tmp_path / module)
    docs = tmp_path / "docs"
    (docs / lesson).parent.mkdir(parents=True)
    (docs / lesson).write_text("# 手写教程", encoding="utf-8")
    (docs / "index.md").write_text("# 首页", encoding="utf-8")
    exported = _run(tmp_path, "-o", "export")
    assert exported.returncode == 0, exported.stderr
    output = tmp_path / "export/docs"
    api = (output / "api/evpiece/frame.md").read_text(encoding="utf-8")
    assert "refinement.expand(" in api and "[usage-" not in api and "{#dstz" not in api
    assert "核对粗焦元展开后包含哪些子类" in api
    assert not (output / "guides/functions").exists()
    assert (output / lesson).read_bytes() == (docs / lesson).read_bytes()


def test_export(tmp_path: Path) -> None:
    """验证独立导出保留图片与手写页，拒绝覆盖已有的不同内容。

    Args:
        tmp_path: pytest 提供的独立临时目录。

    Returns:
        None: 导出目录可按同一配置重复生成，冲突时不改动原文件。

    Examples:
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     test_export(Path(folder))
    """
    preview = tmp_path / "preview"
    exported = _run(ROOT, "-o", str(preview))
    assert exported.returncode == 0, exported.stderr
    assert _snapshot(preview / "docs") == _snapshot(ROOT / "docs")
    assert (preview / "mkdocs.yml").read_bytes() == (ROOT / "mkdocs.yml").read_bytes()
    assert _run(ROOT, "-o", str(preview)).returncode == 0
    (preview / "docs/index.md").write_text("我的首页", encoding="utf-8")
    (preview / "docs/api/edl.md").unlink()
    original = _snapshot(preview)
    assert _run(ROOT, "-o", str(preview)).returncode == 1
    assert _snapshot(preview) == original

    legacy = json.loads((ROOT / "mkgenerate/mkinfo.json").read_text(encoding="utf-8"))
    for key in ("usage_titles", "markdown_extensions", "extra_javascript", "extra_css"):
        legacy.pop(key)
    legacy["site_name"] = "独立预览"
    settings = tmp_path / "legacy.json"
    settings.write_text(json.dumps(legacy), encoding="utf-8")
    site = tmp_path / "legacy"
    exported = _run(ROOT, "--config", str(settings), "-o", str(site))
    assert exported.returncode == 0, exported.stderr
    assert _snapshot(site / "docs") == _snapshot(ROOT / "docs")
    config = (site / "mkdocs.yml").read_text(encoding="utf-8")
    expected = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    assert config == re.sub(r"^site_name: .*", "site_name: 独立预览", expected)


def test_readme_export(tmp_path: Path) -> None:
    """以仓库 README 为首页构建独立站点，检查页面反馈、链接、数学公式和函数详情。

    Args:
        tmp_path: pytest 提供的独立临时目录。

    Returns:
        None: 首页与原文一致且严格构建成功，未安装 MkDocs 时跳过。

    References:
        [Material for MkDocs 数学公式](https://squidfunk.github.io/mkdocs-material/reference/math/)
        及 `mkgenerate/mkinfo.json @ v0.0.8`。

    Examples:
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     test_readme_export(Path(folder))
    """
    pytest.importorskip("mkdocs")
    custom = tmp_path / "custom"
    assert _run(ROOT, "--readme", "README.md", "-o", str(custom)).returncode == 0
    assert (custom / "docs/index.md").read_bytes() == (ROOT / "README.md").read_bytes()
    build = subprocess.run(
        [sys.executable, "-B", "-m", "mkdocs", "build", "--strict", "-f", str(custom / "mkdocs.yml")],
        cwd=ROOT, capture_output=True, text=True, timeout=300, check=False,
    )
    assert build.returncode == 0, build.stderr
    titles, descriptions = set(), set()
    for path in (custom / "site").rglob("index.html"):
        head, body = path.read_text(encoding="utf-8").split("</head>", 1)
        location = path.parent.relative_to(custom / "site").as_posix()
        if location.split("/", 1)[0] in LOCALIZED:
            continue
        canonical = urljoin("https://ztxtech.github.io/dstz/docs/", location + "/")
        assert f'<link rel="canonical" href="{canonical}">' in head
        assert f'<meta property="og:url" content="{canonical}">' in head
        links = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>报告此页问题</a>', body)
        assert len(links) == 1, path
        issue = urlsplit(unescape(links[0]))
        assert (issue.scheme, issue.netloc, issue.path) == (
            "https", "github.com", "/ztxtech/dstz/issues/new",
        )
        fields = parse_qs(issue.query, strict_parsing=True)
        assert fields["title"][0].startswith("[文档] ") and fields["title"][0][5:].strip()
        report = fields["body"][0]
        assert "<!-- dstz-page-report -->" in report and f"页面：{canonical}\n" in report
        if location == "guides/tutorial/combination":
            assert "证据融合" in fields["title"][0]
            assert "docs/guides/tutorial/combination.md" in report
        title = re.findall(r"<title>(.+?)</title>", head)
        description = re.findall(r'<meta name="description" content="([^"]+)"', head)
        assert len(title) == len(description) == 1, path
        assert f'<meta property="og:title" content="{title[0]}">' in head
        assert f'<meta property="og:description" content="{description[0]}">' in head
        assert title[0] not in titles and description[0] not in descriptions, path
        titles.add(title[0])
        descriptions.add(description[0])
    localization = json.loads(
        (ROOT / "mkgenerate/mkinfo.json").read_text(encoding="utf-8")
    )["localization"]["languages"]
    default_search = json.loads(
        (custom / "site/search/search_index.json").read_text(encoding="utf-8")
    )
    assert default_search["config"]["lang"] == ["zh"]
    assert all(
        doc["location"].split("/", 1)[0] not in LOCALIZED
        for doc in default_search["docs"]
    )
    for locale in LOCALIZED:
        not_found = custom / "site" / locale / "404.html"
        assert not_found.is_file(), not_found
        not_found_text = not_found.read_text(encoding="utf-8")
        assert f'<html lang="{locale}"' in not_found_text
        language_links = {
            language: href
            for href, language in re.findall(
                r'href="([^"]+)"[^>]*hreflang="([^"]+)"', not_found_text
            )
        }
        assert language_links == {
            "zh": "/dstz/docs/",
            **{
                locale_code: f"/dstz/docs/{locale_code}/"
                for locale_code in LOCALIZED
            },
        }
        localized_search = json.loads(
            (custom / "site" / locale / "search/search_index.json").read_text(
                encoding="utf-8"
            )
        )
        assert localized_search["config"]["lang"] == [locale]
        assert localized_search["docs"]
        assert all(
            doc["location"].split("/", 1)[0] == locale
            for doc in localized_search["docs"]
        )
        language = next(item for item in localization if item["locale"] == locale)
        docs_strings = language["strings"]["docs"]
        localized_root = custom / "docs" / locale
        for source in sorted(localized_root.rglob("*.md")):
            relative = source.relative_to(localized_root)
            location = (relative.parent if relative.stem == "index"
                        else relative.parent / relative.stem).as_posix()
            path = custom / "site" / locale / location / "index.html"
            assert path.is_file(), path
            head, body = path.read_text(encoding="utf-8").split("</head>", 1)
            assert f'<html lang="{locale}"' in head
            assert 'var rootSearch = siteBase + "search/search_index.json";' in body
            assert 'var localizedSearch = siteBase + locale + "/search/search_index.json";' in body
            assert '"https://ztxtech.github.io/dstz/docs/"' in body
            assert "XMLHttpRequest.prototype.open" in body
            alternates = set(re.findall(r'<link rel="alternate"[^>]*hreflang="([^"]+)"', head))
            assert alternates == {"zh", *LOCALIZED}, (path, alternates)
            canonical = urljoin("https://ztxtech.github.io/dstz/docs/", f"{locale}/{location}/")
            assert f'<link rel="canonical" href="{canonical}">' in head
            assert f">{language['strings']['page']['report_issue']}</a>" in body
            page_strings = language["strings"]["page"]
            assert "dstz-translation-notice" in body
            assert page_strings["translation_notice_before"] in body
            assert page_strings["translation_feedback"] in body
            assert page_strings["translation_notice_after"] in body
        catalog = json.loads(
            (custom / "docs/i18n" / locale / "docstrings/dstz.edl.json").read_text(
                encoding="utf-8"
            )
        )
        lead = catalog["dstz.edl"].splitlines()[0].strip()
        edl = (custom / "site" / locale / "api/edl/index.html").read_text(encoding="utf-8")
        assert lead in edl
        assert docs_strings["usage_link"] in edl
        assert docs_strings["functions"] in edl
        assert f'aria-label="{docs_strings["member_overview"]}"' in edl
        assert f"<th>{docs_strings['members']}</th>" in edl
        parameter_header = {
            "en": "Name",
            "ja": "名前",
            "ko": "이름",
            "fr": "Nom",
            "es": "Nombre",
            "de": "Name",
            "pt": "Nome",
            "ru": "Имя",
            "it": "Nome",
        }[locale]
        assert f"<th>{parameter_header}</th>" in edl
        assert "<th>成员</th>" not in edl
        sampling_catalog = json.loads(
            (custom / "docs/i18n" / locale / "docstrings/dstz.evpiece.sampling.json")
            .read_text(encoding="utf-8")
        )
        sampling = (custom / "site" / locale / "api/evpiece/sampling/index.html").read_text(
            encoding="utf-8"
        )
        sampling_text = unescape(re.sub("<[^>]+>", "", sampling))
        for identifier in ("Likelihoods", "Seed"):
            expected = sampling_catalog[f"dstz.evpiece.sampling.{identifier}"].replace("`", "")
            assert expected in sampling_text
    root_index = (custom / "site/index.html").read_text(encoding="utf-8")
    assert "dstz-translation-notice" not in root_index
    root_not_found = (custom / "site/404.html").read_text(encoding="utf-8")
    assert '<html lang="zh"' in root_not_found
    assert f"var locales={json.dumps(list(LOCALIZED))}" in root_not_found
    assert "location.replace" in root_not_found
    api = custom / "site/api"
    atom = (api / "core/atom/index.html").read_text(encoding="utf-8")
    for location in ("heading", "toc"):
        for kind in ("module", "class", "attribute", "method"):
            assert f"doc-symbol-{location} doc-symbol-{kind}" in atom
    matrix = (api / "math/matrix/dual/index.html").read_text(encoding="utf-8")
    assert 'id="dstz.math.matrix.dual._combine"' in matrix
    assert "doc-symbol-heading doc-symbol-function" in matrix
    assert "doc-symbol-toc doc-symbol-function" in matrix
    assert 'class="references"' in matrix and "Examples:" in matrix
    assert "mathjax@" in matrix and "tex-svg.js" in matrix
    assert r'<div class="arithmatex">\[' in matrix
    assert r'<span class="arithmatex">\(M_Q\)' in matrix
    assert "<pre><code>disjunctive:" not in matrix
    frame = (api / "evpiece/frame/index.html").read_text(encoding="utf-8")
    assert "refinement.expand(" in frame and "marginalization.project(" in frame
    assert 'doc-symbol-heading doc-symbol-function"></code> <code>refinement.expand(' in frame
    assert 'doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand' in frame
    guides = custom / "site/guides/functions"
    dual = (guides / "evpiece/dual/index.html").read_text(encoding="utf-8")
    assert 'class="md-sidebar md-sidebar--primary"' in dual and 'class="md-sidebar__scrollwrap"' in dual
    assert 'href="../../../../stylesheets/sidebar.css"' in dual
    assert 'href="../../../../stylesheets/sidebar.css"' in matrix
    stylesheet = custom / "site/stylesheets/sidebar.css"
    assert stylesheet.read_bytes() == (ROOT / "docs/stylesheets/sidebar.css").read_bytes()
    index = (guides / "index.html").read_text(encoding="utf-8")
    index_links = {urljoin("/guides/functions/", link) for link in re.findall(r'href="([^"]+)"', index)}
    expected = set()
    for path in (ROOT / "dstz").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        definitions = [node for node in ast.walk(tree)
                       if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
        relative = path.relative_to(ROOT / "dstz")
        page = relative.parent if path.name == "__init__.py" else relative.with_suffix("")
        guide_html = (guides / page / "index.html").read_text(encoding="utf-8")
        api_html = (api / page / "index.html").read_text(encoding="utf-8")
        module = ".".join(("dstz", *page.parts))
        intro = api_html.split(f'id="{module}"', 1)[1].split('class="doc doc-children"', 1)[0]
        if path.name == "__init__.py":
            before, table = intro.split("<th>直属成员</th>", 1)
            assert "<p>" in before and "暂无说明" not in table, module
            children = re.findall(
                r'<td><a href="([^"]+)"><code>([^<]+)</code></a></td>\s*'
                r'<td>(子包|模块)</td>\s*<td>\S', table.split("</table>", 1)[0],
            )
            expected_children = [
                (child.name + "/", f"{module}.{child.name}",
                 "子包" if (path.parent / child.name / "__init__.py").is_file() else "模块")
                for child in (api / page).iterdir() if child.is_dir()
            ]
            assert sorted(children) == sorted(expected_children), module
        headings = re.findall(r'<h3 id="([^"]+)" class="doc doc-heading"', api_html)
        summary = intro.partition('<table aria-label="成员概览">')[2].partition("</table>")[0]
        assert re.findall(r'href="#([^"]+)"', summary) == headings, module
        assert len(re.findall(r"<td><p>\S", summary)) == len(headings), module
        anchors = re.findall(r'<h[23] id="usage-([^"]+)"', guide_html)
        assert len(set(anchors)) == len(anchors) == len(definitions), path
        api_url = (Path("/api") / page).as_posix() + "/"
        guide_url = (Path("/guides/functions") / page).as_posix() + "/"
        api_links = {urljoin(api_url, link) for link in re.findall(r'href="([^"]+)"', api_html)}
        guide_links = {urljoin(guide_url, link) for link in re.findall(r'href="([^"]+)"', guide_html)}
        for anchor in anchors:
            assert api_html.count(f'id="{anchor}"') == 1, anchor
            assert f"{guide_url}#usage-{anchor}" in api_links & index_links, anchor
            assert f"{api_url}#{anchor}" in guide_links & index_links, anchor
        expected.update(anchors)
    assert set(re.findall(r'href="[^"]*#usage-([^"]+)"', index)) == expected
