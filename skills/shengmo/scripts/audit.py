# -*- coding: utf-8 -*-
"""Run the bundled mechanical auditor (tools/md2std_standard_auditor)."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))


def _normalize_args(argv: list[str]) -> list[str]:
    normalized: list[str] = []
    for arg in argv:
        if arg == "--json":
            normalized.extend(["--format", "json"])
        else:
            normalized.append(arg)
    return normalized


def main(argv: list[str] | None = None) -> int:
    argv = _normalize_args(list(argv or []))
    from md2std_standard_auditor.cli import main as auditor_main

    return auditor_main(argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
