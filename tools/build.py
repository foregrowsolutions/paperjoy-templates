"""
Builds the files the Paperjoy app downloads:

  catalog.json                        list of templates, festival dates, sizes and checksums
  templates/<id>/v<version>.json      one editable template (the design or letterhead)
  pictures/tpl-<checksum>.webp        pictures used inside templates (sources: tools/pictures, see pic() in dsl.py)

Run from the repository root:   python3 tools/build.py
Then commit and push. Phones see the change the next time they open the Templates tab online.

To add a template: add it to tools/new_templates.py (copy one that looks similar).
To change a template: edit it and raise its version (version=2 …) — phones then offer "Update".
Old versions stay in the repository so designs people already made are never affected.
"""
import datetime
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from base_templates import BASE  # noqa: E402
from new_templates import NEW  # noqa: E402
from occasions import OCCASIONS  # noqa: E402
import dsl  # noqa: E402
import text_fit  # noqa: E402
import redesign  # noqa: E402
from more_templates import MORE  # noqa: E402
import birthday_pictures  # noqa: E402
import festival_pictures  # noqa: E402
from shop_posters import SHOP  # noqa: E402
from premium import PREMIUM  # noqa: E402
from new_year_photo import NEW_YEAR_PHOTO  # noqa: E402
from new_year_frames import NEW_YEAR_FRAMES  # noqa: E402

# Resumes need app version with the resume editor (26 December 2026); older versions skip them. False hides them from the catalogue.
PUBLISH_RESUMES = True

# occasions for the templates that came from the app
BASE_OCCASIONS = {"fs-diwali": "diwali"}

KINDS = {"Card", "Invite", "Poster", "Letterhead", "Resume"}
EL_TYPES = {"text", "sticker", "shape", "image"}
FONTS = {"Modern", "Elegant", "Script", "Handwritten", "Display"}
# a template's pictures together: keeps downloads quick on mobile data
MAX_PICTURES = 900 * 1024
SHAPES = {"Rect", "Circle", "Pill", "Triangle", "Star", "Line"}


def pictures(t):
    """The published names of the pictures a template uses."""
    person = (t.get("resume") or {}).get("person") or {}
    return sorted({e["src"] for e in (t["design"] or {"els": []})["els"] if e.get("src")} | {p for p in [person.get("pic")] if p})


def check(t, occasion_ids):
    where = t["id"]
    assert t["kind"] in KINDS, f"{where}: unknown kind {t['kind']}"
    assert t["occasion"] is None or t["occasion"] in occasion_ids, f"{where}: unknown occasion {t['occasion']}"
    if t["kind"] == "Letterhead":
        assert t["letterhead"], f"{where}: letterhead missing"
        return
    if t["kind"] == "Resume":
        assert t["resume"] and t["resume"]["sections"], f"{where}: resume missing"
        return
    d = t["design"]
    assert d and d["w"] > 0 and d["h"] > 0, f"{where}: design missing"
    ids = [e["id"] for e in d["els"]]
    assert len(ids) == len(set(ids)), f"{where}: repeated element id"
    for e in d["els"]:
        assert e["t"] in EL_TYPES, f"{where}: bad element type {e['t']}"
        assert e["w"] > 0 and e["h"] > 0, f"{where}: element {e['id']} has no size"
        if e["t"] == "text":
            assert e["font"] in FONTS and e["text"].strip(), f"{where}: bad text element {e['id']}"
        if e["t"] == "shape":
            assert e["shape"] in SHAPES, f"{where}: bad shape {e['id']}"
        if e.get("src"):
            assert e["t"] == "image" and e["src"] in dsl.PICTURES, f"{where}: unknown picture {e['src']}"
    assert sum(len(dsl.PICTURES[n]) for n in pictures(t)) <= MAX_PICTURES, f"{where}: its pictures are too big, make them smaller"


def same(a, b, key=None):
    """True when two templates differ only by rounding (a Mac and GitHub can disagree in the last digit, or give -180 for 180)."""
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        d = abs(a - b)
        return min(d % 360, 360 - d % 360) <= .11 if key == "rot" else d <= .0011
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k], k) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b


