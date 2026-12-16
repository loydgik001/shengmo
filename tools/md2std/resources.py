# -*- coding: utf-8 -*-
"""Package resource helpers for bundled md2std assets.

Templates are stored in the repository as base64 text (``*.docx.b64``) so the
whole skill stays text-only and reviewable. At runtime they are decoded once
into a cache directory and the decoded ``.docx`` path is returned. A real
``.docx`` file placed next to the ``.b64`` takes precedence, which keeps local
template tweaking possible.
"""

from __future__ import annotations

import base64
import hashlib
import tempfile
from contextlib import ExitStack
from importlib import resources
from pathlib import Path

_RESOURCE_STACK = ExitStack()
_CACHE_DIR = Path(tempfile.gettempdir()) / "shengmo-templates"


def _decoded_template(filename: str) -> str | None:
    encoded = resources.files("md2std").joinpath("templates", filename + ".b64")
    if not encoded.is_file():
        return None
    data = base64.b64decode(encoded.read_bytes())
    digest = hashlib.sha256(data).hexdigest()[:12]
    _CACHE_DIR.mkdir(parents=True, exist_ok=True)
    target = _CACHE_DIR / ("%s-%s" % (digest, filename))
    if not target.is_file() or target.stat().st_size != len(data):
        target.write_bytes(data)
    return str(target)


def template_path(filename: str) -> str:
    """Return a filesystem path for a bundled template asset."""
    candidate = resources.files("md2std").joinpath("templates", filename)
    if candidate.is_file():
        return str(_RESOURCE_STACK.enter_context(resources.as_file(candidate)))
    decoded = _decoded_template(filename)
    if decoded is not None:
        return decoded
    raise FileNotFoundError("找不到模板资源：%s" % filename)


def template_candidates(*filenames: str) -> list[str]:
    paths = []
    for filename in filenames:
        try:
            paths.append(template_path(filename))
        except FileNotFoundError:
            continue
    return paths


def package_root() -> Path:
    return Path(__file__).resolve().parent
