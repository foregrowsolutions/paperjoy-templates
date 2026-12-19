"""Redesigned invitations (300 x 420; the town hall is 420 x 300). Every keyed field (title, date, time, venue,
address, host, contact) keeps its key so the app's quick-edit form still fills it."""
from dsl import *
from deco import *
from redesign_festivals import flat, toran, garland, moon, splash, chakra, GOLD

IW, IH = 300, 420


def inv(bg, *parts, w=IW, h=IH):
    return Design(w, h, bg, list(flat(parts)))


def when_where(y, date, time, venue, address=None, c1="#333333", c2="#555555", serif=True, x=20, w=260, venue_lines=1):
    """The date / time / venue / address block. Returns (elements, bottom y)."""
    f = P if serif else Font.Modern
    out = [tx(date, x, y, w, 24, f, 16, c1, weight=700, key="date"),
           tx(time, x, y + 24, w, 18, size=12, color=c2, key="time")]
    vy = y + 48
    vh = 20 if venue_lines == 1 else 38
    out.append(tx(venue, x, vy, w, vh, f, 14, c1, weight=700, key="venue", lh=1.25))
    end = vy + vh
    if address:
        out.append(tx(address, x, end, w, 18, size=11.5, color=c2, key="address"))
        end += 18
    return out, end


def pill_text(text, cx, y, w, h, fill, color, key=None, size=11.5, weight=700, op=1.0, stroke=None):
    return [sh(PILL, cx - w / 2, y, w, h, fill, op=op, stroke=stroke, sw=1.2), tx(text, cx - w / 2 + 6, y, w - 12, h, size=size, color=color, weight=weight, key=key)]


def ww(*a, **k):
    return when_where(*a, **k)[0]


