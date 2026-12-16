# 绳墨 shengmo

> 绳墨之起，为不直也。——《韩非子·有度》

AI 编写中文标准的**单一完整技能**：需求收集 → 真实证据检索与阅读 → 证据表 →
按 GB/T 1.1—2020 起草 md2std Markdown → 机械审校 + AI 清单审查 → 修订 →
生成标准版式 Word（`.docx`）交付，一条龙完成，不再拆分为多个技能、多个仓库。

适用于国家标准、行业标准、地方标准、团体标准、企业标准的起草、修订、审校，
以及标准 Markdown 转 DOCX。

## 仓库结构

```text
SKILL.md                        技能主说明（全流程编排，AI 读这个）
agents/openai.yaml              界面元数据
references/
  gbt-writing-rules.md          GB/T 1.1—2020 编写规则摘要
  md2std-contract.md            md2std Markdown 输入契约（封面、锚点、交叉引用、转换）
  ai-review-checklist.md        AI 清单审查（机械规则覆盖不到的问题）
  toolchain.md                  工具职责边界与证据检索原则
scripts/
  run_mechanical_audit.py       机械审校入口
  run_md2std.py                 DOCX 生成入口
  requirements.txt              Python 依赖
tools/
  md2std/                       内置生成器：Markdown → 标准版式 DOCX
  md2std_standard_auditor/      内置机械审校器：确定性规则与结构化报告
examples/                       示例标准 Markdown（智能井盖、图表引用、表格合并等）
docs/
  generator.md                  生成器完整说明
  auditor.md                    审校器完整说明（规则清单）
tests/                          生成器与审校器测试
```

生成器模板（封面蓝图与版式资产）以 base64 文本存放在
`tools/md2std/templates/*.docx.b64`，运行时由 `md2std.resources` 解码还原，
保证仓库全文本、可 diff、可审查。

## 安装

作为技能使用：把本仓库克隆/链接到你的技能目录即可，技能名 `shengmo`。

```powershell
git clone https://github.com/loydgik001/shengmo.git
```

首次生成 DOCX 前装依赖（在仓库根目录）：

```powershell
python -m pip install -r scripts/requirements.txt
```

也可以作为 Python 包安装，得到 `md2std` 与 `md2std-audit` 命令：

```powershell
python -m pip install .
```

## 快速验证

```powershell
python -X utf8 scripts/run_mechanical_audit.py examples/智能井盖运行维护规范.md
python -X utf8 scripts/run_md2std.py examples/智能井盖运行维护规范.md -o "$env:TEMP/shengmo-test.docx"
```

看到审校报告与 `OK -> ...docx` 且输出文件非空，说明审校器与生成器可用。

## 推荐流程

1. 收集意图：主题、标准化对象、标准类型、适用范围、核心章节、交付格式。
2. 检索并阅读真实证据（标准、政策、数据、用户文档），建证据表；不编造数据与引用。
3. 按 `references/gbt-writing-rules.md` 与 `references/md2std-contract.md` 起草 Markdown，不手写编号。
4. 跑机械审校，再按 `references/ai-review-checklist.md` 做 AI 清单审查，修复 `error` 与“必须修改”。
5. 生成 DOCX 交付，并说明证据、审校结果与仍需专家确认事项。

机械审校通过只表示 Markdown 未触发已知规则错误，不代表技术内容已经通过专家审查。

## 外部证据工具（可选）

GBMCP（标准检索/下载）、CKCEST（政策/项目/统计）等 MCP 工具可作为证据来源接入，
职责边界见 `references/toolchain.md`。未配置时技能仍可工作，用其他检索手段并标注来源。

## 维护

- 确定性审校规则加进 `tools/md2std_standard_auditor/` 并补 `tests/test_auditor.py`。
- 非确定性审查提示加进 `references/ai-review-checklist.md`。
- 生成器语法变化同步更新 `references/md2std-contract.md` 与 `docs/generator.md`。
- 技能与工具同仓同版，发布时在本仓库打 tag。

## License

MIT，见 [LICENSE](LICENSE)。
