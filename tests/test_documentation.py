"""从命令行验证文档分区、同步和独立导出，所有写入均在临时项目中。"""

import shutil
import subprocess
import sys
from pathlib import Path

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

    Returns:
        None: 栏目边界、页面集合和当前源码均与生成配置吻合。

    Examples:
        >>> test_documentation_sections()
    """
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    home, guides, api, development = config["nav"]
    assert home == {"首页": "index.md"}
    for section, label, directory in (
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
        expected = (ROOT / "docs" / directory).rglob("*.md")
        assert sorted(pages) == sorted(page.relative_to(ROOT / "docs").as_posix()
                                        for page in expected)
        assert list(section[label][0].values()) == [f"{directory}/index.md"]
    check = _run(ROOT, "--check")
    assert check.returncode == 0, check.stderr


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
    assert _run(tmp_path, "--sync").returncode == 0
    assert (docs / "api/new_module.md").read_text(encoding="utf-8") == "::: dstz.new_module\n"
    assert "new_module.md" in (docs / "api/index.md").read_text(encoding="utf-8")
    after = _snapshot(tmp_path)
    for path, content in before.items():
        if (path.parts[:2] in (("docs", "guides"), ("docs", "development"))
                or path == Path("docs/index.md")):
            assert after[path] == content
    assert _run(tmp_path, "--check").returncode == 0
    assert _run(tmp_path, "--sync").returncode == 0
    assert _snapshot(tmp_path) == after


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


def test_readme_export(tmp_path: Path) -> None:
    """指定仓库 README 作为独立站点首页时，检查实际构建中的链接。

    Args:
        tmp_path: pytest 提供的独立临时目录。

    Returns:
        None: 首页与原文一致且严格构建成功，未安装 MkDocs 时跳过。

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
