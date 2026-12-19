# 维护文档与发布

## 改动应该写在哪里

| 内容 | 编辑位置 | 同步方式 |
| --- | --- | --- |
| 教程 | `docs/guides/tutorial/` | 在 `tutorial_navigation` 中按课程组织章节，第一项是课程入口 |
| 使用文档 | `docs/guides/` 下的操作指南 | 从实际问题开始，给出完整步骤。新页面加入 `guide_navigation` |
| 函数使用指南 | `dstz/` 中的 `Usage:` 和 `Examples:` | 自动生成 `docs/guides/functions/`。模块中文标题在 `usage_titles` 中配置 |
| API | `dstz/` 下的模块和函数文档字符串 | 采用 Google 风格，类型、选项、返回值、异常和 `Examples` 与签名一致。`docs/api/` 由生成器维护 |
| 开发文档 | `docs/development/` | 记录模块边界、算法出处、验证方法和工程流程。新页面加入 `development_navigation` |

`docs/index.md` 只负责导览。仓库与发行包使用 `README.md`。站点主题、导航和文档依赖的源文件是 `mkgenerate/mkinfo.json`，生成结果是 `mkdocs.yml`、`docs/requirements.txt`、函数使用指南和 API 页面。

## 函数文档

每个类、函数和方法对应一个使用条目，包含私有函数和局部函数。重导出的同一对象共用定义处的条目。可以对照同一个函数的[用法](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule)和 [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)。

在 Google 风格文档字符串的用途及原理之后、参数表之前加 `Usage:`。第一行写能独立阅读的任务标题，空一行后说明什么时候用、如何准备输入、怎样读懂示例的实际输出。示例代码只写在 `Examples:`，两处共用。

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

使用页从 `Usage:` 提取任务说明，并附上 `Examples:` 中的交互记录。API 页通过 `docs/templates/` 下的模板把 `Usage:` 转成指向该条目的链接。两边都以定义所在的模块和对象名定位，改中文标题不会改变链接。

1. 首句说明用途。算法先定义符号，再给出和实现一致的公式。含 LaTeX 的文档字符串以 `r"""` 开头。行内公式用 `$...$`，独立公式用 `$$` 单独起止，前后留空行，与正文左边对齐。多缩进四格会变成代码块。
2. `Args:` 逐项说明参数含义、取值范围、默认行为和所有有限选项。类型可以写在签名或参数名后的括号内。只有 `self` 或没有参数时，正文写 `**Args:** 无需传参。` 并说明使用的对象或上下文。
3. `Returns:` 写返回类型和各项含义，原地操作也写明返回 `None`。按需说明形状、轴顺序、空集质量、归一化、单位、设备和副作用。生成器补 `Yields:`，异常列在 `Raises:`。
4. `References:` 写出可定位的论文、公式编号、文档链接或带版本的源码位置。说明本包对原方法的调整。通用工具函数说明依赖的接口和本包约定。
5. `Examples:` 用 `>>>` 写出完整导入、具体输入、调用和可核对的输出。浮点结果可适当舍入。局部函数通过外层入口演示，生成器会把它的说明附在模块页末尾。

站点用 Arithmatex 解析数学标记，MathJax 从 `unpkg.com` 加载并将公式排成 SVG。离线查看且没有脚本缓存时，页面保留 TeX 源文。`tests/test_documentation.py` 检查参数与签名、返回值、引用、示例及导出页面。示例的计算结果另由 doctest 验证。

## 多语言文档

站点提供简体中文、English、Français、Español、Deutsch、Português、Русский、Italiano、日本語和한국어。简体中文是默认语言，源页面直接位于 `docs/`；其余语言保留相同相对路径，放在 `docs/<locale>/`。语言名称、站点信息和界面文字统一写在 `mkgenerate/mkinfo.json` 的 `localization` 中。

