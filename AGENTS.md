# AGENTS.md

绳墨（shengmo）是技能优先的仓库：`skills/shengmo/` 是自包含的完整技能，
AI 工具安装技能时只带走这一个文件夹。改动时遵守：

- 技能运行所需的一切（SKILL.md、references、scripts、tools、examples、docs）
  必须在 `skills/shengmo/` 内，不引用仓库根目录的文件。
- 工具源码只有一份，在 `skills/shengmo/tools/`；根目录 `pyproject.toml`
  从那里打包，不要在根目录复制一份源码。
- 改审校规则：改 `skills/shengmo/tools/md2std_standard_auditor/`，
  同步 `skills/shengmo/docs/auditor.md` 与 `tests/test_auditor.py`。
- 改生成器语法：改 `skills/shengmo/tools/md2std/`，
  同步 `skills/shengmo/references/md2std-contract.md`、
  `skills/shengmo/docs/generator.md` 与 `tests/test_cross_refs.py`。
- 改全流程：改 `skills/shengmo/SKILL.md`；清单类改动进
  `skills/shengmo/references/ai-review-checklist.md`。
- 模板以 base64 文本存放在 `skills/shengmo/tools/md2std/templates/*.docx.b64`，
  运行时解码；不要提交二进制 .docx。
- 验证：`python -X utf8 skills/shengmo/scripts/audit.py skills/shengmo/examples/智能井盖运行维护规范.md`
  与 `PYTHONPATH=skills/shengmo/tools python -m pytest tests/ -q`。
