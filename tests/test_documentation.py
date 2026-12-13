"""从命令行验证文档分区、同步和独立导出，所有写入均在临时项目中。"""

import ast
import doctest
import json
import re
import shutil
import subprocess
import sys
from html import unescape
from pathlib import Path
from types import FrameType
from urllib.parse import parse_qs, urljoin, urlsplit

import pytest

yaml = pytest.importorskip("yaml")
ROOT = Path(__file__).resolve().parents[1]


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
        cwd=project, capture_output=True, text=True, timeout=30, check=False,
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
    home, tutorials, guides, api, development = config["nav"]
    assert home == {"首页": "index.md"}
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
        cwd=ROOT, capture_output=True, text=True, timeout=90, check=False,
    )
    assert build.returncode == 0, build.stderr
    titles, descriptions = set(), set()
    for path in (custom / "site").rglob("index.html"):
        head, body = path.read_text(encoding="utf-8").split("</head>", 1)
        location = path.parent.relative_to(custom / "site").as_posix()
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