手工正文的各语言译文随源文一起维护。翻译标题、说明和表格文字时，保留代码块、公式、链接目标、图片路径、显式锚点、模板指令和文献标识。Python 文档字符串的译文按模块放在 `docs/i18n/<locale>/docstrings/<module>.json`，键是模块、类、方法和函数的完整对象路径。Google 风格的小节名保持英文，`Examples` 必须与源码逐字一致，因为测试会执行其中的示例。

非默认语言关闭整页回退。缺少页面、模块目录、对象译文或界面资源时，严格构建和测试会直接失败，不发布夹有中文的译文页面。构建会为各语言页面补上共享图片和媒体的校验别名，使译文保留原相对路径时仍能通过严格链接检查。构建结束时还会把 Material 搜索索引按语言拆分：默认语言使用 `search/search_index.json`，其他语言使用各自的 `<locale>/search/search_index.json`，页面的 XHR 和 fetch 请求都只查询当前语言的索引。每种语言还会生成自己的 404 页面；根 404 保留中文内容，并根据失效网址的语言前缀跳转到对应页面。

API 页面和函数使用指南由生成器按语言写入 `docs/<locale>/api/` 和 `docs/<locale>/guides/functions/`，不要手工修改。增删有文档字符串的对象后，同步更新各语言的目录和对应模块页面，再运行：

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

论文墙、论文库和知识图谱在站点根目录生成简体中文页，并在各语言目录下生成对应语言页。界面文字以及论文、标签、关系和图注的显示译文放在 `data/i18n/gallery/<locale>/`；稳定标识、匹配别名、公式、代码和检索用语仍保留在中文源文件。每个语言页都带有规范链接、语言互链和本语言文档入口，切换语言时会保留查询参数和当前站内位置。方法详情和论文详情打开时也会记录在查询参数中，切换语言后重新打开同一内容。新增显示文字时，同时补齐全部语言译文并运行 `python -m pytest tests/test_gallery.py`。

## 同步与检查

