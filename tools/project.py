"""Locates the documentary project the tools work on.

Select it with the DOC_PROJECT environment variable (a folder under projects/ or any path):
    DOC_PROJECT=dumas python3 tools/render.py
"""
import os
import re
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


_WORD = re.compile(r"[^\W\d_]+")


def tr_upper(s):
    """Uppercase with Turkish rules (i -> İ, ı -> I).

    Foreign names listed in the project's LATIN_CAPS keep the plain capital I
    (ERIC, EILEEN, not ERİC, EİLEEN); a Turkish suffix after an apostrophe still
    follows Turkish rules (Eileen'in -> EILEEN'İN)."""
    keep = {w.casefold() for w in cfg("LATIN_CAPS", ())}

    def up(m):
        w = m.group(0)
        if w.casefold() in keep:
            return w.upper()
        return w.replace("i", "İ").replace("ı", "I").upper()
    return _WORD.sub(up, s)
