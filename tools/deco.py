"""
Decorations for template designs, built only from what the app can draw (shapes, emoji, text, photo spots):
bunting, confetti, mandalas, light rays, string lights, frames, dividers and photo frames.
Everything is deterministic: the same seed always gives the same confetti.
"""
import math
import random

from dsl import ShapeKind, sh, st, tx, ph, Font, Align

RECT, CIRCLE, PILL, TRI, STAR = ShapeKind.Rect, ShapeKind.Circle, ShapeKind.Pill, ShapeKind.Triangle, ShapeKind.Star


def confetti(seed, n, area, colors, avoid=(), size=(4, 9), kinds=("pill", "dot", "star", "square"), op=1.0):
    """Small pieces scattered in area (x0, y0, x1, y1), kept out of the avoid boxes."""
    r = random.Random(seed)
    x0, y0, x1, y1 = area
    out, tries = [], 0
    while len(out) < n and tries < n * 60:
        tries += 1
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        s = r.uniform(*size)
        if any(ax0 - s < x < ax1 and ay0 - s < y < ay1 for ax0, ay0, ax1, ay1 in avoid):
            continue
        k, col = r.choice(kinds), r.choice(colors)
        if k == "pill":
            out.append(sh(PILL, x, y, s * .42, s * 1.5, col, op=op, rot=round(r.uniform(0, 180))))
        elif k == "square":
            out.append(sh(RECT, x, y, s * .8, s * .8, col, op=op, r=1, rot=round(r.uniform(0, 90))))
        elif k == "star":
            out.append(sh(STAR, x, y, s * 1.1, s * 1.1, col, op=op))
        else:
            out.append(sh(CIRCLE, x, y, s * .7, s * .7, col, op=op))
    return out


def bunting(y, colors, n=9, w=300, flag=26, string="#ffffff", sag=10, x0=0):
    """A string of hanging triangle flags across the top, gently sagging in the middle."""
    out = []
    step = w / n
    for i in range(n):
        cx = x0 + step * (i + .5)
        t = (cx - x0) / w
        dy = sag * 4 * t * (1 - t)
        out.append(sh(TRI, cx - flag * .45, y + dy, flag * .9, flag, colors[i % len(colors)], rot=180))
    # the string: short pieces following the sag
    for i in range(n * 2):
        xa = x0 + w * i / (n * 2)
        t = (xa + w / (n * 4) - x0) / w
        out.append(sh(RECT, xa, y + sag * 4 * t * (1 - t) - 1, w / (n * 2) + 1, 1.6, string, op=.8))
    return out


