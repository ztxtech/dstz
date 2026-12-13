# 复核论文生成的补丁

投稿方法见[申请复现论文算法](../guides/paper.md)。每次运行处理一个 DOI，候选代码只保存在 Actions 产物中。工作流没有写仓库、发评论、合并或发布权限。

读到原文时，对照[研究分支索引](../guides/tutorial/index.md#branches)。论文提出了课程尚未覆盖的研究方向，就按[从论文扩展研究分支](index.md#research-branches)补上练习。即使候选补丁生成失败或已有等价实现，也可以根据原文完成这一步。

## 从原文核对数值

1. 在 `report.json` 中核对 `run_id` 与 Actions 运行页面网址末尾的 ID。`run_attempt` 表示这次运行的第几次尝试。再核对 `base`、`doi`、`host`、`pdf_sha256` 和 PDF 页码。页码从文件首页算起。出现 `layout_fractions` 时，打开原 PDF 逐项核对分子和分母。预印本修订后，先比较文件摘要，再查公式是否变化。
2. 阅读 `candidate.patch` 的函数和两个算例。确认空集、全集、冲突、归一化和对数底数等约定。数值向量表示幂集时，索引是子集位掩码，索引 0 对应空集。用原文例子或独立推导重算期望值。函数和算例出自同一模型，可能共有同一个错误。
3. 在隔离的检出目录核对补丁范围，确认只新增 `dstz/paper_*.py` 与 `tests/test_paper_*.py`。审查完成前不要在本机执行补丁。
4. 对照现有 API。已有等价实现时，优先补充独立算例。需要新函数时，按[架构与扩展](architecture.md)选择归属模块，批量计算经 `dstz.math.backend`，补边界、异常和后端一致性测试。将调用示例写入使用文档，按[维护文档与发布](documentation.md)生成 API 页并验证导航。

第 3 步可用这两条命令查看改动范围和能否应用补丁。两条命令都不会写入工作树。

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## 工作流各阶段

| 阶段 | 处理与限制 | 排查方法 |
| --- | --- | --- |
| 请求 | `scripts/paper_request.py` 从事件文件读取 DOI 和目标。表单以 DOI 栏为准。无关编辑直接跳过 | 对照表单标签，检查是否有多个不同 DOI |
| `download` | `scripts/paper_source.py` 识别 arXiv DOI，其他 DOI 查询 [OpenAlex](https://developers.openalex.org/) 的开放位置。只访问允许的 HTTPS 站点，逐跳检查公网地址，PDF 上限 32 MiB | 核实开放版本、服务限流和域名。不要把任意网址加入下载器 |
| `extract` | `pdftotext` 提取前 100 页。`scripts/paper_text.py` 按目标和方法、示例等线索选取最多 9500 个字符。单个公式编号能唯一定位时，仅用对应页的选段，并把页号与编号写入生成约束 | 检查 `pages` 和 `equation`。若页码有歧义，按多页选段核对。识别不到指定编号时，可改用原文方法名 |
| `model` | 使用 [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) 与 [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3)，CPU 推理。工作流校验程序和 GGUF 的 SHA-256 | 检查下载、校验值、退出码和超时。更新依赖时重新核验来源与摘要 |
| `validate` | `scripts/paper_draft.py` 核对页码、公式编号或原文短语，限制函数体语法，用数值常量构造两条断言。支持标量和一维数值列表，测试会排除布尔值。两组期望值须能在测试容差内区分 | `validation_errors` 记录具体字段或截断位置。模型明确找不到依据时直接停止 |
| `pytest`、`failed`、`review` | `scripts/paper_workflow.py` 在临时副本运行两条测试。执行未结束、未通过和待人工复核分别对应这三个状态 | 测试失败时查看 `pytest.txt`。不要用函数输出替换手算期望值 |

PDF 转成文本时，分数线可能消失。`fraction_hints` 要求编号在页内选段中只出现一次，等号右侧留白，分子和分母同列。两个简单分式可以并排出现。若一行还包含其他运算或正文，工作流只保留原文，避免把 `K / S + 1` 截成 `K / S`。若选段在分母行中间结束，结尾的省略号表示该行不完整，工作流会省略分式提示。模型和审查者看到的分式提示一致。

`attempt` 表示本次运行内的模型生成次数，每次推理最多 660 秒。首次输出截断时，工作流丢弃残缺的内容，请模型缩短回答。首次草稿格式有误时，模型根据出错字段修正。两种情况合计最多重试一次，测试输出不会传回模型。

检查算例时，先按参数顺序读 `inputs`。如果函数只接收一个 `list[float]`，`[2, 0]` 和 `[[2, 0]]` 都表示传入一个向量。两个标量参数则用 `[2, 0]`。函数体若因换行符重复转义而无法解析，会先还原换行，再执行同一套语法和参数检查。诊断会区分语法错误、未定义变量、参数重写和缺少返回值。

PDF 转换、推理和测试各用一个断网、非特权、只读容器。每次只挂载该阶段的输入目录，限制内存、进程数和运行时间。测试容器只收到包源码和候选文件。临时 PDF、选段、模型及仓库凭据都不进入审查包。

## 验证与重跑

离线测试覆盖事件、开放来源、选段、补丁和容器参数，使用手写夹具模拟外部进程。真实推理需要在 GitHub 的默认分支上运行工作流。维护者可以手动触发，无需新建公开 Issue。

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

打开对应运行，确认状态和产物。手动运行的产物名用运行编号代替 Issue 编号。重新运行同一任务时，按运行次数区分产物。
