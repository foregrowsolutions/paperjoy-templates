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

# The version each template had before this redesign; the redesign is that version + 1.
# Kept fixed so later builds don't raise the version again.
BEFORE = {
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


def apply(templates):
    ids = {t["id"] for t in templates}
    unknown = set(REDESIGN) - ids
    assert not unknown, f"redesign for unknown templates: {unknown}"
    for t in templates:
        d = REDESIGN.get(t["id"])
        if d is None:
            continue
        old = t["design"]
        assert (d["w"], d["h"]) == (old["w"], old["h"]), f"{t['id']}: size changed"
        old_keys = sorted(e["key"] for e in old["els"] if e.get("key"))
        new_keys = sorted(e["key"] for e in d["els"] if e.get("key"))
        assert old_keys == new_keys, f"{t['id']}: keyed fields changed {old_keys} -> {new_keys}"
        t["design"] = d
        t["version"] = BEFORE.get(t["id"], t["version"]) + 1