在仓库根目录执行。变更模块、`Usage:`、`Examples:` 或局部函数说明后，同步并检查两个栏目。

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` 保留手写页面。若某个对象缺少用法或预期输出，或生成页面失去对应模块，生成器会指出位置并停止写入。`--check` 只读检查生成文件，并核对每种语言的手写页面与默认语言保持同路径、同数量，缺页或多页都会失败。严格构建还会检查漏挂导航的 Markdown 页面、页面链接和 Python 对象解析。

改动函数行为时，一并更新用到它的教程和示例。按[完整验证](index.md)运行 API 与 Markdown 示例，避免文档能构建却跑不通。

## 独立导出

`-o` 将配置、首页、教程、使用文档、API、开发文档和插图导出到独立目录。构建时使用已安装的当前包。下面的命令在临时目录生成预览，不改动仓库中的 `site/`。

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

用 `--config` 指定其他配置并沿用本仓库的教程或使用文档时，生成器会从 `mkgenerate/mkinfo.json` 补齐缺少的 `usage_titles`、`markdown_extensions`、`extra_css` 和 `extra_javascript`。旧配置若已把《动手学证据理论》列在 `guide_navigation` 中，可将整个课程条目移到 `tutorial_navigation`，沿用原有页面地址。

桌面端的长目录在左侧栏内滚动。`docs/stylesheets/sidebar.css` 从视口高度中扣除顶栏的 `2.4rem` 和侧栏上下各 `1.2rem` 的留白。升级主题时，用[合并集合、排列和图](../guides/functions/evpiece/dual.md)检查页尾能否滚动到最后一个目录项，同时确认手机端仍可打开抽屉菜单。

## 维护项目站

[方法库](https://ztxtech.github.io/dstz/)与 API 文档从同一次提交构建。在 `example/gallery.yml` 中按方法填写题录、接口、变量定义、LaTeX 公式与推导。示例和测试各自导入所需函数，只依赖基础包。测试用 `assert` 验证一个独立算例，两个代码块分别打印预期结果。构建时从同一次提交抽取函数实现，并将公式转为 MathML。

在 `assets/gallery/figures/index.yml` 中记录核实过的图表编号、版本、页码、出处与解读。可以展示原图时填写 `image`，只有图题或页码时保留原文入口。缺少图源的方法卡片展示公式。

第一面（论文墙）收录当前检索题录的引用量 Top 200 篇，MkDocs 文档、`data/paper_methods.yml` 和 `example/gallery.yml` 实际引用过的论文，以及规则论文，三类取并集并按引用量排序。卡片和筛选器只标示引用量等级：Top 10、Top 20、Top 50、Top 200；等级逐级包含，因此 Top 10 论文同时属于 Top 20、Top 50 和 Top 200。卡片视觉依次取方法库原图、论文图、论文公式，三者都没有时在构建时生成可复现的 SVG 封面；原图加载失败时，卡片在浏览器中退回公式，没有公式时退回封面。论文公式写在 `data/paper_visuals.yml`，键为主记录的 `citation`（DOI 或 arXiv 编号），每条记录填写 `formula`（完整 LaTeX）、可选的 `preview_formula`（卡片用紧凑公式）、原文位置 `note` 和核对出处 `source`；有可再分发原图时再填 `image`、`label`、`caption`、`source_url`、`credit`。构建会校验键、LaTeX 到 MathML 的转换、HTTPS 链接和本地图片路径。

### 维护研究标签与论文脉络

[论文脉络](https://ztxtech.github.io/dstz/#map)默认展示整张研究知识图谱：全部研究标签（当前 27 个）和第一面的论文节点同时出现，尚未归入方向的论文集中在“未归类论文”分组中。标签之间以前序、后续和相似关系相连，论文节点连到它所属的方向。页面无需先选论文或方向，可直接拖拽、缩放、搜索、按论文来源筛选、切换连线类型和布局；点选标签可查看经典论文、库内最新论文和其他同方向论文，点选论文可查看视觉预览、研究方向和相关论文，并打开方法详情或论文详情。通过标签年表视图可按年份浏览全部方向。图谱的标签数据来自 `data/labels.yml`，论文节点来自第一面论文墙，引用说明来自 `data/relations.yml`；实现位于 `assets/gallery/graph.js`，构建时以 `#graph-index` 嵌入数据。

修改 `data/labels.yml` 即可更新图谱。每项的英文标识用于链接，`name` 是显示名称。

| 字段 | 维护方式 |
| --- | --- |
| `classic` | 选一篇能说明该方向核心方法的代表作。填写方法标识或 `data/papers.jsonl` 内的 DOI。图中年份优先采用方法页注明的发表年，其余使用题录年份。 |
| `methods` | 明确属于这个方向的方法标识。一个方法可属于多个方向，作经典论文的方法也填在这里。 |
| `include` | 可选。对于仅靠题名难以准确归类的论文，核实后填写种子库中的 DOI 列表。 |
| `aliases` | 同一技术的中英文名称与缩写，例如 `EDL` 和 `evidential deep learning`。完整别名用于搜索和标注。 |
| `terms` | 用于匹配题名的短语。构建时忽略大小写、重音和连字符，匹配范围限于逗号或分号分隔的短语。命中任一词组即可加入。每日新增题录也经过同一规则。 |
| `previous` | 直接前序标签，代表阅读这一方向时可先了解的早期工作。前序经典论文的年份须更早，后序由构建脚本反向补全。 |
| `similar` | 相关方向。只需填写一侧，构建时生成双向链接。 |

库内最新论文按 `published` 降序选取，日期精度取自数据源。预印本可早于正式发表时间。同标签论文优先显示与所选文章共享标签较多的题录，再按日期排序。新增方向后检查命中结果，尤其是多个领域共用的短语。

实际引文和方法对照保存在 `data/relations.yml`。引用从被引论文指向施引论文，附 `reference` 和 `url`。方法对照填写 `note`。在方法页展开「引用与方法对照」可查阅原文出处。尚未匹配到标签的题录显示「待归类」，可在论文库中检索。

