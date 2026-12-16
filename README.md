# 绳墨 shengmo

> 绳墨之起，为不直也。——《韩非子·有度》

AI 编写中文标准的**单一完整技能**：需求收集 → 真实证据检索与阅读 → 证据表 →
按 GB/T 1.1—2020 起草 md2std Markdown → 机械审校 + AI 清单审查 → 修订 →
生成标准版式 Word（`.docx`）交付，一条龙完成。

适用于国家标准、行业标准、地方标准、团体标准、企业标准的起草、修订、审校，
以及标准 Markdown 转 DOCX。

## 安装技能（推荐）

技能是自包含的：流程、规则、审校器、生成器、模板、示例都在
`skills/shengmo/` 一个文件夹里，AI 工具装走这一个文件夹即可完整工作。

```bash
npx skills add loydgik001/shengmo
```

或手动把 `skills/shengmo/` 复制/链接到你的技能目录。
机械审校零依赖、开箱可用；首次生成 DOCX 前装一次第三方依赖：

```powershell
python -m pip install -r skills/shengmo/scripts/requirements.txt
```

## 当 CLI 用

也可以从仓库根目录作为 Python 包安装，得到统一命令 `shengmo`：

```powershell
python -m pip install "git+https://github.com/loydgik001/shengmo.git"
shengmo audit input.md
shengmo build input.md -o output.docx
```

工具源码只有一份，就在技能文件夹内，pip 打包直接取自那里，不存在两份代码。

## 仓库结构

```text
skills/shengmo/                 ← 自包含技能，AI 工具安装的就是它
  SKILL.md                      全流程编排（AI 读这个）
  agents/openai.yaml            界面元数据
  references/
    gbt-writing-rules.md        GB/T 1.1—2020 编写规则摘要
    md2std-contract.md          md2std Markdown 输入契约
    ai-review-checklist.md      AI 清单审查
    toolchain.md                工具职责边界与证据检索原则
  scripts/
    audit.py                    机械审校入口
    build.py                    DOCX 生成入口
    requirements.txt            第三方依赖（仅生成 DOCX 需要）
  tools/
    md2std/                     生成器：Markdown → 标准版式 DOCX
    md2std_standard_auditor/    机械审校器
    shengmo_cli.py              统一命令 shengmo audit / build
  examples/                     示例标准 Markdown
  docs/                         生成器与审校器完整说明
tests/                          生成器与审校器测试
.claude-plugin/marketplace.json Claude 插件市场清单
AGENTS.md                       维护路由
pyproject.toml                  pip 打包（源码取自技能文件夹）
```

生成器模板以 base64 文本存放在 `skills/shengmo/tools/md2std/templates/*.docx.b64`，
运行时自动解码还原，仓库全文本、可 diff、可审查。

## 快速验证

```powershell
python -X utf8 skills/shengmo/scripts/audit.py skills/shengmo/examples/智能井盖运行维护规范.md
python -X utf8 skills/shengmo/scripts/build.py skills/shengmo/examples/智能井盖运行维护规范.md -o "$env:TEMP/shengmo-test.docx"
```

看到审校报告与 `OK -> ...docx` 且输出文件非空，说明审校器与生成器可用。

## 推荐流程

1. 收集意图：主题、标准化对象、标准类型、适用范围、核心章节、交付格式。
2. 检索并阅读真实证据（标准、政策、数据、用户文档），建证据表；不编造数据与引用。
3. 按 GB/T 编写规则与 md2std 输入契约起草 Markdown，不手写编号。
4. 跑机械审校，再做 AI 清单审查，修复 `error` 与“必须修改”。
5. 生成 DOCX 交付，并说明证据、审校结果与仍需专家确认事项。

机械审校通过只表示 Markdown 未触发已知规则错误，不代表技术内容已经通过专家审查。

## 外部证据工具（可选）

GBMCP（标准检索/下载）、CKCEST（政策/项目/统计）等 MCP 工具可作为证据来源接入，
职责边界见 `skills/shengmo/references/toolchain.md`。未配置时技能仍可工作，
用其他检索手段并标注来源。

## License

MIT，见 [LICENSE](LICENSE)。
