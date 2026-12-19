"""
Version 2 of templates whose text was too big for its box on phones.

Measured with the standard Android fonts (Dancing Script, Noto Serif, Coming Soon, Roboto):
at the old size these titles wrapped onto a second line and ran into the text below,
or a long word was split in the middle. Each entry is the text and its new size.
Version 1 stays published, so designs people already made are unchanged.
"""

TEXT_FIT = {
    "an-hearts": {"With love, The Sharma Family": 18},
    "bd-confetti": {"BIRTHDAY": 57},
    "fs-bhai-dooj": {"For the brother who is always there for me.": 16},
    "fs-christmas": {"Merry Christmas": 44},
    "fs-fathers-day": {"To my first hero and forever friend.": 15},
    "fs-independence": {"Independence Day": 28},
    "fs-karwa-chauth": {"Happy Karwa Chauth": 34},
    "fs-mothers-day": {"Thank you for your endless love, Maa.": 17},
    "fs-rakhi": {"A thread of love, a promise for life.": 16},
    "fs-shivratri": {"Happy Maha Shivratri": 33},
    "inv-baby-shower": {"as she gets ready to welcome her little one!": 11},
    "inv-engage": {"Sneha  ♥  Rohan": 39},
    "inv-holi-party": {"HOLI PARTY": 49},
    "inv-townhall": {"ANNUAL": 29},
    "po-ganesh-status": {"Ganpati Bappa Morya!": 32},
    "po-meeting": {"Annual General Meeting": 20},
    "po-newyear-sale": {"NEW YEAR": 37},
    "po-notice": {"Office will remain closed": 20},
    "po-sale": {"UP TO 50% OFF": 28},
}


def apply(templates):
    """Sets the new sizes and makes these templates version 2."""
    for t in templates:
        fit = TEXT_FIT.get(t["id"])
        if not fit or not t.get("design"):
            continue
        found = set()
        for e in t["design"]["els"]:
            if e["t"] == "text" and e["text"] in fit:
                e["size"] = fit[e["text"]]
                found.add(e["text"])
        missing = set(fit) - found
        assert not missing, f"{t['id']}: text not found: {missing}"
        t["version"] = max(t["version"], 2)