### 按技术和研究问题查论文

[论文库](https://ztxtech.github.io/dstz/#papers)可以同时筛选技术、研究问题和年份。例如选择[证据深度学习与故障诊断](https://ztxtech.github.io/dstz/#papers/edl/faults)，点蓝色的研究方向标签进入脉络图，点绿色的问题标签查看同类任务。搜索 `EDL`、`deep evidential learning` 或“证据深度学习”会查同一个标识 `edl`。

已有研究方向沿用 `data/labels.yml` 的标识。其他技术和问题写入 `data/tags.yml`，每行依次为标识、类别（`technique` 或 `problem`）、显示名和匹配短语。新增前先查现有名称和别名，同义词追加到原条目。构建时会检查重复标识和跨标签的名称冲突，比较时忽略大小写、重音、空格与标点。每次构建对全库重新标注，修订词表也会更新旧论文。

标注依据包括已核对的方法、指定论文、题名短语、来源关键词和摘要术语。缺少研究问题的依据时可以留空。下载的 `papers.json` 中，顶层 `tags` 是词表，每篇的 `tags` 将标识映射到标注依据。`labels` 存放能进入脉络图的技术标识。

增量检索从 arXiv、OpenAlex 和 Crossref 提供的摘要中提取词表内的多词短语。`abstract_terms` 保存命中的短语，`abstract:` 表示摘要提及该概念，可能出现在背景或对照实验中。要确认论文提出或采用了哪种算法，请查 `paper:` 对应的原文位置。

核对作者在论文或项目页给出的代码链接后，把 GitHub 仓库主页写入题录的 `repository` 字段。论文库支持按仓库名搜索。尚未关联的条目在 SQLite 中可用 `WHERE repository IS NULL` 查找。

`papers.sqlite` 用 `citation` 关联题录和标签。`paper_tags` 的联合主键保证每篇论文的同一标签只出现一次。`tags` 记录显示名和类别，`tag_aliases` 保存检索别名，`sources` 保存最近成功检索日期。下面的查询列出用 EDL 研究故障诊断的论文和判定依据。

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

题录按来源提供的内容保存文献类型、出版商、语言、卷期、页码、文章编号、OpenAlex 标识及方法入口。`keywords`、`issn`、`isbn` 和 `authors` 使用 JSON 数组。`keywords` 保留来源给出的分类或关键词，规范标签通过 `paper_tags` 查询。

### 按原文标注方法 {#paper-methods}

题名和关键词可以帮你选论文。读到原文里可复算的步骤后，把方法写进 `data/paper_methods.yml`。例如，Yang 等 2007 年的论文既使用规则激活，又讨论了几种训练目标。检索 `brb-activation` 可以找到共用这一步的两篇论文，检索 `brb-numerical-training` 则定位到数值输出的优化模型。

1. 核对 `data/papers.jsonl` 中的 DOI 或 arXiv 编号和版本。新论文先补题录，保留同一工作的两种编号。章节和原刊有各自的 DOI 时，按实际阅读的版本引用。
2. 在 `data/paper_methods.yml` 复用已有方法的 `id`，向 `sources` 追加 `[文献编号, 原文定位和计算内容]`。预印本写成 `1806.01768v3`。新方法另起一条，填写唯一的 `id`、`name` 和 `data/labels.yml` 中的 `branch`。同一篇可以支持多个方法。纯理论工作可记录定义、命题或反例。遇到新方向时同步[增加分支和练习](index.md#research-branches)。
3. `api` 填写实现这个步骤的完整函数名。`tutorial` 指向动手学里演示该方法的小节，例如 `reasoning.md#activation`。只演示特例或局部步骤时用 `exercise`。没有对应入口时省略相应字段。用 `python -m pytest tests/test_gallery.py tests/test_documentation.py` 检查标注与示例。

运行 `python -m scripts.paper_coverage` 在本地核对引用和方法入口。`--site` 可指定含 `papers.json` 的预览目录，`--resume-pages` 可读取已发布的快照。题录与标注按标识符合并。预印本版本变化后重新读相应段落再更新编号。构建项目站时，`papers.json` 和 SQLite 的 `paper_tags.evidence` 会保留以 `paper:` 开头的原文定位，可按方法标识筛选。每条标注只说明所列步骤的出处。

### 构建与每日检索

在仓库根目录运行以下命令。打开临时目录中的 `index.html` 即可预览首页。省略 `--refresh` 可以离线构建方法库。

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` 在 `main` 更新、每日 UTC 02:17 或从 `main` 手动运行时发布。流程执行页面中的每段示例和测试，核对输出和 API 链接。`--resume-pages` 读取已发布的 `papers.json`，本地默认读取预览目录中的快照。两者都与 `data/papers.jsonl` 合并，再按来源最近的成功日期往前重查七天。

arXiv 优先查修订日期，服务繁忙时按首次提交日期分批补录。Crossref 查新注册的 DOI，OpenAlex 按发表日期查题名短语。检索词见 `scripts/paper_library.py`。使用 DOI、arXiv 编号、原文链接和题名与第一作者姓氏去重：正式发表版作主记录，书章重印和预印本的其他编号写入 `versions`；题名被改写、作者和词集合高度重合的预印本由 `library.consolidate` 并回。`published` 保留原始日期精度。

Semantic Scholar 按批补齐引用次数，缺号时用 Crossref 逐条查询，`citation_source` 和 `cited_at` 记录来源与统计日期。没有 DOI 或尚未被索引的会议论文可能暂时没有数字，条目只显示刊名。论文库默认按引用次数从高到低排，可切换为按发表时间；接口限流时可重复运行，`.agents/local/citation-cache.json` 记录已查过的 DOI。

`ccf`、`ccf_type` 和 `venue_short` 来自 `data/venues.yml`，该文件由 [CCF 2026 推荐目录](https://ccf.atom.im/)生成：

```bash
python -m scripts.paper_venues --update
```

匹配期刊全称、会议全称、简称和别名。期刊只做精确与别名匹配，避免把 “Journal of Advanced Computational Intelligence and Intelligent Informatics” 误判成 “Computational Intelligence”；会议名允许 “Proceedings of” 和年份前缀。等级随目录版本变化，更新后重新构建即可。

没有 DOI 的会议录（NeurIPS、ICML、ICLR、UAI 等）在每日构建中通过 Semantic Scholar 的会议过滤补录。PMLR 出版的 UAI、AISTATS 只提供网页，题录用 `link` 保存原文页，站点以它为「原文」入口；其余会议有 Crossref DOI，随新 DOI 入库。一次性补齐和整理用：

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

该命令依次检索 CCF A、B 类会议、补引用、合并同题、标注等级，再写回 `data/papers.jsonl` 并更新 `.agents/local/paper-duplicates.md`。`--enrich` 分批查询 Semantic Scholar，单批限流时跳过，剩余的再由 Crossref 逐条补齐。

单个来源失败时保留其旧记录和检索日期。全部来源失败或历史快照校验失败时停止发布。可从最近一次成功的 Pages 工作流下载站点归档，取出 `papers.json` 放到预览目录，再运行上面的构建命令恢复。新题录可通过[复现表单](../guides/paper.md)申请实现。

## 发布前检查

Read the Docs 使用 `.readthedocs.yaml` 指定的 Python 环境、`docs/requirements.txt` 和已提交的 `mkdocs.yml`。生成文件应随源码一起提交。发布 Python 包前，检查 `pyproject.toml` 中的版本、发行包内容和干净环境安装结果。

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

上述命令只做本地构建和校验。标签发布和 TestPyPI 演练由 `.github/workflows/publish.yml` 负责，详见仓库 [README 的发布说明](https://github.com/ztxtech/dstz#发布)。
