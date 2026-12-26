"""
Festival, New Year and occasion designs with real pictures (December 2026). Each one replaces the older design of the
same template: the words, fonts and keyed fields are taken over from that design, and the version goes up by one so
phones offer "Update".

The pictures are our own 3D renders: tools/art/party.cpp (scenes in festival_scenes.inc), saved in tools/pictures as
<template id>.webp. To change a design here after it is published, raise its version.
"""
import copy

import dsl
from dsl import *
from deco import *
from more_templates import at, design

SIZE = {"Card": 375, "Invite": 420, "Poster": 424}
GOLD, FRAME_SHADOW = "#f3d77a", "#000000"
FESTIVALS = {}  # id: recipe


def fest(id_, version, bg, description, *tags, under=(), over=(), text=None, h=None):
    """
    under: pieces below the picture (photo spots); over: pieces between the picture and the words (panels, lines).
    text: changes to the older design's words by their order, for example {2: dict(y=286, size=14)}.
    """
    FESTIVALS[id_] = dict(version=version, bg=bg, description=description, tags=list(tags), under=under, over=over, text=text or {}, h=h)


def line(y, color, w=130, cx=150):
    return lambda: divider(cx, y, w, color)


def glass(x, y, w, h, fill, op, stroke=None, r=16):
    return lambda: panel(x, y, w, h, fill, op=op, r=r, stroke=stroke)


def pill(x, y, w, h, fill, stroke=None):
    return lambda: sh(PILL, x, y, w, h, fill, stroke=stroke, sw=1.2)


def photo(x, y, w, h, **k):
    return lambda: polaroid(x, y, w, h, **k)


def circle_photo(cx, cy, d, ring_color, ring_w=5):
    return lambda: round_photo(cx, cy, d, ring_color, ring_w)


# ---- Diwali and Navratri
fest("fs-diwali", 4, lin(180, "#3a0f4a", "#7a1f3a"), "Glowing 3D diyas, paper lanterns, marigolds and golden fireworks.", "lanterns", "3d", over=[line(170, "#ffb74d", 140)])
fest("fs-diwali-gold", 3, lin(180, "#1c0f0a", "#4a2410"), "A golden diya inside a marigold wreath, with a row of glowing lamps.", "marigold", "3d", over=[line(216, "#d4af37")],
     text={0: dict(y=158), 1: dict(x=20, y=229, w=260, h=44, size=12.5), 2: dict(y=282)})
fest("inv-diwali-puja", 3, lin(180, "#4a0e1a", "#7d2413"), "A golden kalash, a mango-leaf toran, a lotus and glowing diyas.", "kalash", "3d", over=[line(252, "#d4af37")])
fest("po-diwali-sale", 4, lin(180, "#ffd45a", "#ff9a3c"), "A big 3D offer seal with lanterns, shopping bags, gifts and diyas.", "gifts", "3d", over=[pill(40, 364, 220, 28, "#7a1c00")],
     text={0: dict(color="#b3160c"), 1: dict(color="#7a1c00"), 2: dict(y=174), 3: dict(y=188, size=52, h=66), 4: dict(y=248), 5: dict(y=308, color="#7a1c00", weight=700), 6: dict(y=335, color="#7a1c00")})
fest("inv-garba", 4, lin(180, "#3b0d4f", "#7d1a4a"), "Dandiya sticks, a dhol, a glowing garbo and party lights.", "dandiya", "3d",
     over=[glass(30, 231, 240, 92, "#000000", .28, "#ffd54f"), pill(40, 334, 220, 26, "#ffd54f")],
     text={3: dict(y=238), 4: dict(y=262), 5: dict(y=286), 6: dict(y=334)})
fest("fs-dussehra", 3, lin(180, "#4a0d12", "#8f2414"), "A golden bow and arrow with marigold garlands and diyas.", "bow", "3d", over=[line(188, "#ffb74d")], text={0: dict(y=125)})

