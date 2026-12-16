---
name: shengmo
description: |
  AI 编写中文标准的完整技能（单一技能，不拆分）：从需求收集、真实证据检索与阅读、证据表、
  按 GB/T 1.1—2020 起草 md2std Markdown、机械审校 + AI 清单审查、修订，
  到生成标准版式 Word（.docx）交付，一条龙完成。适用于国家标准、行业标准、地方标准、
  团体标准、企业标准的起草、修订、审校与 Markdown 转 DOCX。
  Use for end-to-end Chinese standard drafting, auditing, and DOCX generation in one skill.
---

# 绳墨（shengmo）· AI 标准编写

一个技能覆盖全流程，不再拆分为起草 / 审校 / 生成三个技能，配套工具也同仓内置：

| 阶段 | 做什么 | 用什么 |
| --- | --- | --- |
| 1. 需求与证据 | 收集意图、检索并阅读真实来源、建证据表 | `references/toolchain.md` 的检索边界 |
| 2. 起草 | 按 GB/T 1.1—2020 写 md2std Markdown | `references/gbt-writing-rules.md`、`references/md2std-contract.md` |
| 3. 审校 | 机械审校 + AI 清单审查，修订问题 | `scripts/run_mechanical_audit.py`（内置 `tools/md2std_standard_auditor/`）、`references/ai-review-checklist.md` |
| 4. 生成交付 | Markdown → 标准版式 DOCX | `scripts/run_md2std.py`（内置 `tools/md2std/`） |

只做其中一段也可以：只审校时从阶段 3 进入，只转换时先确认输入符合
`references/md2std-contract.md` 再走阶段 4，但交付前仍应跑一遍机械审校。

## References（按需读，不要全读）

- `references/gbt-writing-rules.md` — GB/T 1.1—2020 编写规则摘要（结构、要素、条款表述、引用、术语等）。
- `references/md2std-contract.md` — md2std Markdown 输入契约：封面元数据、章条、表/图/公式锚点与交叉引用、规范性引用文件注册、转换命令。
- `references/ai-review-checklist.md` — AI 清单审查：机械规则覆盖不到的起草质量问题。
- `references/toolchain.md` — 检索工具（GBMCP、CKCEST 等外部 MCP，如已配置）的职责边界与证据要求；内置工具的命令与边界。
- `examples/智能井盖运行维护规范.md` — 紧凑完整的输入示例；`examples/` 下还有图表引用、表格合并、地热温泉等示例。
- `docs/generator.md`、`docs/auditor.md` — 内置生成器与审校器的完整说明（规则清单、参数、维护）。

## 不可违反的规则

- 起草技术条款前，先阅读来源标准、政策、文献或用户文档；不凭记忆编条款。
- 不得编造数据、日期、标准编号、政策名称、引用文件、指标、限值、试验方法、发布机构或实施日期。
- 证据优先用检索工具的真实结果：标准类用 GBMCP（或等效标准检索），政策/项目/统计用 CKCEST（或等效来源），用户文档用提取后的原文。工具未配置时，用可用的检索手段并说明来源与局限。
- 规范性引用文件只保留真正构成条款依据的，宜少于 8 篇，除非范围确实需要更多。
- 每条含技术要求、数据、限值、分类或试验方法的最终条款，都应能追溯到来源、用户要求，或明确标注为起草判断。
- 不手写生成器负责的编号：章条号、表号、图号、公式号、参考文献序号都不写进 Markdown（详见 `references/md2std-contract.md`）。
- 机械审校通过只表示未触发已知规则错误，不代表技术内容通过专家审查；交付时要区分机械审校、AI 清单审查与专家审查。

## 阶段 1：需求与证据

### 1.1 收集意图

确立以下字段，只问无法推断的：

```text
主题：
标准化对象：
拟定标准类型：
适用范围：
核心技术章节：
需查证的问题：
预期交付：
```

同时记录来源材料、领域风险、地区/行业约束，以及是否需要 DOCX 的 Word COM 后处理（分页、域更新、续表）。

### 1.2 检索真实证据

先检索、后写要求：

- 标准检索（如 GBMCP）：同类标准、候选规范性引用文件、可下载正文、术语、分类、方法、限值、试验与检验规则。
- 政策/数据检索（如 CKCEST）：政策依据、科研项目、技术趋势、统计指标。

记录来源标题、编号、发布机构、日期、URL/工具结果 ID、下载文件路径。未核实事实标 `待核实`，不进入最终要求。检索工具的细则见 `references/toolchain.md`。

### 1.3 提取与映射来源

对每个有用来源提取/阅读正文，归纳为：范围与标准化对象、术语和定义、分类或体系结构、技术要求、试验/检验方法、标志/包装/储存/运输/安全/环保要求、候选规范性引用文件、数据与政策依据。

维护一张紧凑的证据表（条款 ↔ 来源）。不要把长段来源原文粘进最终标准。

### 1.4 决定引用文件

区分：

- 规范性引用文件：其内容构成标准必要条款的文件。
- 参考文献：背景、政策、研究、数据等资料性引用。

规则：

