"""
December 2026 additions: shop posters, wedding invitations, photo and lettering birthday cards, and a New Year 2027 set.

Start every new design with at(n), using a number after the last one: published files must not change.

The styles follow what is popular now (huge lettering, one drawn object, flat shapes, arches), but every
drawing here is our own, built from the shapes, text and photo spots the app can draw.
"""
import math

import dsl
from dsl import *
from deco import *
from redesign_festivals import flat, GOLD
from redesign_posters import burst
from redesign_invites import pill_text, ww
from redesign import _on_card

LEFT, RIGHT = Align.Left, Align.Right


def at(n):
    """Starts the next design's element numbers here, so changing one design never renumbers another."""
    dsl._n[0] = n


def design(w, h, bg, *parts):
    d = Design(w, h, bg, list(flat(parts)))
    d["els"] = [e for e in d["els"] if _on_card(e, w, h)]
    return d


def poster(bg, *p): return design(300, 424, bg, *p)
def invite(bg, *p): return design(300, 420, bg, *p)
def card(bg, *p): return design(300, 375, bg, *p)
def square(bg, *p): return design(300, 300, bg, *p)


# ---------------------------------------------------------------- drawing helpers

def box(x, y, w, h, col, r=0, op=1, rot=0):
    return sh(RECT, x, y, w, h, col, r=r, op=op, rot=rot)


def dot(cx, cy, d, col, op=1, stroke=None, sw=2):
    return sh(CIRCLE, cx - d / 2, cy - d / 2, d, d, col, op=op, stroke=stroke, sw=sw)


def seg(x1, y1, x2, y2, w, col, op=1):
    """A straight line of width w between two points."""
    ln = math.hypot(x2 - x1, y2 - y1)
    # rounded first: a level line pointing left is 180 on one computer and -180 on another
    a = math.degrees(math.atan2(round(y2 - y1, 9) + 0.0, round(x2 - x1, 9)))
    return sh(RECT, (x1 + x2) / 2 - ln / 2, (y1 + y2) / 2 - w / 2, ln, w, col, op=op, r=w / 2, rot=round(a, 1))


def sprig(x, y, step, ang, col, n=6, leaf=(6, 17), bend=0, op=1, stem=1.2, spread=42, taper=.07):
    """A leafy branch from (x, y). ang: 0 points up, 90 points right; bend turns it a little at each step."""
    out = []
    for i in range(n):
        a = math.radians(ang)
        nx, ny = x + step * math.sin(a), y - step * math.cos(a)
        out.append(seg(x, y, nx, ny, stem, col, op))
        k = 1 - i * taper
        lw, ll = leaf[0] * k, leaf[1] * k
        for s in (-1, 1):
            b = math.radians(ang + s * spread)
            cx, cy = nx + ll / 2 * math.sin(b), ny - ll / 2 * math.cos(b)
            out.append(sh(PILL, cx - lw / 2, cy - ll / 2, lw, ll, col, op=op, rot=round(ang + s * spread) % 360))
        x, y, ang = nx, ny, ang + bend
    a = math.radians(ang)
    ll = leaf[1] * (1 - n * taper)
    out.append(sh(PILL, x + ll / 2 * math.sin(a) - leaf[0] * .35, y - ll / 2 * math.cos(a) - ll / 2, leaf[0] * .7, ll, col, op=op, rot=round(ang) % 360))
    return out


def flower(cx, cy, d, petal, core, n=6, op=1, turn=0):
    return ring(cx, cy, d * .27, n, d * .34, d * .46, petal, op=op, turn=turn) + [dot(cx, cy, d * .28, core)]


def marigold(cx, cy, d, a="#ff9f0a", b="#ffc328", c_="#f57c00"):
    return ring(cx, cy, d * .33, 7, d * .36, d * .34, a) + [dot(cx, cy, d * .62, b), dot(cx, cy, d * .3, c_)]


def bud(cx, cy, d, a="#ff9f0a", b="#ffc328", c_="#f57c00"):
    """A tiny marigold for long strings."""
    return [dot(cx, cy, d, a), dot(cx, cy, d * .68, b), dot(cx, cy, d * .32, c_)]


def firework(cx, cy, d, col, n=16, op=1, tip=None, w=1.8):
    """Long and short rays from a centre, with a bead at each long tip."""
    r = d / 2
    return (ring(cx, cy, r * .62, n, w, r * .6, col, op=op) + ring(cx, cy, r * .42, n, w * .8, r * .3, col, op=op * .8, turn=180 / n) +
            dots(cx, cy, r, n, w * 1.9, tip or col, op=op))


def sparkle(cx, cy, s, col, op=1):
    """A four-pointed twinkle."""
    return [sh(PILL, cx - s * .09, cy - s / 2, s * .18, s, col, op=op), sh(PILL, cx - s * .36, cy - s * .09, s * .72, s * .18, col, op=op),
            box(cx - s * .13, cy - s * .13, s * .26, s * .26, col, rot=45, op=op)]


def lobed_arch(cx, top, w, h, col, op=1):
    """A palace arch: straight sides, a scalloped round head and a small point on top."""
    r = w / 2
    cy = top + r * 1.02
    out = [box(cx - r, cy, w, h - r * 1.02, col, op=op), dot(cx, cy, w * .93, col, op=op)]
    for deg in (0, 45, 90, 135, 180):
        a = math.radians(deg)
        out.append(dot(cx - r * .78 * math.cos(a), cy - r * .78 * math.sin(a), w * .24 if deg in (0, 180) else w * .36, col, op=op))
    s = w * .2
    out.append(box(cx - s / 2, cy - r * 1.17, s, s, col, rot=45, op=op))
    return out


def bell_string(x, length, colors, d=9, gap=8.4, end="#c9a227"):
    """A hanging flower string with a drop at the end."""
    n = max(1, int(length / gap))
    out = [sh(RECT, x - .5, 0, 1, length, colors[0], op=.5)]
    for i in range(n):
        out.append(dot(x, i * gap + d / 2, d if i % 3 else d * 1.2, colors[i % len(colors)]))
    return out + [box(x - 3.5, n * gap + 2, 7, 7, end, rot=45)]


# ---------------------------------------------------------------- shop posters

def chai_glass(cx, top, s=1.0):
    """A cutting-chai glass with steam."""
    w, h = 74 * s, 96 * s
    x = cx - w / 2
    out = [sh(PILL, cx + dx * s - 3 * s, top - (44 + k) * s, 6 * s, 34 * s, "#fff3d6", op=.75, rot=r_) for dx, k, r_ in ((-16, 0, 10), (2, 10, -10), (19, 0, 10))]
    out += [sh(PILL, x - 14 * s, top + h - 5 * s, w + 28 * s, 13 * s, "#7a1f12"), sh(PILL, x - 6 * s, top + h - 5 * s, w + 12 * s, 6 * s, "#b5402a")]
    out += [box(x, top, w, h, "#fff6e2", r=9 * s), box(x + 5 * s, top + 14 * s, w - 10 * s, h - 20 * s, "#c9742b", r=6 * s),
            box(x + 5 * s, top + 14 * s, w - 10 * s, 9 * s, "#e7a45c", r=4 * s)]
    out += [box(x + (12 + i * 14) * s, top + 32 * s, 5 * s, h - 44 * s, "#e08d42", r=2.5 * s, op=.8) for i in range(4)]
    out.append(box(x + 9 * s, top + 6 * s, 5 * s, h - 22 * s, "#ffffff", r=2.5 * s, op=.55))
    return out


