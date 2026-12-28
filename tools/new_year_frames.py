"""
New Year 2027 cards with a photo frame, a name plate and a short wish (December 2026).

The pictures are our own 3D renders, saved in tools/pictures as nf-<name>.webp. A picture lies above the photo spot and
has a hole there, so any frame shape works. To change a design here after it is published, raise its version.
"""
from dsl import *
from more_templates import at

NEW_YEAR_FRAMES = []


def card(number, name, title, description, tags, bg, spot, *text, version=1):
    """spot: x, y, width, height, corner radius and turn of the photo."""
    at(9700 + 40 * number)
    x, y, w, h, r, rot = spot
    photo = ph(x, y, w, h, r=r)
    if rot:
        photo["rot"] = rot
    els = [photo, pic(f"nf-{name}.webp", 0, 0, 300, 375)] + [dict(t, id=f"e{9710 + 40 * number + i}") for i, t in enumerate(text)]
    NEW_YEAR_FRAMES.append(T(f"ny-{name}", title, Kind.Card, "Festivals", description, ["new year", "2027", "photo", "frame", "name"] + tags,
                             Design(300, 375, solid(bg), els), occasion="new-year", version=version))


card(1, "snowman-sign", "Snowman Sign 2027", "A snowy wooden signpost, a snowman and your photo in a wooden frame.", ["snowman", "winter", "snow", "wood"],
     "#cfe3f8", (34.25, 159.25, 127.5, 113.5, 0, -3.0),
     tx("Your Name", 30, 288.3, 140, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=-1),
     tx("Happy", 60, 13, 180, 34, V, 26, "#fff3dc", weight=700, rot=-2),
     tx("New Year", 50, 45, 200, 40, V, 31, "#ffe08a", weight=700, rot=1.5),
     tx("May this New Year bring you joy, happiness and success!", 50, 322, 156, 48, Font.Modern, 12, "#14285f", weight=700, italic=True, lh=1.28))