# ---- Holi
HOLI = lin(180, "#ffffff", "#fff6e8")
fest("fs-holi", 4, HOLI, "Clouds of colour, gulal bowls and pichkaris.", "gulal", "3d")
fest("po-holi", 4, HOLI, "Clouds of colour, gulal bowls and pichkaris around your event details.", "gulal", "3d", over=[glass(40, 200, 220, 84, "#ffffff", .92, "#f1d1ff")])
fest("inv-holi-party", 5, HOLI, "Clouds of colour, gulal bowls and pichkaris around your party details.", "gulal", "3d",
     over=[glass(40, 166, 220, 132, "#ffffff", .92, "#f1d1ff"), pill(60, 314, 180, 26, "#7b2cbf")], text={1: dict(size=44)})

# ---- Christmas
fest("fs-christmas", 4, lin(180, "#a81226", "#6d0a1a"), "A 3D snowman, a Christmas tree, gifts and a golden star.", "snowman", "tree", "3d", over=[line(182, GOLD)])
fest("fs-christmas-photo", 3, lin(180, "#e4f2fc", "#bcdcf2"), "Your photo between golden bells, a Christmas tree and a snowman.", "snowman", "tree", "3d",
     under=[photo(80, 104, 140, 160, bottom=22)], text={0: dict(y=25), 2: dict(x=70, y=274, w=156, h=48, size=16.5)})
fest("inv-christmas-party", 4, lin(180, "#0a3a28", "#115238"), "A Santa hat, bells, a snowman and gifts in the snow.", "santa", "3d",
     over=[glass(30, 192, 240, 96, "#ffffff", .1, GOLD)], text={0: dict(y=110), 1: dict(y=164)})

# ---- New Year
fest("fs-newyear", 3, lin(180, "#0b1033", "#1f2a6b"), "Bright fireworks with navy and gold balloons.", "fireworks", "balloons", "3d", text={0: dict(y=101)})
fest("ny-rangoli", 3, lin(170, "#fff5ea", "#ffe6ee"), "2027 with a flower rangoli for the zero.", "flowers", "3d")
fest("ny-sunrise", 3, lin(180, "#ffe3c4", "#ffc4a8"), "The sun rises over the sea as the zero of 2027.", "sea", "3d",
     over=[glass(56, 268, 188, 88, "#0b4256", .72, None, 14)], text={4: dict(x=62, y=274, w=176, h=52, size=12), 5: dict(x=62, y=326, w=176, h=26)})
fest("ny-emerald", 3, lin(170, "#06281e", "#0c4634"), "Golden leaves and pearls on deep green.", "leaves", "3d", over=[line(234, "#c9a24a")],
     text={0: dict(y=110), 1: dict(y=130), 2: dict(y=244), 3: dict(y=286)})
fest("ny-fairy-lights", 2, lin(180, "#1c0d3a", "#4a1c5e"), "2027 written in glowing light bulbs.", "bulbs", "3d")
fest("ny-deco", 3, lin(170, "#231347", "#3a1f66"), "Glossy art deco rings in gold, coral and violet.", "gold", "3d")
fest("ny-photo", 3, lin(180, "#fff7ea", "#ffeacc"), "Your photo of the year with 3D balloons and foil stars.", "balloons", "3d", under=[photo(68, 118, 164, 174, pad=9, bottom=34)])
fest("ny-midnight", 2, lin(180, "#4a0a14", "#7a121f"), "A golden clock about to strike twelve, with balloons and streamers.", "balloons", "3d")
fest("ny-loading", 4, lin(170, "#ffd3dd", "#e3d2ff"), "A glossy 3D pop-up: the new year is 99% loaded.", "3d",
     text={1: dict(x=100, y=84, w=146), 5: dict(y=277)})
fest("inv-ny-party", 3, lin(180, "#0a0f33", "#3a2070"), "Fireworks over a glowing city, with two glasses of champagne.", "champagne", "3d",
     over=[glass(40, 272, 220, 74, "#ffffff", .1, GOLD), pill(75, 391, 150, 23, GOLD)])
fest("po-newyear-sale", 4, lin(170, "#2a1266", "#5a1f8a"), "Fireworks, balloons, shopping bags and gifts around your offer.", "gifts", "3d",
     over=[pill(50, 228, 200, 52, "#ffc94d")], text={0: dict(y=116), 1: dict(y=152), 2: dict(y=230), 3: dict(y=288), 4: dict(y=324), 5: dict(y=348)})