def sun_rays(cx, cy, length, n, w, col, op=1):
    """Wide rays like an old matchbox label."""
    return ring(cx, cy, length / 2, n, w, length, col, op=op, kind=TRI, turn=0)


at(4645)
CHAI = poster(
    solid("#0d4a4b"),
    [seg(150, 236, 150 + 420 * math.sin(math.radians(a)), 236 - 420 * math.cos(math.radians(a)), 17, "#14605f") for a in range(0, 360, 15)],
    dot(150, 236, 172, "#f3b233"), dot(150, 236, 154, "#e2542f"),
    chai_glass(150, 196, 1.02),
    box(0, 0, 300, 14, "#f3b233"), box(0, 410, 300, 14, "#f3b233"), box(0, 0, 12, 424, "#f3b233"), box(288, 0, 12, 424, "#f3b233"),
    sh(RECT, 17, 19, 266, 386, None, stroke="#fff0cf", sw=1.4, r=8),
    tx("गरमा गरम", 26, 26, 248, 34, Font.Modern, 23, "#fff0cf", weight=700),
    tx("CHAI", 24, 51, 252, 102, B, 86, "#f3b233", weight=900, ls=7, key="title"),
    burst(240, 180, 66, "#fff0cf", n=14), tx("ONLY", 212, 158, 56, 14, size=9.5, color="#7a1f12", weight=800, ls=1.4), tx("₹15", 208, 170, 64, 32, B, 26, "#c23a1d", weight=900),
    dot(54, 180, 46, "#7a1f12"), tx("FRESH\nALL DAY", 32, 166, 44, 28, size=8.6, color="#fff0cf", weight=800, lh=1.25),
    box(24, 322, 252, 32, "#c23a1d", r=5), tx("Samosa · Bun Maska · Vada Pav", 28, 324, 244, 28, size=14, color="#fff0cf", weight=700),
    tx("Sharma Tea Stall", 24, 356, 252, 28, P, 18, "#f3b233", weight=700, key="host"),
    tx("Near City Bus Stand, Nagpur · 6 AM to 10 PM", 24, 383, 252, 18, size=10.5, color="#fff0cf", key="venue"),
)

at(4714)
CAFE = poster(
    solid("#174a3f"),
    # an arched window with a table
    sh(PILL, 62, 118, 176, 300, "#f6c453"), box(0, 346, 300, 78, "#0f342c"), box(40, 338, 220, 10, "#f7efdd", r=3),
    tx("COLD COFFEE", 6, 16, 288, 66, B, 47, "#f7efdd", weight=900, key="title"),
    tx("Warm people.", 20, 78, 260, 36, V, 27, "#f6c453", weight=700),
    # straw, glass, coffee and ice
    box(162, 142, 7, 100, "#e2602a", r=3, rot=11),
    box(106, 180, 88, 158, "#fffaf0", r=12, op=.94), box(112, 206, 76, 126, "#5a2f16", r=9), box(112, 206, 76, 44, "#b9793f", r=9),
    [dot(cx, cy, d, col, op=o) for cx, cy, d, col, o in ((128, 256, 34, "#b9793f", .9), (154, 266, 40, "#8a5228", .95), (174, 254, 28, "#b9793f", .9), (138, 288, 26, "#7a4420", .9), (164, 296, 20, "#7a4420", .8))],
    [box(x, y, q, q, "#fffaf0", r=5, rot=rt, op=.86) for x, y, q, rt in ((118, 192, 26, 14), (146, 186, 27, -12), (163, 204, 22, 24))],
    [box(x, y, q, q, "#e9cfae", r=3, rot=rt, op=.6) for x, y, q, rt in ((124, 198, 14, 14), (152, 192, 15, -12))],
    box(113, 216, 5, 98, "#ffffff", r=2.5, op=.5),
    # a small plant and a cookie plate
    box(70, 314, 26, 25, "#e2602a", r=5), sprig(83, 314, 9, -8, "#2f7d5b", n=4, leaf=(6, 16), bend=4), sprig(80, 314, 7, -38, "#2f7d5b", n=3, leaf=(5, 13)), sprig(86, 314, 7, 34, "#2f7d5b", n=3, leaf=(5, 13)),
    sh(PILL, 200, 332, 48, 7, "#ffffff"), dot(217, 324, 19, "#b06a32"), dot(231, 325, 17, "#c98245"), [dot(x, y, 3, "#5a2f16") for x, y in ((213, 321), (220, 326), (229, 322), (234, 328))],
    burst(250, 164, 70, "#e2602a", n=14), tx("FROM", 222, 144, 56, 13, size=9, color="#ffe9d6", weight=800, ls=1.2), tx("₹99", 216, 154, 68, 32, B, 25, "#ffffff", weight=900),
    tx("Bean Street Café", 22, 354, 170, 28, P, 17, "#f6c453", weight=700, align=LEFT, key="host"),
    tx("FC Road, Pune · 8 AM – 11 PM", 22, 384, 190, 18, size=11, color="#d6e6df", align=LEFT, key="venue"),
    pill_text("90000 12345", 236, 366, 96, 27, "#f7efdd", "#174a3f", key="contact", size=12.5),
)

at(4796)
SALON = poster(
    lin(180, "#f7e6df", "#efd2c8"),
    dot(286, 30, 150, "#e9bfb2", .6), dot(4, 420, 190, "#e9bfb2", .55),
    # photo in an arch
    sh(PILL, 142, 26, 140, 256, "#a4503f"), sh(PILL, 137, 21, 150, 266, None, stroke="#a4503f", sw=1, op=.5),
    ph(148, 32, 128, 244, r=64),
    sprig(290, 296, 13, -30, "#7d3426", n=5, leaf=(7, 18), bend=7),
    tx("NEW LOOK\nNEW YOU", 20, 36, 116, 30, size=10.5, color="#a4503f", weight=800, align=LEFT, ls=1.6, lh=1.35),
    tx("Glow\nup\ntime", 18, 66, 124, 150, P, 42, "#4a1f18", weight=700, align=LEFT, lh=.98, key="title"),
    box(20, 224, 40, 3, "#a4503f"),
    tx("20% OFF", 18, 232, 110, 30, B, 25, "#a4503f", weight=900, align=LEFT),
    tx("on your first visit", 18, 260, 110, 18, size=11.5, color="#4a1f18", align=LEFT),
    panel(18, 300, 264, 62, "#ffffff", op=.78, r=12),
    tx("Haircut  ₹299\nFacial  ₹699", 30, 306, 116, 50, size=13, color="#4a1f18", weight=600, align=LEFT, lh=1.6),
    box(149, 312, 1, 38, "#dcb1a5"),
    tx("Hair spa  ₹899\nBridal  ₹7,999", 162, 306, 114, 50, size=13, color="#4a1f18", weight=600, align=LEFT, lh=1.6),
    tx("Riya's Beauty Studio", 18, 370, 162, 26, P, 14, "#4a1f18", weight=700, align=LEFT, key="host"),
    tx("Sector 9, Chandigarh", 18, 394, 160, 18, size=11, color="#7a4a3e", align=LEFT, key="venue"),
    pill_text("90000 12345", 232, 380, 100, 27, "#a4503f", "#ffffff", key="contact", size=12.5),
)

