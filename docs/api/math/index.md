# `dstz.math` 包

::: dstz.math
    options:
      show_source: false
      extra:
        submodules: |
          | 直属成员 | 类型 | 用途 |
          | --- | --- | --- |
          | [`dstz.math.backend`](backend.md) | 模块 | 数组库的唯一适配入口。稀疏 Evidence 仍使用 Python 浮点数。 |
          | [`dstz.math.func`](func.md) | 模块 | 证据理论中的信任函数 Bel、似然函数 Pl 与公共函数 Q。 |
          | [`dstz.math.matrix`](matrix/index.md) | 子包 | 按子集顺序把质量分配写成向量，批量计算证据变换、组合、撤回和频谱。 |
          | [`dstz.math.stat`](stat/index.md) | 子包 | 计算焦元的信息量、矩和 Deng 熵，构造集合或排列上的最大熵分布。 |
