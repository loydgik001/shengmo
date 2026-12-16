# -*- coding: utf-8 -*-
"""Unified `shengmo` command: audit and build subcommands.

Installed via pip from the repository root; the same code also ships inside
the self-contained skill folder (skills/shengmo/tools/).
"""

from __future__ import annotations

import sys

USAGE = """绳墨 shengmo — AI 编写中文标准

用法：
  shengmo audit <input.md> [--json]     机械审校标准 Markdown
  shengmo build <input.md> -o <output.docx> [--kind national|group]
                                        生成标准版式 DOCX
"""


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        sys.stdout.write(USAGE)
        return 0
    command, rest = args[0], args[1:]
    if command == "audit":
        rest = ["--format", "json"] if rest == ["--json"] else [
            item for arg in rest for item in (["--format", "json"] if arg == "--json" else [arg])
        ]
        from md2std_standard_auditor.cli import main as audit_main

        return audit_main(rest)
    if command == "build":
        from md2std.cli import main as build_main

        return build_main(rest)
    sys.stderr.write("未知子命令：%s\n\n%s" % (command, USAGE))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
