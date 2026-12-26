"""
Birthday designs with real pictures (December 2026). Each one replaces the older design of the same template,
keeping its id, words and keyed fields, and gets the next version number so phones offer "Update".

The pictures are our own 3D renders: tools/art/party.cpp (scenes in party_scenes.inc), saved in tools/pictures.
To change a design here after it is published, raise its version.
"""
from dsl import *
from deco import *
from redesign_invites import pill_text, ww
from more_templates import at, card, invite, box

WHOLE = (0, 0, 300, 375)
TILES = [("H", 0), ("A", 1), ("P", 0), ("P", 0), ("Y", 0), ("B", 0), ("I", 0), ("R", 0), ("T", 1), ("H", 0), ("D", 0), ("A", 0), ("Y", 1)]


def tile_letters():
    """White letters on the toy blocks (brown on the yellow ones)."""
    out = []
    for i, (ch, yellow) in enumerate(TILES):
        cx, cy, size = (38 + i % 5 * 56, 67 + i // 5 * 68, 50) if i < 10 else (45 + (i - 10) * 70, 212, 62)
        out.append(tx(ch, cx - 30, cy - 40, 60, 80, B, size, "#6b4100" if yellow else "#ffffff", weight=900))
    return out


# id: (version, design, description, extra tags)
PICTURE_CARDS = {}


def put(id_, version, design, description, *tags):
    PICTURE_CARDS[id_] = (version, design, description, list(tags))


at(7000)
put("bd-balloons", 4, card(
    lin(170, "#fff7fb", "#ffdcea"),
    blob(150, 226, 260, "#ffffff", .45),
    sh(RECT, 94, 160, 124, 140, "#ffb3d0", r=6, rot=-7), polaroid(86, 156, 128, 142),
    pic("balloon-party.webp", *WHOLE),
    eyebrow("it's your special day", 45, "#d63f82", size=9.5),
    tx("Happy", 20, 56, 260, 42, V, 36, "#c2185b", weight=700),
    tx("Birthday!", 10, 96, 280, 56, V, 48, "#c2185b", weight=700),
    tx("Wishing you a day full of smiles", 80, 306, 150, 50, H, 17, "#7d2f58", lh=1.3),
), "Glossy 3D balloons, bunting, a gift and a cupcake around your photo.", "photo", "gift")

at(7100)
put("bd-confetti", 4, card(
    rad(.5, .36, "#3a2a92", "#130b40"),
    pic("confetti-pop.webp", *WHOLE),
    tx("HAPPY", 20, 62, 260, 54, B, 50, "#ffd34d", ls=8),
    tx("BIRTHDAY", 15, 111, 270, 50, B, 44, "#ffffff", ls=4),
    divider(150, 172, 150, "#ffd34d"),
    tx("Dear Aarav,", 40, 180, 220, 40, V, 31, "#ffa8d3", weight=700),
    tx("May your year be as bright as you are!", 30, 222, 240, 20, size=13, color="#ece8ff"),
), "A candle-lit 3D cake, party poppers and foil stars on a night-blue card.", "cake", "party")

at(7200)
put("bd-dino", 3, card(
    lin(180, "#dff6ff", "#e9f9dc"),
    round_photo(150, 193, 114, "#ffffff", 5),
    pic("dino-land.webp", *WHOLE),
    tx("ROAR!", 10, 26, 260, 66, B, 51, "#2e7d32", ls=4),
    tx("It's your birthday!", 20, 88, 260, 40, V, 30, "#d84e00", weight=700),
    tx("Have a dino-mite day!", 101, 265, 94, 78, H, 18, "#1b5e20", lh=1.3, weight=700),
), "Two friendly 3D dinosaurs in party hats, with a photo spot.", "3d")

at(7300)
put("bd-elegant", 3, card(
    rad(.5, .28, "#2a2622", "#0b0a09"),
    frame(14, "#d4af37", 300, 375, sw=1.1, r=3, double=5, op=.55),
    pic("champagne-gold.webp", *WHOLE),
    eyebrow("cheers to you", 130, "#dcb84a", size=9.5, ls=4),
    tx("Happy Birthday", 20, 146, 260, 56, V, 38, "#f6dc88", weight=700),
    divider(150, 209, 150, "#d4af37"),
    tx("Here's to another year of laughter, love and wonderful memories.", 40, 219, 220, 44, P, 13, "#f1e9d6", italic=True, lh=1.5),
    tx("— Cheers, Neha", 70, 270, 160, 28, H, 18.5, "#f6dc88"),
), "Clinking champagne glasses with black and gold balloons, for grown-ups.", "champagne", "balloons")

at(7400)
put("bd-unicorn", 3, card(
    lin(160, "#fdeaff", "#e2dbff"),
    round_photo(150, 197, 112, "#ffffff", 5, halo="#f8bbd0"),
    pic("unicorn-dream.webp", *WHOLE),
    tx("Happy Birthday", 40, 26, 220, 48, V, 35, "#8e24aa", weight=700),
    tx("Little Princess!", 40, 70, 220, 40, V, 29, "#e0337a", weight=700),
    tx("— Love, Mumma & Papa", 20, 345, 260, 26, H, 17.5, "#7b1fa2"),
), "A sweet 3D unicorn, a rainbow and a golden crown on your photo.", "rainbow", "crown", "3d")

at(7500)
put("bd-golden-50", 3, card(
    rad(.5, .28, "#33240a", "#0f0a02"),
    pic("golden-laurel.webp", *WHOLE),
    tx("50", 85, 58, 130, 92, B, 70, "#f6dc88"),
    tx("Happy Birthday", 20, 190, 260, 54, V, 41, "#f6dc88", weight=700),
    divider(150, 249, 140, "#d4af37"),
    tx("Fifty years of love, laughter and wisdom. Cheers to many more!", 35, 259, 230, 42, size=12.5, color="#f3ead4", lh=1.45),
    tx("— With love, the whole family", 28, 308, 244, 26, H, 15, "#f6dc88"),
), "A golden laurel wreath around the big number, with black and gold balloons. Change 50 to any age.", "balloons", "laurel")

at(7600)
put("bd-bestie", 3, card(
    lin(170, "#fff6da", "#ffe7b0"),
    blob(150, 215, 270, "#ffffff", .4),
    sh(RECT, 88, 138, 130, 148, "#5ccfc0", r=6, rot=6), polaroid(84, 134, 134, 150),
    pic("bestie-hearts.webp", *WHOLE),
    tx("Happy Birthday,", 20, 26, 260, 26, size=19, color="#3d2c8d", weight=800),
    tx("Bestie!", 20, 47, 260, 68, B, 57, "#f0454b", ls=2),
    tx("Partners in crime since forever 💛", 80, 298, 134, 46, H, 16, "#3d2c8d", lh=1.3),
), "Shiny foil hearts, cupcakes and donuts around a photo of you two.", "hearts", "donuts")

at(7700)
put("bd-blocks", 2, card(
    lin(180, "#fffaf0", "#fdeed6"),
    pic("toy-blocks.webp", *WHOLE), tile_letters(),
    tx("CHEERS TO YOU", 130, 9, 158, 16, size=9.5, color="#2b2b45", weight=800, ls=2.4, align=Align.Right),
    tx("Rohan, have the best one yet!", 14, 270, 272, 34, H, 18.5, "#2b2b45", weight=700, key="title"),
    tx("Eat the cake. Make the wish. Dance like no one's watching.", 40, 304, 220, 34, size=12, color="#4d4d64", lh=1.4),
    tx("— Your Name", 40, 341, 220, 26, H, 16, "#d92f58", key="host"),
), "Happy Birthday on shiny wooden toy blocks, with a balloon.", "blocks", "toys")

at(7800)
put("inv-kids", 3, invite(
    lin(180, "#e4f4ff", "#fff0f9"),
    round_photo(150, 178, 98, "#ffc94d", 5, halo="#ffffff"),
    panel(30, 238, 240, 118, "#ffffff", op=.94, r=18, stroke="#d7e3ff"),
    pic("sweet-party.webp", 0, 0, 300, 420),
    tx("You're Invited!", 15, 41, 270, 52, H, 34, "#f0454b", weight=700, key="title"),
    tx("Aanya is turning 7 🎂", 20, 94, 260, 26, size=17, color="#5b3fd1", weight=800),
    ww(248, "Sunday, 10 January 2027", "4:00 PM – 7:00 PM", "FunZone Play Café", "Koramangala, Bengaluru", c1="#3b2a8f", c2="#4f5c7a", serif=False, x=40, w=220),
    pill_text("RSVP Neha: 98200 12345", 148, 363, 180, 25, "#e83e48", "#ffffff", key="contact"),
), "Balloons, a cupcake, a lollipop and a gift around your child's photo.", "balloons", "sweets")


def apply(templates):
    by_id = {t["id"]: t for t in templates}
    for id_, (version, design_, description, tags) in PICTURE_CARDS.items():
        t = by_id[id_]
        assert version > t["version"], f"{id_}: the picture design needs a version after {t['version']}"
        t["version"], t["design"], t["description"] = version, design_, description
        t["tags"] = t["tags"] + [g for g in tags if g not in t["tags"]]
