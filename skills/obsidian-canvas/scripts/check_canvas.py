#!/usr/bin/env python3
"""Check an Obsidian .canvas file before you hand it over.

Usage: python check_canvas.py board.canvas [--vault /path/to/vault]

Checks: valid JSON, required fields, unique ids, edges point to real nodes,
no overlapping cards, cards fully inside or fully outside each group, and
(with --vault) every file card points to a file that exists.
Exit code 0 = clean, 1 = errors found.
"""
import argparse, json, pathlib, sys

REQUIRED = {"id", "type", "x", "y", "width", "height"}
TYPES = {"text", "file", "link", "group"}


def box(n):
    return n["x"], n["y"], n["x"] + n["width"], n["y"] + n["height"]


def overlap(a, b):
    ax1, ay1, ax2, ay2 = box(a)
    bx1, by1, bx2, by2 = box(b)
    return ax1 < bx2 and bx1 < ax2 and ay1 < by2 and by1 < ay2


def inside(a, g):
    ax1, ay1, ax2, ay2 = box(a)
    gx1, gy1, gx2, gy2 = box(g)
    return ax1 >= gx1 and ay1 >= gy1 and ax2 <= gx2 and ay2 <= gy2


def main():
    p = argparse.ArgumentParser()
    p.add_argument("canvas")
    p.add_argument("--vault", help="vault root, to check that file cards exist")
    a = p.parse_args()

    try:
        data = json.loads(pathlib.Path(a.canvas).read_text(encoding="utf-8"))
    except Exception as e:
        print(f"ERROR invalid JSON: {e}")
        return 1

    errors = []
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    ids = {}
    for n in nodes:
        missing = REQUIRED - n.keys()
        if missing:
            errors.append(f"node {n.get('id', '?')}: missing {sorted(missing)}")
            continue
        if n["type"] not in TYPES:
            errors.append(f"node {n['id']}: unknown type {n['type']}")
        if n["id"] in ids:
            errors.append(f"duplicate id {n['id']}")
        ids[n["id"]] = n
        if n["type"] == "file":
            if "file" not in n:
                errors.append(f"node {n['id']}: file card without 'file'")
            elif a.vault and not (pathlib.Path(a.vault) / n["file"]).exists():
                errors.append(f"node {n['id']}: file not found: {n['file']}")
        if n["type"] == "link" and "url" not in n:
            errors.append(f"node {n['id']}: link card without 'url'")

    for e in edges:
        for end in ("fromNode", "toNode"):
            if e.get(end) not in ids:
                errors.append(f"edge {e.get('id', '?')}: {end} '{e.get(end)}' does not exist")

    cards = [n for n in nodes if REQUIRED <= n.keys() and n["type"] != "group"]
    groups = [n for n in nodes if REQUIRED <= n.keys() and n["type"] == "group"]
    for i, c in enumerate(cards):
        for d in cards[i + 1:]:
            if overlap(c, d):
                errors.append(f"cards overlap: {c['id']} and {d['id']}")
        for g in groups:
            if overlap(c, g) and not inside(c, g):
                errors.append(f"card {c['id']} sticks out of group '{g.get('label', g['id'])}'")

    for err in errors:
        print("ERROR", err)
    print(f"{len(nodes)} nodes, {len(edges)} edges, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
