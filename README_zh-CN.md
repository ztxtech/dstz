<p align="center">
  <img src="https://raw.githubusercontent.com/ztxtech/dstz/main/docs/assets/logo.png" width="112" alt="DSTZ 标志">
</p>

<h1 align="center">DSTZ</h1>

<p align="center">
  <strong>用 Python 进行证据理论与不确定性感知推理</strong>
</p>

<p align="center">
  用于表示、融合、学习和审计证据的研究型工具包。
</p>

<p align="center">
  <a href="https://ztxtech.github.io/dstz/">方法库</a> ·
  <a href="https://dstz.readthedocs.io/">文档</a> ·
  <a href="https://ztxtech.github.io/dstz/#papers">论文库</a> ·
  <a href="https://github.com/ztxtech/dstz/discussions">讨论区</a>
</p>

<p align="center">
  <a href="https://github.com/ztxtech/dstz/blob/main/README.md">English</a> ·
  <a href="#研究工作流">研究工作流</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#文档">文档</a>
</p>

**dstz** 是一个面向证据理论研究与应用的 Python 库。它把不确定性保留在证据结构中，让读者可以区分“支持某个命题”和“暂时无法区分多个命题”，再用可复算的规则完成融合、推理和决策。

项目覆盖经典的 Dempster–Shafer 框架，也支持随机排列集、随机图集、连续区间证据和证据深度学习。方法库为每个算法保留公式、论文出处、实现入口、运行示例与测试结果，适合研究复现、教学演示和工程原型。

### 项目特点

| 方向 | 内容 |
| --- | --- |
| 证据表示 | 集合焦元、排列焦元、有向图焦元、区间焦元，以及每个焦元独立的判断特征 |
| 证据融合 | 合取规则、Dempster 规则、冲突质量、信任函数、似然函数和概率转换 |
| 结构化推理 | 随机排列集、随机图集、模式推理、网络传播和状态预测 |
| 证据学习 | 证据分类、回归、聚类、Dirichlet 参数化和不确定性分解 |
| 研究复现 | 论文题录、研究脉络图、公式标注、独立算例、API 文档和回归测试 |
| 数值后端 | NumPy，另可选 PyTorch 与 JAX，保留张量计算和自动求导 |

## 研究工作流

DSTZ 围绕可追溯的研究工作流组织代码和文档。

1. **明确问题。** 从教程开始，说明证据需要区分哪些命题。
2. **选择表示。** 根据观测结构选择集合、排列、图或区间表示。
3. **融合证据。** 明确融合规则、冲突处理、归一化方式和独立性假设。
4. **检查结果。** 综合查看信任度、似然度、质量和不确定性，避免过早把证据压缩为单一概率。
5. **复现方法。** 在方法库中沿着论文链接、公式标注、可运行示例和回归测试复核算法。

## 快速开始

### 安装

~~~bash
python -m pip install dstz
~~~

基础包支持 Python 3.9 及以上版本并使用 NumPy。`plot`、`edl` 和 `torch` 扩展也支持 Python 3.9 及以上版本。`jax` 扩展安装 JAX 0.8.1 或更高版本，需要 Python 3.11 及以上版本。

~~~bash
python -m pip install 'dstz[plot]'       # Matplotlib，Python 3.9+
python -m pip install 'dstz[edl,torch]'  # SciPy 和 PyTorch，Python 3.9+
python -m pip install 'dstz[jax]'        # JAX 后端，Python 3.11+
~~~

### 第一个融合示例

两个传感器分别提供关于下雨和不下雨的相反证据。未决质量保留在全集上，不会被强行分配给某个类别。

~~~python
from dstz import Element, ds_rule, edl, use_backend

classes = ["rain", "dry"]
radar = edl.to_evidence([2, 0], classes)
station = edl.to_evidence([0, 2], classes)
combined = ds_rule(radar, station)

print(combined[Element(set(classes))])

with use_backend("numpy"):
    fused = edl.fuse_views([[2, 0], [0, 2]])
    print(edl.dirichlet(fused).probability.tolist())
~~~

在这个刻意构造的冲突示例中，三分之一的质量保留在全集上，两个类别的概率都是 0.5。经典的 `conjunctive_rule` 会保留空集质量，而 `ds_rule` 会按非空质量归一化，并在完全冲突时抛出 `ValueError`。

