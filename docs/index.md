---
title: Python 库使用文档与教程
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ 证据理论 {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Package on PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT License](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Source on GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

气象站有 0.42 的证据支持下雨，0.18 支持不下雨，剩下的 0.40 暂时分不清。该怎样保留这部分信息？另一台设备给出相反的判断时，怎样计算冲突？

[![Weather station with 0.42 for rain, 0.40 for either outcome and 0.18 for no rain](assets/weather.png){ .lesson-figure }](assets/weather.png)

从[一份天气预报](guides/evidence.md)开始，用 DSTZ 在 Python 中算出信任区间，比较 [Dempster–Shafer 证据融合规则](guides/tutorial/combination.md)，再把结果画出来。还可以用[随机排列集和随机图集](guides/tutorial/graphset.md)保留顺序和连接关系，或用[证据深度学习](guides/tutorial/deep.md)估计预测不确定性。

想系统学习，可以从[动手学证据理论](guides/tutorial/index.md)开始。先解释两份同样报出 50% 降雨概率的记录有什么区别，再沿着示例读到函数实现。最后在[配送实验](guides/tutorial/lab.md)里找出一条改变决策的重复消息。

在[证据理论方法库](https://ztxtech.github.io/dstz/)中按论文或函数名查找算法，查看原文图表、数学推导和函数实现，复制 Python 示例与测试。试试从[证据深度学习分类](https://ztxtech.github.io/dstz/#method/edl)读起，在[论文脉络图](https://ztxtech.github.io/dstz/#map/edl)中点选前序、后续和相似标签，对照各方向的经典与最新论文。也可按[标签年表](https://ztxtech.github.io/dstz/#map/all)浏览，或检索[每日更新的论文库](https://ztxtech.github.io/dstz/#papers)。

| 入口 | 在这里可以找到 |
| --- | --- |
| [教程](guides/tutorial/index.md) | 跟着《动手学证据理论》做练习，梳理[研究脉络](guides/tutorial/traditions.md)，查阅[经典选集的 30 章](guides/tutorial/classics.md)和[专题论文](guides/tutorial/papers.md) |
| [使用文档](guides/index.md) | 安装与快速上手，或[按任务查找函数](guides/functions/index.md)，看输入怎么准备、选项怎么选、输出怎么读 |
| [API](api/index.md) | 按模块查询函数签名、参数、返回值、异常和调用示例 |
| [开发文档](development/index.md) | 代码分层、后端扩展、算法出处、复现实验、测试和文档维护 |
