# 维护文档与发布

## 改动应该写在哪里

| 内容 | 编辑位置 | 同步方式 |
| --- | --- | --- |
| 使用文档 | `docs/guides/` | 从一个实际问题开始，给出输入、完整调用和可核对的输出。新页面加入 `guide_navigation` |
| API | `dstz/` 下的模块和函数文档字符串 | 采用 Google 风格，类型、选项、返回值、异常和 `Examples` 与签名一致。`docs/api/` 由生成器维护 |
| 开发文档 | `docs/development/` | 记录模块边界、算法出处、验证方法和工程流程。新页面加入 `development_navigation` |

`docs/index.md` 只负责导览。仓库与发行包使用 `README.md`。站点主题、导航和文档依赖的源文件是 `mkgenerate/mkinfo.json`，生成结果是 `mkdocs.yml`、`docs/requirements.txt` 和 API 页面。

## 同步与检查

在仓库根目录执行。添加、删除或重命名模块时，先检查受影响的导入和链接，再同步导航与 API。

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` 保留手写页面。若生成器发现失去对应模块的 API 页面，会列出路径并停止写入。确认旧页面可以移除或迁移后，再运行同步命令。`--check` 只读检查仓库中的生成文件。严格构建还会检查漏挂导航的 Markdown 页面、页面链接和 Python 对象解析。

改动函数行为时，一并更新用到它的教程和示例。按[完整验证](index.md)运行 API 与 Markdown 示例，避免文档能构建却跑不通。

## 独立导出

`-o` 将配置、首页、三栏内容和插图导出到独立目录。构建时使用已安装的当前包。下面的命令在临时目录生成预览，不改动仓库中的 `site/`。

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

## 发布前检查

Read the Docs 使用 `.readthedocs.yaml` 指定的 Python 环境、`docs/requirements.txt` 和已提交的 `mkdocs.yml`。生成文件应随源码一起提交。发布 Python 包前，检查 `pyproject.toml` 中的版本、发行包内容和干净环境安装结果。

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

上述命令只做本地构建和校验。标签发布和 TestPyPI 演练由 `.github/workflows/publish.yml` 负责，详见仓库 [README 的发布说明](https://github.com/ztxtech/dstz#发布)。
