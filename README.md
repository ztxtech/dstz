# dstz

![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-green)
[![Python](https://img.shields.io/badge/PyPI-3670A0?logo=PyPI&logoColor=ffdd54)](https://pypi.org/project/dstz/)
[![Python Version](https://img.shields.io/badge/python-%3E%3D3.9-blue.svg)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![GitHub Repository](https://img.shields.io/badge/repository-GitHub-blue.svg)](https://github.com/ztxtech/dstz)
[![GitHub Issues](https://img.shields.io/github/issues/ztxtech/dstz.svg)](https://github.com/ztxtech/dstz/issues)
[![Documentation Status](https://readthedocs.org/projects/dstz/badge/?version=latest)](https://dstz.readthedocs.io/en/latest/?badge=latest)

## 简介

`dstz` 让一份证据保留暂时无法区分的可能性。用 `Element` 表示集合、排列或有向图，用 `Evidence` 保存各焦元的质量。可以直接组合两份证据，也可以从网络输出或聚类结果得到质量分配。

“A 或 B 发生了”和“A、B 同时发生了”涉及同样的两个命题。按 [FSS 论文的三值编码](https://doi.org/10.1016/j.fss.2026.109913)，前者可写成 `(0, 0)`，后者写成 `(1, 1)`。每个图焦元可以有自己的[真值表和连续特征](https://github.com/ztxtech/dstz/blob/main/docs/guides/structure.md)。如果观测给出的是取值范围，可以用 `IntervalEvidence` 对区间做积分和融合。

## 安装

已发布的版本可用 `python -m pip install dstz` 安装。使用当前仓库的新增功能时，在仓库根目录安装开发版。

```bash
python -m pip install -e .
```

基础包需要 Python 3.9 或以上版本和 NumPy。完整示例建议用 Python 3.12。

| 用途 | 在仓库根目录执行 |
| --- | --- |
| 焦元与信任区间绘图 | `python -m pip install -e '.[plot]'` |
| NumPy 特殊函数、PyTorch 训练和六视图数据读取 | `python -m pip install -e '.[edl,torch]'` |
| JAX 自动求导，要求 Python 3.11 或以上版本 | `python -m pip install -e '.[jax]'` |

## 从模型输出到融合

两台设备分别给出下雨和不下雨的支持量。`to_evidence` 为单类和全集分配质量，`ds_rule` 组合两个独立来源。

```python
from dstz import Element, ds_rule, edl, plot_evidence, use_backend

classes = ["rain", "dry"]
radar = edl.to_evidence([2, 0], classes)
station = edl.to_evidence([0, 2], classes)
combined = ds_rule(radar, station)
print(combined[Element(set(classes))])

with use_backend("numpy"):
    fused = edl.fuse_views([[2, 0], [0, 2]])
    print(edl.dirichlet(fused).probability.tolist())
```

融合后还有三分之一的质量留在全集，两个类别的预测概率各为 0.5。安装绘图扩展后用 `plot_evidence(combined).savefig("weather.svg")` 导出。排列和图证据用 `plot_focals`。

将 `use_backend` 的参数换成 `"torch"` 或 `"jax"` 即可切换数组计算。训练时保留张量，转成 `Evidence` 时结束自动求导。经典合取 `conjunctive_rule` 保留空集质量，`ds_rule` 按非空质量之和归一化，完全冲突时抛出 `ValueError`。

## 例子

仓库中的示例脚本用模块方式运行。

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
pip install -e .
python -m example.space_example
```

在仓库根目录运行 `python -m example.<脚本名>`，确保解释器能找到本地包。

- 见[`./example/conflict_example.py`](https://github.com/ztxtech/dstz/blob/main/example/conflict_example.py)
  中实现了一个经典的证据冲突的融合。
- 见[`./example/ppt.py`](https://github.com/ztxtech/dstz/blob/main/example/ppt.py)
  中实现了一个pignistic probability transformation。
- 见[`./example/moment.py`](https://github.com/ztxtech/dstz/blob/main/example/moment.py)
  中实现了一个计算证据对应的矩的例子。
- 见[`./example/space_example.py`](https://github.com/ztxtech/dstz/blob/main/example/space_example.py)
  中实现了辨识框架的幂集与排列集构造，以及对应的最大熵分布。
- 见[`./example/rps_example.py`](https://github.com/ztxtech/dstz/blob/main/example/rps_example.py)
  中实现了随机排列集左交融合的例子。
- 见[`./example/wang_orthogonal_example.py`](https://github.com/ztxtech/dstz/blob/main/example/wang_orthogonal_example.py)
中实现了论文[`Wang, Y., Li, Z., & Deng, Y. (2024). A new orthogonal sum in Random Permutation Set. Fuzzy Sets and Systems, 109034`](https://doi.org/10.1016/j.fss.2024.109034)
中的正交rps融合规则。

## 文档

[证据理论方法库](https://ztxtech.github.io/dstz/)提供原文图表、数学推导、函数实现和可独立运行的 Python 示例与测试。在[论文脉络图](https://ztxtech.github.io/dstz/#map)中按研究标签查看前序、后续和相似方向，对照经典论文与库内最新论文，或从[每日更新的论文库](https://ztxtech.github.io/dstz/#papers)下载 SQLite 和 JSON 题录。

第一次接触证据理论，可以从[动手学证据理论](https://github.com/ztxtech/dstz/blob/main/docs/guides/tutorial/index.md)开始。试着用同一份预报手算上下界，运行 Python 示例，再打开函数源码。准备组会时可按[研究脉络](https://github.com/ztxtech/dstz/blob/main/docs/guides/tutorial/traditions.md)、[经典选集逐章导读](https://github.com/ztxtech/dstz/blob/main/docs/guides/tutorial/classics.md)或[专题书目](https://github.com/ztxtech/dstz/blob/main/docs/guides/tutorial/papers.md)选读。

在[在线文档](https://dstz.readthedocs.io/)中也可以按任务查找。

- [使用文档](https://github.com/ztxtech/dstz/blob/main/docs/guides/index.md)从天气预报讲起，示范证据融合、网络推理、状态预测、绘图、证据学习和 JSON 读写。
- [API](https://github.com/ztxtech/dstz/blob/main/docs/api/index.md)按模块列出接口。安装文档依赖并运行 `python -m mkdocs build --strict` 可查看完整签名、参数和示例。
- [开发文档](https://github.com/ztxtech/dstz/blob/main/docs/development/index.md)说明数学后端、代码分层、算法来源、复现实验和文档同步流程。

## 发布

发行包从 GitHub 直接发布到 PyPI，本地与仓库都不保存 PyPI token，鉴权使用 PyPI 的 trusted publishing（OIDC 短期令牌）：

1. 一次性配置（在 PyPI 完成）：在 dstz 项目的 Publishing settings 里添加 pending publisher，
   指定仓库 `ztxtech/dstz`、工作流 `publish.yml`、environment `pypi`；
   TestPyPI 同理，环境名为 `testpypi`。GitHub 侧在仓库 Settings → Environments
   创建同名 environment（可按需要加审批人）。
2. 本地预检（可选）：`sh ./build.sh`，只做清理、打包和 `twine check --strict`，不上传。
3. 正式发布：把 `pyproject.toml` 里的 `version` 改成目标版本号并提交，
   然后打标签推送：

   ```bash
   git tag v0.0.8
   git push origin v0.0.8
   ```

   CI 会先校验标签与 `pyproject.toml` 版本一致，再构建、校验并发布到 PyPI。
4. 想先演练整条链路：在 Actions 里手动运行 `publish` 工作流，`target` 选
   `testpypi`，产物投递到 TestPyPI。

每次推送标签都会同时构建 sdist 与 wheel；PR 与推送到 main 的提交由 `ci` 工作流跑测试并校验发行包。

## 支持与交流

想把论文中的方法加入 DSTZ，可以[提交论文复现请求](https://github.com/ztxtech/dstz/issues/new?template=paper.yml)。填写论文标题和 DOI，最好附上公式编号。工作流查找开放全文，生成一个候选函数和两条数值测试，结果在[论文复现](https://github.com/ztxtech/dstz/actions/workflows/paper.yml)中按 Issue 编号查看。维护者核对原文后再决定是否合入。

用法问题、想法和一般讨论请到 [GitHub Discussions](https://github.com/ztxtech/dstz/discussions) 交流；可复现的缺陷和功能请求请使用新建 Issue 页面中的对应模板提交。安全漏洞不要公开提交，请按 [SECURITY.md](https://github.com/ztxtech/dstz/blob/main/SECURITY.md) 通过[私有漏洞报告](https://github.com/ztxtech/dstz/security/advisories/new)私下联系维护者。

## 许可证

本项目遵循[MIT License](https://opensource.org/licenses/MIT)。

作者：Tianxiang Zhan 电子邮件：[zhantianxianguestc@hotmail.com](mailto:zhantianxianguestc@hotmail.com)

## 致谢

感谢所有贡献者和社区成员的帮助和支持。

## 相关论文

本软件包的编程思想基于Zhan等人的论文，如果涉及相关内容，请引用相关文献。

```bibtex
@article{zhan2024generalized,
  title={Generalized information entropy and generalized information dimension},
  author={Zhan, Tianxiang and Zhou, Jiefeng and Li, Zhen and Deng, Yong},
  journal={Chaos, Solitons \& Fractals},
  volume={184},
  pages={114976},
  year={2024},
  publisher={Elsevier}
}
```

```bibtex
@article{zhan2024random,
  title={Random Graph Set and Evidence Pattern Reasoning Model},
  author={Zhan, Tianxiang and Li, Zhen and Deng, Yong},
  journal={arXiv preprint arXiv:2402.13058},
  year={2024}
}
```
