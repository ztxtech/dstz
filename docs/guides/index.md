# 安装与快速上手

## 安装

已发布版本可用 `python -m pip install dstz` 安装。本指南与仓库源码同步，运行全部新功能请在仓库根目录安装当前版本。

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

基础包需要 Python 3.9 及以上版本和 NumPy。要运行全部教程，建议使用 Python 3.12，再按需安装扩展。

| 用途 | 安装命令 |
| --- | --- |
| 绘制并导出证据图 | `python -m pip install -e '.[plot]'` |
| 用 NumPy 计算含特殊函数的损失 | `python -m pip install -e '.[edl]'` |
| PyTorch 训练和读取六视图 MAT 数据 | `python -m pip install -e '.[torch,edl]'` |
| JAX 数组与自动求导 | `python -m pip install -e '.[jax]'` |
| 运行本栏所有示例 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## 第一次融合

雷达把 0.6 的质量给了下雨，其余 0.4 留给两种天气。地面站有 0.3 的质量支持不下雨。先看两份预报有多少冲突。

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

两个来源相互独立时，可以用 Dempster 规则把非空质量除以 `1 − 0.18`。融合后明确支持下雨的质量是 0.5122。把尚未排除下雨的情况也计入，上界就到了 0.8537。

## 按任务继续

| 想做的事 | 示例 |
| --- | --- |
| 读懂 Bel、Pl、BetP，比较冲突处理，画出区间 | [从一份预报读懂证据](evidence.md) |
| 表达顺序和连接关系，切换数组库，计算信息量 | [集合、排列、图与数值后端](structure.md) |
| 从天气推断路面状况，或预测下一时刻 | [多变量推理与状态预测](network.md) |
| 从网络输出构造证据，训练分类、回归和多视图模型 | [训练证据分类与回归模型](learning.md) |
| 保存集合、排列、图和显式零质量 | [用 JSON 保存和恢复证据](serialization.md) |
| 对齐其他库的冲突、折扣和变换约定 | [从其他证据库迁移](coverage.md) |
| 提交论文 DOI，查看候选函数和数值算例 | [申请复现论文算法](paper.md) |