def fit_phone_fonts(templates):
    """
    Some phones replace every font with their own wider one, which broke long words in two. tools/phone_fonts.json holds
    the text sizes and boxes that still fit there. To change one of those designs again, raise its version in that file.
    """
    fixes = json.load(open(os.path.join(HERE, "phone_fonts.json"), encoding="utf-8"))
    for t in templates:
        fix = fixes.pop(t["id"], None)
        if not fix:
            continue
        assert fix["version"] > t["version"], f"{t['id']}: raise its version in phone_fonts.json above {t['version']}"
        words = dict(fix["text"])
        for e in t["design"]["els"]:
            if e["t"] == "text" and e["text"] in words:
                e.update(words[e["text"]])
        missing = set(words) - {e.get("text") for e in t["design"]["els"]}
        assert not missing, f"{t['id']}: phone_fonts.json names words that are not in the design: {missing}"
        t["version"] = fix["version"]
    assert not fixes, f"phone_fonts.json names unknown templates: {list(fixes)}"


def main():
    for t in BASE:
        t["occasion"] = BASE_OCCASIONS.get(t["id"])
    templates = BASE + NEW
    text_fit.apply(templates)
    redesign.apply(templates)
    templates = templates + MORE
    birthday_pictures.apply(templates)
    festival_pictures.apply(templates)
    templates = templates + SHOP
    fit_phone_fonts(templates)
    # first in the list: the app shows new designs in this order
    templates = NEW_YEAR_FRAMES + NEW_YEAR_PHOTO + templates
    # resumes hold words, not placed pieces: the app lays them out, so the two steps above don't apply
    if PUBLISH_RESUMES:
        from resumes import templates as resume_templates
        templates = templates + resume_templates()
    ids = [t["id"] for t in templates]
    assert PREMIUM <= set(ids), f"premium.py names unknown templates: {PREMIUM - set(ids)}"
    for t in templates:
        t["premium"] = t["id"] in PREMIUM
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"repeated template ids: {dup}"
    occasion_ids = {o["id"] for o in OCCASIONS}
    for o in OCCASIONS:
        for dt in o.get("dates", []):
            datetime.date.fromisoformat(dt)
        assert ("every" in o) != ("dates" in o), f"{o['id']}: give either every or dates"

    entries = []
    for t in templates:
        check(t, occasion_ids)
        names = pictures(t)
        # v 2 = has pictures: apps too old to show them ask for an update instead (a resume still works there, with a simple drawing)
        body = {"format": "paperjoy-template", "v": 2 if names and t["design"] else 1, "id": t["id"], "version": t["version"], "kind": t["kind"].lower()}
        if t["kind"] == "Letterhead":
            body["letterhead"] = t["letterhead"]
        elif t["kind"] == "Resume":
            body["resume"] = t["resume"]
        else:
            body["design"] = t["design"]
        data = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        rel = f"templates/{t['id']}/v{t['version']}.json"
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if os.path.exists(path):
            old = open(path, "rb").read()
            # a published version must never change: phones check its checksum
            if old != data and same(json.loads(old), body):
                data = old  # only rounding noise between computers: the published file stays as it is
            if old != data:
                sys.exit(f"{rel} already exists with different content. Raise the version of '{t['id']}' instead of changing it.")
        else:
            open(path, "wb").write(data)
        d = t["design"]
        size = (d["w"], d["h"]) if d else (794, 1123) if t["kind"] == "Resume" else (420, 594)
        entries.append({
            "id": t["id"], "title": t["title"], "kind": t["kind"].lower(), "category": t["category"], "premium": t["premium"],
            "version": t["version"], "description": t["description"], "tags": t["tags"], "occasion": t["occasion"],
            "w": size[0], "h": size[1],
            "path": rel, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
        })
        for n in names:
            os.makedirs(os.path.join(ROOT, "pictures"), exist_ok=True)
            with open(os.path.join(ROOT, "pictures", n), "wb") as f:
                f.write(dsl.PICTURES[n])
        if names:
            entries[-1]["pics"] = sum(len(dsl.PICTURES[n]) for n in names)

    out = os.path.join(ROOT, "catalog.json")
    updated = datetime.date.today().isoformat()
    if os.path.exists(out):
        old = json.load(open(out, encoding="utf-8"))
        if old.get("templates") == entries and old.get("occasions") == OCCASIONS:
            updated = old.get("updated", updated)
    catalog = {
        "format": "paperjoy-catalog", "v": 1,
        "updated": updated,
        "occasions": OCCASIONS,
        "templates": entries,
    }
    with open(out, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=1)
    kinds = {k: sum(1 for t in templates if t["kind"] == k) for k in sorted(KINDS)}
    seasonal = sum(1 for t in templates if t["occasion"])
    print(f"{len(templates)} templates ({kinds}), {seasonal} tied to {len(OCCASIONS)} occasions")


if __name__ == "__main__":
    main()
