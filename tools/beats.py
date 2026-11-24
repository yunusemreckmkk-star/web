"""Script DSL shared by all documentary projects.

A project's script.py does `from beats import *` and then lists beats in order:
  CH(no, title, years)        chapter card
  V(img, move, focus, ...)    picture shown from the next narration line on
  L(text, pause=...)          narrator sentence
  Q(text, source, voice=...)  big on-screen quote + narration
  CAP(text)                   place/date caption, lower left
  MUSIC(name) / SFX(name) / FX(name, on) / SIL(seconds) / MAP() / COUNTER(text) / TITLE() / END()
Moves: in, out, left, right, up, down, pan  (focus=(x, y) in image coordinates 0..1)
"""

BEATS = []


def _add(kind, **kw):
    kw["kind"] = kind
    BEATS.append(kw)


def CH(no, title, years):
    _add("chapter", no=no, title=title, years=years)


def V(img, move="in", focus=None, mode=None, zoom=None):
    _add("visual", img=img, move=move, focus=focus, mode=mode, zoom=zoom)


def L(text, pause=0.45, voice="narrator"):
    _add("line", text=text, pause=pause, voice=voice)


def Q(text, source="", voice="letter", pause=1.2, show=None):
    _add("quote", text=text, source=source, voice=voice, pause=pause, show=show)


def CAP(text):
    _add("caption", text=text)


def MUSIC(name, gain=1.0):
    _add("music", name=name, gain=gain)


def SFX(name, offset=0.0, gain=1.0):
    _add("sfx", name=name, offset=offset, gain=gain)


def FX(name, on=True):
    _add("fx", name=name, on=on)


def SIL(sec):
    _add("silence", sec=sec)


def MAP():
    _add("map")


def COUNTER(text):
    _add("counter", text=text)


def TITLE():
    _add("title")


def END():
    _add("end")


__all__ = ["BEATS", "CH", "V", "L", "Q", "CAP", "MUSIC", "SFX", "FX", "SIL", "MAP", "COUNTER", "TITLE", "END"]
