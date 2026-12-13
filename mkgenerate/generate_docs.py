"""生成或检查 MkDocs 导航和 API 页面，保留手写的首页、使用文档与开发文档。"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml


def load_or_create_config(config_path: Path) -> dict | None:
    """读取 JSON 配置，首次使用时在指定路径写入模板。

    Args:
        config_path: 配置文件路径。

    Returns:
        dict | None: 已有配置的内容。首次创建模板时返回 None。

    Examples:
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


def create_md_file(md_path: Path, package_name: str, py_path: Path, src_root: Path) -> None:
    """写入一个指向 Python 模块的 mkdocstrings 页面。

    Args:
        md_path: 输出页面的路径。
        package_name: 可导入的顶层包名。
        py_path: 要导出文档的模块文件。
        src_root: 顶层包目录。

    Returns:
        None: 创建所需的父目录并写入页面。

    Examples:
        >>> from tempfile import TemporaryDirectory
        >>> with TemporaryDirectory() as folder:
        ...     create_md_file(Path(folder) / 'edl.md', 'dstz', Path('dstz/edl.py'), Path('dstz'))
    """
    relative = py_path.relative_to(src_root)
    is_package = py_path.name == "__init__.py"
    module = relative.parent if is_package else relative.with_suffix("")
    reference = ".".join((package_name, *module.parts))
    content = f"::: {reference}\n"
    if is_package:
        links = []
        for child in sorted(py_path.parent.iterdir()):
            if (child / "__init__.py").is_file():
                links.append(f"- [`{reference}.{child.name}`]({child.name}/index.md)")
            elif child.suffix == ".py" and child != py_path:
                links.append(f"- [`{reference}.{child.stem}`]({child.stem}.md)")
        if links:
            title = "API 索引" if not module.parts else f"`{reference}` 模块"
            content = f"# {title}\n\n" + "\n".join(links) + "\n\n" + content
            content += "    options:\n      show_source: false\n"
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(content, encoding="utf-8")


def build_nav_recursive(current_dir: Path, docs_root: Path) -> list:
    """按文件名构建 API 导航，优先展示各级索引。

    Args:
        current_dir: 当前 API 目录。
        docs_root: 页面路径的起点。

    Returns:
        list: MkDocs 使用的嵌套导航列表。

    Examples:
        >>> build_nav_recursive(Path("docs/api"), Path("docs"))[0]
        {'API 索引': 'api/index.md'}
    """
    nav = []
    items = sorted(current_dir.iterdir())
    index_file = current_dir / 'index.md'
    if index_file in items:
        title = "API 索引" if current_dir == docs_root / "api" else current_dir.name + " 模块"
        path = index_file.relative_to(docs_root).as_posix()
        nav.append({title: path})
        items.remove(index_file)
    for item in items:
        if item.is_dir():
            sub_nav = build_nav_recursive(item, docs_root)
            if sub_nav:
                nav.append({item.name: sub_nav})
        elif item.is_file() and item.suffix == '.md':
            title = item.stem.upper() if item.stem in {'edl', 'enn'} else item.stem
            path = item.relative_to(docs_root).as_posix()
            nav.append({title: path})
    return nav


