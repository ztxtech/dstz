---
title: 安装 DSTZ 并用 Python 融合两份证据
description: 用 pip 安装 DSTZ，运行第一个证据融合示例。按需安装绘图、PyTorch 训练和 JAX 自动求导扩展。
---

# 安装与快速上手

如果你已经知道要解决的问题，可以直接[按任务查用法](functions/index.md)。
例如，想知道两台设备有多大分歧，可以先看[怎么计算冲突](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule)，
再从示例跳到对应的 API 查看公式、参数和返回值。

## 安装

已发布版本可用 `python -m pip install dstz` 安装。本指南与仓库源码同步，运行全部新功能请在仓库根目录安装当前版本。

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

基础包需要 Python 3.9 及以上版本和 NumPy。`plot`、`edl` 和 `torch` 扩展也支持 Python 3.9 及以上；`jax` 扩展安装 JAX 0.8.1 及以上版本，需要 Python 3.11 及以上。要运行全部教程，建议使用 Python 3.12，再按需安装扩展。

| 用途 | 最低 Python | 安装命令 |
| --- | --- | --- |
| 绘制并导出证据图 | 3.9 | `python -m pip install -e '.[plot]'` |
| 用 NumPy 计算含特殊函数的损失 | 3.9 | `python -m pip install -e '.[edl]'` |
| PyTorch 训练和读取六视图 MAT 数据 | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| JAX 数组与自动求导 | 3.11 | `python -m pip install -e '.[jax]'` |
| 运行本栏所有示例 | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## 第一次融合

雷达把 0.6 的质量给了下雨，其余 0.4 留给两种天气。地面站有 0.3 的质量支持不下雨。先看两份预报有多少冲突。

[![Radar and station reports overlap in four ways. Rain and no rain conflict with mass 0.18.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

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

## 对照示例读 API

从[两份独立报告的用法](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule)点进 [`ds_rule` 的 API](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)，可以逐项核对刚才的 `forecast = ds_rule(radar, station)`。

| 你想确认什么 | 看哪一栏 | 这次调用怎样读 |
| --- | --- | --- |
| 为什么只传两个参数？ | `Parameters` | `ev1`、`ev2` 分别接收 `radar`、`station`。`curItem` 默认用 `Element` 构造焦元，可以省略。 |
| 结果能直接当成降雨概率吗？ | `Returns` | `forecast` 是一份新的 `Evidence`。用 `forecast[rain]` 读单个焦元的质量，用 `bel`、`pl` 查看某个事件的支持范围。 |
| 为什么分母是 0.82？ | 公式和 `References` | 将冲突量 `K = 0.18` 代入 `1 − K`。这里两份输入的总质量各为 1。 |
| 如果两台设备完全相反呢？ | `Raises` | 完全冲突时分母为零，`ds_rule` 会抛出 `ValueError`。可先用 `conflict_mass` 核对冲突。 |

换成自己的数据时，先单独跑通 `Examples`，核对提示符下方的预期输出，再替换输入。点“查看用法”可以回到同一函数的操作说明。

## 按任务继续

想知道公式为什么这样定义，可以读[动手学证据理论](tutorial/index.md)。从[两条消息如何合并](tutorial/combination.md)能看到上面四个质量乘积的来历，再去[冲突与来源依赖](tutorial/conflict.md)试试同一条预报被转发两次的情况。

| 想做的事 | 示例 |
| --- | --- |
| 读懂 Bel、Pl、BetP，比较冲突处理，画出区间 | [从一份预报读懂证据](evidence.md) |
| 从交集表推到逐元素乘法，批量合并多份报告 | [Smets 的矩阵法与快速组合](matrix.md) |
| 表达顺序和连接关系，切换数组库，计算信息量 | [集合、排列、图与数值后端](structure.md) |
| 从天气推断路面状况，或预测下一时刻 | [多变量推理与状态预测](network.md) |
| 从网络输出构造证据，训练分类、回归和多视图模型 | [训练证据分类与回归模型](learning.md) |
| 保存集合、排列、图和显式零质量 | [用 JSON 保存和恢复证据](serialization.md) |
| 对齐其他库的冲突、折扣和变换约定 | [从其他证据库迁移](coverage.md) |
| 提交论文 DOI，查看候选函数和数值算例 | [申请复现论文算法](paper.md) |