at(4830)
COACHING = poster(
    solid("#f3eee3"),
    dot(226, 262, 134, "#e02b20"),
    tx("ADMISSIONS OPEN 2027–28", 22, 22, 256, 18, size=11, color="#e02b20", weight=800, align=LEFT, ls=1.6),
    tx("STUDY\nSMART.", 20, 34, 262, 134, B, 66, "#141414", weight=900, align=LEFT, lh=.88, key="title"),
    tx("SCORE\nHIGH.", 20, 153, 200, 114, B, 56, "#141414", weight=900, align=LEFT, lh=.88),
    # a stack of books with a pencil
    box(152, 296, 124, 20, "#1c3f94", r=3), box(152, 300, 118, 12, "#f3eee3", r=2), box(152, 296, 26, 20, "#1c3f94", r=3),
    box(164, 276, 108, 20, "#141414", r=3), box(170, 280, 102, 12, "#f3eee3", r=2), box(164, 276, 22, 20, "#141414", r=3),
    box(156, 256, 104, 20, "#f2b632", r=3), box(156, 260, 98, 12, "#f3eee3", r=2), box(156, 256, 24, 20, "#f2b632", r=3),
    box(238, 146, 13, 92, "#f2b632", rot=16), box(248.5, 135, 13, 15, "#f08a8a", r=3, rot=16), sh(TRI, 224.5, 235, 13, 18, "#e8cfa0", rot=196), sh(TRI, 224, 246, 5, 7, "#141414", rot=196),
    box(22, 272, 48, 4, "#e02b20"),
    tx("Class 8 to 12\nMaths · Science\nJEE · NEET", 22, 280, 126, 62, size=13.5, color="#141414", weight=700, align=LEFT, lh=1.4),
    box(0, 346, 300, 78, "#141414"),
    tx("Bright Future Classes", 22, 354, 256, 26, P, 17, "#ffffff", weight=700, align=LEFT, key="host"),
    tx("2nd Floor, Gandhi Chowk, Indore", 22, 380, 256, 16, size=11, color="#cfcac0", align=LEFT, key="venue"),
    tx("Free demo class · 90000 12345", 22, 397, 256, 18, size=12.5, color="#f2b632", weight=700, align=LEFT, key="contact"),
)

at(4853)
HIRING = poster(
    solid("#ffc21a"),
    tx("THIS SEAT IS YOURS", 22, 22, 256, 18, size=11.5, color="#151515", weight=800, align=LEFT, ls=2.4),
    tx("WE'RE\nHIRING", 20, 33, 264, 158, B, 75, "#151515", weight=900, align=LEFT, lh=.87, key="title"),
    # floor, light and an empty office chair
    box(0, 300, 300, 124, "#151515"), dot(206, 246, 122, "#ffd968"),
    box(171, 182, 70, 76, "#1d3fbb", r=16), box(178, 189, 56, 60, "#3158e0", r=11),
    box(200, 252, 12, 18, "#2b2b2b"), box(160, 264, 92, 17, "#1d3fbb", r=8), box(166, 264, 80, 7, "#3158e0", r=3.5),
    box(154, 232, 6, 38, "#2b2b2b", r=3), box(150, 228, 26, 7, "#2b2b2b", r=3.5), box(252, 232, 6, 38, "#2b2b2b", r=3), box(236, 228, 26, 7, "#2b2b2b", r=3.5),
    box(202, 280, 8, 26, "#8f8f8f"), seg(206, 304, 172, 316, 6, "#8f8f8f"), seg(206, 304, 240, 316, 6, "#8f8f8f"), seg(206, 304, 206, 320, 6, "#8f8f8f"),
    dot(171, 319, 9, "#d9d9d9"), dot(241, 319, 9, "#d9d9d9"), dot(206, 323, 9, "#d9d9d9"),
    tx("Sales Executive\nAccountant\nStore Helper", 22, 196, 130, 78, size=15, color="#151515", weight=700, align=LEFT, lh=1.45),
    tx("Freshers welcome", 22, 276, 126, 18, size=12, color="#5c4300", weight=700, align=LEFT),
    tx("Gupta Electronics", 22, 330, 256, 28, P, 18, "#ffffff", weight=700, align=LEFT, key="host"),
    tx("Walk in: 10 AM – 5 PM, Hazratganj, Lucknow", 22, 358, 256, 18, size=11.5, color="#d8d8d8", align=LEFT, key="venue"),
    pill_text("Call 90000 12345", 92, 382, 140, 27, "#ffc21a", "#151515", key="contact", size=13),
)


def windows(x, y, cols, rows, w, h, gx, gy, on, lit="#ffd27a", dark="#23407a"):
    return [box(x + i * gx, y + j * gy, w, h, lit if (i * 7 + j * 3 + i * j * 2) % 10 in on else dark, r=1.5) for j in range(rows) for i in range(cols)]


at(4879)
TO_LET = poster(
    lin(180, "#fdf6e9", "#fbe3c0"),
    dot(240, 196, 100, "#ff9d4d"), dot(240, 196, 80, "#ffb673"),
    tx("TO LET", 8, 20, 284, 100, B, 82, "#17305f", weight=900, ls=1, key="title"),
    box(22, 122, 34, 4, "#e4572e"), tx("2 BHK FLAT FOR RENT", 64, 114, 216, 20, size=13.5, color="#e4572e", weight=800, align=LEFT, ls=1.2),
    # buildings
    box(24, 204, 62, 126, "#8fb0d9"), windows(32, 214, 3, 6, 11, 12, 17, 19, (0, 3, 6), "#fff3d0", "#5d83b5"),
    box(214, 220, 66, 110, "#8fb0d9"), windows(223, 230, 3, 5, 12, 12, 18, 20, (1, 4, 8), "#fff3d0", "#5d83b5"),
    box(80, 156, 140, 174, "#17305f"), box(74, 150, 152, 9, "#e4572e", r=2), box(134, 136, 32, 15, "#17305f", r=2),
    windows(92, 170, 4, 5, 20, 17, 32, 25, (0, 2, 5, 7)),
    box(136, 296, 28, 34, "#e4572e", r=2), dot(158, 314, 3.5, "#ffd27a"),
    [dot(x, 326, d, "#4f8f5b") for x, d in ((14, 40), (92, 22), (208, 24), (290, 42))],
    box(0, 330, 300, 94, "#17305f"),
    tx("₹18,000 / month", 20, 338, 150, 26, P, 16.5, "#ffd27a", weight=700, align=LEFT),
    tx("Lift · Parking · 24-hour water", 20, 364, 170, 18, size=11, color="#dfe8f8", align=LEFT),
    tx("Shanti Nagar, near Metro, Jaipur", 20, 382, 176, 18, size=11, color="#dfe8f8", align=LEFT, key="venue"),
    tx("Owner, no broker", 20, 399, 170, 16, size=10.5, color="#ffb673", weight=700, align=LEFT, key="host"),
    box(196, 344, 86, 60, "#e4572e", r=10), tx("CALL", 200, 350, 78, 14, size=10, color="#ffffff", weight=800, ls=2),
    tx("90000 12345", 197, 368, 84, 26, size=12, color="#ffffff", weight=800, key="contact"),
)

# ---------------------------------------------------------------- wedding invitations

ROSE = ["#f48fb1", "#ec6a94", "#ffc1d5"]