REDESIGN = {
    "inv-wedding": inv(
        lin(180, "#fffdf6", "#f8efdc"),
        frame(12, "#c9a227", IW, IH, sw=1.4, r=4, double=5), corners(12, "#c9a227", IW, IH, size=10),
        mandala(150, 50, 74, ["#e0b84a", "#f3d77a", "#fff6dc"], op=.7), st("🪷", 136, 38, 28),
        st("🌸", 2, 2, 46), st("🌿", 36, 10, 28, rot=-30), st("🌸", 252, 372, 46), st("🌿", 236, 386, 28, rot=150),
        eyebrow("together with their families", 92, "#a8841c", size=9, ls=2.6),
        tx("Priya & Arjun", 15, 108, 270, 58, V, 44, "#7a5a12", key="title"),
        tx("request the pleasure of your company at their wedding", 45, 166, 210, 36, P, 12.5, "#5c4a1a", italic=True, lh=1.4),
        divider(150, 212, 120, "#c9a227"),
        ww(222, "Saturday, 14 February 2027", "7:00 PM onwards", "The Grand Palace Banquet", "MG Road, Pune, Maharashtra", c1="#5c3d0a", c2="#7a6a4a"),
        divider(150, 320, 80, "#c9a227"),
        tx("Hosted by the Kapoor & Rao families", 25, 330, 250, 20, P, 12, "#6b5a2a", italic=True, key="host"),
        tx("RSVP: +91 98765 43210", 25, 352, 250, 18, size=11.5, color="#8a6d1d", weight=700, key="contact"),
    ),
    "inv-engage": inv(
        lin(180, "#fff5f7", "#ffe0e8"),
        blob(0, 0, 170, "#ffd0dc", .55), blob(300, 420, 190, "#ffd0dc", .55),
        st("🌹", 6, 6, 44), st("🌹", 250, 370, 44), st("🍃", 44, 8, 26, rot=-20), st("🍃", 232, 384, 26, rot=160),
        glow(150, 62, 90, "#ffe082", layers=2, op=.3), st("💍", 124, 34, 52),
        tx("Ring Ceremony", 20, 96, 260, 36, P, 26, "#8e1a3d", weight=700, key="title"),
        tx("Sneha  ♥  Rohan", 10, 132, 280, 56, V, 40, "#c2185b"),
        tx("Please join us to celebrate their engagement", 45, 190, 210, 36, P, 12.5, "#6d3b4a", italic=True, lh=1.4),
        divider(150, 236, 120, "#e57399"),
        panel(40, 248, 220, 116, "#ffffff", op=.75, r=16, stroke="#f3b6c8"),
        ww(258, "Sunday, 21 March 2027", "6:30 PM", "Hotel Orchid, Ballroom", "Vile Parle, Mumbai", c1="#8e1a3d", c2="#7a4a5a", x=46, w=208),
        pill_text("RSVP: 99300 54321", 150, 376, 160, 24, "#c2185b", "#ffffff", key="contact"),
    ),
    "inv-kids": inv(
        lin(180, "#e8f6ff", "#fff3fb"),
        bunting(0, ["#ff6fa5", "#ffc94d", "#4fd1b5", "#a98bff", "#5bb8ff"], n=10, flag=22, string="#9ab", sag=8),
        confetti(41, 24, (8, 30, 292, 410), ["#ff6fa5", "#ffc94d", "#4fd1b5", "#a98bff"], avoid=[(20, 36, 280, 132), (90, 126, 210, 232), (30, 236, 270, 360), (60, 362, 240, 400)], size=(4, 8)),
        tx("You're Invited!", 15, 40, 270, 54, H, 36, "#ff5a5f", weight=700, key="title"),
        tx("Aanya is turning 7 🎂", 20, 94, 260, 26, size=17, color="#5b3fd1", weight=800),
        round_photo(150, 178, 96, "#ffc94d", 5),
        st("🎈", 22, 134, 54, rot=-12), st("🎈", 226, 140, 50, rot=10),
        panel(30, 238, 240, 118, "#ffffff", op=.92, r=18, stroke="#d7e3ff"),
        ww(248, "Sunday, 10 January 2027", "4:00 PM – 7:00 PM", "FunZone Play Café", "Koramangala, Bengaluru", c1="#3b2a8f", c2="#5d6b8a", serif=False, x=36, w=228),
        pill_text("RSVP Neha: 98200 12345", 150, 368, 190, 26, "#ff5a5f", "#ffffff", key="contact"),
        st("🧁", 14, 362, 40), st("🎁", 248, 362, 40),
    ),
    "inv-baby-shower": inv(
        lin(180, "#effaf6", "#fdeef4"),
        hanging(14, 0, 62, "⭐", 20, "#d6b4c8"), hanging(30, 0, 14, "☁️", 22, "#d6b4c8"), hanging(270, 0, 14, "☁️", 22, "#d6b4c8"), hanging(286, 0, 62, "🌙", 20, "#d6b4c8"),
        confetti(42, 16, (8, 8, 292, 410), ["#f8bbd0", "#b2dfdb", "#fff59d"], kinds=("dot", "star"), size=(3, 6), avoid=[(20, 30, 280, 240), (30, 240, 270, 410)]),
        tx("Baby Shower", 15, 40, 270, 58, V, 46, "#7e57c2", key="title"),
        eyebrow("join us to celebrate", 100, "#26a69a", size=9.5, ls=3),
        tx("Ananya", 20, 116, 260, 50, V, 40, "#ec407a"),
        tx("as she gets ready to welcome her little one!", 45, 166, 210, 36, P, 12.5, "#5d4a6a", italic=True, lh=1.4),
        st("🍼", 24, 186, 36), st("🧸", 240, 184, 38),
        panel(34, 214, 232, 128, "#ffffff", op=.85, r=18, stroke="#e1d5f5"),
        ww(224, "Sunday, 14 March 2027", "11:00 AM – 2:00 PM", "Lotus Banquet Hall, Andheri West, Mumbai", c1="#5e35b1", c2="#6d6080", x=42, w=216, venue_lines=2),
        pill_text("RSVP: Priya · +91 98200 12345", 150, 356, 220, 26, "#7e57c2", "#ffffff", key="contact"),
        st("🎀", 134, 388, 28),
    ),
    "inv-naming": inv(
        lin(180, "#fffaf0", "#fdebd3"),
        toran(0, leaf="#43a047", flower="#ffb300", alt="#ffe082", rope="#d84315"),
        tx("Namkaran Sanskar", 10, 42, 280, 52, V, 34, "#c2185b", key="title"),
        round_photo(150, 150, 104, "#ffd54f", 5, halo="#ffcc80"),
        st("👶", 196, 92, 40), st("⭐", 74, 104, 24), st("✨", 214, 186, 24),
        tx("Please join us to bless our little one", 30, 214, 240, 22, P, 13.5, "#6d4a2a", italic=True),
        divider(150, 248, 120, "#e0a040"),
        ww(258, "Sunday, 24 January 2027", "11:30 AM onwards", "Our home, 12 Lake View Road, Bengaluru", c1="#8d3a12", c2="#7a5a3a", venue_lines=2, x=30, w=240),
        tx("— The Reddy Family", 20, 348, 260, 30, H, 19, "#c2185b", key="host"),
        st("🪔", 20, 374, 34), st("🌼", 246, 376, 32),
    ),
    "inv-housewarming": inv(
        lin(180, "#fff8ec", "#ffe9c7"),
        toran(0),
        glow(150, 74, 110, "#ffcc80", layers=2, op=.3), st("🏡", 116, 40, 68),
        tx("Griha Pravesh", 15, 108, 270, 56, V, 44, "#a23a12", key="title"),
        tx("We are moving into our new home and would love you to bless it with us.", 40, 164, 220, 40, size=12, color="#6d4a2a", lh=1.4),
        divider(150, 214, 120, "#e08a2a"),
        ww(224, "Sunday, 7 February 2027", "Puja at 10:00 AM · Lunch at 1:00 PM", "Flat 402, Sunshine Residency", "Baner, Pune", c1="#7a2e0e", c2="#7a5a3a"),
        tx("The Deshpande Family", 20, 316, 260, 30, H, 20, "#a23a12", key="host"),
        pill_text("Call: +91 98765 43210", 150, 352, 180, 24, "#a23a12", "#ffffff", key="contact"),
        st("🪔", 18, 376, 36), st("🌼", 248, 378, 32),
    ),
    "inv-retirement": inv(
        lin(180, "#10234a", "#1d3f72"),
        confetti(43, 34, (8, 8, 292, 412), [GOLD, "#ffffff", "#8fb3ff"], size=(3, 7), avoid=[(20, 60, 280, 330), (30, 330, 270, 410)]),
        st("🎉", 14, 12, 44), st("🥂", 244, 14, 42),
        tx("Happy Retirement", 15, 64, 270, 54, V, 40, GOLD, key="title"),
        eyebrow("join us for a farewell to", 122, "#c7d4ee", size=9.5, ls=2.6),
        tx("Mr. R. K. Iyer", 20, 138, 260, 38, P, 28, "#ffffff", weight=700),
        tx("after 32 years of dedicated service", 30, 178, 240, 20, P, 12.5, "#c7d4ee", italic=True),
        panel(30, 212, 240, 104, "#ffffff", op=.1, r=16, stroke="#f3d77a"),
        tx("Wednesday, 31 March 2027", 36, 224, 228, 24, P, 16, GOLD, weight=700, key="date"),
        tx("5:00 PM · Conference Hall, 3rd Floor", 36, 250, 228, 18, size=12, color="#ffffff", key="time"),
        tx("High tea will be served", 36, 276, 228, 20, P, 13, "#c7d4ee", italic=True, key="venue"),
        tx("— Human Resources", 20, 336, 260, 28, H, 18, GOLD, key="host"),
        st("🎁", 132, 372, 34),
    ),
    "inv-holi-party": inv(
        solid("#ffffff"),
        splash(11, 6, 4, 90, "#ff4fa0"), splash(12, 298, 10, 90, "#ffd23f"), splash(13, 20, 400, 120, "#3ddc97"), splash(14, 290, 390, 130, "#5c7cfa"),
        splash(15, 284, 220, 44, "#ff8a3d"), splash(16, 14, 236, 40, "#b15cff"),
        eyebrow("you're invited to our", 62, "#7b2cbf", size=10, ls=3),
        tx("HOLI PARTY", 15, 78, 270, 56, B, 48, "#e91e63", ls=2, key="title"),
        tx("Colours · Music · Thandai · Fun", 30, 134, 240, 20, size=13, color="#7b2cbf", weight=700),
        panel(40, 166, 220, 132, "#ffffff", op=.92, r=18, stroke="#f1d1ff"),
        ww(178, "Monday, 22 March 2027", "10:00 AM onwards", "Green Park Society Lawn", c1="#3a1a5a", c2="#5d4a6a", serif=False, x=46, w=208),
        tx("Wear white · Bring your smile!", 46, 254, 208, 30, H, 14, "#e91e63"),
        pill_text("RSVP: +91 99887 66554", 150, 314, 180, 26, "#7b2cbf", "#ffffff", key="contact"),
        st("🎨", 128, 348, 44),
    ),
    "inv-garba": inv(
        rad(.5, .35, "#b0125b", "#3d0a3a"),
        lights(-4, ["#ffd54f", "#ff7043", "#66bb6a", "#42a5f5", "#ec407a"], n=12, sag=14),
        mandala(150, 430, 190, ["#ff9800", "#ffd54f", "#ec407a"], op=.55),
        sh(PILL, 143, 160, 7, 52, "#ffd54f", rot=-28), sh(PILL, 150, 160, 7, 52, "#ffd54f", rot=28),
        sh(CIRCLE, 128, 158, 9, 9, "#e53935"), sh(CIRCLE, 163, 158, 9, 9, "#43a047"),
        eyebrow("navratri special", 46, "#ffd54f", size=10.5, ls=4),
        tx("Garba Night", 15, 62, 270, 62, V, 52, "#ffffff", key="title"),
        tx("Dandiya · Live dhol · Prizes for best dressed", 10, 128, 280, 22, size=11.5, color="#ffe0f0"),
        st("💃", 64, 160, 50), st("🥁", 192, 164, 44),
        panel(30, 218, 240, 98, "#000000", op=.25, r=16, stroke="#ffd54f"),
        ww(228, "Saturday, 2 October 2027", "8:00 PM onwards", "Club House Ground, Vastrapur", c1="#ffd54f", c2="#ffe0f0", serif=False, x=36, w=228),
        pill_text("Entry passes: +91 98250 11223", 150, 332, 220, 26, "#ffd54f", "#5a0a3a", key="contact"),
    ),
    "inv-diwali-puja": inv(
        rad(.5, .3, "#7a1020", "#3a0610"),
        frame(12, "#d4af37", IW, IH, sw=1.4, r=4, double=5), corners(12, "#d4af37", IW, IH, size=10),
        mandala(150, 66, 96, ["#d4af37", "#f3d77a", "#7a1020"], op=.85), st("🪔", 132, 50, 36),
        tx("Diwali", 20, 118, 260, 56, V, 48, GOLD, key="title"),
        tx("LAKSHMI PUJA", 20, 172, 260, 26, B, 19, "#ffffff", ls=6),
        tx("We warmly invite you and your family to join us for puja and dinner.", 40, 202, 220, 40, size=12, color="#f8e3cf", lh=1.4),
        divider(150, 252, 120, "#d4af37"),
        tx("Friday, 29 October 2027", 20, 262, 260, 24, P, 16, GOLD, weight=700, key="date"),
        tx("Puja at 7:00 PM · Dinner follows", 20, 286, 260, 18, size=12, color="#f8e3cf", key="time"),
        tx("Agarwal Niwas, Civil Lines, Jaipur", 20, 308, 260, 20, P, 13.5, "#ffffff", weight=700, key="venue"),
        tx("— The Agarwal Family", 20, 336, 260, 30, H, 19, GOLD, key="host"),
        [st("🪔", 34 + i * 54, 372, 28) for i in range(5)],
    ),
    "inv-christmas-party": inv(
        rad(.5, .3, "#1f6b3a", "#0b2e18"),
        lights(-4, ["#ff5252", "#ffd54f", "#40c4ff", "#ffffff"], n=12, sag=14),
        confetti(44, 34, (8, 30, 292, 360), ["#ffffff"], kinds=("dot", "star"), size=(2, 5), op=.7, avoid=[(20, 40, 280, 340)]),
        st("🎄", 116, 34, 68),
        tx("Christmas Party", 15, 104, 270, 56, V, 42, "#ffffff", key="title"),
        tx("Secret Santa · Carols · Cake", 20, 158, 260, 20, size=13, color=GOLD, weight=700),
        panel(30, 190, 240, 98, "#ffffff", op=.1, r=16, stroke="#f3d77a"),
        ww(200, "Friday, 24 December 2027", "4:00 PM onwards", "Cafeteria, Block B", c1="#ffffff", c2="#cfe8d6"),
        tx("Dress code: something red!", 20, 296, 260, 30, H, 15, "#ff8a80"),
        tx("— The Fun Committee", 20, 324, 260, 28, H, 18, GOLD, key="host"),
        sh(CIRCLE, -40, 360, 170, 110, "#ffffff"), sh(CIRCLE, 100, 370, 150, 100, "#eef3f0"), sh(CIRCLE, 200, 356, 160, 120, "#ffffff"),
        st("⛄", 28, 352, 46), st("🎁", 232, 362, 38), st("🎅", 132, 366, 38),
    ),
    "inv-opening": inv(
        rad(.5, .3, "#1c4a32", "#0b2216"),
        confetti(45, 30, (8, 8, 292, 412), [GOLD, "#ffffff"], kinds=("star", "dot"), size=(2, 6), avoid=[(20, 40, 280, 380)]),
        sh(RECT, 0, 18, IW, 22, "#c62828"), sh(RECT, 0, 22, IW, 2, GOLD), sh(RECT, 0, 34, IW, 2, GOLD), st("🎀", 128, 4, 46),
        st("✂️", 252, 42, 30, rot=-20),
        tx("GRAND", 20, 66, 260, 62, B, 56, GOLD, ls=8, key="title"),
        tx("OPENING", 20, 124, 260, 50, B, 40, "#ffffff", ls=6),
        tx("Green Leaf Organics", 20, 178, 260, 32, P, 21, "#cdebd8", italic=True, key="host"),
        divider(150, 220, 120, GOLD),
        ww(232, "Friday, 5 March 2027", "10:00 AM", "Shop 4, Lake View Plaza", "Baner, Pune", c1="#ffffff", c2="#cdebd8", serif=False),
        pill_text("Call 020 1234 5678", 150, 330, 170, 26, GOLD, "#0b2216", key="contact"),
        st("🌿", 20, 364, 40), st("🎊", 132, 366, 36), st("🌿", 240, 364, 40, rot=0),
    ),
    "inv-silver-jubilee": inv(
        lin(180, "#fbfcfe", "#e8edf3"),
        frame(12, "#9aa7b8", IW, IH, sw=1.4, r=4, double=5), corners(12, "#9aa7b8", IW, IH, size=10),
        dots(150, 74, 52, 32, 3, "#9aa7b8"), sh(CIRCLE, 108, 32, 84, 84, None, stroke="#7d8aa0", sw=2),
        tx("25", 100, 42, 100, 64, B, 50, "#5f6b80"),
        st("💍", 220, 34, 32), st("✨", 50, 40, 24),
        tx("Silver Jubilee", 20, 128, 260, 54, V, 42, "#4a5568", key="title"),
        tx("Please join us in celebrating the 25th wedding anniversary of", 40, 182, 220, 36, P, 12, "#5f6b80", italic=True, lh=1.4),
        tx("Suresh & Kavita", 20, 220, 260, 36, P, 24, "#2d3748", weight=700),
        divider(150, 264, 120, "#9aa7b8"),
        ww(272, "Saturday, 20 February 2027", "7:30 PM onwards · Dinner follows", "The Grand Ballroom, Hotel Residency, Lucknow", c1="#2d3748", c2="#5f6b80", venue_lines=2, x=30, w=240),
        tx("With love, Rohan & Ishita", 20, 362, 260, 30, H, 18, "#4a5568", key="host"),
    ),
    "inv-anniv-dinner": inv(
        lin(180, "#fff6f3", "#fbdcd6"),
        blob(300, 0, 170, "#f8c4bb", .5), blob(0, 420, 190, "#f8c4bb", .5),
        st("🥂", 18, 14, 42), st("🌹", 246, 16, 40),
        tx("Anniversary Dinner", 10, 54, 280, 52, V, 34, "#a0293b", key="title"),
        eyebrow("celebrating 10 years of togetherness", 104, "#b5566a", size=9, ls=2),
        polaroid(92, 126, 116, 124, rot=-3, bottom=18),
        st("❤️", 196, 120, 30),
        ww(262, "Saturday, 10 April 2027", "8:00 PM", "Olive Bistro, Bandra West, Mumbai", c1="#7a1a2a", c2="#8a5a62"),
        pill_text("RSVP: Aman · +91 98111 22334", 150, 340, 210, 26, "#a0293b", "#ffffff", key="contact"),
        st("🌹", 22, 372, 34), st("🕯️", 136, 372, 30), st("🌹", 244, 372, 34),
    ),
    "inv-townhall": inv(
        lin(110, "#ffffff", "#eef3fb"),
        sh(RECT, 0, 0, 150, 300, "#12306b"), sh(CIRCLE, 40, 226, 100, 100, "#1f4ea3", op=.6), sh(CIRCLE, -60, -60, 150, 150, "#1f4ea3", op=.5),
        dots(75, 76, 40, 24, 2.4, "#ffc94d", op=.8),
        st("📣", 51, 52, 48),
        tx("ANNUAL", 10, 136, 130, 28, B, 22, "#ffc94d", ls=4),
        tx("TOWN HALL", 10, 162, 130, 30, B, 22, "#ffffff", ls=1),
        sh(RECT, 50, 200, 50, 3, "#ffc94d"),
        tx("Annual Town Hall 2027", 168, 22, 244, 30, P, 19, "#12306b", weight=700, align=Align.Left, key="title"),
        tx("Join leadership for year-end highlights, awards and the road ahead.", 168, 54, 236, 36, size=11.5, color="#4a5a75", align=Align.Left, lh=1.4),
        sh(RECT, 168, 98, 40, 3, "#ffc94d"),
        tx("📅  Thursday, 28 January 2027", 168, 112, 240, 22, size=13, color="#12306b", weight=700, align=Align.Left, key="date"),
        tx("🕒  3:00 PM – 5:00 PM", 168, 138, 240, 22, size=13, color="#12306b", weight=700, align=Align.Left, key="time"),
        tx("📍  Conference Hall B, 4th Floor", 168, 164, 240, 22, size=13, color="#12306b", weight=700, align=Align.Left, key="venue"),
        tx("Tower 2, Business Park, Gurugram", 190, 186, 220, 18, size=11.5, color="#4a5a75", align=Align.Left, key="address"),
        sh(RECT, 168, 222, 236, 1, "#d0d9e8"),
        tx("Hosted by HR & Admin", 168, 232, 236, 20, size=11.5, color="#4a5a75", italic=True, align=Align.Left, key="host"),
        tx("Queries: hr@company.com", 168, 254, 236, 20, size=11.5, color="#1f4ea3", weight=700, align=Align.Left, key="contact"),
        w=420, h=300,
    ),
}
