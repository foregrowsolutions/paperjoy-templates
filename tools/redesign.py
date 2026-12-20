"""
The December 2026 redesign: new artwork for every card, invitation and poster.

Each redesigned template keeps its id, texts and keyed fields but gets a new design and the next
version number, so phones offer "Update" and designs people already made from the old version stay as they were.
"""
from redesign_cards import REDESIGN as CARDS
from redesign_festivals import REDESIGN as FESTIVALS
from redesign_invites import REDESIGN as INVITES
from redesign_posters import REDESIGN as POSTERS

REDESIGN = {**CARDS, **FESTIVALS, **INVITES, **POSTERS}


def _c(h):
    return int("ff" + h.lstrip("#"), 16)


# Letterheads move to the new header styles (app version with Flow/Split/Crest/Arc/Facet/Ribbon).
# id: (style, main colour, accent, title, description)
LETTERHEADS = {
    "lh-wave": ("Flow", "#5b3fd6", "#9d8cff", "Corporate Wave", "Flowing gradient wave header and matching footer. Perfect for quotations and office letters."),
    "lh-teal": ("Flow", "#0f766e", "#5eead4", "Teal Wave", "Fresh teal gradient waves for clinics, consultants and startups."),
    "lh-band": ("Split", "#0f4c81", "#5aa9e6", "Bold Band", "Angled colour panel with your logo, and phone, e-mail and website on the right."),
    "lh-charcoal": ("Ribbon", "#1f2937", "#c9a227", "Charcoal & Gold", "Serious charcoal and gold letterhead with a serif name, for law firms and CAs."),
    "lh-classic": ("Crest", "#7a5c2e", "#c9a24a", "Classic Serif", "Centred crest with an ornamental rule and a fine page border — timeless and formal."),
    "lh-royal": ("Crest", "#7a1022", "#d4a017", "Royal Maroon", "Maroon and gold crest with a framed page, for trusts, schools and family businesses."),
    "lh-minimal": ("Arc", "#16805a", "#4cc79a", "Modern Minimal", "Clean layout with soft overlapping circles in the corners."),
    "lh-sage": ("Arc", "#4d7c5a", "#a7c4a0", "Sage Minimal", "Calm sage-green circles for wellness, yoga and organic brands."),
    "lh-corner": ("Facet", "#e0582b", "#ffb347", "Geo Corner", "Bold geometric facets in the corners for creative studios and agencies."),
    "lh-navy-corner": ("Facet", "#1e3a5f", "#f97316", "Navy Corner", "Confident navy and orange facets for builders, agencies and traders."),
}

# The version each template had before this redesign; the redesign is that version + 1.
# Kept fixed so later builds don't raise the version again.
BEFORE = {
    "lh-wave": 2,
    "lh-band": 1,
    "lh-classic": 1,
    "lh-minimal": 1,
    "lh-corner": 1,
    "lh-royal": 1,
    "lh-teal": 1,
    "lh-charcoal": 1,
    "lh-navy-corner": 1,
    "lh-sage": 1,
    "bd-balloons": 2,
    "bd-confetti": 2,
    "an-hearts": 2,
    "an-gold": 1,
    "fs-diwali": 1,
    "ty-bloom": 1,
    "gw-sunny": 1,
    "cg-win": 1,
    "inv-wedding": 2,
    "inv-kids": 1,
    "inv-opening": 1,
    "inv-townhall": 2,
    "inv-engage": 2,
    "po-sale": 2,
    "po-holi": 1,
    "po-notice": 2,
    "fs-christmas": 2,
    "fs-christmas-photo": 1,
    "fs-newyear": 1,
    "fs-lohri": 1,
    "fs-sankranti": 1,
    "fs-republic": 1,
    "fs-valentine": 1,
    "fs-shivratri": 2,
    "fs-womens-day": 1,
    "fs-eid": 1,
    "fs-eid-adha": 1,
    "fs-holi": 1,
    "fs-ugadi": 1,
    "fs-mothers-day": 2,
    "fs-fathers-day": 2,
    "fs-independence": 2,
    "fs-rakhi": 2,
    "fs-janmashtami": 1,
    "fs-ganesh": 1,
    "fs-teachers-day": 1,
    "fs-onam": 1,
    "fs-dussehra": 1,
    "fs-karwa-chauth": 2,
    "fs-diwali-gold": 1,
    "fs-bhai-dooj": 2,
    "fs-chhath": 1,
    "fs-childrens-day": 1,
    "bd-dino": 1,
    "bd-elegant": 1,
    "inv-housewarming": 1,
    "inv-baby-shower": 2,
    "inv-naming": 1,
    "inv-retirement": 1,
    "inv-holi-party": 2,
    "inv-garba": 1,
    "inv-diwali-puja": 1,
    "inv-christmas-party": 1,
    "po-diwali-sale": 1,
    "po-newyear-sale": 2,
    "po-grand-opening": 1,
    "po-meeting": 2,
    "po-independence": 1,
    "po-eid-wishes": 1,
    "po-ganesh-status": 2,
    "bd-unicorn": 1,
    "bd-golden-50": 1,
    "bd-bestie": 1,
    "inv-silver-jubilee": 1,
    "inv-anniv-dinner": 1,
    "baby-girl": 1,
    "baby-boy": 1,
}


def _on_card(e, w, h):
    """False for a piece that lies wholly outside the card, even after rotation: no one can see it."""
    import math
    ex, ey, ew, eh = e["x"], e["y"], e["w"], e["h"]
    # a rotated box's extent around its centre
    r = math.radians(e.get("rot") or 0)
    hw = (abs(ew * math.cos(r)) + abs(eh * math.sin(r))) / 2
    hh = (abs(ew * math.sin(r)) + abs(eh * math.cos(r))) / 2
    cx, cy = ex + ew / 2, ey + eh / 2
    return not (cx + hw < 0 or cy + hh < 0 or cx - hw > w or cy - hh > h)


def apply(templates):
    ids = {t["id"] for t in templates}
    unknown = set(REDESIGN) - ids
    assert not unknown, f"redesign for unknown templates: {unknown}"
    for t in templates:
        if t["id"] in LETTERHEADS:
            style, col, acc, title, desc = LETTERHEADS[t["id"]]
            t["letterhead"] = {"style": style, "color": _c(col), "accent": _c(acc)}
            t["title"], t["description"] = title, desc
            t["version"] = BEFORE.get(t["id"], t["version"]) + 1
            continue
        d = REDESIGN.get(t["id"])
        if d is None:
            continue
        old = t["design"]
        assert (d["w"], d["h"]) == (old["w"], old["h"]), f"{t['id']}: size changed"
        old_keys = sorted(e["key"] for e in old["els"] if e.get("key"))
        new_keys = sorted(e["key"] for e in d["els"] if e.get("key"))
        assert old_keys == new_keys, f"{t['id']}: keyed fields changed {old_keys} -> {new_keys}"
        kept = [e for e in d["els"] if _on_card(e, d["w"], d["h"])]
        trimmed = len(kept) < len(d["els"])
        t["design"] = {**d, "els": kept}
        # +2: the first redesign (published) still had pieces outside the card that no one could see
        t["version"] = BEFORE.get(t["id"], t["version"]) + (2 if trimmed else 1)