at(4956)
PALACE = invite(
    lin(180, "#7d1431", "#4d0a1e"),
    [mandala(x, y, 90, ["#a83253", "#b8860b", "#8f1f40"], op=.45) for x, y in ((0, 0), (300, 0), (0, 420), (300, 420))],
    lobed_arch(150, 33, 256, 388, "#d4a94a"), lobed_arch(150, 38, 246, 383, "#fff8ea"),
    [bell_string(x, n, ROSE) for x, n in ((12, 150), (27, 96), (42, 58), (258, 58), (273, 96), (288, 150))],
    tx("॥ श्री गणेशाय नमः ॥", 70, 72, 160, 20, size=11.5, color="#8f1f40", weight=700),
    tx("Together with their families", 60, 98, 180, 18, P, 11, "#7a5a3a", italic=True),
    tx("Ananya", 40, 114, 220, 54, V, 44, "#8f1f40", weight=700, key="title"),
    divider(150, 174, 90, "#c9962f"),
    tx("Vikram", 40, 178, 220, 54, V, 44, "#8f1f40", weight=700),
    tx("invite you to bless their wedding", 50, 234, 200, 20, P, 12, "#5c3a2a", italic=True),
    ww(264, "Friday, 19 February 2027", "Muhurat 7:45 PM", "Raj Mahal Gardens", "Civil Lines, Jaipur", c1="#6d1230", c2="#7a5a3a", x=36, w=228),
    sprig(44, 414, 12, 28, "#5e8a5a", n=5, leaf=(6, 16), bend=-4), sprig(256, 414, 12, -28, "#5e8a5a", n=5, leaf=(6, 16), bend=4),
    flower(38, 398, 38, "#ec6a94", "#ffd36b"), flower(64, 408, 28, "#f48fb1", "#ffd36b", turn=20), flower(18, 376, 26, "#ffc1d5", "#e0a030", turn=10),
    flower(262, 398, 38, "#ec6a94", "#ffd36b"), flower(236, 408, 28, "#f48fb1", "#ffd36b", turn=20), flower(282, 376, 26, "#ffc1d5", "#e0a030", turn=10),
    tx("With love,\nMehra & Singh families", 84, 357, 132, 32, P, 10.5, "#7a5a3a", italic=True, lh=1.3, key="host"),
)

DOOR_G, DOOR_D, DOOR_L = "#3f7fc1", "#235a96", "#79aee0"


def door_leaf(x, y, w, h):
    out = [box(x, y, w, h, DOOR_G)]
    for yy, hh in ((y + h * .08, h * .34), (y + h * .5, h * .42)):
        out += [sh(RECT, x + 6, yy, w - 12, hh, DOOR_L, r=3, stroke=DOOR_D, sw=1), *sprig(x + w / 2, yy + hh - 8, hh * .15, 0, DOOR_D, n=4, leaf=(3.4, 9), stem=.9)]
    return out


at(5383)
HAVELI = invite(
    lin(180, "#fff8e8", "#ffe3a8"),
    tx("WE'RE GETTING MARRIED", 30, 16, 240, 16, size=9.5, color="#b3541e", weight=700, ls=2.6),
    tx("Ishita & Kabir", 10, 30, 280, 54, V, 41, "#1f4f8a", weight=700, key="title"),
    # the doorway
    box(66, 104, 168, 188, "#f3b65a"), box(58, 94, 184, 12, "#d98a2b", r=2), box(64, 106, 172, 4, "#b86d1a"),
    [box(66 + i * 14, 110, 8, 6, "#d98a2b", r=1) for i in range(12)],
    box(66, 118, 12, 174, "#e59f3e"), box(222, 118, 12, 174, "#e59f3e"),
    lobed_arch(150, 116, 124, 176, "#fff3d6"), lobed_arch(150, 122, 112, 170, DOOR_D),
    door_leaf(97, 178, 52, 114), door_leaf(151, 178, 52, 114),
    dot(150, 156, 30, None, stroke=DOOR_L, sw=1.4), mandala(150, 156, 28, [DOOR_L, DOOR_G, DOOR_L]),
    dot(144, 236, 7, "#d9a93f"), dot(156, 236, 7, "#d9a93f"),
    box(48, 292, 204, 9, "#d98a2b", r=2), box(38, 301, 224, 8, "#b86d1a", r=2),
    [[bud(x, 116 + i * 12, 13.5, *(("#ff9f0a", "#ffc328", "#f57c00") if i % 2 else ("#ffd21f", "#ffe873", "#ffab00"))) for i in range(n)] for x, n in ((62, 9), (76, 5), (224, 5), (238, 9))],
    [bud(76 + i * 14.8, 114 + 9 * 4 * (i / 10) * (1 - i / 10), 14, *(("#ff9f0a", "#ffc328", "#f57c00") if i % 2 else ("#e8442e", "#ff7a5c", "#b71c1c"))) for i in range(11)],
    # flower pots
    [[box(x - 11, 278, 22, 17, "#c4663c", r=4), box(x - 13, 275, 26, 5, "#a8512b", r=2)] for x in (44, 256)],
    sprig(44, 276, 8, -14, "#6fa06a", n=4, leaf=(5, 13), bend=6), sprig(256, 276, 8, 14, "#6fa06a", n=4, leaf=(5, 13), bend=-6),
    ww(312, "Sunday, 28 November 2027", "11:30 AM onwards", "Haveli Dharampura", "Chandni Chowk, Delhi", c1="#1f4f8a", c2="#7a5230"),
    tx("RSVP: 90000 12345", 40, 398, 220, 16, size=11, color="#b3541e", weight=700, key="contact"),
)

at(5694)
HALDI = invite(
    lin(180, "#fff3c0", "#ffd75a"),
    dot(150, 176, 226, "#ffe58c", .8),
    [[marigold(x, 12 + i * 21, 24, *(("#ff9f0a", "#ffc328", "#f57c00") if i % 2 == 0 else ("#ffd21f", "#ffe873", "#ffab00"))) for i in range(n)] for x, n in ((14, 7), (41, 4), (68, 2), (232, 2), (259, 4), (286, 7))],
    [marigold(95 + i * 22, 8, 22, "#ffd21f", "#ffe873", "#ffab00") for i in range(6)],
    [[sh(PILL, x - 4, y, 8, 22, "#4e8f3a", rot=8), sh(PILL, x - 10, y - 3, 7, 18, "#6cab55", rot=32), sh(PILL, x + 3, y - 3, 7, 18, "#6cab55", rot=-32)] for x, y in ((14, 152), (41, 90), (259, 90), (286, 152))],
    tx("Come, get coloured in", 60, 62, 180, 24, H, 15, "#a35a00"),
    tx("Haldi", 40, 78, 220, 88, V, 72, "#d9480f", weight=700, key="title"),
    tx("& MEHENDI", 50, 164, 200, 34, B, 27, "#3f7a2e", weight=800, ls=5),
    tx("of our dearest", 60, 200, 180, 20, P, 12.5, "#8a5200", italic=True),
    tx("Kavya", 50, 214, 200, 48, V, 38, "#a8341a", weight=700),
    # turmeric bowl
    panel(38, 268, 224, 98, "#ffffff", op=.72, r=16, stroke="#f0b429"),
    ww(275, "Wed, 17 February 2027", "10:00 AM – 1:00 PM", "Our home terrace", "14, Lake View Road, Bhopal", c1="#8a3a00", c2="#8a6414", x=44, w=212),
    tx("Wear yellow · Lunch will be served", 50, 369, 200, 18, size=11, color="#8a5200", weight=700),
    [marigold(x, 404, d) for x, d in ((22, 34), (52, 26), (248, 26), (278, 34))],
    tx("With love, the Joshi family", 72, 388, 156, 22, P, 11.5, "#8a3a00", italic=True, key="host"),
)

# ---------------------------------------------------------------- birthday cards

def mix(a, b, t):
    """The colour t of the way from a to b."""
    p = [(int(a[i:i + 2], 16), int(b[i:i + 2], 16)) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in p)


