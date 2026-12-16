# 工具链参考

本技能是单一完整技能：起草、审校、生成都在本仓库内，不再拆分、不依赖其他技能仓库。
外部检索工具（GBMCP、CKCEST 等 MCP）是可选的证据来源；未配置时用可用的检索手段替代，并说明来源与局限。

## 职责总览

| 组件 | 位置 | 职责 | 不承担 |
| --- | --- | --- | --- |
| 本技能 `SKILL.md` | 仓库根 | 全流程编排：需求、证据、起草、审校、修订、交付 | 不复制机械规则细节 |
| GB/T 编写规则 | `references/gbt-writing-rules.md` | GB/T 1.1—2020 起草规则摘要 | 不做机械校验 |
| md2std 输入契约 | `references/md2std-contract.md` | Markdown 语法、封面元数据、锚点与交叉引用 | 不判断技术内容 |
| AI 审查清单 | `references/ai-review-checklist.md` | 机械规则覆盖不到的审查项 | 不替代专家审查 |
| 机械审校器 | `tools/md2std_standard_auditor/`，入口 `scripts/run_mechanical_audit.py` | 确定性机械审校、结构化问题清单 | 不生成 DOCX，不判断证据是否充分 |
| 生成器 md2std | `tools/md2std/`，入口 `scripts/run_md2std.py` | Markdown → 标准版式 DOCX | 不检索证据，不审校内容 |
| GBMCP（外部，可选） | MCP 工具 | 标准检索、详情、可下载标准文本 | 不起草、不审校、不排版 |
| CKCEST（外部，可选） | MCP 工具 | 政策、科研项目、统计数据检索 | 不起草、不审校、不排版 |

## 外部证据检索（可选工具）

### 标准检索（如 GBMCP）

优先用途：查找真实标准编号、名称、状态、发布/实施日期、ICS/CCS、归口/起草信息；下载可公开获取的标准正文；为规范性引用文件和参考文献提供真实来源。

使用原则：

- 支撑草案条款前必须阅读下载的标准正文或详情页内容，不只依据检索结果标题编写要求。
- 普通国家标准元数据用 SAMR / openstd 类工具；可下载 GB/GB/T/GB/Z 先查可下载源再下载；行业标准按来源选择对应主管部门渠道。
- 搜索、详情、下载分步执行；不要把元数据工具当下载工具。
- 规范性引用文件只选对条款不可缺少的，优先少而准，最好少于 8 篇。

### 政策/项目/统计检索（如 CKCEST）

优先用途：政策依据与监管要求、科研项目与技术方向、统计指标支撑范围/现状/指标设定/编制说明。

使用原则：

- 标准正文中的数据、年份、项目数量、国家/地区对比、政策事实必须来自检索结果或用户资料，不得伪造。
- 多项对比先用工具取得真实指标和 ID，不能猜 ID；需要登录时按该工具自己的说明处理凭据。
- 数据库无结果时写明未取得数据或换源检索，不补写看似合理的数字。

### 文档提取和摘要

适用输入：用户提供的 PDF、CAJ、DOCX、网页、标准正文、政策全文、项目详情、统计导出表。

- 对下载的标准/政策文档先提取结构化文本再摘要；编写前必须阅读/抽取所有会影响条款的来源。
- 摘要保留可追溯信息：文件名、标准号/政策号、发布日期、页码或章节位置。
- 只把能回溯到来源的事实写入正文或编制依据；无法确认的标 `待核实`。
- 从来源提取术语、定义、指标、试验方法、限值、分类、流程和引用文件候选。

## 内置工具命令

在技能根目录执行。首次使用先装依赖：

```powershell
python -m pip install -r scripts/requirements.txt
```

机械审校：

```powershell
python -X utf8 scripts/run_mechanical_audit.py input.md
python -X utf8 scripts/run_mechanical_audit.py input.md --json
```

生成 DOCX：

```powershell
python -X utf8 scripts/run_md2std.py input.md -o output.docx
python -X utf8 scripts/run_md2std.py input.md -o output.docx --word-com-postprocess
```

也可以把本仓库作为 Python 包安装，得到 `md2std` 与 `md2std-audit` 两个命令：

```powershell
python -m pip install .
```

边界：

- 脚本只做机械审校与排版生成。条款类型、术语定义质量、数据真实性和技术合理性仍需按 `SKILL.md` 工作流由模型/人工复核。
- 机械规则清单以 `docs/auditor.md` 和 `tests/test_auditor.py` 为准；生成器细节以 `docs/generator.md` 和 `tests/test_cross_refs.py` 为准。
- `--word-com-postprocess` 仅适用于安装了 Microsoft Word 的 Windows 环境（域更新、真实分页、续表处理）。