fest("po-ny-business", 2, lin(170, "#fffaf0", "#fff1da"), "Smooth 3D arcs in gold, navy and coral for your business.", "3d")

# ---- National days
FLAG_BG = lin(180, "#fffaf2", "#f4fbf2")
fest("fs-republic", 3, FLAG_BG, "The Ashoka Chakra, silk ribbons, two flags and marigolds.", "chakra", "3d")
fest("fs-independence", 4, lin(180, "#e6f5ff", "#fffdf6"), "The flag flying high with tricolour balloons and marigolds.", "balloons", "3d")
fest("po-independence", 3, lin(180, "#eef8ff", "#fffdf6"), "The Ashoka Chakra, tricolour balloons and flags for your event.", "chakra", "balloons", "3d",
     over=[glass(46, 244, 208, 74, "#ffffff", .92, "#ffcc80")], text={3: dict(y=252), 4: dict(y=276), 5: dict(y=295), 6: dict(y=356, color="#138808")})

# ---- Hindu festivals and family days
fest("fs-lohri", 3, lin(180, "#1d1140", "#6a2414"), "A crackling bonfire with a dhol, popcorn and sugarcane.", "popcorn", "3d", over=[line(110, "#ffb74d")])
fest("fs-sankranti", 3, lin(180, "#8fd3f7", "#e8f8ff"), "Bright kites, a smiling sky, til ladoos and Pongal pots.", "pongal", "3d", text={2: dict(x=44, w=212)})
fest("fs-shivratri", 4, lin(180, "#0c1440", "#2c3f8c"), "A golden trishul and damru above snowy Kailash.", "kailash", "3d", text={3: dict(y=277)})
fest("fs-ugadi", 4, lin(180, "#fff6d8", "#ffe39a"), "A decorated gudi, a kalash, a toran, mangoes and marigold rangoli.", "mango", "kalash", "3d", over=[line(191, "#e08a2a")])
fest("fs-rakhi", 4, lin(180, "#ffeedd", "#ffd3c4"), "A jewelled rakhi above your photo, with ladoos and a gift.", "sweets", "3d", under=[photo(92, 160, 116, 120, bottom=18)], text={0: dict(y=71)})
fest("fs-janmashtami", 4, lin(180, "#062a4a", "#0e6a80"), "A pot of butter, a flute, peacock feathers and marigolds.", "peacock", "3d", text={2: dict(y=241), 3: dict(y=284)})
SWEET = dict(color="#b3160c"), dict(color="#7a2a00")
fest("fs-ganesh", 3, lin(180, "#ffe9b8", "#ffb870"), "A plate of modaks in a flower ring, with hibiscus, a toran and diyas.", "flowers", "3d",
     text={0: dict(y=166, **SWEET[0]), 1: dict(y=210, **SWEET[1]), 2: dict(y=241, color="#5d2a08")})
fest("po-ganesh-status", 4, lin(180, "#ffe9b8", "#ffb870"), "A plate of modaks in a flower ring, for your status.", "flowers", "3d",
     text={0: dict(y=148, **SWEET[0]), 1: dict(y=192, **SWEET[1]), 2: dict(y=224, color="#8a1c0a")})
fest("fs-onam", 4, lin(180, "#fff8dc", "#ffeba8"), "A flower pookalam above a snake boat and palm trees.", "boat", "3d",
     text={0: dict(y=164), 1: dict(x=22, y=226, w=256, h=40, size=12), 2: dict(y=266)})
fest("fs-karwa-chauth", 4, lin(180, "#3a0a1e", "#7a1430"), "Your photo inside a decorated sieve, under a full moon.", "sieve", "3d", under=[lambda: ph(82, 44, 136, 136, r=68)])
fest("fs-bhai-dooj", 5, lin(180, "#fff0da", "#ffd9b0"), "A puja thali, a gift and marigolds around your photo.", "marigold", "3d", under=[circle_photo(150, 192, 120, "#f3c55a", 6)],
     text={2: dict(y=276), 3: dict(y=314)})
fest("fs-chhath", 3, lin(180, "#ffb066", "#ffdca0"), "Sunrise over the river, floating diyas and a basket of fruit.", "river", "3d")

