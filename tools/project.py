"""Locates the documentary project the tools work on.

Select it with the DOC_PROJECT environment variable (a folder under projects/ or any path):
    DOC_PROJECT=dumas python3 tools/render.py
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
_sel = os.environ.get("DOC_PROJECT", "dostoyevski")
ROOT = os.path.abspath(_sel if os.path.isdir(_sel) and os.sep in _sel else os.path.join(REPO, "projects", _sel))
if not os.path.isdir(ROOT):
    raise SystemExit(f"project not found: {ROOT}")
NAME = os.path.basename(ROOT)
for p in (TOOLS, ROOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import script  # noqa: E402  (the project's script.py)


def cfg(name, default=None):
    return getattr(script, name, default)
