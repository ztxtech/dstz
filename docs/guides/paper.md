# 申请复现论文算法

打开[论文复现表单](https://github.com/ztxtech/dstz/issues/new?template=paper.yml)，填写标题和一个 DOI。想复现的算法越具体，越容易找到对应的公式。比如，想从分类器的证据向量计算不确定性，可以这样填。

| 字段 | 示例 |
| --- | --- |
| 论文标题 | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| 目标公式或算法 | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

这篇论文的[公式（1）](https://arxiv.org/pdf/1806.01768#page=3)把类别数除以总强度。输入 `[2, 0]` 时，两类强度为 3 和 1，不确定性为 `2 / 4 = 0.5`。输入 `[0, 0]` 时，不确定性为 1。这个例子可以直接用已有的 [EDL 接口](../api/edl.md)核对。

目标栏可以只写公式编号和方法名。想检查某个边界时，建议写清参数和返回值。上例中的 `list[float]` 表示函数接收一个证据向量，每个分量对应一个类别。检索公式时会跳过方括号里的示例数字。

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

这两个例子都是二分类。再换成三分类的 `[1, 1, 1]`，总强度为 `2 + 2 + 2 = 6`，所以 `u = 3 / 6 = 0.5`。如果代码把类别数写死为 2，就会算出 `2 / (3 + 2) = 0.4`。

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## 查看结果

1. 提交后，在 [Actions 的论文复现列表](https://github.com/ztxtech/dstz/actions/workflows/paper.yml)中找到对应的 `Issue #编号`，打开运行摘要。
2. 登录 GitHub 后，在 **Artifacts** 下载 `paper-编号-运行次数`。压缩包保留 14 天。`report.json` 记录 DOI、来源站点、文件摘要和进度。生成成功后还有 `candidate.patch` 和 `pytest.txt`，分别包含函数与测试的补丁和实测输出。
3. 对照论文核对公式、输入顺序与算例。比如上例中，分子是类别数 `K`。如果生成的函数和算例都漏掉了 `K`，两条测试仍可能通过。用零证据代入就能发现问题，两分类时 `1 / S` 只得到 `0.5`，原式 `K / S` 应得到 `1`。维护者会检查已有接口和适用条件，决定是否合入。

## 没有得到补丁时

- **缺少全文**。系统凭 DOI 查询公开 PDF。可以把 DOI 改成公开预印本的 DOI。无需上传全文或提供账号，流程不会打开 Issue 中任意附件或下载链接。
- **找不到公式**。扫描件、图片公式和双栏排版可能影响识别。建议写出原文中的算法名和公式编号，目标栏最多读取 160 个字符。每次聚焦一个能用标量或一维数值列表验证的函数。
- **算例失败**。打开 `pytest.txt` 查看预期值和实际值，在 Issue 里补充手算过程。维护者可参考[复核流程](../development/paper.md)排查。

普通 Issue 的标题或正文里单独出现一个 DOI 或 `doi.org` 链接也能触发。修改 DOI 或表单中的目标会重新运行。仅修改其他文字或发表评论不会重跑。
