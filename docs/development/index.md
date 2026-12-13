# 开发环境与工作流程

在仓库根目录运行以下命令。基础测试只需要 NumPy 和 pytest。三后端、绘图、文档和独立参考库的组合测试建议使用 Python 3.12。

```bash
python -m pip install -e . pytest
python -m pytest
```

## 完整验证

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` 列出跳过的测试及原因。只安装基础包时，可选后端和参考库的测试会跳过。提交涉及这些模块的改动前，请在装好相应依赖的环境中重新运行。

## 增加一个算法

从 Issue 收到 DOI 时，先按[论文复现流程](paper.md)检查原文、候选补丁和隔离测试结果。

1. 先写出最小可手算的例子，说明辨识框架、空集含义和质量是否归一化。为冲突、边界和无效输入补测试。
2. 按[架构与扩展](architecture.md)选择模块。复用焦元运算和数值后端，保留已有调用方式。
3. 在函数文档中写明输入、返回值、异常、示例和公式来源。对照其他库时，记录版本、不同的约定和[实际验证的范围](validation.md)。
4. 在使用文档中演示一个完整任务。新模块或导航变更按[文档维护流程](documentation.md)同步，检查生成差异，再运行完整验证。

持续集成配置在 `.github/workflows/ci.yml`。基础测试覆盖 Python 3.9、3.11、3.13。Python 3.9 使用 Ubuntu 24.04，因为 `actions/setup-python` 在 Ubuntu 26.04 上没有对应的 x64 安装包。数值任务使用 Python 3.12，文档任务使用 3.13。构建发行包和向 PyPI 发布使用不同的工作流。