def balloon(cx, cy, d, tones, tilt=0, steps=None):
    """A glossy round balloon: many thin layers from the dark edge to the lit side, then two reflections."""
    dark, mid, light = tones
    n = steps or max(9, round(d / 1.9))
    out = [sh(CIRCLE, cx - d * .5 + 1.5, cy - d * .53 + 4, d, d * 1.08, "#5a1a2e", op=.13, rot=tilt)]
    for i in range(n):
        t = i / (n - 1)
        k = 1 - .84 * t
        col = mix(dark, mid, t / .45) if t < .45 else mix(mid, light, (t - .45) / .55)
        w, h = d * k, d * 1.08 * k
        out.append(sh(CIRCLE, cx - d * .17 * t - w / 2, cy - d * .19 * t - h / 2, w, h, col, rot=tilt))
    out += [sh(CIRCLE, cx - d * .29, cy - d * .36, d * .2, d * .12, "#ffffff", op=.85, rot=-38), dot(cx + d * .27, cy + d * .27, d * .07, "#ffffff", .4)]
    return out


ROSE_B, BLUSH_B, WINE_B, GOLD_B, PEARL_B = (("#cf5a70", "#ec7f91", "#fbb0ba"), ("#e59ea2", "#f6b9ba", "#ffdcd8"), ("#6d1737", "#93264b", "#c4527a"),
                                            ("#b98230", "#dba94c", "#f8d98f"), ("#e2cabf", "#f5e5dc", "#ffffff"))
at(6044)
BIG_NAME = card(
    lin(180, "#fff3ee", "#fbd0d2"),
    # soft light behind the photo
    [dot(x, y, d, "#ffffff", o) for x, y, d, o in ((150, 122, 290, .22), (150, 122, 240, .25), (28, 286, 60, .25), (276, 262, 84, .22), (258, 344, 50, .2), (48, 352, 34, .22))],
    confetti(24, 34, (8, 8, 292, 226), ["#d9a441", "#e7bd63", "#c2475f", "#ffffff"], avoid=[(48, 22, 252, 218)], size=(2.5, 6), kinds=("dot", "star", "square")),
    # balloons behind the ring
    balloon(238, 34, 50, WINE_B, 8), balloon(200, 20, 38, GOLD_B, -6), balloon(272, 66, 44, BLUSH_B, 12), balloon(59, 202, 48, WINE_B, 10), balloon(27, 172, 43, BLUSH_B, -8), balloon(97, 214, 29, GOLD_B, 14),
    # a gold ring round the photo
    dot(152, 128, 188, "#5a1a2e", .1), dot(150, 122, 186, "#a8721f"), dot(149.3, 121.3, 184, "#d39a3a"), dot(149, 121, 181, "#f6d98c"), dot(149.6, 121.6, 178, "#fff3c9"), dot(150, 122, 175.5, "#c58c30"), dot(150, 122, 172, "#ffffff"), dot(150, 122, 164, "#f9dcd9"),
    ph(68, 40, 164, 164, r=82),
    # balloons in front, clear of faces
    balloon(236, 70, 30, PEARL_B, 6), balloon(263, 101, 34, ROSE_B, 10), balloon(218, 44, 24, ROSE_B), balloon(258, 131, 19, GOLD_B), balloon(280, 122, 15, PEARL_B),
    balloon(59, 169, 31, PEARL_B, -8), balloon(36, 142, 34, ROSE_B, -10), balloon(82, 193, 25, ROSE_B), balloon(38, 113, 18, GOLD_B), balloon(18, 122, 14, WINE_B), balloon(113, 207, 17, PEARL_B),
    tx("Happy Birthday", 6, 224, 288, 56, V, 41, "#7a1f3d", weight=700),
    # a satin ribbon for the name
    [[box(x, 291, 30, 25, "#6f1836"), sh(TRI, tx_, 297.5, 25, 12, mix("#fff3ee", "#fbd0d2", .81), rot=r_), ] for x, tx_, r_ in ((53, 46.5, 90), (217, 228.5, -90))],
    box(70, 283, 160, 30, "#96254b", r=2), box(70, 283, 160, 10, "#b03a62", r=2, op=.7), box(70, 285.2, 160, .9, "#f0c96f"), box(70, 310, 160, .9, "#f0c96f"),
    tx("Aanya", 74, 283, 152, 28, P, 17.5, "#fff3df", weight=700, ls=1.6, key="title"),
    tx("May your day be as lovely as you are.", 24, 322, 252, 19, P, 12.5, "#6b3245", italic=True),
    tx("— With love, Maa & Papa", 30, 341, 240, 24, H, 15, "#a13353", key="host"),
)

at(6058)
SOFT = card(
    solid("#f5ebe0"),
    dot(278, 36, 170, "#ecd6c5", .8), dot(16, 352, 180, "#ecd6c5", .8), dot(262, 366, 84, "#e3bfae", .6),
    sprig(244, -4, 15, 206, "#b08968", n=8, leaf=(7, 21), bend=5, op=.9), sprig(284, 40, 13, 214, "#c9a27e", n=5, leaf=(6, 17), bend=6, op=.8),
    sprig(26, 380, 14, 4, "#b08968", n=6, leaf=(7, 20), bend=3, op=.9), sprig(62, 382, 11, 24, "#c9a27e", n=5, leaf=(6, 16), bend=5, op=.8),
    tx("Happy", 20, 73, 200, 74, V, 62, "#7f4f36", weight=700, align=LEFT),
    tx("Birthday", 36, 142, 258, 82, V, 66, "#7f4f36", weight=700, key="title"),
    st("🤍", 138, 222, 24),
    tx("Wishing you a day as warm and wonderful as your heart.", 62, 250, 190, 42, P, 13, "#6b4a35", italic=True, lh=1.45),
    tx("— Your Name", 80, 302, 160, 28, H, 18, "#a0522d", key="host"),
)

BLOCKS = [("H", "#ef476f", "#ffe1e8"), ("A", "#ffd166", "#7a4b00"), ("P", "#06a77d", "#d6fff3"), ("P", "#f78c3b", "#fff0e2"), ("Y", "#3a5bd9", "#dfe7ff"),
          ("B", "#7b4fd0", "#efe6ff"), ("I", "#ef476f", "#ffe1e8"), ("R", "#06a77d", "#d6fff3"), ("T", "#ffd166", "#7a4b00"), ("H", "#f78c3b", "#fff0e2")]