# ---- Eid
EID = lin(180, "#052e24", "#0d5a44")
fest("fs-eid", 3, EID, "Golden lanterns, a crescent moon and a glowing mosque.", "mosque", "3d", over=[line(222, "#d4af37", 120)], text={0: dict(y=156), 1: dict(y=232), 2: dict(y=294)})
fest("po-eid-wishes", 3, EID, "Golden lanterns and a crescent moon, for your status.", "mosque", "3d")
fest("fs-eid-adha", 3, lin(180, "#fdf3dc", "#f7dfb0"), "A golden crescent, lanterns, palm trees and a mosque in the desert.", "mosque", "palm", "3d", over=[line(198, "#c9953a")])

# ---- Special days
fest("fs-valentine", 3, lin(180, "#ffe9ee", "#ffc3d0"), "Foil hearts, red roses and a love letter around your photo.", "roses", "3d", under=[photo(82, 118, 136, 156, bottom=22)],
     text={0: dict(color="#d6336c"), 1: dict(color="#b3123f"), 2: dict(x=62, w=176, y=278, color="#8e1a3d")})
fest("fs-womens-day", 4, lin(170, "#f4e6ff", "#ffe3f0"), "A garden of 3D tulips and roses with a violet heart.", "tulips", "3d", text={2: dict(y=199), 3: dict(x=30, y=244, w=240, h=22)})
fest("fs-mothers-day", 4, lin(170, "#fff4f1", "#ffdcdc"), "Roses, daisies and tulips around your photo with Maa.", "roses", "3d", under=[circle_photo(150, 176, 112, "#ffffff", 5)], text={2: dict(x=60, y=252, w=180, h=40)})
fest("fs-fathers-day", 4, lin(180, "#0f2547", "#1c4478"), "A golden trophy, a tie, a crown and gifts for Papa.", "trophy", "crown", "3d",
     under=[lambda: sh(RECT, 88, 110, 124, 124, "#f3b341", r=12), lambda: sh(RECT, 92, 114, 116, 116, "#ffffff", r=9), lambda: ph(98, 120, 104, 104, r=6)])
fest("fs-teachers-day", 3, lin(180, "#1f5a46", "#174536"), "A chalkboard with books, an apple and bright pencils.", "books", "3d", over=[line(192, "#cfe3d7")])
fest("fs-childrens-day", 3, lin(180, "#e6f6ff", "#fff6d9"), "A cuddly teddy, balloons, a kite and a rainbow around your photo.", "teddy", "rainbow", "3d", under=[circle_photo(150, 202, 118, "#ffb300", 5)],
     text={2: dict(x=50, y=275, w=200, h=42, size=14.5)})


def flat_list(parts):
    out = []
    for p in parts:
        p = p() if callable(p) else p
        out += p if isinstance(p, list) else [p]
    return out


def build(id_, recipe, old, number):
    at(number)
    w, h = old["w"], old["h"]
    els = flat_list(recipe["under"]) + [pic(f"{id_}.webp", 0, 0, w, h)] + flat_list(recipe["over"])
    words = [e for e in old["els"] if e["t"] == "text"]
    assert all(i < len(words) for i in recipe["text"]), f"{id_}: there is no such line of text"
    for i, e in enumerate(words):
        e = copy.deepcopy(e)
        e["id"] = dsl._id()
        for k, v in recipe["text"].get(i, {}).items():
            e[k] = c(v) if k == "color" else v
        els.append(e)
    return design(w, h, recipe["bg"], els)


def apply(templates):
    by_id = {t["id"]: t for t in templates}
    for n, (id_, r) in enumerate(FESTIVALS.items()):
        t = by_id[id_]
        assert r["version"] == t["version"] + 1, f"{id_}: the picture design needs version {t['version'] + 1}"
        spots = lambda d: sum(e["t"] == "image" and not e.get("src") for e in d["els"])
        new = build(id_, r, t["design"], 8000 + 100 * n)
        assert spots(new) == spots(t["design"]), f"{id_}: the photo spot is missing"
        t["version"], t["design"], t["description"] = r["version"], new, r["description"]
        t["tags"] = t["tags"] + [g for g in r["tags"] if g not in t["tags"]]