def ring(cx, cy, radius, n, w, h, color, op=1.0, kind=PILL, turn=0.0):
    """n pieces round a circle, their long side pointing out: petals, rays, beads."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n + math.radians(turn)
        px, py = cx + radius * math.cos(a), cy + radius * math.sin(a)
        out.append(sh(kind, px - w / 2, py - h / 2, w, h, color, op=op, rot=round(math.degrees(a) + 90) % 360))
    return out


def dots(cx, cy, radius, n, d, color, op=1.0):
    return [sh(CIRCLE, cx + radius * math.cos(2 * math.pi * i / n) - d / 2, cy + radius * math.sin(2 * math.pi * i / n) - d / 2, d, d, color, op=op) for i in range(n)]


def mandala(cx, cy, size, colors, op=1.0):
    """A rangoli-like flower: petal rings, bead rings and a centre."""
    a, b, c = (colors * 3)[:3]
    s = size / 100
    return (
        ring(cx, cy, 38 * s, 16, 10 * s, 26 * s, a, op) +
        dots(cx, cy, 50 * s, 24, 4 * s, b, op) +
        ring(cx, cy, 24 * s, 12, 9 * s, 20 * s, b, op, turn=15) +
        [sh(CIRCLE, cx - 16 * s, cy - 16 * s, 32 * s, 32 * s, c, op=op)] +
        dots(cx, cy, 10 * s, 8, 3.5 * s, a, op)
    )


def rays(cx, cy, inner, length, n, width, color, op=.35):
    """Light rays round a point (sun, diya, halo)."""
    return ring(cx, cy, inner + length / 2, n, width, length, color, op)


def glow(cx, cy, d, color, layers=3, op=.16):
    """A soft round glow: a few circles, each a little smaller and stronger."""
    return [sh(CIRCLE, cx - d * (1 - i * .22) / 2, cy - d * (1 - i * .22) / 2, d * (1 - i * .22), d * (1 - i * .22), color, op=op) for i in range(layers)]


def frame(inset, color, w, h, sw=1.5, r=10, double=4.0, op=1.0):
    """A thin border, doubled inside for an elegant look."""
    out = [sh(RECT, inset, inset, w - 2 * inset, h - 2 * inset, None, r=r, stroke=color, sw=sw, op=op)]
    if double:
        i2 = inset + double
        out.append(sh(RECT, i2, i2, w - 2 * i2, h - 2 * i2, None, r=max(0, r - double), stroke=color, sw=max(.8, sw * .55), op=op * .8))
    return out


def corners(inset, color, w, h, size=16, op=1.0):
    """Small diamonds in the four corners of a frame."""
    out = []
    for x, y in ((inset, inset), (w - inset, inset), (inset, h - inset), (w - inset, h - inset)):
        out.append(sh(RECT, x - size / 2, y - size / 2, size, size, color, op=op, rot=45))
    return out


def divider(cx, y, w, color, op=1.0, gem=7):
    """A fine line with a small diamond in the middle."""
    half = w / 2 - gem - 3
    return [
        sh(RECT, cx - w / 2, y - .6, half, 1.2, color, op=op),
        sh(RECT, cx + gem + 3, y - .6, half, 1.2, color, op=op),
        sh(RECT, cx - gem / 2, y - gem / 2, gem, gem, color, op=op, rot=45),
    ]


def lights(y, colors, w=300, n=13, sag=14, d=7, x0=0, wire="#3b3b3b"):
    """String lights: a dark wire with round coloured bulbs."""
    out = []
    for i in range(n * 2):
        xa = x0 + w * i / (n * 2)
        t = (xa + w / (n * 4) - x0) / w
        out.append(sh(RECT, xa, y + sag * 4 * t * (1 - t) - .6, w / (n * 2) + 1, 1.2, wire, op=.7))
    for i in range(n):
        cx = x0 + w * (i + .5) / n
        t = (cx - x0) / w
        cy = y + sag * 4 * t * (1 - t) + 4
        col = colors[i % len(colors)]
        out += [sh(CIRCLE, cx - d * 1.1, cy - d * .6, d * 2.2, d * 2.2, col, op=.25), sh(CIRCLE, cx - d / 2, cy, d, d * 1.25, col)]
    return out


def hanging(x, top, length, emoji, size, color="#c9a227"):
    """An ornament on a thin cord: lanterns, stars, baubles."""
    return [sh(RECT, x - .6, top, 1.2, length, color, op=.8), st(emoji, x - size / 2, top + length - size * .12, size)]


def polaroid(x, y, w, h, rot=0, photo_r=4, pad=8, bottom=22, paper="#ffffff", shadow="#000000"):
    """A photo spot in a white instant-photo frame with a soft shadow."""
    return [
        sh(RECT, x + 3, y + 5, w, h, shadow, op=.12, r=6, rot=rot),
        sh(RECT, x, y, w, h, paper, r=6, rot=rot),
        ph(x + pad, y + pad, w - 2 * pad, h - pad - bottom, r=photo_r),
    ]


def round_photo(cx, cy, d, ring_color, ring_w=4, halo=None):
    """A round photo spot with a coloured ring (and an optional soft halo)."""
    out = []
    if halo:
        out += glow(cx, cy, d + 34, halo, layers=2, op=.18)
    out += [sh(CIRCLE, cx - d / 2 - ring_w, cy - d / 2 - ring_w, d + 2 * ring_w, d + 2 * ring_w, ring_color), ph(cx - d / 2, cy - d / 2, d, d, r=d / 2)]
    return out


def arch(x, y, w, h, color, op=1.0, stroke=None, sw=2):
    """A doorway arch (rounded top), for Eid and temple designs."""
    if stroke:
        return [sh(PILL, x, y, w, w, None, stroke=stroke, sw=sw, op=op), sh(RECT, x, y + w / 2, w, h - w / 2, None, stroke=stroke, sw=sw, op=op)]
    return [sh(CIRCLE, x, y, w, w, color, op=op), sh(RECT, x, y + w / 2, w, h - w / 2, color, op=op)]


def blob(cx, cy, d, color, op=.35):
    return sh(CIRCLE, cx - d / 2, cy - d / 2, d, d, color, op=op)


def panel(x, y, w, h, color, op=1.0, r=14, stroke=None, sw=1.2):
    out = [sh(RECT, x, y, w, h, color, op=op, r=r)]
    if stroke:
        out.append(sh(RECT, x, y, w, h, None, r=r, stroke=stroke, sw=sw))
    return out


def eyebrow(text, y, color, w=300, size=10.5, ls=3.2, x=0, h=16):
    """A small spaced-out capital line above a title."""
    return tx(text.upper(), x + 20, y, w - 40, h, Font.Modern, size, color, weight=700, ls=ls)