def letter_tiles():
    out, s = [], 56
    for i, (ch, bg, fg) in enumerate(BLOCKS):
        x, y = 10 + (i % 5) * s, 34 + (i // 5) * 70
        shape = [box(x, y, s, 70, bg)]
        out += shape + [tx(ch, x - 4, y, s + 8, 70, B, 62, fg, weight=900)]
    # DAY sits on three wider tiles
    for i, (ch, bg, fg) in enumerate((("D", "#3a5bd9", "#dfe7ff"), ("A", "#ef476f", "#ffe1e8"), ("Y", "#ffd166", "#7a4b00"))):
        x = 10 + i * 70
        out += [box(x, 174, 70, 84, bg), tx(ch, x - 4, 171, 78, 90, B, 76, fg, weight=900)]
    # and a balloon tile fills the row
    out += [box(220, 174, 70, 84, "#06a77d"), seg(255, 222, 252, 256, 1.6, "#d6fff3"), sh(CIRCLE, 236, 184, 38, 42, "#ffd166"), sh(TRI, 251, 223, 8, 7, "#ffd166"), dot(247, 198, 8, "#ffffff", .7)]
    return out


at(6142)
BOLD = card(
    solid("#fff8ec"),
    letter_tiles(),
    tx("Rohan, have the best one yet!", 6, 270, 288, 34, H, 18.5, "#2b2b45", weight=700, key="title"),
    tx("Eat the cake. Make the wish. Dance like no one's watching.", 40, 304, 220, 34, size=12, color="#5a5a72", lh=1.4),
    tx("— Your Name", 40, 340, 220, 26, H, 16, "#ef476f", key="host"),
    [dot(x, 18, 8, col_) for x, col_ in ((22, "#ef476f"), (42, "#ffd166"), (62, "#06a77d"))], tx("CHEERS TO YOU", 130, 10, 158, 16, size=9.5, color="#2b2b45", weight=800, ls=2.4, align=RIGHT),
)

# ---------------------------------------------------------------- New Year 2027

NIGHT, CREAM = "#0b1437", "#fbf1dc"


def soft_msg(text, y, color, h=38, size=12.5, x=35, w=230, **k):
    return tx(text, x, y, w, h, size=size, color=color, lh=1.42, **k)


at(6180)
NY_EMERALD = card(
    rad(.5, .45, "#1d5c46", "#0d3a2b"),
    # fine raised curves, like embossed paper
    [dot(cx, cy, d, None, stroke="#2f7a5f", sw=1.6, op=.8) for cx, cy, n in ((0, 0, 6), (300, 375, 3)) for d in (60 + i * 44 for i in range(n))],
    sprig(286, 6, 15, 212, "#c9a24a", n=7, leaf=(6, 18), bend=6, op=.95), sprig(14, 369, 13, 22, "#c9a24a", n=5, leaf=(6, 16), bend=6, op=.95),
    frame(12, "#c9a24a", 300, 375, sw=1.1, r=4, double=0, op=.8),
    tx("HAPPY NEW YEAR", 30, 118, 240, 24, P, 15.5, "#e9cf8a", weight=700, ls=3.4),
    tx("2027", 20, 138, 260, 92, P, 74, "#e9cf8a", weight=700, ls=2, key="title"),
    divider(150, 236, 110, "#c9a24a"),
    soft_msg("May the year ahead bring you peace, good health and quiet joy.", 248, "#dcebe2", x=50, w=200),
    tx("— The Kapoor Family", 50, 296, 200, 26, V, 19, "#e9cf8a", key="host"),
)

at(6236)
NY_POP = card(
    solid("#fff6e4"),
    # a rangoli is the zero
    tx("2", 50, 26, 100, 166, P, 132, "#0f7c7a", weight=700), mandala(206, 112, 98, ["#d6246e", "#ff9f1c", "#5a2a82"]), dots(206, 112, 55, 28, 4, "#0f7c7a"),
    tx("2", 50, 138, 100, 166, P, 132, "#d6246e", weight=700), tx("7", 152, 138, 108, 166, P, 132, "#5a2a82", weight=700),
    [mandala(x, y, 96, ["#ffd9a0", "#f9c6da", "#ffe9c4"]) for x, y in ((0, 0), (300, 375))], [mandala(x, y, 70, ["#bfe3df", "#ffd9a0", "#e3d2f0"]) for x, y in ((300, 0), (0, 375))],
    tx("HAPPY NEW YEAR", 20, 288, 260, 26, B, 20, "#3a1c4f", weight=800, ls=5, key="title"),
    tx("A little colour for every day of it.", 30, 314, 240, 20, size=12, color="#6b5876"),
    tx("— Your Name", 60, 336, 180, 26, H, 16.5, "#d6246e", key="host"),
)

at(6575)
NY_DECO = card(
    solid("#2b1b4d"),
    # overlapping arches and a sun
    dot(232, 66, 92, "#f4b6a6"), dot(300, 146, 132, "#c8553d"), box(234, 146, 66, 240, "#c8553d"),
    dot(0, 60, 150, "#e98a6d"), dot(0, 60, 110, "#fbe6d4"), dot(0, 60, 70, "#2b1b4d"),
    dot(40, 338, 160, "#fbe6d4"), dot(40, 338, 120, "#e98a6d"), dot(40, 338, 78, "#2b1b4d"), dot(262, 372, 150, "#f4b6a6"), dot(262, 372, 112, "#2b1b4d"), dot(262, 372, 74, "#fbe6d4"),
    [box(250 + i * 9, 180, 1.4, 118, "#f4b6a6", op=.8) for i in range(6)], [box(96 + i * 7, 0, 1.4, 64 - abs(i - 3) * 9, "#f4b6a6") for i in range(7)],
    box(36, 100, 200, 188, "#2b1b4d", r=4), sh(RECT, 42, 106, 188, 176, None, stroke="#f4b6a6", sw=1, r=2),
    tx("HAPPY", 46, 112, 180, 20, size=13, color="#fbe6d4", weight=700, ls=9),
    tx("New Year", 46, 126, 180, 50, V, 39, "#ffffff", weight=700),
    tx("2027", 44, 173, 184, 74, P, 60, "#ffc9a3", weight=700, key="title"),
    tx("Fresh starts and brighter days.", 46, 245, 180, 34, P, 11, "#fbe6d4", italic=True, lh=1.35),
    box(92, 318, 122, 30, "#2b1b4d", r=15), tx("— Your Name", 92, 320, 122, 26, H, 15, "#ffc9a3", key="host"),
)

at(6608)
NY_SUN = card(
    lin(180, "#a9dbe8", "#ffd9b8"),
    glow(121, 166, 200, "#ffffff", layers=3, op=.28),
    # the sun is the zero, half way out of the sea
    tx("2", 14, 98, 64, 128, B, 108, "#12395b", weight=900), dot(121, 166, 82, "#ff7a45"), dot(121, 166, 68, "#ff9a5c"),
    tx("2", 165, 98, 64, 128, B, 108, "#12395b", weight=900), tx("7", 224, 98, 64, 128, B, 108, "#12395b", weight=900),
    box(0, 200, 300, 175, "#1d7f93"), box(0, 200, 300, 26, "#4fb0b8"), box(0, 226, 300, 34, "#2f97a5"),
    [sh(PILL, 121 - w / 2, y, w, 4.5, "#ffc79c", op=.95) for y, w in ((205, 84), (215, 66), (226, 74), (238, 48), (249, 34), (259, 18))],
    [sh(PILL, x, y, w, 2.4, "#d6f1f0", op=.6) for x, y, w in ((16, 212, 34), (196, 208, 46), (244, 222, 40), (34, 236, 28), (188, 240, 38), (252, 252, 30), (18, 256, 40))],
    # a sail boat
    sh(TRI, 243, 211, 20, 30, "#ffffff"), sh(TRI, 232, 219, 13, 22, "#ffe3c9"), sh(PILL, 226, 242, 42, 8, "#12395b"),
    [q for x, y in ((34, 84), (52, 78), (246, 80)) for q in (seg(x, y, x + 7, y - 4, 1.6, "#12395b"), seg(x + 7, y - 4, x + 14, y, 1.6, "#12395b"))],
    tx("Happy New Year", 15, 14, 270, 50, V, 37, "#12395b", weight=700, key="title"),
    soft_msg("Same sun, brand new start. Wishing you a calm and bright year ahead.", 274, "#f2fbfb", x=40, w=220),
    tx("— Your Name", 50, 322, 200, 28, H, 18, "#ffd9b8", key="host"),
)

DIGITS = {"2": ("111", "001", "111", "100", "111"), "0": ("111", "101", "101", "101", "111"), "7": ("111", "001", "001", "001", "001")}


def light_curtain(x0, top, gx, gy):
    """Strings of fairy lights hanging side by side; the bright bulbs spell 2027."""
    lit = {(1 + k * 4 + i, 3 + j) for k, ch in enumerate("2027") for j, row in enumerate(DIGITS[ch]) for i, v in enumerate(row) if v == "1"}
    out = []
    for i in range(17):
        x, n = x0 + i * gx, 11 + (1 if i % 2 else 0)
        out.append(box(x - .5, top, 1, n * gy + 2, "#6a5aa8", op=.8))
        for j in range(1, n + 1):
            y = top + j * gy
            if (i, j) in lit: out += [dot(x, y, 17, "#ffb02e", .3), dot(x, y, 10.5, "#ffe08a")]
            else: out.append(dot(x, y, 4.4, "#8f7fd1"))
    return out


at(6644)
NY_LIGHTS = card(
    lin(180, "#1b1147", "#5a2370"),
    box(0, 0, 300, 5, "#ffb02e"), light_curtain(22, 5, 16, 18),
    tx("Happy New Year", 6, 238, 288, 56, V, 39, "#ffe3a3", weight=700, key="title"),
    soft_msg("May every day of it have a little light.", 296, "#eadfff", h=22),
    tx("— Your Name", 50, 324, 200, 28, H, 17.5, "#ffb02e", key="host"),
)

def clock(cx, cy, d, face, ink):
    """A clock at one minute to midnight."""
    t = [seg(cx + d * k * math.sin(math.radians(a)), cy - d * k * math.cos(math.radians(a)), cx + d * .43 * math.sin(math.radians(a)), cy - d * .43 * math.cos(math.radians(a)), 2.6 if a % 90 == 0 else 1.4, ink)
         for a in range(0, 360, 30) for k in (.35 if a % 90 == 0 else .385,)]
    return [dot(cx, cy, d, face), dot(cx, cy, d * .92, None, stroke=ink, sw=1.2)] + t + [seg(cx, cy + 5, cx - 1.4, cy - d * .23, 4.4, ink), seg(cx + .8, cy + 8, cx - d * .035, cy - d * .34, 2.6, "#d8322f"), dot(cx, cy, 7, ink)]


at(6901)
NY_RED = card(
    rad(.5, .4, "#b3172c", "#6f0a1c"),
    frame(12, "#f3c98b", 300, 375, sw=1.1, r=6, double=0, op=.7),
    tx("2", 44, 18, 106, 150, B, 128, "#fff0d9", weight=900), clock(204, 94, 94, "#fff0d9", "#5a0716"),
    tx("2", 44, 122, 106, 150, B, 128, "#fff0d9", weight=900), tx("7", 151, 122, 106, 150, B, 128, "#f3b562", weight=900),
    tx("It's almost time.", 30, 258, 240, 22, P, 14, "#ffd8b0", italic=True),
    tx("HAPPY NEW YEAR", 24, 280, 252, 28, B, 21, "#fff0d9", weight=800, ls=4.5, key="title"),
    tx("Wishing you a year full of good news.", 34, 308, 232, 18, size=11.8, color="#ffd2c8"),
    tx("— Your Name", 60, 328, 180, 26, H, 16.5, "#f3b562", key="host"),
)

at(6926)
NY_PHOTO = card(
    solid("#f6efe2"),
    dot(150, 200, 216, "#f9d9a8"),
    tx("20", 2, 0, 148, 126, B, 106, "#e2542f", weight=900, align=RIGHT), tx("27", 151, 0, 147, 126, B, 106, "#17305f", weight=900, align=LEFT),
    polaroid(68, 118, 164, 174, rot=0, pad=9, bottom=34),
    tx("Our favourite people", 74, 260, 152, 28, H, 14, "#17305f"),
    box(122, 110, 56, 17, "#f2b632", op=.9, rot=-4),
    sparkle(34, 156, 20, "#17305f"), sparkle(264, 168, 24, "#e2542f"), sparkle(38, 246, 15, "#e2542f"), sparkle(262, 258, 15, "#17305f"),
    tx("Happy New Year", 20, 294, 260, 46, V, 34, "#17305f", weight=700, key="title"),
    tx("— Love, the Nair family", 40, 340, 220, 24, H, 15.5, "#e2542f", key="host"),
)

# a cheerful pop-up window: everything has its own row, nothing shares space
INK = "#2a2157"
at(6948)
NY_LOADING = card(
    lin(160, "#ffe2a8", "#ff9dba"),
    dot(286, 20, 120, "#ffffff", .28), dot(10, 352, 150, "#ffffff", .22),
    sparkle(15, 150, 13, INK), sparkle(288, 118, 14, "#ffffff"), dot(15, 232, 7, "#ff5f7e"), dot(284, 324, 8, "#7c5cff"), dot(16, 318, 8, "#ffffff"),
    tx("Happy New Year", 10, 16, 280, 56, V, 40, INK, weight=700, key="title"),
    # the window, with a solid shadow
    box(36, 88, 240, 228, INK, r=17.5), box(30, 82, 240, 228, "#ffffff", r=17.5),
    box(30, 82, 240, 34, "#b7a3ff", r=17.5), box(30, 100, 240, 16, "#b7a3ff"), box(30, 115, 240, 2.4, INK),
    sh(RECT, 30, 82, 240, 228, None, stroke=INK, sw=2.4, r=16),
    [dot(47 + i * 14, 99, 9, c_) for i, c_ in enumerate(("#ff5f7e", "#ffd23f", "#3ecf8e"))],
    tx("new-year.app", 100, 90, 156, 18, size=11, color=INK, weight=700, align=RIGHT),
    tx("2027", 40, 118, 220, 104, B, 88, INK, weight=900, ls=3),
    # the loading bar: nine blocks done, one to go
    sh(RECT, 48, 222, 204, 26, None, stroke=INK, sw=2.2, r=8),
    [box(53 + i * 19.5, 227, 16.5, 16, c_, r=3.5) for i, c_ in enumerate(("#ffd23f", "#ffb938", "#ff9f45", "#ff8557", "#ff6b6b", "#f7588a", "#d957b0", "#ab5cd6", "#7c5cff", "#e9e4fb"))],
    tx("Loading good things…", 48, 252, 150, 18, size=12, color=INK, weight=600, align=LEFT), tx("99%", 202, 252, 50, 18, size=12, color="#7c5cff", weight=800, align=RIGHT),
    box(100, 275, 100, 25, "#ffd23f", r=12.5), sh(PILL, 100, 275, 100, 25, None, stroke=INK, sw=1.8), tx("Let's go!", 104, 278, 92, 19, size=12.5, color=INK, weight=800),
    tx("Bigger plans. Better naps. Same good people.", 16, 324, 268, 18, size=11.6, color=INK, weight=600),
    tx("— Your Name", 50, 342, 200, 25, H, 17, INK, key="host"),
)

at(6974)
NY_STATUS = square(
    solid("#f7f3ea"),
    box(0, 0, 300, 8, "#12306b"), dot(286, 262, 168, "#f2b632"), dot(286, 262, 128, "#f7f3ea"), dot(286, 262, 90, "#e2542f"), dot(10, 6, 90, "#12306b"),
    [box(214 + i * 12, 18 + j * 12, 3, 3, "#12306b", r=1.5) for i in range(6) for j in range(4)],
    tx("Happy New Year", 22, 58, 180, 28, P, 18, "#12306b", weight=700, align=LEFT, key="title"),
    tx("2027", 18, 72, 264, 128, B, 108, "#12306b", weight=900, align=LEFT, ls=2),
    box(22, 200, 46, 4, "#e2542f"),
    tx("Thank you for your trust in 2026. Here's to growing together.", 22, 210, 186, 38, size=12.5, color="#3b4666", align=LEFT, lh=1.4),
    tx("Your Business Name", 22, 256, 180, 24, size=14.5, color="#e2542f", weight=800, align=LEFT, key="host"),
)

at(7008)
NY_PARTY = invite(
    lin(180, "#0b1437", "#1d2460"),
    firework(58, 64, 88, "#f3d77a", n=18), firework(244, 58, 76, "#ff8fb8", n=16), firework(274, 126, 36, "#8fd3ff", n=12), firework(27, 132, 34, "#ff8fb8", n=12),
    confetti(71, 30, (8, 8, 292, 220), ["#f3d77a", "#ffffff"], kinds=("star", "dot"), size=(2, 4), avoid=[(24, 104, 276, 220), (10, 20, 114, 128), (204, 18, 284, 98)]),
    tx("COUNTDOWN TO", 40, 118, 220, 18, size=11.5, color="#f3d77a", weight=700, ls=4),
    tx("2027", 20, 126, 260, 108, B, 92, "#ffffff", weight=900, ls=3),
    tx("New Year's Eve Party", 14, 226, 272, 42, V, 31, "#f3d77a", weight=700, key="title"),
    # skyline
    [box(x, y, w, 420 - y, "#070d28") for x, y, w in ((0, 372, 34), (30, 352, 26), (60, 384, 40), (104, 366, 22), (130, 388, 46), (180, 362, 26), (210, 380, 30), (244, 350, 24), (270, 374, 30))],
    [box(x, y, 3.4, 4.4, "#f3d77a", op=.8) for x, y in ((8, 380), (18, 392), (36, 360), (44, 374), (110, 374), (116, 390), (186, 370), (196, 384), (250, 358), (258, 374), (278, 384), (288, 396), (70, 394), (222, 392))],
    panel(40, 272, 220, 74, "#ffffff", op=.1, r=14, stroke="#f3d77a"),
    tx("Thursday, 31 December 2026", 42, 278, 216, 22, P, 13, "#ffffff", weight=700, key="date"),
    tx("8:30 PM till midnight", 46, 299, 208, 18, size=12, color="#f3d77a", weight=700, key="time"),
    tx("Skyline Terrace, Bandra West", 46, 318, 208, 20, size=12.5, color="#e1e6ff", key="venue"),
    pill_text("RSVP 90000 12345", 150, 391, 150, 23, "#f3d77a", "#0b1437", key="contact", size=11.5),
)

_c, _i, _p = Kind.Card, Kind.Invite, Kind.Poster
_f = "Festivals"

MORE = [
    # New Year first: they are the ones people need now
    T("ny-rangoli", "Rangoli 2027", _c, _f, "Big colourful 2027 with a rangoli for the zero.", ["new year", "2027", "rangoli", "colourful", "indian"], NY_POP, occasion="new-year", version=2),
    T("ny-sunrise", "New Sun 2027", _c, _f, "The sun rises out of the sea as the zero of 2027.", ["new year", "2027", "sunrise", "sea", "calm"], NY_SUN, occasion="new-year", version=2),
    T("ny-emerald", "Emerald & Gold 2027", _c, _f, "Deep green card with gold lettering and golden leaves.", ["new year", "2027", "elegant", "gold", "green"], NY_EMERALD, occasion="new-year", version=2),
    T("ny-fairy-lights", "Fairy Lights 2027", _c, _f, "A curtain of fairy lights spells out 2027.", ["new year", "2027", "lights", "night", "creative"], NY_LIGHTS, occasion="new-year"),
    T("ny-deco", "Art Deco 2027", _c, _f, "Plum, peach and terracotta arches in a classic poster style.", ["new year", "2027", "geometric", "retro", "art deco"], NY_DECO, occasion="new-year", version=2),
    T("ny-photo", "Our 2027", _c, _f, "Giant 2027 with your photo in an instant-photo frame.", ["new year", "2027", "photo", "family"], NY_PHOTO, occasion="new-year", version=2),
    T("ny-midnight", "One Minute to 2027", _c, _f, "Deep red card with a clock about to strike twelve.", ["new year", "2027", "clock", "midnight", "red"], NY_RED, occasion="new-year"),
    T("ny-loading", "2027 Loading", _c, _f, "A cheerful pop-up window with 2027 almost loaded. Fun for friends.", ["new year", "2027", "funny", "colourful", "app"], NY_LOADING, occasion="new-year", version=3),
    T("inv-ny-party", "New Year's Eve Party", _i, "Festival Announcements", "Midnight-blue party invitation with fireworks over the city.", ["new year", "2027", "party", "31 december", "countdown"], NY_PARTY, occasion="new-year", version=2),
    T("po-ny-business", "New Year Wishes from Your Business", _p, "Festival Announcements", "Square New Year post with your business name.", ["new year", "2027", "business", "status", "social media", "square"], NY_STATUS, occasion="new-year"),
    # shop posters
    T("po-chai", "Garma Garam Chai", _p, "Promotional Posters", "Old signboard style poster for tea stalls and snack shops.", ["chai", "tea", "snacks", "food", "stall", "retro"], CHAI),
    T("po-cafe", "Cold Coffee", _p, "Promotional Posters", "A tall cold coffee in an arched window, for cafés.", ["cafe", "coffee", "food", "drinks", "modern"], CAFE),
    T("po-salon", "Glow Up Time", _p, "Promotional Posters", "Soft salon poster with an arched photo and a price list.", ["salon", "beauty", "parlour", "spa", "price list", "photo"], SALON),
    T("po-coaching", "Study Smart", _p, "Promotional Posters", "Strong black and red poster for coaching classes and tuition.", ["coaching", "tuition", "admission", "school", "classes"], COACHING, version=2),
    T("po-hiring", "We're Hiring", _p, "Office Events", "An empty chair waits for your next team member.", ["hiring", "job", "vacancy", "staff", "recruitment"], HIRING, version=2),
    T("po-to-let", "To Let", _p, "Promotional Posters", "Clear flat or shop for rent poster with price and phone.", ["to let", "rent", "flat", "property", "house", "pg"], TO_LET),
    # wedding invitations
    T("inv-palace", "Palace Arch Wedding", _i, "Wedding", "Ivory palace arch on maroon with hanging flowers.", ["wedding", "shaadi", "palace", "royal", "traditional"], PALACE, version=2),
    T("inv-haveli", "Haveli Door Wedding", _i, "Wedding", "A blue haveli door hung with marigold garlands.", ["wedding", "shaadi", "haveli", "rajasthani", "marigold"], HAVELI),
    T("inv-haldi", "Haldi & Mehendi", _i, "Wedding", "Sunny yellow invitation hung with marigold garlands.", ["haldi", "mehendi", "mehndi", "wedding", "marigold"], HALDI),
    # birthday cards
    T("bd-big-photo", "Big Birthday Photo", _c, "Birthday", "Your photo in a gold ring with glossy balloons and a satin name ribbon.", ["birthday", "photo", "balloons", "gold", "pink", "elegant"], BIG_NAME, version=3),
    T("bd-soft-leaves", "Soft Leaves Birthday", _c, "Birthday", "Handwritten wishes on warm beige with leafy branches.", ["birthday", "elegant", "leaves", "beige", "minimal"], SOFT, version=2),
    T("bd-blocks", "Bold Blocks Birthday", _c, "Birthday", "Happy Birthday in bright letter blocks.", ["birthday", "colourful", "bold", "letters", "fun"], BOLD),
]
