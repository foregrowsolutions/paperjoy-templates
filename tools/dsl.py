"""
Helpers for writing Paperjoy templates.

They mirror the app's own builders (android/.../data/Catalog.kt, object D), so a template written here
turns into exactly the JSON the app reads (data/Models.kt: Design, El, Bg, Letterhead).

Design units: a card is 300 wide x 375 tall, an invitation 300 x 420, an A4 poster 300 x 424,
a square post 300 x 300. x/y are measured from the top-left corner.
"""
import datetime
import hashlib
import os

false, true, null = False, True, None


def listOf(*items):
    return list(items)


class Font:  # app: enum class Font
    Modern, Elegant, Script, Handwritten, Display = "Modern", "Elegant", "Script", "Handwritten", "Display"


class Align:
    Left, Center, Right = "Left", "Center", "Right"


class ShapeKind:
    Rect, Circle, Pill, Triangle, Star, Line = "Rect", "Circle", "Pill", "Triangle", "Star", "Line"


class Kind:
    Card, Invite, Poster, Letterhead = "Card", "Invite", "Poster", "Letterhead"


class LhStyle:
    Wave, Band, Classic, Minimal, Corner = "Wave", "Band", "Classic", "Minimal", "Corner"
    # added in the December 2026 redesign; older apps read these as Minimal
    Flow, Split, Crest, Arc, Facet, Ribbon = "Flow", "Split", "Crest", "Arc", "Facet", "Ribbon"


V, H, P, B = Font.Script, Font.Handwritten, Font.Elegant, Font.Display
L, R = Align.Left, Align.Right


def c(hex_: str) -> int:
    """'#ff8800' -> ARGB number, as the app stores colours."""
    h = hex_.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return int("FF" + h, 16)


_n = [0]
PICTURES = {}  # published name -> contents, filled by pic()


def _id():
    _n[0] += 1
    return f"e{_n[0]}"


def _num(v):
    v = float(v)
    return int(v) if v.is_integer() else round(v, 3)


def tx(text, x, y, w, h, font=Font.Modern, size=14, color="#222222", weight=400, italic=False, align=Align.Center, lh=1.2, ls=0, rot=0, key=None):
    e = {"id": _id(), "t": "text", "x": _num(x), "y": _num(y), "w": _num(w), "h": _num(h), "text": text,
         "font": font, "size": _num(size), "color": c(color), "weight": weight, "italic": italic, "align": align, "lh": _num(lh), "ls": _num(ls)}
    if rot: e["rot"] = _num(rot)
    if key: e["key"] = key
    return e


def st(emoji, x, y, s, rot=0):
    e = {"id": _id(), "t": "sticker", "x": _num(x), "y": _num(y), "w": _num(s), "h": _num(s), "emoji": emoji}
    if rot: e["rot"] = _num(rot)
    return e


def sh(shape, x, y, w, h, fill, op=1, r=0, stroke=None, sw=2, rot=0):
    e = {"id": _id(), "t": "shape", "x": _num(x), "y": _num(y), "w": _num(w), "h": _num(h), "shape": shape,
         "fill": c(fill) if fill else None, "r": _num(r), "stroke": c(stroke) if stroke else None, "sw": _num(sw)}
    if op != 1: e["op"] = _num(op)
    if rot: e["rot"] = _num(rot)
    return e


def ph(x, y, w, h, r=12, border=0):
    """An empty photo spot the user fills with their own photo."""
    return {"id": _id(), "t": "image", "x": _num(x), "y": _num(y), "w": _num(w), "h": _num(h), "r": _num(r), "border": _num(border)}


def picture(file):
    """The published name of a file in tools/pictures; its contents are remembered for the build."""
    data = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pictures", file), "rb").read()
    name = f"tpl-{hashlib.sha256(data).hexdigest()[:32]}.{file.rsplit('.', 1)[1]}"
    PICTURES[name] = data
    return name


def pic(file, x, y, w, h, r=0, op=1, rot=0, lock=True):
    """
    A real picture from tools/pictures (webp, png or jpg). It is published in pictures/ under a name made from its
    contents, so a changed picture gets a new name and older designs keep theirs.
    lock: taps in the editor go through it to what lies behind. Needs the app from 26 December 2026 or later.
    Only use pictures we made or may share: this repository is public.
    """
    name = picture(file)
    e = {"id": _id(), "t": "image", "x": _num(x), "y": _num(y), "w": _num(w), "h": _num(h), "r": _num(r), "border": 0,
         "src": name}
    if op != 1: e["op"] = _num(op)
    if rot: e["rot"] = _num(rot)
    if lock: e["lock"] = True
    return e


def solid(hex_):
    return {"type": "Solid", "colors": [c(hex_)]}


def lin(angle, a, b):
    return {"type": "Linear", "colors": [c(a), c(b)], "angle": _num(angle)}


def rad(cx, cy, a, b):
    return {"type": "Radial", "colors": [c(a), c(b)], "cx": _num(cx), "cy": _num(cy)}


def Design(w, h, bg, els):
    return {"w": w, "h": h, "bg": bg, "els": els}


def lh(style, color, accent):
    return {"style": style, "color": color, "accent": accent}


def Template(id, title, kind, category, premium, version, sizeKb, description, tags, design=None, letterhead=None, occasion=None):
    """sizeKb is ignored: the real file size is measured when the catalogue is built."""
    return {"id": id, "title": title, "kind": kind, "category": category, "premium": premium, "version": version,
            "description": description, "tags": tags, "design": design, "letterhead": letterhead, "occasion": occasion}


def T(id, title, kind, category, description, tags, design=None, letterhead=None, occasion=None, premium=False, version=1):
    """Shorter form for new templates."""
    return Template(id, title, kind, category, premium, version, 0, description, tags, design, letterhead, occasion)


def day(y, m, d):
    """'Friday, 29 October 2027' — always the right weekday."""
    t = datetime.date(y, m, d)
    return f"{t.strftime('%A')}, {t.day} {t.strftime('%B')} {t.year}"
