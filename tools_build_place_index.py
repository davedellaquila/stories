#!/usr/bin/env python3
"""Generate story-place-index.json — the story<->place mention index behind
the Gazette's bidirectional story/Places links. Derived from the links
actually on the story pages (pages are the source of truth): every
places.fiddletowngazette.com link in a story becomes one mention.
Events Buddy consumes this file (served at
https://stories.fiddletowngazette.com/story-place-index.json) to render the
Stories section on each place's detail page.
"""
import json, re
from pathlib import Path
from lxml import html as lh

REPO = Path(__file__).resolve().parent
STOCKPILE = REPO.parent / "stories-stockpile"
BASE = "https://stories.fiddletowngazette.com"

# slug -> (status, date) from QUEUE.md, Dec 15, 2026
SCHEDULE = {
    "kit-carson": ("published", "2026-11-15"),
    "snowshoe-thompson": ("published", "2026-11-15"),
    "mormon-emigrant-trail": ("published", "2026-11-29"),
    "sutters-fort": ("published", "2026-12-06"),
    "jose-maria-amador": ("published", "2026-12-13"),
    "cook-s-station": ("stockpiled", "2026-12-20"),
    "ham-s-station": ("stockpiled", "2026-12-27"),
    "oldest-vines": ("stockpiled", "2027-01-03"),
    "great-immigration": ("stockpiled", "2027-01-10"),
    "donner-party": ("stockpiled", "2027-01-17"),
    "bear-flag-revolt": ("stockpiled", "2027-01-24"),
    "mexican-american-war": ("stockpiled", "2027-01-31"),
    "kearny-s-army-of-the-west": ("stockpiled", "2027-02-07"),
    "the-palace-at-76-main": ("stockpiled", "2027-02-14"),
    "buena-vista-store-saloon": ("stockpiled", "2027-02-21"),
}

def scan(page: Path):
    doc = lh.parse(str(page)).getroot()
    h1 = doc.find(".//h1")
    title = re.sub(r"\s+", " ", h1.text_content()).strip() if h1 is not None else page.parent.name
    places = []
    seen = set()
    for a in doc.findall(".//a[@href]"):
        href = a.get("href") or ""
        m = re.search(r"#/place/([a-z0-9\-]+)", href)
        if m and m.group(1) not in seen:
            seen.add(m.group(1))
            places.append({
                "slug": m.group(1),
                "name": re.sub(r"\s+", " ", a.text_content()).strip(),
                "url": f"https://places.fiddletowngazette.com/?place={m.group(1)}#/place/{m.group(1)}",
            })
    return title, places

def main():
    stories = []
    for slug, (status, date) in SCHEDULE.items():
        page = (REPO / slug / "index.html") if status == "published" else (STOCKPILE / slug / "index.html")
        if not page.exists():
            print("missing page:", slug)
            continue
        title, places = scan(page)
        stories.append({
            "story_slug": slug,
            "title": title,
            "url": f"{BASE}/{slug}/",
            "status": status,
            "date": date,
            "places": places,
        })
    index = {
        "version": 1,
        "updated": "2026-12-15",
        "note": "One entry per story; 'places' lists the Places records the story links to (first substantive mention, linked on the story page). Only status=published stories should be surfaced on place detail pages.",
        "stories": stories,
    }
    out = REPO / "story-place-index.json"
    out.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    for s in stories:
        print(f"{s['status']:10s} {s['story_slug']:28s} {len(s['places'])} places: {[p['slug'] for p in s['places']]}")

    # Place-keyed derivative for Events Buddy's Places detail view
    # (story-places.json): PUBLISHED stories only, keyed by place slug.
    # Dual-attach: Ham's Station has two DB records for one place (the
    # operating cafe and the historic marker); a mention of Ham's Station
    # attaches to both.
    DUAL = {"hams-station-cafe": ["hams-station-cafe", "hams-station"]}
    by_place = {}
    for s in stories:
        if s["status"] != "published":
            continue
        entry = {"title": s["title"], "url": s["url"], "date": s["date"]}
        for p in s["places"]:
            for slug in DUAL.get(p["slug"], [p["slug"]]):
                by_place.setdefault(slug, []).append(entry)
    derivative = {"generated": "2026-12-15", "places": by_place}
    (REPO / "story-places.json").write_text(
        json.dumps(derivative, ensure_ascii=False, indent=1), encoding="utf-8")
    print("story-places.json:", {k: len(v) for k, v in sorted(by_place.items())})

if __name__ == "__main__":
    main()