- `# 规范性引用文件` 中每条以注册标记开头，如 `{{std:GB/T 11615}} GB/T 11615  地热资源地质勘查规范`。
- 每条已注册的规范性引用文件必须在正文用 `{{std:...}}` 引用；正文每个 `{{std:...}}` 必须与已注册条目或其可推导的注日期/不注日期别名对应。
- 引用具体章、条、图、表、公式，或不能自动接受未来变更时，用注日期引用。
- 无规范性引用文件时写：`本文件没有规范性引用文件。`
- 规范性引用文件不要混入 `# 参考文献`；排序与格式细节见 `references/md2std-contract.md` 与 `references/gbt-writing-rules.md`。

## 阶段 2：起草 md2std Markdown

证据齐备且来源已阅读后再起草。语法细节以 `references/md2std-contract.md` 为准，本文件不复述生成器语法；编写规则以 `references/gbt-writing-rules.md` 为准。

起草要点：

- 自称用 `本文件`。
- 不手写章条、表、图、公式编号；表/图/公式用类型锚点 `#tbl:id`、`#fig:id`、`#eq:id`，交叉引用用 `{{tbl:id:label}}` 等双花括号语法。
- 要求用 `应/不应`，推荐用 `宜/不宜`，允许用 `可/不必`；条款类型与助动词匹配。
- `# 范围` 用陈述型条款，不写要求。
- 封面、前言、引言元数据只写在 YAML front matter（`standard_type`、`number`、`title`、`draft_version`、`ics`、`ccs` 等），ICS 等可能被解析为数字的值要加引号。
- 引用与数据保持可追溯到证据表。

## 阶段 3：审校与修订

### 3.1 机械审校（内置审校器）

在技能根目录执行：

```powershell
python -X utf8 scripts/run_mechanical_audit.py input.md
python -X utf8 scripts/run_mechanical_audit.py input.md --json
```

- `error`：交付/生成前必须修复；`warning`：复核提示。
- 默认以 `error` 为失败门槛；仅在用户要求时才以 warning 级别判失败。
- 机械规则的权威清单在 `docs/auditor.md` 与审校器测试中，本文件不复制规则；新增确定性规则应加进 `tools/md2std_standard_auditor/` 并补测试。

### 3.2 AI 清单审查

读 `references/ai-review-checklist.md` 并逐项审查机械规则难以判定的问题：范围表述是否为陈述型、术语是否为定义式表述、规范性引用是否必要、技术要求是否有来源支撑、助动词是否与条款类型匹配、证据是否充分。

证据缺失时仍跑机械审校，但把依赖证据的 AI 结论标为 `待核实`，不虚构来源支撑。

### 3.3 审校报告与修订

报告至少包含：机械审校摘要、AI 清单必须修改项、AI 清单建议复核项、证据缺口/需专家确认项、建议下一步。问题表用：

| 严重性 | 类型 | 位置 | 问题 | 建议 |
| --- | --- | --- | --- | --- |
| error/warning/review | mechanical/ai | 行/章 | 简明问题 | 具体改法 |

严重性：`error` 破坏 md2std 契约、违背 GB/T 1.1 要点或阻塞生成/交付；`warning` 疑似起草问题需复核；`review` 无法机械判定或缺领域证据。

修复全部机械 `error` 与 AI `必须修改`，复核 `warning` 与 `建议复核`，然后重跑机械审校确认清零。表述结论时用准确措辞：`机械审校通过`、`AI 清单未发现明显问题`、`仍需专家确认`（技术正确性、安全、计量、试验方法、法规符合性、领域限值）。

## 阶段 4：生成 DOCX 与交付

审校修订完成后生成 Word。依赖未装时先在技能根目录装一次：

```powershell
python -m pip install -r scripts/requirements.txt
```

生成：

```powershell
python -X utf8 scripts/run_md2std.py input.md -o output.docx
python -X utf8 scripts/run_md2std.py input.md -o output.docx --kind national   # 自动识别不够时指定类型（national/group）
python -X utf8 scripts/run_md2std.py input.md -o output.docx --word-com-postprocess  # 仅 Windows + Microsoft Word：域更新、分页、续表
python -X utf8 scripts/run_md2std.py input.md -o output.docx --cover-form-protection # 仅需封面旧式下拉框立即生效时
```

解析/生成失败视为起草错误，改 Markdown 直到转换成功。不要向用户推荐其他生成后端。

交付清单：

- 最终 Markdown 路径；DOCX 路径（如已生成）。
- 证据摘要与已阅读的来源文件清单。
- 审校结果（机械 + AI 清单）。
- md2std 转换状态。
- 剩余假设、未读来源、需专家确认事项。

只跑了机械审校时不要宣称全面符合 GB/T 1.1。

## 质量清单（交付前自检）

- [ ] 用户意图与适用范围明确。
- [ ] 起草前已检索并阅读真实标准/政策/数据。
- [ ] 无编造数据或来源事实；`待核实` 未进入最终要求。
- [ ] 证据来源可追溯（证据表齐全）。
- [ ] 规范性引用文件与参考文献已分离，且引用必要、正文已引用。
- [ ] `# 范围` 只有陈述型条款。
- [ ] 术语用定义式表述；要求助动词正确。
- [ ] 机械审校无 `error`，AI 清单 `必须修改` 已清零。
- [ ] md2std DOCX 生成成功，输出非空。
