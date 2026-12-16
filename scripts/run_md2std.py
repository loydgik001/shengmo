# -*- coding: utf-8 -*-
"""Run the bundled md2std generator (tools/md2std) from the skill root."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))


def main(argv: list[str] | None = None) -> int:
    try:
        from md2std.cli import main as md2std_main
    except ModuleNotFoundError as exc:
        sys.stderr.write(
            "md2std dependencies are not installed (%s). Run from the skill root:\n"
            "  python -m pip install -r scripts/requirements.txt\n" % exc.name
        )
        return 1
    return md2std_main(argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
