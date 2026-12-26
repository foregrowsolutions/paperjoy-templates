"""
Shop posters with real pictures. The pictures are our own 3D renders: tools/art/party.cpp (scenes in poster_scenes.inc),
saved in tools/pictures as <template id>.webp. To change a design here after it is published, raise its version.
"""
from dsl import *
from more_templates import at, poster
from redesign_invites import pill_text

GOLD = "#ffd873"

at(9000)
COMING_SOON = poster(
    rad(.5, .56, "#8a35c8", "#1a0b40"),
    pic("po-coming-soon.webp", 0, 0, 300, 424),
    tx("SOMETHING NEW IS", 60, 47, 180, 16, size=11, color="#f3e6ff", weight=700, ls=2.5),
    tx("COMING", 54, 65, 192, 52, B, 45, GOLD, ls=1.5),
    tx("SOON", 54, 113, 192, 72, B, 64, "#ffffff", ls=3),
    tx("Fresh Bites Café", 48, 320, 204, 34, V, 28, GOLD, key="title"),
    tx("Opening " + day(2027, 1, 15), 48, 355, 204, 18, size=12, color="#ffffff", weight=700, key="date"),
    tx("Shop 5, Galaxy Mall, Pune", 50, 373, 200, 16, size=11, color="#e6d5ff", key="venue"),
    pill_text("Call: +91 90000 12345", 150, 394, 160, 21, GOLD, "#2a0f52", key="contact", size=11),
)

SHOP = [
    T("po-coming-soon", "Coming Soon", Kind.Poster, "Business Opening", "Velvet curtains open on a mystery gift. For a new shop, product or event.",
      ["coming soon", "launch", "opening", "teaser", "new shop", "new product", "curtain", "gift", "3d"], COMING_SOON),
]
