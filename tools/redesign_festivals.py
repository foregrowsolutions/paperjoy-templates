"""Redesigned festival and special-day cards (300 x 375)."""
import math
from dsl import *
from deco import *

CW, CH = 300, 375


def flat(parts):
    for p in parts:
        if isinstance(p, list):
            yield from flat(p)
        else:
            yield p


def card(bg, *parts):
    return Design(CW, CH, bg, list(flat(parts)))


def msg(text, y, color, h=56, size=13, font=Font.Modern, italic=False, x=35, w=230):
    return tx(text, x, y, w, h, font, size, color, italic=italic, lh=1.45)


def chakra(cx, cy, d, color):
    """The Ashoka Chakra: a ring with 24 spokes."""
    return [sh(CIRCLE, cx - d / 2, cy - d / 2, d, d, None, stroke=color, sw=d * .07)] + \
        ring(cx, cy, d * .22, 24, d * .025, d * .42, color, kind=RECT) + [sh(CIRCLE, cx - d * .08, cy - d * .08, d * .16, d * .16, color)]


def toran(y, w=300, n=15, leaf="#2e7d32", flower="#ff9800", alt="#ffd54f", rope="#c62828"):
    """A door toran: a rope with mango leaves and marigolds hanging from it."""
    out = [sh(RECT, 0, y, w, 4, rope)]
    step = w / n
    for i in range(n):
        cx = step * (i + .5)
        if i % 2 == 0:
            out.append(sh(TRI, cx - 7, y + 3, 14, 26, leaf, rot=180))
        else:
            out += [sh(RECT, cx - .6, y + 3, 1.2, 10, rope), sh(CIRCLE, cx - 7, y + 11, 14, 14, flower), sh(CIRCLE, cx - 3.5, y + 14.5, 7, 7, alt)]
    return out


def garland(x, top, n, d, colors):
    """A vertical string of marigolds."""
    return [sh(CIRCLE, x - d / 2, top + i * d * .82, d, d, colors[i % len(colors)]) for i in range(n)]


def feather(hx, hy, s, rot):
    """A peacock feather from ovals: the eye at (hx, hy), the stem running away from it."""
    a = math.radians(rot)
    dx, dy = math.sin(a), -math.cos(a)
    L = 90 * s
    mx, my = hx - dx * L / 2, hy - dy * L / 2
    out = [sh(PILL, mx - 1, my - L / 2, 2, L, "#c9a24a", rot=rot)]
    for w, h, col, op, back in ((34, 120, "#7cc576", .45, 34), (40, 74, "#2e7d32", 1, 8), (30, 54, "#00897b", 1, 4), (20, 34, "#1565c0", 1, 0), (10, 16, "#0d1b4d", 1, -2)):
        cx, cy = hx - dx * back * s, hy - dy * back * s
        out.append(sh(PILL, cx - w * s / 2, cy - h * s / 2, w * s, h * s, col, op=op, rot=rot))
    return out


def kite(x, y, s, color, tail="#ffffff", rot=0):
    return [sh(RECT, x, y, s, s, color, rot=45 + rot), sh(RECT, x + s / 2 - .5, y + s / 2, 1, s * .9, "#ffffff", rot=45 + rot, op=.6),
            sh(TRI, x + s * .35, y + s * 1.25, s * .3, s * .3, tail, rot=rot), sh(TRI, x + s * .38, y + s * 1.6, s * .24, s * .24, tail, rot=rot + 30)]


def moon(cx, cy, d, color, bg):
    return [sh(CIRCLE, cx - d / 2, cy - d / 2, d, d, color), sh(CIRCLE, cx - d / 2 + d * .28, cy - d / 2 - d * .08, d, d, bg)]


def mosque(y, color, op=.35, w=300):
    out = [sh(RECT, 0, y + 40, w, CH - y - 40, color, op=op)]
    for cx, d in ((150, 70), (78, 40), (222, 40)):
        out.append(sh(CIRCLE, cx - d / 2, y + 44 - d * .7, d, d, color, op=op))
        out.append(sh(TRI, cx - 4, y + 44 - d * .7 - 12, 8, 14, color, op=op))
    for mx in (34, 266):
        out += [sh(RECT, mx - 5, y - 30, 10, 75, color, op=op), sh(TRI, mx - 7, y - 46, 14, 18, color, op=op), sh(CIRCLE, mx - 8, y - 32, 16, 10, color, op=op)]
    return out


