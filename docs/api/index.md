# API 索引

::: dstz
    options:
      show_source: false
      extra:
        submodules: |
          | 直属成员 | 类型 | 用途 |
          | --- | --- | --- |
          | [`dstz.clustering`](clustering.md) | 模块 | 全幂集证据 C 均值聚类。 |
          | [`dstz.core`](core/index.md) | 子包 | 用 `Element` 表示焦元，用 `Evidence` 记录分配给各焦元的质量。 |
          | [`dstz.edl`](edl.md) | 模块 | 证据深度学习的分类和回归输出、逐样本损失及 DST 转换。 |
          | [`dstz.element`](element/index.md) | 子包 | 用集合、排列或有向图表示焦元，并按各自的规则比较和组合它们。 |
          | [`dstz.enn`](enn.md) | 模块 | 根据样本到各个原型的距离计算支持度，融合成一份质量分配。 |
          | [`dstz.evpiece`](evpiece/index.md) | 子包 | 按证据语义组织的组合、分解、变换和采样运算。 |
          | [`dstz.math`](math/index.md) | 子包 | 查询事件的支持度，批量变换质量向量，计算熵和信息量，并选择数值后端。 |
          | [`dstz.serialization`](serialization.md) | 模块 | 稀疏证据的版本化 JSON 文本。 |
          | [`dstz.visualization`](visualization.md) | 模块 | 展示集合证据的信任区间以及排列和图焦元的结构。 |
