"""
New Year 2027 cards with a frame for the user's own photo (December 2026).

The pictures are our own 3D renders, saved in tools/pictures as np-<scene>.webp. A picture lies above its photo spots and has holes there, so any frame shape works.
To change a design here after it is published, raise its version: card(..., version=2).
"""
import math

import dsl
from dsl import *
from deco import *
from more_templates import at

W, G = "#ffffff", "#f6dc88"
NEW_YEAR_PHOTO = []


def spot(x, y, w, h, r=0, rot=0):
    e = ph(x, y, w, h, r=r)
    if rot:
        e["rot"] = rot
    return e


def paper(cx, cy, w, h, hx, hy, hw, hh, roll):
    """The photo spot of an instant photo: its middle, its size, the hole inside it, and how far it leans."""
    a = math.radians(-roll)
    ox, oy = hx + hw / 2 - w / 2, hy + hh / 2 - h / 2
    x, y = cx + ox * math.cos(a) - oy * math.sin(a), cy + ox * math.sin(a) + oy * math.cos(a)
    return round(x - hw / 2 - .6, 3), round(y - hh / 2 - .6, 3), hw + 1.2, hh + 1.2, 0, -roll


def card(id_, picture_, title, description, tags, bg, spots, *text, version=1):
    at(9100 + 40 * len(NEW_YEAR_PHOTO))
    els = [spot(*s) for s in spots] + [pic(picture_, 0, 0, 300, 375)] + [dict(t, id=dsl._id()) for t in text]
    NEW_YEAR_PHOTO.append(T(id_, title, Kind.Card, "Festivals", description, tags, Design(300, 375, bg, els), occasion="new-year", version=version))


card("ny-fireworks-night", "np-fireworks.webp", "Fireworks Night 2027",
     "Your photo in a golden ring under a sky full of fireworks.", ["new year", "2027", "photo", "fireworks", "night", "gold"],
     lin(180, "#0b0f3a", "#3a1a63"), [(80, 78, 140, 140, 70)],
     tx("HAPPY NEW YEAR", 40, 8, 220, 24, size=13, color="#ffe3a0", weight=800, ls=3.6), tx("2027", 60, 270, 180, 46, P, 38, "#ffd98a", weight=700, ls=8), tx("May your year sparkle  — Your Name", 40, 316, 220, 20, size=11.5, color="#e6e4ff", weight=600))
card("ny-two-hearts", "np-hearts.webp", "Two Hearts 2027",
     "A glossy heart frame for the photo of someone you love.", ["new year", "2027", "photo", "heart", "love", "couple", "pink"],
     lin(180, "#fff3ea", "#ffbccb"), [(62, 88, 176, 184)],
     tx("Happy New Year", 15, 14, 270, 50, V, 37, "#c20f35", weight=700), tx("— Your Name", 100, 342, 100, 24, H, 14.5, "#8e1a3d", weight=700))
card("ny-golden-balloons", "np-gold.webp", "Golden Balloons 2027",
     "Golden balloons spell the year around your photo.", ["new year", "2027", "photo", "balloons", "gold", "black", "elegant"],
     rad(.5, .45, "#2b2140", "#0a0812"), [(77, 113, 146, 146, 73)],
     tx("Happy New Year", 45, 280, 210, 40, V, 28.5, G, weight=700), tx("May every day shine bright for you", 95, 319, 110, 32, size=10.5, color="#f1e9d6", lh=1.35), tx("— Your Name", 100, 351, 100, 20, H, 12, G))
card("ny-you-and-me", "np-couple.webp", "You & Me 2027",
     "Two instant photos side by side, for you and your partner.", ["new year", "2027", "photo", "couple", "love", "two photos", "red"],
     lin(180, "#6d0f2c", "#a3203f"), [paper(90, 146, 112, 134, 7, 7, 98, 100, 6), paper(212, 160, 112, 134, 7, 7, 98, 100, -6)],
     tx("You & Me", 40, 12, 220, 46, V, 34, "#ffd9a0", weight=700), tx("Happy New Year", 40, 262, 220, 42, V, 29, W, weight=700), tx("2027", 90, 299, 120, 34, P, 26, "#ffd9a0", weight=700, ls=6), tx("Another year of us", 90, 333, 120, 18, size=11.5, color="#ffe6e6", weight=600), tx("— Your Name", 90, 350, 120, 20, H, 13, "#ffd9a0"))
card("ny-time-for", "np-clock.webp", "Time for 2027",
     "Your photo in a clock that is about to strike twelve.", ["new year", "2027", "photo", "clock", "midnight", "green"],
     lin(180, "#0e5a5e", "#052a30"), [(79, 121, 142, 142, 71)],
     eyebrow("it's time for a", 10, "#ffd98a", size=9, ls=3.2), tx("Happy New Year", 20, 22, 260, 38, V, 28, W, weight=700),
     tx("2027", 60, 308, 180, 38, P, 32, "#ffd98a", weight=700, ls=6), tx("Make every minute count  — Your Name", 30, 347, 240, 18, size=11, color="#e6f4f2"))
card("ny-shubh-nav-varsh", "np-rangoli.webp", "Shubh Nav Varsh 2027",
     "Hindi wishes with your photo inside a bright rangoli.", ["new year", "2027", "photo", "hindi", "rangoli", "diya", "indian", "nav varsh"],
     lin(180, "#fff8ea", "#ffe3cf"), [(81, 77, 138, 138, 69)],
     tx("नव वर्ष 2027 की", 30, 256, 240, 34, size=20, color="#b3160c", weight=700), tx("हार्दिक शुभकामनाएँ", 20, 285, 260, 40, size=25, color="#c2185b", weight=800), tx("— आपका नाम", 105, 334, 90, 24, size=12.5, color="#7a2a00", weight=700))