def splash(seed, cx, cy, d, color):
    import random
    r = random.Random(seed)
    out = [sh(CIRCLE, cx - d / 2, cy - d / 2, d, d, color, op=.9)]
    for _ in range(9):
        a = r.uniform(0, 2 * math.pi); k = r.uniform(.45, .75); s = d * r.uniform(.12, .3)
        out.append(sh(CIRCLE, cx + math.cos(a) * d * k - s / 2, cy + math.sin(a) * d * k - s / 2, s, s, color, op=.85))
    return out


GOLD = "#f3d77a"
TRI_SAFF, TRI_GREEN, NAVY = "#ff9933", "#138808", "#0b2a7a"

REDESIGN = {
    # ---------------------------------------------------------------- Diwali
    "fs-diwali": card(
        lin(180, "#1d0b3f", "#4a0d3e"),
        lights(-6, ["#ffd54f", "#ff7043", "#ec407a", "#66bb6a", "#42a5f5"], sag=16, n=13),
        confetti(21, 26, (8, 30, 292, 260), [GOLD, "#ffffff", "#ffb74d"], kinds=("star", "dot"), size=(2.5, 6), avoid=[(24, 92, 276, 300)]),
        glow(150, 380, 260, "#ff9800", layers=3, op=.14),
        mandala(150, 392, 150, ["#ff7043", "#ffd54f", "#ec407a"], op=.9),
        st("🪔", 126, 50, 48),
        tx("Happy Diwali", 15, 98, 270, 64, V, 52, GOLD),
        divider(150, 170, 140, "#ffb74d"),
        msg("May the festival of lights fill your home with joy, peace and prosperity.", 180, "#f6e7ff", h=60),
        tx("— The Mehta Family", 20, 242, 260, 30, H, 19, GOLD),
        st("🪔", 20, 318, 44), st("🪔", 236, 318, 44),
    ),
    "fs-diwali-gold": card(
        rad(.5, .35, "#7a1020", "#3a0610"),
        frame(12, "#d4af37", CW, CH, sw=1.4, r=4, double=5), corners(12, "#d4af37", CW, CH, size=10),
        mandala(150, 84, 110, ["#d4af37", "#f3d77a", "#7a1020"], op=.85),
        st("🪔", 130, 64, 40),
        tx("Shubh Deepavali", 20, 150, 260, 56, V, 42, GOLD),
        divider(150, 214, 140, "#d4af37"),
        msg("May the divine light of Diwali bring peace, prosperity and happiness to you.", 224, "#f8e9d0", h=60, font=P, italic=True),
        tx("— The Agarwal Family", 20, 288, 260, 30, H, 18, GOLD),
        [st("🪔", 30 + i * 56, 322, 30) for i in range(5)],
    ),
    # ---------------------------------------------------------------- Christmas
    "fs-christmas": card(
        rad(.5, .3, "#c62828", "#6d0a0a"),
        confetti(22, 40, (6, 6, 294, 330), ["#ffffff"], kinds=("dot", "star"), size=(2, 6), op=.75, avoid=[(24, 112, 276, 306)]),
        hanging(40, 0, 40, "🔔", 28, "#f3d77a"), hanging(260, 0, 30, "⭐", 24, "#f3d77a"), hanging(222, 0, 56, "🎁", 24, "#f3d77a"), hanging(78, 0, 22, "❄️", 20, "#f3d77a"),
        glow(150, 74, 120, "#fff3c4", layers=2, op=.14),
        st("🎄", 112, 30, 76),
        tx("Merry Christmas", 10, 114, 280, 60, V, 42, "#ffffff"),
        divider(150, 182, 140, GOLD),
        msg("Wishing you warmth, joy and wonderful moments with the people you love.", 192, "#ffe9e9", h=60),
        tx("— The Fernandes Family", 20, 256, 260, 30, H, 18, GOLD),
        sh(CIRCLE, -40, 318, 170, 110, "#ffffff"), sh(CIRCLE, 100, 326, 150, 100, "#f1f4f8"), sh(CIRCLE, 200, 314, 160, 120, "#ffffff"),
        st("⛄", 30, 300, 46), st("🎁", 230, 312, 38), st("🎅", 128, 318, 40),
    ),
    "fs-christmas-photo": card(
        lin(180, "#eaf4ff", "#ffffff"),
        confetti(23, 34, (6, 6, 294, 370), ["#b3d4f5", "#d9e9fb"], kinds=("star", "dot"), size=(4, 9), avoid=[(20, 22, 280, 104), (68, 104, 232, 268), (20, 266, 280, 332)]),
        sh(RECT, 0, 0, CW, 8, "#c62828"), sh(RECT, 0, 8, CW, 3, "#2e7d32"),
        tx("Season's Greetings", 15, 22, 270, 54, V, 40, "#b71c1c"),
        eyebrow("from our home to yours", 76, "#2e7d32", size=9.5, ls=3),
        polaroid(80, 104, 140, 160, rot=-3),
        st("🎄", 12, 168, 64), st("🎁", 236, 210, 46), st("🔔", 226, 104, 36),
        tx("Merry Christmas & a Happy New Year", 30, 274, 240, 50, H, 18, "#2e7d32", lh=1.3),
        st("❄️", 24, 330, 30), st("⛄", 128, 326, 40), st("❄️", 246, 330, 30),
    ),
    # ---------------------------------------------------------------- New Year
    "fs-newyear": card(
        rad(.5, .2, "#1e2a78", "#070b2a"),
        rays(56, 64, 10, 34, 16, 2.4, "#ffd54f", op=.8), rays(250, 50, 8, 28, 14, 2.4, "#ff6fa5", op=.8), rays(262, 346, 6, 20, 12, 2.2, "#5be3d1", op=.7),
        rays(36, 350, 5, 18, 12, 2, "#ffd54f", op=.6),
        confetti(24, 40, (6, 6, 294, 370), [GOLD, "#ffffff", "#ff9ecf", "#8fb3ff"], kinds=("star", "dot"), size=(2, 5), avoid=[(24, 96, 276, 300)]),
        tx("HAPPY", 20, 98, 260, 34, B, 28, "#ffffff", ls=10),
        tx("New Year", 15, 128, 270, 62, V, 54, GOLD),
        tx("2027", 20, 186, 260, 56, B, 52, "#ffffff", ls=10),
        msg("New dreams, new hopes, new beginnings. Have a wonderful year!", 244, "#d6dcff", h=40, size=12.5),
        tx("— Team Paperjoy", 20, 290, 260, 28, H, 18, GOLD),
        st("🥂", 132, 322, 38),
    ),
    # ---------------------------------------------------------------- Lohri / Sankranti / Republic
    "fs-lohri": card(
        lin(180, "#1a1035", "#b23a0e"),
        confetti(25, 26, (10, 10, 290, 230), ["#ffd54f", "#ff8a65", "#ffffff"], kinds=("dot", "star"), size=(2, 5), avoid=[(24, 30, 276, 236)]),
        moon(252, 46, 40, "#fff3c4", "#1d1236"),
        tx("Happy Lohri", 15, 40, 270, 62, V, 52, "#ffcc80"),
        divider(150, 110, 130, "#ffb74d"),
        msg("Lohri di lakh lakh vadhaiyan! May the bonfire bring warmth, joy and a rich harvest to your home.", 120, "#fff1e0", h=78),
        tx("— The Gill Family", 20, 204, 260, 30, H, 19, "#ffcc80"),
        glow(150, 320, 190, "#ffb300", layers=3, op=.2),
        rays(150, 322, 40, 30, 16, 4, "#ffcc80", op=.4),
        st("🔥", 106, 264, 88),
        st("🌾", 22, 300, 52), st("🥁", 236, 304, 46), st("🍿", 74, 330, 30), st("🥜", 200, 330, 30),
    ),
    "fs-sankranti": card(
        lin(180, "#8fd3ff", "#fff3cf"),
        glow(254, 56, 120, "#ffd54f", layers=3, op=.25), rays(254, 56, 30, 20, 16, 4, "#ffb300", op=.6), sh(CIRCLE, 230, 32, 48, 48, "#ffca28"),
        kite(40, 34, 30, "#e53935", "#ffeb3b", rot=-10), kite(118, 70, 22, "#8e24aa", "#4fc3f7", rot=12), kite(196, 106, 18, "#43a047", "#ff7043"),
        sh(PILL, 54, 70, 1, 90, "#ffffff", op=.6, rot=-25),
        tx("Happy Makar\nSankranti", 20, 132, 260, 72, P, 28, "#0d47a1", weight=700, lh=1.12),
        tx("& Pongal", 20, 202, 260, 42, V, 32, "#e65100"),
        msg("May your life soar high like these kites, with sweetness like til-gud.", 248, "#4e342e", h=44, size=12.5),
        st("🌾", 18, 306, 54), st("🍯", 124, 314, 46), st("🎋", 232, 300, 56),
    ),
    "fs-republic": card(
        solid("#ffffff"),
        sh(PILL, -60, -40, 420, 80, TRI_SAFF, rot=-8), sh(PILL, -60, -64, 420, 80, "#ffb366", op=.6, rot=-8),
        sh(PILL, -60, 336, 420, 80, TRI_GREEN, rot=-8), sh(PILL, -60, 358, 420, 80, "#4caf50", op=.6, rot=-8),
        glow(150, 96, 90, "#90caf9", layers=2, op=.2), chakra(150, 96, 62, NAVY),
        tx("Happy\nRepublic Day", 20, 138, 260, 74, P, 30, NAVY, weight=700, lh=1.12),
        eyebrow("26 january", 214, "#e65100", size=11, ls=5),
        msg("Let us honour the Constitution and celebrate the spirit of our nation.", 234, "#37474f", h=44, size=12.5),
        tx("Jai Hind!", 20, 280, 260, 40, V, 32, TRI_GREEN),
    ),
    "fs-independence": card(
        lin(180, "#fff3e0", "#e8f5e9"),
        sh(RECT, 0, 0, CW, 14, TRI_SAFF), sh(RECT, 0, CH - 14, CW, 14, TRI_GREEN),
        kite(26, 38, 24, TRI_SAFF, TRI_GREEN, rot=-12), kite(250, 50, 20, TRI_GREEN, TRI_SAFF, rot=10),
        glow(150, 86, 100, "#bbdefb", layers=2, op=.25), chakra(150, 86, 66, NAVY),
        tx("Happy", 20, 126, 260, 40, V, 34, "#e65100"),
        tx("INDEPENDENCE DAY", 15, 162, 270, 36, B, 27, NAVY, ls=1),
        eyebrow("15 august", 200, TRI_GREEN, size=11, ls=5),
        msg("Freedom in our minds, faith in our words and pride in our hearts.", 222, "#37474f", h=44, size=12.5),
        tx("Vande Mataram", 20, 270, 260, 38, V, 30, TRI_GREEN),
        st("🇮🇳", 128, 312, 44),
    ),
    # ---------------------------------------------------------------- Love & family days
    "fs-valentine": card(
        lin(165, "#ff4f81", "#b0124a"),
        confetti(26, 20, (6, 6, 294, 370), ["#ffd1dc", "#ffffff"], kinds=("dot",), size=(3, 7), op=.6, avoid=[(24, 20, 276, 118), (76, 112, 224, 278), (24, 278, 276, 320)]),
        [st(e, x, y, s, rot=r) for e, x, y, s, r in (("💕", 18, 24, 30, -10), ("💖", 252, 30, 30, 12), ("💗", 24, 330, 26, 0), ("💘", 236, 322, 40, 0), ("❤️", 136, 334, 28, 0), ("💞", 26, 180, 30, 0))],
        tx("Be My", 20, 16, 260, 42, V, 34, "#ffe3ea"),
        tx("Valentine", 15, 58, 270, 60, V, 54, "#ffffff"),
        polaroid(82, 118, 136, 156, rot=3),
        tx("You make every day feel special.", 40, 278, 220, 50, H, 17, "#fff0f4", lh=1.3),
    ),
    "fs-mothers-day": card(
        lin(170, "#fff4ee", "#ffdfe6"),
        blob(0, 0, 160, "#ffd0dc", .6), blob(300, 375, 180, "#ffe1cc", .7),
        st("🌸", 8, 8, 52), st("🌷", 50, 2, 34, rot=20), st("🌼", 254, 14, 34), st("🌸", 236, 324, 48), st("🌷", 12, 330, 38),
        tx("Happy", 20, 24, 260, 38, V, 30, "#c2185b"),
        tx("Mother's Day", 15, 56, 270, 56, V, 44, "#ad1457"),
        round_photo(150, 176, 112, "#ffffff", 5, halo="#f48fb1"),
        st("💗", 196, 116, 34),
        msg("Thank you for your endless love, Maa.", 248, "#6d3b4a", h=44, size=15, font=H),
        tx("— Your loving child", 20, 292, 260, 28, V, 22, "#ad1457"),
    ),
    "fs-fathers-day": card(
        lin(180, "#0f2547", "#1d3f72"),
        sh(RECT, 0, 0, CW, 6, "#f3b341"),
        confetti(27, 18, (8, 10, 292, 370), ["#f3b341", "#ffffff"], kinds=("star",), size=(3, 6), op=.7, avoid=[(24, 20, 276, 270), (24, 270, 276, 336)]),
        eyebrow("happy", 24, "#f3b341", size=13, ls=10, h=20),
        tx("Father's Day", 15, 42, 270, 60, V, 48, "#ffffff"),
        sh(RECT, 88, 110, 124, 124, "#f3b341", r=10, rot=4),
        sh(RECT, 92, 114, 116, 116, "#ffffff", r=8),
        ph(98, 120, 104, 104, r=6),
        st("👑", 182, 92, 38, rot=16),
        msg("To my first hero and forever friend.", 244, "#d9e4f5", h=40, size=14, font=P, italic=True),
        tx("Love you, Papa!", 20, 288, 260, 34, H, 22, "#f3b341"),
        st("👔", 22, 324, 36), st("⭐", 140, 334, 22), st("🏆", 242, 324, 36),
    ),
    "fs-rakhi": card(
        lin(180, "#fff3e0", "#ffd8cc"),
        sh(RECT, 0, 34, CW, 3.5, "#d32f2f"), sh(RECT, 0, 38, CW, 1.5, "#ffb300"),
        mandala(150, 38, 62, ["#ff9800", "#d32f2f", "#ffd54f"]),
        st("🌺", 22, 22, 32), st("🌼", 248, 22, 30),
        tx("Happy", 20, 76, 260, 36, V, 30, "#c62828"),
        tx("Raksha Bandhan", 15, 104, 270, 52, V, 42, "#b71c1c"),
        polaroid(92, 160, 116, 120, rot=-3, bottom=18),
        st("🎁", 20, 196, 44), st("🍬", 238, 206, 38),
        msg("A thread of love, a promise for life.", 284, "#8a2a1a", h=26, size=16, font=H, x=20, w=260),
        tx("To the best brother in the world!", 20, 312, 260, 22, size=12.5, color="#b71c1c", weight=700),
        st("💛", 138, 340, 24),
    ),
    "fs-bhai-dooj": card(
        lin(170, "#fff8e1", "#ffd6c2"),
        mandala(300, 375, 170, ["#ff9800", "#e91e63", "#ffd54f"], op=.35), mandala(0, 0, 130, ["#ff9800", "#e91e63", "#ffd54f"], op=.35),
        tx("Happy", 20, 22, 260, 38, V, 30, "#d84315"),
        tx("Bhai Dooj", 15, 52, 270, 60, V, 50, "#c2185b"),
        sh(CIRCLE, 74, 116, 152, 152, "#f3c55a"), sh(CIRCLE, 80, 122, 140, 140, "#ffe9a8"),
        ph(90, 132, 120, 120, r=60),
        st("🪔", 58, 228, 38), st("🍬", 206, 230, 36), st("🌼", 214, 112, 32),
        msg("For the brother who is always there for me.", 274, "#6d3b20", h=42, size=13, x=22, w=256),
        tx("Love you, Bhaiya!", 20, 316, 260, 32, H, 22, "#c2185b"),
    ),
    "fs-karwa-chauth": card(
        lin(180, "#2a0a2f", "#7b0f2a"),
        confetti(28, 30, (6, 6, 294, 370), ["#fff3c4", "#ffffff"], kinds=("star", "dot"), size=(2, 5), avoid=[(52, 20, 248, 210), (24, 208, 276, 330)]),
        glow(150, 112, 210, "#fff3c4", layers=3, op=.12),
        dots(150, 112, 92, 36, 4, "#f3d77a"),
        sh(CIRCLE, 64, 26, 172, 172, None, stroke="#f3d77a", sw=2),
        sh(CIRCLE, 74, 36, 152, 152, "#fff6d5"),
        ph(84, 46, 132, 132, r=66),
        tx("Happy", 20, 210, 260, 34, V, 28, "#ffd8a8"),
        tx("Karwa Chauth", 15, 238, 270, 52, V, 42, "#f3d77a"),
        msg("May the moon light up your life with love and togetherness forever.", 290, "#ffe6ef", h=42, size=12.5),
        st("🪔", 20, 326, 36), st("🪔", 244, 326, 36),
    ),
    "fs-womens-day": card(
        lin(160, "#f3e5ff", "#ffd9ec"),
        mandala(0, 0, 150, ["#ce93d8", "#f48fb1", "#ffffff"], op=.55), mandala(300, 375, 170, ["#ce93d8", "#f48fb1", "#ffffff"], op=.55),
        st("💐", 118, 34, 64),
        eyebrow("8 march · celebrating you", 104, "#8e24aa", size=9.5, ls=3),
        tx("Happy\nWomen's Day", 20, 122, 260, 76, P, 30, "#6a1b9a", weight=700, lh=1.12),
        msg("To every woman who inspires, leads and cares — thank you.", 204, "#5b3a68", h=44, size=13),
        panel(40, 260, 220, 44, "#ffffff", op=.85, r=22, stroke="#ce93d8"),
        tx("Strong. Kind. Unstoppable.", 46, 267, 208, 30, H, 15, "#8e24aa"),
        st("🌷", 26, 318, 34), st("💜", 136, 326, 28), st("🌸", 244, 318, 34),
    ),
    "fs-childrens-day": card(
        solid("#fffdf5"),
        [sh(RECT, -20 + i * 46, -10, 34, 60, c, r=4, rot=-20) for i, c in enumerate(["#ff5252", "#ffb300", "#66bb6a", "#29b6f6", "#ab47bc", "#ff7043", "#26c6da", "#ffd54f"])],
        sh(RECT, 0, 40, CW, 18, "#fffdf5", rot=-3),
        confetti(29, 18, (8, 60, 292, 370), ["#ff5252", "#ffb300", "#66bb6a", "#29b6f6", "#ab47bc"], size=(4, 8), avoid=[(24, 58, 276, 140), (78, 132, 222, 270), (24, 268, 276, 326)]),
        tx("Happy", 20, 56, 260, 40, H, 26, "#ff5252"),
        tx("Children's Day", 15, 90, 270, 48, B, 38, "#3949ab"),
        round_photo(150, 202, 118, "#ffb300", 5),
        kite(38, 154, 24, "#ff5252", "#29b6f6", rot=-14), st("🎈", 232, 150, 44), st("✏️", 24, 230, 36, rot=-20), st("🧸", 236, 214, 40),
        msg("Keep smiling, keep dreaming, keep shining!", 274, "#5d4037", h=50, size=16, font=H),
        st("🌈", 20, 326, 36), st("⭐", 140, 334, 24), st("🎨", 244, 326, 36),
    ),
    "fs-teachers-day": card(
        solid("#7a4a22"),
        sh(RECT, 10, 10, 280, 355, "#2b4a3a", r=4), sh(RECT, 10, 10, 280, 355, None, r=4, stroke="#5a3418", sw=2),
        confetti(30, 30, (16, 16, 284, 348), ["#ffffff"], kinds=("dot",), size=(1.5, 3.5), op=.12),
        tx("A B C", 22, 22, 80, 20, H, 14, "#ffffff", op=None) if False else tx("A B C", 22, 22, 80, 20, H, 14, "#cfe3d7"),
        tx("2 + 2 = 4", 196, 22, 84, 20, H, 13, "#cfe3d7"),
        st("📚", 30, 46, 40), st("🍎", 232, 46, 38),
        tx("Happy", 20, 92, 260, 40, H, 30, "#ffffff"),
        tx("Teachers' Day", 15, 130, 270, 52, H, 38, "#ffe082"),
        divider(150, 192, 120, "#cfe3d7"),
        msg("Thank you for teaching us not just lessons, but life.", 202, "#f1f7f3", h=48, size=15, font=H),
        tx("— Your student", 20, 258, 260, 30, H, 19, "#ffe082"),
        sh(RECT, 10, 330, 280, 10, "#7a4a22"),
        sh(RECT, 40, 323, 34, 6, "#ffffff", r=2), sh(RECT, 84, 324, 26, 5, "#ffe082", r=2), sh(RECT, 120, 324, 22, 5, "#f48fb1", r=2),
        st("✏️", 236, 290, 34, rot=0), st("🌟", 24, 286, 28),
    ),
    # ---------------------------------------------------------------- Islamic
    "fs-eid": card(
        rad(.5, .3, "#0e6b55", "#04261f"),
        sh(PILL, 40, 70, 220, 520, None, stroke="#d4af37", sw=1.6, op=.9), sh(PILL, 48, 78, 204, 504, None, stroke="#d4af37", sw=.8, op=.6),
        hanging(28, 0, 64, "🏮", 30, "#d4af37"), hanging(272, 0, 50, "🏮", 30, "#d4af37"), hanging(64, 0, 30, "⭐", 18, "#d4af37"), hanging(236, 0, 24, "⭐", 18, "#d4af37"),
        confetti(31, 22, (6, 6, 294, 370), [GOLD], kinds=("star",), size=(2.5, 5), avoid=[(30, 60, 270, 340)]),
        moon(150, 120, 60, GOLD, "#0d5f4c"), sh(STAR, 160, 106, 14, 14, GOLD),
        tx("Eid Mubarak", 50, 162, 200, 56, V, 40, GOLD),
        divider(150, 226, 120, "#d4af37"),
        msg("May this Eid bring peace, happiness and prosperity to you and your family.", 236, "#e3f3ec", h=60, size=12.5, x=56, w=188),
        tx("— With love, the Khan Family", 40, 300, 220, 26, H, 14, GOLD),
    ),
    "fs-eid-adha": card(
        lin(180, "#fff4dc", "#f0d4a0"),
        mosque(318, "#9c6b2f", op=.3),
        glow(150, 62, 110, "#ffe082", layers=2, op=.3), moon(150, 62, 56, "#c9902a", "#fbeccc"), sh(STAR, 160, 48, 14, 14, "#c9902a"),
        hanging(40, 0, 50, "🏮", 26, "#b07b2c"), hanging(260, 0, 40, "🏮", 26, "#b07b2c"),
        tx("Eid al-Adha", 20, 102, 260, 58, V, 46, "#6d4416"),
        tx("MUBARAK", 20, 158, 260, 30, B, 22, "#b07b2c", ls=9),
        divider(150, 198, 120, "#b07b2c"),
        msg("May Allah accept your sacrifices and bless your home with joy and peace.", 208, "#5b3a12", h=60, size=12.5),
        tx("— The Qureshi Family", 20, 270, 260, 28, H, 17, "#6d4416"),
    ),
    # ---------------------------------------------------------------- Hindu festivals
    "fs-holi": card(
        solid("#ffffff"),
        splash(1, 30, 30, 120, "#ff4fa0"), splash(2, 282, 46, 110, "#ffd23f"), splash(3, 20, 350, 130, "#3ddc97"), splash(4, 290, 330, 130, "#5c7cfa"),
        splash(5, 250, 190, 60, "#ff8a3d"), splash(6, 40, 200, 52, "#b15cff"),
        sh(CIRCLE, 40, 76, 220, 220, "#ffffff", op=.9),
        tx("Happy", 20, 86, 260, 40, V, 34, "#e91e63"),
        tx("HOLI", 20, 128, 260, 90, B, 86, "#7b2cbf", ls=6),
        msg("May your life be as colourful as the festival!", 216, "#4a3a5a", h=44, size=14, font=H, x=60, w=180),
        st("🎨", 128, 268, 44), st("💦", 62, 252, 30), st("💦", 210, 252, 30),
    ),
    "fs-ugadi": card(
        lin(180, "#fffbe8", "#ffe7a3"),
        toran(0),
        mandala(150, 400, 160, ["#ff9800", "#e53935", "#43a047"], op=.75),
        st("🏺", 124, 46, 52),
        tx("Happy Gudi Padwa", 15, 100, 270, 40, P, 27, "#8d1c1c", weight=700),
        tx("& Ugadi", 20, 138, 260, 44, V, 34, "#e65100"),
        divider(150, 190, 120, "#e65100"),
        msg("May the new year bring new hopes, good health and prosperity.", 200, "#5d3a12", h=44, size=13),
        tx("— The Patil Family", 20, 250, 260, 28, H, 18, "#8d1c1c"),
        st("🥭", 16, 290, 40), st("🌼", 252, 292, 36),
    ),
    "fs-janmashtami": card(
        lin(170, "#0c3a7a", "#0a5c5a"),
        hanging(38, 0, 62, "🏺", 36, "#d4af37"), hanging(262, 0, 44, "🏺", 36, "#d4af37"), garland(38, 0, 4, 9, ["#ff9800", "#ffd54f"]), garland(262, 0, 3, 9, ["#ff9800", "#ffd54f"]),
        dots(150, 70, 66, 36, 3.5, GOLD), dots(150, 70, 76, 44, 2.5, GOLD, op=.6),
        confetti(32, 22, (6, 6, 294, 370), [GOLD, "#ffffff"], kinds=("star", "dot"), size=(2, 5), avoid=[(30, 150, 270, 320), (0, 30, 110, 140), (190, 30, 300, 140)]),
        glow(150, 70, 110, "#ffe082", layers=2, op=.18),
        st("🦚", 116, 32, 68),
        tx("Happy", 20, 150, 260, 40, V, 32, "#ffe3a3"),
        tx("Janmashtami", 15, 184, 270, 58, V, 48, GOLD),
        msg("May Lord Krishna fill your life with love, joy and sweet melodies.", 244, "#e0f2f1", h=44, size=12.5),
        eyebrow("jai shri krishna", 296, GOLD, size=11, ls=5),
        st("🌼", 24, 320, 32), st("🧈", 132, 318, 36), st("🌼", 244, 320, 32),
    ),
    "fs-ganesh": card(
        rad(.5, .3, "#ffb347", "#e8590c"),
        [garland(x, 0, n, 12, ["#ff6f00", "#ffd54f"]) for x, n in ((14, 7), (40, 4), (260, 4), (286, 7))],
        sh(RECT, 0, 0, CW, 6, "#b71c1c"),
        mandala(150, 96, 120, ["#ffe082", "#ff6f00", "#fff3e0"], op=.75),
        st("🪔", 130, 76, 40),
        tx("Ganpati Bappa Morya!", 15, 164, 270, 46, V, 32, "#fff8e1"),
        tx("Happy Ganesh Chaturthi", 20, 208, 260, 26, B, 19, "#5d1a00", ls=2),
        msg("May Lord Ganesha remove all obstacles and bless you with wisdom and success.", 240, "#fff3e0", h=60, size=12.5),
        st("🌺", 22, 318, 36), st("🥟", 132, 316, 36), st("🌼", 242, 318, 36),
    ),
    "fs-onam": card(
        lin(180, "#fffdf3", "#fff1c9"),
        mandala(150, 78, 150, ["#ff9800", "#ffd600", "#d32f2f"]),
        dots(150, 78, 90, 44, 6, "#8e24aa"), dots(150, 78, 100, 48, 5, "#ffffff"),
        tx("Happy Onam", 15, 170, 270, 62, V, 52, "#b8860b"),
        msg("May this Onam bring prosperity, happiness and good health to your family.", 232, "#5d4a1a", h=58, size=12.5),
        tx("— The Nair Family", 20, 290, 260, 28, H, 18, "#8d6e1d"),
        sh(RECT, 0, 334, CW, 41, "#ffffff"), sh(RECT, 0, 338, CW, 5, "#d4af37"), sh(RECT, 0, 347, CW, 2, "#d4af37"),
        st("🌴", 14, 300, 46), st("🛶", 128, 342, 38), st("🌴", 242, 300, 46),
    ),
    "fs-dussehra": card(
        lin(180, "#3e0a12", "#c2410c"),
        glow(150, 300, 260, "#ffb300", layers=3, op=.16), rays(150, 300, 70, 70, 20, 4, "#ffcc80", op=.25),
        sh(RECT, 0, 0, CW, 4, "#ffb300"),
        [st("🌼", 6 + i * 36, -6, 22) for i in range(9)],
        st("🏹", 112, 40, 76),
        tx("Happy Dussehra", 15, 120, 270, 60, V, 46, GOLD),
        divider(150, 186, 130, "#ffb74d"),
        msg("May the victory of good over evil inspire you always.", 196, "#ffe9d6", h=44, size=13),
        tx("— The Sharma Family", 20, 246, 260, 30, H, 19, GOLD),
        st("🔥", 24, 300, 48), st("🪔", 134, 316, 34), st("🔥", 228, 300, 48),
    ),
    "fs-chhath": card(
        lin(180, "#ff8a3d", "#ffd08a"),
        sh(RECT, 0, 238, CW, 137, "#2b6cb0"), sh(RECT, 0, 238, CW, 137, "#1e3a8a", op=.35),
        glow(150, 238, 200, "#ffe082", layers=3, op=.25), sh(CIRCLE, 100, 188, 100, 100, "#ffca28"), sh(RECT, 0, 238, CW, 137, "#2b6cb0", op=.9),
        [sh(PILL, x, y, w, 2.4, "#ffe082", op=.6) for x, y, w in ((110, 248, 80), (124, 258, 52), (90, 270, 40), (170, 270, 40), (134, 282, 32))],
        [sh(PILL, x, y, w, 1.6, "#ffffff", op=.35) for x, y, w in ((20, 300, 60), (220, 296, 60), (60, 330, 50), (200, 334, 70))],
        tx("Happy Chhath Puja", 10, 30, 280, 44, P, 25, "#5a1a00", weight=700),
        divider(150, 84, 120, "#7a2e00"),
        msg("May Chhathi Maiya bless you with health and happiness.", 94, "#4e1c00", h=44, size=14, font=P, italic=True),
        st("🧺", 22, 138, 46), st("🍌", 238, 140, 42),
        [st("🪔", x, 304, 26) for x in (40, 96, 152, 208)],
    ),
    "fs-shivratri": card(
        lin(180, "#0b1033", "#1f2d6e"),
        confetti(33, 40, (6, 6, 294, 300), ["#ffffff", "#bcd0ff"], kinds=("dot", "star"), size=(1.5, 4.5), op=.8, avoid=[(24, 40, 276, 300)]),
        moon(244, 52, 50, "#fff3c4", "#0e1438"),
        sh(TRI, -40, 290, 220, 110, "#141c4a"), sh(TRI, 120, 276, 240, 124, "#18225a"), sh(TRI, 60, 310, 180, 90, "#0f1640"),
        sh(TRI, 59, 290, 22, 11, "#e8eefc", op=.7), sh(TRI, 228, 276, 24, 12, "#e8eefc", op=.6),
        glow(150, 76, 100, "#8fb3ff", layers=2, op=.2), st("🔱", 116, 42, 68),
        tx("ॐ नमः शिवाय", 20, 116, 260, 32, size=22, color="#ffd27a", weight=700),
        tx("Happy\nMaha Shivratri", 20, 150, 260, 80, V, 34, "#ffffff", lh=1.05),
        msg("May Lord Shiva bless you with strength, peace and wisdom.", 228, "#d4ddff", h=44, size=12.5),
        eyebrow("har har mahadev", 330, "#ffd27a", size=11, ls=5),
    ),
}