## 文档

| 资源 | 内容 |
| --- | --- |
| [动手学证据理论](https://github.com/ztxtech/dstz/blob/main/docs/guides/tutorial/index.md) | 包含推导、练习、示例和研究分支的系统课程 |
| [使用指南](https://github.com/ztxtech/dstz/blob/main/docs/guides/index.md) | 面向融合、网络、学习、可视化和 JSON I/O 的任务型入门 |
| [API 参考](https://github.com/ztxtech/dstz/blob/main/docs/api/index.md) | 签名、参数契约、返回值、异常和可运行示例 |
| [方法库](https://ztxtech.github.io/dstz/) | 公式卡片、原始论文、方法关系、图表、测试和交互式关系图 |
| [论文库](https://ztxtech.github.io/dstz/#papers) | 支持搜索的论文目录，以及 JSON 和 SQLite 快照 |
| [开发者指南](https://github.com/ztxtech/dstz/blob/main/docs/development/index.md) | 架构、后端扩展、验证、复现和文档维护 |

## 多语言文档

文档站提供简体中文、English、日本語、한국어、Français、Español、Deutsch、Português、Русский和Italiano版本。

| 简体中文 | [English](https://github.com/ztxtech/dstz/blob/main/README.md) | [日本語](https://github.com/ztxtech/dstz/blob/main/docs/ja/index.md) | [한국어](https://github.com/ztxtech/dstz/blob/main/docs/ko/index.md) | [Français](https://github.com/ztxtech/dstz/blob/main/docs/fr/index.md) |
| --- | --- | --- | --- | --- |
| [Español](https://github.com/ztxtech/dstz/blob/main/docs/es/index.md) | [Deutsch](https://github.com/ztxtech/dstz/blob/main/docs/de/index.md) | [Português](https://github.com/ztxtech/dstz/blob/main/docs/pt/index.md) | [Русский](https://github.com/ztxtech/dstz/blob/main/docs/ru/index.md) | [Italiano](https://github.com/ztxtech/dstz/blob/main/docs/it/index.md) |

## 示例

从仓库根目录运行示例，确保本地包可以被导入。

~~~bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
python -m example.space_example
~~~

| 示例 | 重点 |
| --- | --- |
| [conflict_example.py](https://github.com/ztxtech/dstz/blob/main/example/conflict_example.py) | 经典证据冲突下的融合 |
| [ppt.py](https://github.com/ztxtech/dstz/blob/main/example/ppt.py) | BetP 概率转换 |
| [moment.py](https://github.com/ztxtech/dstz/blob/main/example/moment.py) | 证据相关矩 |
| [space_example.py](https://github.com/ztxtech/dstz/blob/main/example/space_example.py) | 幂集、排列集和最大熵分布 |
| [rps_example.py](https://github.com/ztxtech/dstz/blob/main/example/rps_example.py) | 随机排列集的左交融合 |
| [wang_orthogonal_example.py](https://github.com/ztxtech/dstz/blob/main/example/wang_orthogonal_example.py) | Wang、Li 和 Deng（2024）的正交 RPS 融合 |

## 研究参考

实现遵循[方法库](https://ztxtech.github.io/dstz/)中列出的论文。具体算法的实现请引用其方法页面链接的原始论文。

## 贡献

欢迎贡献代码。若希望根据论文实现新方法，请提交[论文复现请求](https://github.com/ztxtech/dstz/issues/new?template=paper.yml)，并附上题目、DOI 和相关公式编号。问题和想法请使用[讨论区](https://github.com/ztxtech/dstz/discussions)，可复现的缺陷或功能请求请使用 issue 模板。安全问题请通过[私密漏洞表单](https://github.com/ztxtech/dstz/security/advisories/new)报告。

## 发布

最新发布的包可以在 [PyPI](https://pypi.org/project/dstz/) 获取。发行版从版本标签构建，并通过 GitHub Actions 的 PyPI trusted publishing 发布。

本地开发可以运行：

~~~bash
python -m pip install -e .
~~~

## 许可证

DSTZ 使用 [MIT License](LICENSE) 发布。