def _generate(src_path: Path, config: dict, output_path: Path) -> None:
    """在独立目录生成配置、依赖清单和每个模块的 API 页面。

    Args:
        src_path: Python 包所在目录。
        config: 已解析的站点配置。
        output_path: 本次生成所用的空目录。

    Returns:
        None: 写入生成文件，手写 Markdown 由调用方单独处理。

    Examples:
        >>> config = json.loads(Path("mkgenerate/mkinfo.json").read_text(encoding="utf-8"))
        >>> with TemporaryDirectory() as folder:
        ...     _generate(Path("dstz"), config, Path(folder))
        ...     print((Path(folder) / "docs/api/edl.md").is_file())
        True
    """
    docs_path = output_path / "docs"
    api_docs_path = docs_path / "api"
    package_name = src_path.name
    api_docs_path.mkdir(parents=True)
    requirements_list = config.get('docs_requirements', [])
    if requirements_list:
        requirements_path = docs_path / 'requirements.txt'
        requirements_path.write_text('\n'.join(requirements_list) + '\n', encoding="utf-8")

    for py_file in src_path.rglob("*.py"):
        if "__pycache__" in py_file.parts:
            continue
        relative_path = py_file.relative_to(src_path)
        md_file = relative_path.with_suffix(
            '.md') if py_file.name != '__init__.py' else relative_path.parent / 'index.md'
        md_path = api_docs_path / md_file
        create_md_file(md_path, package_name, py_file, src_path)
    nav_structure: list[dict] = [{'首页': 'index.md'}]
    if config.get('guide_navigation'):
        nav_structure.append({'使用文档': config['guide_navigation']})
    nav_structure.append({'API': build_nav_recursive(api_docs_path, docs_path)})
    if config.get('development_navigation'):
        nav_structure.append({'开发文档': config['development_navigation']})

    mkdocs_config = {
        'site_name': config['site_name'], 'site_description': config['site_description'],
        'repo_url': config['repo_url'], 'repo_name': config['repo_name'],
        'theme': config['theme'], 'nav': nav_structure,
        'validation': {'nav': {'omitted_files': 'warn'}},
        'plugins': [
            'search',
            {'mkdocstrings': {
                'handlers': {'python': {
                    'options': {
                        'show_root_heading': True, 'show_source': True,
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

    text = yaml.safe_dump(mkdocs_config, sort_keys=False, allow_unicode=True)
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
        SystemExit: 只读检查发现差异、存在孤立 API 页面或目标路径有冲突。

    Examples:
        >>> with TemporaryDirectory() as folder:
        ...     root = Path(folder)
        ...     _synchronize(root, root, check=True)
    """
    expected = {path.relative_to(generated) for path in generated.rglob("*") if path.is_file()}
    existing = {path.relative_to(target) for path in (target / "docs/api").rglob("*.md")}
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
        print("没有对应模块的 API 页面，请核对", *sorted(orphaned), sep="\n", file=sys.stderr)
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

    Returns:
        None: `--sync` 更新本项目生成文件，`--check` 只检查。
            默认输出到脚本旁的 `out` 目录，`-o` 可另选路径。

    Raises:
        SystemExit: 参数冲突、输入缺失、文档过期或存在孤立 API 页。

    Examples:
        ```python
        import subprocess
        subprocess.run([sys.executable, 'mkgenerate/generate_docs.py', 'dstz', '--check'], check=True)
        ```
    """
    script_dir = Path(__file__).resolve().parent
    project = script_dir.parent
    parser = argparse.ArgumentParser(description="生成、同步或检查 MkDocs 文档。")
    parser.add_argument("package_path", type=Path, help="Python 包目录")
    parser.add_argument("--config", type=Path, default=script_dir / "mkinfo.json", help="站点配置")
    parser.add_argument("--readme", type=Path, help="为独立导出指定首页")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("-o", "--output_dir", type=Path, help="独立导出的目标目录")
    mode.add_argument("--check", action="store_true", help="只检查项目中的文档是否同步")
    mode.add_argument("--sync", action="store_true", help="更新项目导航、依赖和 API 页面")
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
    homepage = args.readme or project / config.get("homepage", "README.md")
    if not homepage.is_file():
        parser.error(f"找不到文档首页 {homepage}")
    with TemporaryDirectory() as folder:
        generated = Path(folder)
        package = args.package_path.resolve()
        _generate(package, config, generated)
        if args.check or args.sync:
            _synchronize(generated, project, check=args.check)
            return
        target = (args.output_dir or script_dir / "out").resolve()
        if (target == project or target.is_relative_to(project / "docs")
                or target.is_relative_to(package)):
            parser.error("独立导出请使用单独的目录。更新当前项目请用 --sync")
        shutil.copyfile(homepage, generated / "docs/index.md")
        for section, directory in (("guide_navigation", "guides"),
                                   ("development_navigation", "development")):
            if config.get(section):
                shutil.copytree(project / "docs" / directory, generated / "docs" / directory)
        _synchronize(generated, target, check=False, export=True)
        print(f"文档已导出到 {target}")


if __name__ == "__main__":
    main()