card(2, "golden-ring", "Golden Ring 2027", "Your photo in a golden ornament hanging over a snowy night.", ["gold", "winter", "night", "gifts"],
     "#16346f", (33.25, 143.25, 141.5, 141.5, 70.75, 0),
     tx("Your Name", 40, 296.3, 128, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-3),
     tx("Happy", 144.4, 8, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 135.75, 36, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("Wishing you good health, happiness and prosperity", 192, 196, 100, 90, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(3, "candy-cabin", "Candy Cabin 2027", "A candy-cane frame next to a cosy log cabin.", ["candy", "winter", "cabin", "fireworks"],
     "#2f3f96", (26.25, 156.25, 131.5, 131.5, 0, -2.0),
     tx("Your Name", 25, 296.3, 134, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-2),
     tx("Happy", 138.4, 10, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 129.75, 38, 164.5, 43.75, V, 35, "#ffe6f0", weight=700, rot=-5),
     tx("Dream big, achieve more in 2027!", 190, 298, 106, 50, Font.Modern, 12, "#14285f", weight=700, italic=True, lh=1.28))
card(4, "red-rose-heart", "Red Rose Heart 2027", "A golden heart frame with deep red roses.", ["heart", "roses", "love", "red"],
     "#fff0f0", (71.64, 150.95, 156.72, 156.35, 0, 0),
     tx("Your Name", 79, 292.3, 142, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True),
     tx("Happy", 78.16, 2, 119.68, 34, V, 27.2, "#241018", weight=700, rot=-3),
     tx("New Year", 70.1, 27, 159.8, 42.5, V, 34, "#b80f2c", weight=700, rot=-3),
     tx("May your life be filled with love, happiness and success", 50, 324, 200, 36, Font.Modern, 12.5, "#8a1230", weight=700, italic=True, lh=1.28))
card(5, "paris-nights", "Paris Nights 2027", "Fireworks over Paris and your photo in a gold frame.", ["paris", "fireworks", "night", "travel"],
     "#1c1650", (32.25, 157.25, 123.5, 129.5, 0, -7.0),
     tx("Your Name", 31, 296.3, 140, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-7),
     tx("Happy", 134.4, 8, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 125.75, 36, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("New year… new dreams… new success!", 40, 338, 220, 20, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(6, "penguin-pal", "Penguin Pal 2027", "A cheerful penguin holds up your photo.", ["penguin", "cute", "kids", "winter"],
     "#a9d0f4", (140.25, 170.25, 123.5, 111.5, 0, 4.0),
     tx("Your Name", 142, 296.3, 124, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=2),
     tx("Happy", 118.88, 12, 130.24, 37, V, 29.6, "#14285f", weight=700, rot=-4),
     tx("New Year", 109.05, 41.6, 173.9, 46.25, V, 37, "#b80f2c", weight=700, rot=-4),
     tx("Stay happy, stay healthy, always keep smiling!", 122, 326, 168, 36, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(7, "gold-toast", "Gold Toast 2027", "Black and gold balloons and two glasses for a toast.", ["party", "balloons", "black", "gold", "cheers"],
     "#120c08", (47.25, 157.25, 137.5, 137.5, 68.75, 0),
     tx("Your Name", 50, 305.3, 132, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 138.4, 10, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 129.75, 38, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("Cheers to new beginnings!", 24, 344, 186, 20, Font.Modern, 12.5, "#ffe9b8", weight=700, italic=True, lh=1.28))
card(8, "magic-globe", "Magic Globe 2027", "Your photo inside a snow globe with a tree and gifts.", ["snow", "globe", "winter", "tree", "gifts"],
     "#1a3a7c", (119.25, 139.25, 117.5, 117.5, 58.75, 0),
     tx("Your Name", 86, 308.3, 128, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True),
     tx("Happy New Year", 20, 12, 260, 50, V, 37, "#ffd97a", weight=700),
     tx("May all your dreams come true!", 50, 348, 200, 20, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(9, "winter-cottage", "Winter Cottage 2027", "A log cottage and a street lamp on a quiet winter evening.", ["winter", "cottage", "snow", "evening"],
     "#a9a4d8", (151.25, 184.25, 121.5, 111.5, 0, -3.0),
     tx("Your Name", 145, 312.3, 134, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-3),
     tx("Happy", 136.4, 12, 123.2, 35, V, 28, "#14285f", weight=700, rot=-5),
     tx("New Year", 127.75, 40, 164.5, 43.75, V, 35, "#1b2a6b", weight=700, rot=-5),
     tx("May this New Year bring joy and peace", 84, 351, 206, 18, Font.Modern, 11.5, "#14285f", weight=700, italic=True, lh=1.28))
card(10, "balloon-heart", "Balloon Heart 2027", "A golden heart among bright balloons.", ["heart", "balloons", "pink", "love"],
     "#ffdbe8", (73.44, 156.44, 153.12, 152.76, 0, 0),
     tx("Your Name", 81, 296.3, 138, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True),
     tx("Happy", 78.16, 4, 119.68, 34, V, 27.2, "#5a1a6e", weight=700, rot=-3),
     tx("New Year", 70.1, 29, 159.8, 42.5, V, 34, "#e0246c", weight=700, rot=-3),
     tx("Be happy, be healthy and successful!", 70, 328, 160, 36, Font.Modern, 12.5, "#8a1450", weight=700, italic=True, lh=1.28))
card(11, "city-signpost", "City Signpost 2027", "A wooden signpost by a snowy city skyline.", ["city", "skyline", "winter", "wood"],
     "#b4d2f4", (36.25, 157.25, 123.5, 113.5, 0, 2.0),
     tx("Your Name", 31, 288.3, 134, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=1),
     tx("Happy", 30, 7, 140, 34, V, 26, "#fff3dc", weight=700, rot=-3),
     tx("New Year", 24, 40, 160, 40, V, 30, "#ffe08a", weight=700, rot=2),
     tx("New year… new goals… new achievements!", 40, 326, 220, 36, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(12, "moon-teddy", "Moon & Teddy 2027", "A golden moon, a white teddy and your photo.", ["moon", "teddy", "night", "stars", "gold"],
     "#1c1a56", (81.25, 165.25, 113.5, 113.5, 56.75, 0),
     tx("Your Name", 65, 296.3, 134, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-3),
     tx("Happy", 142.16, 10, 119.68, 34, V, 27.2, "#ffffff", weight=700, rot=-5),
     tx("New Year", 134.1, 37.2, 159.8, 42.5, V, 34, "#ffd97a", weight=700, rot=-5),
     tx("May your life be filled with happiness", 20, 335, 180, 34, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(13, "rose-bouquet-heart", "Rose Bouquet Heart 2027", "Red and white roses beside a golden heart.", ["heart", "roses", "love", "red", "white"],
     "#fff0ee", (63.44, 162.44, 153.12, 152.76, 0, 0),
     tx("Your Name", 71, 302.3, 138, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-2),
     tx("Happy", 140.16, 14, 119.68, 34, V, 27.2, "#241018", weight=700, rot=-5),
     tx("New Year", 132.1, 41.2, 159.8, 42.5, V, 34, "#b80f2c", weight=700, rot=-5),
     tx("Stay happy, stay blessed, always!", 40, 338, 220, 20, Font.Modern, 12.5, "#8a1230", weight=700, italic=True, lh=1.28))
card(14, "moonlit-deer", "Moonlit Deer 2027", "A deer under the winter moon beside your photo.", ["deer", "moon", "winter", "night"],
     "#1f4688", (140.25, 173.25, 123.5, 113.5, 0, 2.0),
     tx("Your Name", 133, 304.3, 138, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=2),
     tx("Happy", 134.4, 12, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 125.75, 40, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("May this New Year bring peace and prosperity", 100, 338, 190, 33, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(15, "snow-buddy", "Snow Buddy 2027", "A happy snowman in a red hat holds your photo.", ["snowman", "cute", "kids", "winter"],
     "#a4caf2", (37.25, 167.25, 125.5, 113.5, 0, -4.0),
     tx("Your Name", 35, 298.3, 134, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=-2),
     tx("Happy", 22.4, 12, 123.2, 35, V, 28, "#14285f", weight=700, rot=-5),
     tx("New Year", 13.75, 40, 164.5, 43.75, V, 35, "#b80f2c", weight=700, rot=-5),
     tx("Warm wishes for a bright and happy new year!", 14, 334, 170, 34, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(16, "glowing-hearts", "Glowing Hearts 2027", "Glowing hearts and sparklers around your photo.", ["heart", "love", "red", "glow", "couple"],
     "#5c1408", (61.84, 159.46, 160.31, 159.94, 0, 0),
     tx("Your Name", 72, 304.3, 140, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-2),
     tx("Happy", 126.4, 10, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 117.75, 38, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("A new year, a new chapter, a new you!", 30, 338, 240, 20, Font.Modern, 12.5, "#ffe9b8", weight=700, italic=True, lh=1.28))
card(17, "lantern-light", "Lantern Light 2027", "A warm lantern on a fir branch in the snow.", ["lantern", "winter", "night", "fir"],
     "#17397c", (54.25, 164.25, 123.5, 119.5, 0, -3.0),
     tx("Your Name", 52, 300.3, 132, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=-2),
     tx("Happy", 146.16, 14, 119.68, 34, V, 27.2, "#ffffff", weight=700, rot=-5),
     tx("New Year", 138.1, 41.2, 159.8, 42.5, V, 34, "#ffd97a", weight=700, rot=-5),
     tx("May your New Year be bright with hope!", 60, 336, 220, 20, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(18, "tower-lights", "Tower Lights 2027", "A five-sided gold frame above a city of lights.", ["city", "tower", "night", "gold", "fireworks"],
     "#2a2468", (45.21, 137, 165.58, 157.58, 0, 0),
     tx("Your Name", 58, 296.3, 140, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 132.16, 10, 119.68, 34, V, 27.2, "#ffffff", weight=700, rot=-5),
     tx("New Year", 124.1, 37.2, 159.8, 42.5, V, 34, "#ffd97a", weight=700, rot=-5),
     tx("New year… new opportunities!", 40, 338, 220, 20, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(19, "festive-garland", "Festive Garland 2027", "Fir garlands, red bows and baubles around a gold ring.", ["garland", "baubles", "red", "festive"],
     "#fff4e6", (86.25, 148.25, 143.5, 143.5, 71.75, 0),
     tx("Your Name", 87, 296.3, 142, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True),
     tx("Happy", 140.16, 12, 119.68, 34, V, 27.2, "#241018", weight=700, rot=-5),
     tx("New Year", 132.1, 39.2, 159.8, 42.5, V, 34, "#b80f2c", weight=700, rot=-5),
     tx("May all your dreams come true in 2027!", 62, 328, 176, 36, Font.Modern, 12.5, "#8a1230", weight=700, italic=True, lh=1.28))
card(20, "mountain-cabin", "Mountain Cabin 2027", "A cabin below snowy mountains and a blue sky.", ["mountains", "cabin", "snow", "blue"],
     "#b8d8f6", (141.25, 185.25, 129.5, 105.5, 0, 2.0),
     tx("Your Name", 138, 304.3, 136, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=1),
     tx("Happy", 130.64, 12, 126.72, 36, V, 28.8, "#14285f", weight=700, rot=-5),
     tx("New Year", 121.4, 40.8, 169.2, 45, V, 36, "#b80f2c", weight=700, rot=-5),
     tx("Wishing you a wonderful New Year!", 40, 340, 220, 20, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(21, "black-gold-stars", "Black & Gold Stars 2027", "Golden stars on black with your photo in a gold frame.", ["black", "gold", "stars", "elegant"],
     "#0c0a0a", (35.25, 156.25, 125.5, 135.5, 0, -5.0),
     tx("Your Name", 34, 299.3, 140, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-5),
     tx("Happy", 138.4, 10, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 129.75, 38, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("May this New Year bring good health, happiness, success and prosperity", 184, 146, 108, 100, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(22, "pink-rose-heart", "Pink Rose Heart 2027", "Soft pink roses and a rose-gold heart.", ["heart", "roses", "pink", "love"],
     "#ffeef2", (57.64, 160.95, 156.72, 156.35, 0, 0),
     tx("Your Name", 67, 304.3, 138, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-2),
     tx("Happy", 140.16, 14, 119.68, 34, V, 27.2, "#5a2338", weight=700, rot=-5),
     tx("New Year", 132.1, 41.2, 159.8, 42.5, V, 34, "#e0306c", weight=700, rot=-5),
     tx("May all your dreams come true!", 40, 340, 220, 20, Font.Modern, 12.5, "#8a1f4a", weight=700, italic=True, lh=1.28))
card(23, "city-fireworks", "City Fireworks 2027", "Big fireworks over the city at midnight.", ["city", "fireworks", "night", "gold"],
     "#1c2470", (33.25, 155.25, 129.5, 137.5, 0, 0),
     tx("Your Name", 25, 300.3, 146, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 138.4, 8, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 129.75, 36, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("New year… new dreams… new success!", 40, 340, 220, 20, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(24, "spring-garden", "Spring Garden 2027", "Your photo on a swing over grass and daisies.", ["garden", "daisies", "green", "sky"],
     "#bfe8f8", (36.25, 162.25, 129.5, 119.5, 0, -2.0),
     tx("Your Name", 58, 302.3, 132, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=-2),
     tx("Happy", 134.64, 10, 126.72, 36, V, 28.8, "#14306c", weight=700, rot=-5),
     tx("New Year", 125.4, 38.8, 169.2, 45, V, 36, "#d0182c", weight=700, rot=-5),
     tx("Stay happy, stay healthy, achieve bigger goals!", 184, 150, 108, 84, Font.Modern, 12.5, "#14406c", weight=700, italic=True, lh=1.28))
card(25, "champagne-glow", "Champagne Glow 2027", "Two glasses in a warm golden glow.", ["cheers", "gold", "party", "glow"],
     "#4a2a0c", (34.25, 148.25, 147.5, 147.5, 73.75, 0),
     tx("Your Name", 39, 304.3, 138, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-3),
     tx("Happy", 124.4, 8, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 115.75, 36, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("Cheers to new beginnings!", 14, 341, 186, 20, Font.Modern, 12.5, "#ffe9b8", weight=700, italic=True, lh=1.28))
card(26, "sunset-beach", "Sunset Beach 2027", "A happy jump at sunset by the sea.", ["beach", "sunset", "sea", "travel"],
     "#f0a080", (149.25, 161.25, 121.5, 125.5, 0, 3.0),
     tx("Your Name", 136, 294.3, 140, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=2),
     tx("Happy", 136.4, 12, 123.2, 35, V, 28, "#3a1650", weight=700, rot=-5),
     tx("New Year", 127.75, 40, 164.5, 43.75, V, 35, "#b8123a", weight=700, rot=-5),
     tx("May this year bring you joy and success", 12, 324, 122, 36, Font.Modern, 12.5, "#5a2210", weight=700, italic=True, lh=1.28))
card(27, "red-bow-baubles", "Red Bow & Baubles 2027", "Red and gold baubles with a big red bow.", ["baubles", "bow", "red", "gold"],
     "#fff6ec", (34.25, 148.25, 139.5, 139.5, 69.75, 0),
     tx("Your Name", 141, 320.3, 130, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-2),
     tx("Happy", 124.16, 12, 119.68, 34, V, 27.2, "#241018", weight=700, rot=-5),
     tx("New Year", 116.1, 39.2, 159.8, 42.5, V, 34, "#b80f2c", weight=700, rot=-5),
     tx("Wishing you happiness, health and prosperity", 192, 178, 98, 84, Font.Modern, 12, "#8a1230", weight=700, italic=True, lh=1.28))
card(28, "tree-of-lights", "Tree of Lights 2027", "A tree drawn in golden light on black.", ["lights", "tree", "gold", "black"],
     "#120c08", (43.25, 176.25, 125.5, 123.5, 0, -6.0),
     tx("Your Name", 37, 328.3, 142, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-3),
     tx("Happy", 138.4, 8, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 129.75, 36, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("Wishing you joy, light and success all year", 186, 150, 106, 84, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(29, "heart-of-roses", "Heart of Roses 2027", "A heart made of red roses around your photo.", ["heart", "roses", "love", "red"],
     "#ffe6ee", (80.64, 162.4, 138.73, 138.4, 0, 0),
     tx("Your Name", 76, 304.3, 148, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True),
     tx("Happy New Year", 20, 26, 260, 48, V, 34, "#b80f2c", weight=700),
     tx("Love, happiness and good health always!", 30, 340, 240, 20, Font.Modern, 12.5, "#8a1230", weight=700, italic=True, lh=1.28))
card(30, "balloon-ride", "Balloon Ride 2027", "Hot-air balloons over green hills.", ["hot", "air", "balloon", "sky", "green", "travel"],
     "#a6d8f8", (93.25, 182.25, 133.5, 107.5, 0, -3.0),
     tx("Your Name", 87, 306.3, 146, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 130.64, 12, 126.72, 36, V, 28.8, "#14285f", weight=700, rot=-5),
     tx("New Year", 121.4, 40.8, 169.2, 45, V, 36, "#14306c", weight=700, rot=-5),
     tx("Dream big, achieve more!", 60, 341, 180, 20, Font.Modern, 13, "#ffffff", weight=700, italic=True, lh=1.28))
card(31, "violet-fireworks", "Violet Fireworks 2027", "Violet fireworks around a golden ring.", ["fireworks", "violet", "purple", "gold"],
     "#2c0d56", (76.25, 148.25, 147.5, 147.5, 73.75, 0),
     tx("Your Name", 76, 302.3, 148, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 94.16, 8, 119.68, 34, V, 27.2, "#ffffff", weight=700, rot=-4),
     tx("New Year", 86.1, 35.2, 159.8, 42.5, V, 34, "#ffd97a", weight=700, rot=-4),
     tx("Peace, happiness and prosperity to you!", 30, 347, 240, 20, Font.Modern, 12, "#ffffff", weight=700, italic=True, lh=1.28))
card(32, "tall-snowman", "Tall Snowman 2027", "A snowman holds the New Year board, your photo above.", ["snowman", "winter", "board", "snow"],
     "#8fbcf0", (155.25, 27.25, 117.5, 117.5, 58.75, 0),
     tx("Your Name", 141, 312.3, 134, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=1),
     tx("Happy", 143.44, 176, 109.12, 31, V, 24.8, "#4a2408", weight=700, rot=-3),
     tx("New Year", 137.15, 200.8, 145.7, 38.75, V, 31, "#b80f2c", weight=700, rot=-3),
     tx("A cool and happy New Year to you!", 60, 344, 226, 20, Font.Modern, 12.5, "#14285f", weight=700, italic=True, lh=1.28))
card(33, "white-gold-balloons", "White & Gold Balloons 2027", "White and gold balloons around a six-sided gold frame.", ["balloons", "white", "gold", "elegant"],
     "#fff4e0", (78.25, 147, 147.49, 170, 0, 0),
     tx("Your Name", 78, 308.3, 148, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 128.4, 10, 123.2, 35, V, 28, "#4a2408", weight=700, rot=-5),
     tx("New Year", 119.75, 38, 164.5, 43.75, V, 35, "#b8122c", weight=700, rot=-5),
     tx("New year… new opportunities!", 60, 343, 180, 20, Font.Modern, 12.5, "#6a3a10", weight=700, italic=True, lh=1.28))
card(34, "tulips-daisies", "Tulips & Daisies 2027", "Pink tulips and daisies in a photo vase.", ["tulips", "flowers", "pink", "daisies"],
     "#f8eee4", (49.25, 163.25, 125.5, 125.5, 62.75, 0),
     tx("Your Name", 43, 302.3, 138, 19.4, Font.Modern, 14.5, "#5a1230", weight=800, italic=True, rot=-2),
     tx("Happy", 143.92, 14, 116.16, 33, V, 26.4, "#4a2030", weight=700, rot=-5),
     tx("New Year", 136.45, 40.4, 155.1, 41.25, V, 33, "#c8174a", weight=700, rot=-5),
     tx("Stay happy, stay healthy, be successful!", 200, 168, 94, 80, Font.Modern, 12.5, "#7a1c40", weight=700, italic=True, lh=1.28))
card(35, "harbour-lights", "Harbour Lights 2027", "Fireworks over a harbour city at night.", ["city", "harbour", "fireworks", "night"],
     "#16246c", (38.25, 159.25, 123.5, 133.5, 0, -9.0),
     tx("Your Name", 38, 299.3, 140, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-9),
     tx("Happy", 138.4, 10, 123.2, 35, V, 28, "#ffffff", weight=700, rot=-5),
     tx("New Year", 129.75, 38, 164.5, 43.75, V, 35, "#ffd97a", weight=700, rot=-5),
     tx("New year… new hopes… new achievements!", 30, 344, 240, 20, Font.Modern, 12.5, "#ffffff", weight=700, italic=True, lh=1.28))
card(36, "bright-balloons", "Bright Balloons 2027", "Bright balloons and confetti around your photo.", ["balloons", "confetti", "colourful", "party"],
     "#ffeaf2", (86.25, 148.25, 143.5, 143.5, 71.75, 0),
     tx("Your Name", 86, 296.3, 144, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True, rot=-2),
     tx("Happy", 138.4, 10, 123.2, 35, V, 28, "#2a3a9c", weight=700, rot=-5),
     tx("New Year", 129.75, 38, 164.5, 43.75, V, 35, "#e0246c", weight=700, rot=-5),
     tx("Smile big, dream big, shine bright!", 60, 336, 200, 20, Font.Modern, 12.5, "#5a1a8a", weight=700, italic=True, lh=1.28))
card(37, "ivy-wall", "Ivy Wall 2027", "Fresh ivy on a warm wooden wall.", ["ivy", "leaves", "wood", "green", "nature"],
     "#c89458", (53.25, 167.25, 125.5, 117.5, 0, -2.0),
     tx("Your Name", 52, 302.3, 136, 19.4, Font.Modern, 14.5, "#4a2408", weight=800, italic=True, rot=-2),
     tx("Happy", 136.4, 10, 123.2, 35, V, 28, "#fff6e0", weight=700, rot=-5),
     tx("New Year", 127.75, 38, 164.5, 43.75, V, 35, "#fff6e0", weight=700, rot=-5),
     tx("Good health, happiness and prosperity always!", 197, 160, 96, 84, Font.Modern, 12.5, "#fff6e0", weight=700, italic=True, lh=1.28))
card(38, "neon-heart", "Neon Heart 2027", "A glowing neon heart and violet fireworks.", ["neon", "heart", "love", "purple"],
     "#3a0c58", (73.44, 152.44, 153.12, 152.76, 0, 0),
     tx("Your Name", 77, 298.3, 146, 19.4, Font.Modern, 14.5, "#ffffff", weight=800, italic=True),
     tx("Happy New Year", 20, 28, 260, 50, V, 37, "#ffffff", weight=700),
     tx("Let's welcome 2027 with joy!", 40, 338, 220, 20, Font.Modern, 12.5, "#ffd6f2", weight=700, italic=True, lh=1.28))
card(39, "family-sunset", "Family Sunset 2027", "A family walking at sunset beside your photo.", ["family", "sunset", "love", "together"],
     "#ffd08a", (165.25, 164.25, 113.5, 123.5, 0, 3.0),
     tx("Your Name", 160, 295.3, 118, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=2),
     tx("Happy", 130.4, 10, 123.2, 35, V, 28, "#4a1a0a", weight=700, rot=-5),
     tx("New Year", 121.75, 38, 164.5, 43.75, V, 35, "#9c1624", weight=700, rot=-5),
     tx("May this New Year bring happiness to you and your family", 40, 328, 220, 36, Font.Modern, 12.5, "#fff0d0", weight=700, italic=True, lh=1.28))
card(40, "golden-blooms", "Golden Blooms 2027", "Cream roses and golden leaves on black.", ["flowers", "roses", "gold", "black", "elegant"],
     "#100d0c", (79.25, 147.25, 141.5, 141.5, 70.75, 0),
     tx("Your Name", 81, 293.3, 138, 19.4, Font.Modern, 14.5, "#241018", weight=800, italic=True, rot=-2),
     tx("Happy", 95.92, 10, 116.16, 33, V, 26.4, "#ffffff", weight=700, rot=-4),
     tx("New Year", 88.45, 36.4, 155.1, 41.25, V, 33, "#ffd97a", weight=700, rot=-4),
     tx("Have a wonderful New Year!", 96, 327, 108, 34, Font.Modern, 12, "#ffe9b8", weight=700, italic=True, lh=1.28))