card("ny-you-in-zero", "np-zero.webp", "You in 2027",
     "Your photo sits inside the zero of a giant 2027.", ["new year", "2027", "photo", "colourful", "creative", "big 2027"],
     lin(165, "#fff6ec", "#ffe2ee"), [(164, 70, 84, 110, 42)],
     tx("Happy New Year", 20, 6, 260, 42, V, 31, "#5a2fc0", weight=700), tx("The best part of my year is you!", 40, 322, 220, 20, size=13, color="#5b3a55", weight=600), tx("— Your Name", 80, 342, 140, 24, H, 16, "#e0335a", weight=700))
card("ny-hello-memories", "np-memories.webp", "Hello 2027 Memories",
     "Three photos on a string of lights: goodbye 2026, hello 2027.", ["new year", "2027", "photo", "memories", "three photos", "friends", "lights"],
     lin(180, "#1b1740", "#4a2a5c"), [paper(53, 170, 90, 108, 6, 6, 78, 80, 5), paper(150, 178, 90, 108, 6, 6, 78, 80, -2), paper(247, 170, 90, 108, 6, 6, 78, 80, -5)],
     tx("Goodbye 2026", 60, 42, 180, 22, size=12, color="#e8d9f5", weight=600, ls=1.5), tx("Hello 2027!", 40, 58, 220, 42, V, 32, "#ffd98a", weight=700),
     tx("Happy New Year", 30, 244, 240, 46, V, 34, W, weight=700), tx("Thank you for the memories. Here's to many more!", 55, 290, 190, 36, size=11.5, color="#efe4f7", lh=1.4), tx("— Your Name", 100, 326, 100, 20, H, 12.5, "#ffd98a"))
card("ny-neon", "np-neon.webp", "Neon 2027",
     "Glowing neon frame for friends and parties.", ["new year", "2027", "photo", "neon", "party", "friends", "pink"],
     lin(180, "#12062f", "#2c0a4d"), [(74, 84, 152, 152, 18)],
     tx("HAPPY NEW YEAR", 10, 22, 280, 40, B, 28, "#ffd9f0", weight=900, ls=2.5), tx("New year. New vibes. Same us.", 50, 322, 200, 20, size=11.5, color="#c9ecff", weight=600), tx("— Your Name", 80, 342, 140, 22, H, 14, "#ff9ad0"))
card("ny-rose-garden", "np-roses.webp", "Rose Garden 2027",
     "Soft roses and gold around your photo.", ["new year", "2027", "photo", "roses", "flowers", "elegant", "cream"],
     lin(170, "#fffaf6", "#fde0dc"), [(77, 68, 146, 146, 73)],
     tx("Happy New Year", 20, 246, 260, 50, V, 37, "#a32848", weight=700), tx("2027", 80, 290, 140, 34, P, 24, "#a8742a", weight=700, ls=7), tx("Wishing you love, peace and happiness", 55, 322, 190, 18, size=10.5, color="#6d4a48"), tx("— Your Name", 90, 339, 120, 22, H, 13.5, "#a32848"))
card("ny-snow-globe", "np-globe.webp", "Snow Globe 2027",
     "Your photo inside a snow globe.", ["new year", "2027", "photo", "snow globe", "winter", "blue"],
     lin(180, "#173f86", "#6fb0ea"), [(54, 62, 192, 192, 96)],
     tx("Happy New Year", 20, 6, 260, 46, V, 33, W, weight=700), tx("Wishing you a warm and wonderful new year", 85, 302, 130, 34, size=11.5, color="#1c3d78", weight=600, lh=1.35), tx("— Your Name", 90, 340, 120, 22, H, 14, "#b3182e", weight=700))
card("ny-little-star", "np-kids.webp", "Little Star 2027",
     "A cheerful star frame for your little one.", ["new year", "2027", "photo", "kids", "baby", "star", "cute"],
     lin(180, "#5cc4ff", "#d8f3ff"), [(56, 78, 188, 176)],
     tx("HAPPY NEW YEAR", 10, 14, 280, 46, B, 31, "#12408f", weight=900, ls=1), tx("Little Star!", 90, 341, 120, 26, V, 19, "#d8355a", weight=700))
card("ny-family-rings", "np-three.webp", "Family Rings 2027",
     "Three gold rings for the whole family.", ["new year", "2027", "photo", "family", "three photos", "gold", "green"],
     lin(170, "#07392c", "#0c5a42"), [(30, 90, 84, 84, 42), (186, 90, 84, 84, 42), (102, 163, 96, 96, 48)],
     tx("Happy New Year", 35, 270, 230, 44, V, 32, G, weight=700), tx("2027", 80, 307, 140, 28, P, 19, "#f3ead4", weight=700, ls=7), tx("— The Sharma Family", 60, 333, 180, 24, H, 14.5, G))
card("ny-naya-saal", "np-palace.webp", "Naya Saal Mubarak 2027",
     "A palace window with your photo, in warm Indian colours.", ["new year", "2027", "photo", "palace", "indian", "hindi", "royal"],
     lin(180, "#ffb45e", "#ffe9c8"), [(88, 86, 124, 178)],
     tx("Naya Saal Mubarak", 25, 275, 250, 42, V, 29.5, "#a81848", weight=700), tx("2027", 90, 311, 120, 32, P, 25, "#a04a08", weight=700, ls=6), tx("— Your Name", 90, 342, 120, 22, H, 14, "#7a1a34", weight=700))
