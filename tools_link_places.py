#!/usr/bin/env python3
"""Insert Places links into a story page: wrap the first body mention of each
phrase in a link to its Places detail page. Skips nav/TOC/header/footer and
anything already inside a link. Usage: tools_link_places.py <story-dir> <phrase=slug> [...]
"""
import sys
from pathlib import Path
from lxml import html as lh

BASE = "https://places.fiddletowngazette.com/?place={s}#/place/{s}"
SKIP_ANCESTORS = {"nav", "header", "footer", "script", "style", "a", "head", "title"}

def ancestors_ok(el):
    a = el
    while a is not None:
        if a.tag in SKIP_ANCESTORS:
            return False
        cls = (a.get("class") or "")
        if "toc" in cls.split():
            return False
        a = a.getparent()
    return True

def segments(root):
    """Yield (kind, element, text) for every text segment in document order:
    kind 'text' -> element.text ; kind 'tail' -> element.tail (element is the
    preceding sibling/child whose tail it is)."""
    for el in root.iter():
        if el.text and ancestors_ok(el):
            yield ("text", el, el.text)
        if el.tail and ancestors_ok(el):
            yield ("tail", el, el.tail)

def wrap(root, phrase, slug):
    url = BASE.format(s=slug)
    for kind, el, text in segments(root):
        i = text.find(phrase)
        if i < 0:
            continue
        before, after = text[:i], text[i + len(phrase):]
        a = el.makeelement("a", {"href": url})
        a.text = phrase
        a.tail = after
        if kind == "text":
            el.text = before
            el.insert(0, a)
        else:
            el.tail = before
            parent = el.getparent()
            parent.insert(list(parent).index(el) + 1, a)
        return True
    return False

def main():
    story_dir = Path(sys.argv[1])
    pairs = [arg.split("=", 1) for arg in sys.argv[2:]]
    page = story_dir / "index.html"
    doc = lh.parse(str(page))
    root = doc.getroot()
    done = []
    for phrase, slug in pairs:
        if wrap(root, phrase, slug):
            done.append((phrase, slug))
        else:
            print(f"  !! NOT FOUND: {phrase!r} in {story_dir.name}")
    out = lh.tostring(doc, method="html", encoding="unicode", doctype="<!DOCTYPE html>")
    page.write_text(out, encoding="utf-8")
    for phrase, slug in done:
        print(f"  linked: {phrase} -> {slug}")

if __name__ == "__main__":
    main()
