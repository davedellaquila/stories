#!/usr/bin/env python3
"""Link EVERY eligible body mention of each phrase to its Places detail page.
Eligible: text in body copy — paragraphs, captions, list items, fact/route
blocks, place-card titles. Excluded: nav/TOC, header, footer, scripts, styles,
buttons, headings (except inside div.place cards), source lists, photo-credit
lines, and text already inside a link.
Usage: tools_link_places_all.py <index.html> <phrase=slug> [...]  (longest first)
"""
import sys
from pathlib import Path
from lxml import html as lh

BASE = "https://places.fiddletowngazette.com/?place={s}#/place/{s}"
BLOCK_ANCESTOR_TAGS = {"nav", "header", "footer", "script", "style", "button", "a"}
BLOCK_CLASSES = {"toc", "sources"}

def eligible(el):
    chain = []
    a = el
    while a is not None:
        chain.append(a)
        a = a.getparent()
    in_place_card = any("place" in (x.get("class") or "").split() for x in chain)
    for x in chain:
        if x.tag in BLOCK_ANCESTOR_TAGS:
            return False
        if BLOCK_CLASSES & set((x.get("class") or "").split()):
            return False
        if x.tag in ("h1", "h2", "h3") and not in_place_card:
            return False
    # photo-credit / sources paragraphs: skip <p> whose text starts with Photo
    if el.tag == "p" or (el.getparent() is not None and el.getparent().tag == "p"):
        p = el if el.tag == "p" else el.getparent()
        t = (p.text_content() or "").lstrip()
        if t.startswith(("Photo credit", "Photographs:", "Photos:")):
            return False
    return True

def eligible_tail(el):
    # A tail is text of the PARENT element, following el — judge it by the
    # parent's chain, not el's (a tail after a link is ordinary body text).
    p = el.getparent()
    return p is not None and eligible(p)

def segments(root):
    for el in root.iter():
        if el.text and eligible(el):
            yield ("text", el, el.text)
        if el.tail and eligible_tail(el):
            yield ("tail", el, el.tail)

def wrap_all(root, phrase, slug):
    url = BASE.format(s=slug)
    n = 0
    # re-scan after each wrap: the DOM changed
    while True:
        hit = None
        for kind, el, text in segments(root):
            i = text.find(phrase)
            if i >= 0:
                hit = (kind, el, text, i)
                break
        if not hit:
            return n
        kind, el, text, i = hit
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
        n += 1

def main():
    page = Path(sys.argv[1])
    pairs = [arg.split("=", 1) for arg in sys.argv[2:]]
    doc = lh.parse(str(page))
    root = doc.getroot()
    for phrase, slug in pairs:
        n = wrap_all(root, phrase, slug)
        print(f"  {phrase} -> {slug}: {n} newly linked")
    out = lh.tostring(doc, method="html", encoding="unicode", doctype="<!DOCTYPE html>")
    page.write_text(out, encoding="utf-8")

if __name__ == "__main__":
    main()
