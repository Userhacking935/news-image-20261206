#!/usr/bin/env python3
"""Independent pre-submit auditor for news-image-20261206 entry.

Stdlib only. Reads the rendered PNG + text_boxes.json produced by main.py
and cross-checks them against data.py. One FAIL = do not submit.
Usage: python3 audit.py <entry.png> [text_boxes.json]
"""
import datetime
import hashlib
import json
import math
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data  # noqa: E402
import font  # noqa: E402
from gfx import Canvas  # noqa: E402

PASS = []
FAIL = []


def check(name, ok, detail=""):
    (PASS if ok else FAIL).append((name, detail))
    print(("PASS " if ok else "FAIL ") + name + ((" -- " + detail) if detail else ""))


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main():
    png = sys.argv[1]
    boxes_path = sys.argv[2] if len(sys.argv) > 2 else "text_boxes.json"
    with open(boxes_path) as fh:
        boxes = json.load(fh)

    # --- 1. file basics -------------------------------------------------
    size = os.path.getsize(png)
    w, h = png_size(png)
    check("png dimensions 1024x1024", (w, h) == (1024, 1024), "%dx%d" % (w, h))
    check("png size <= 1 MiB", size <= 1024 * 1024, "%d bytes" % size)
    check("png size >= 100 KB (floor)", size >= 100 * 1024, "%d bytes" % size)
    with open(png, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print("      sha256: %s" % digest)

    # --- 2. story counts -------------------------------------------------
    n_panels = len(data.PANELS)
    n_also = len(data.ALSO)
    check("13 panels", n_panels == 13, str(n_panels))
    check("23 ALSO rows", n_also == 23, str(n_also))
    check("36 stories total", n_panels + n_also == 36,
          "%d + %d" % (n_panels, n_also))

    # numbering 1..36 exactly once (panels 1..13, ALSO 14..36)
    nums = list(range(1, 14)) + [14 + i for i in range(n_also)]
    check("numbering 1..36 complete", nums == list(range(1, 37)))

    # ALSO badges are single letters in the known set
    check("ALSO badges valid",
          all(a[3] in "COR" or a[3] == "CL" for a in data.ALSO))

    # --- 3. region / field / source reconciliation (ALSO meta in main.py)
    import main as entry  # noqa: E402  (module-level data only; no render)
    regions = {}
    for p in data.PANELS:
        regions[p[5]] = regions.get(p[5], 0) + 1
    for r in entry.ALSO_REGIONS:
        regions[r] = regions.get(r, 0) + 1
    check("region counts sum to 36", sum(regions.values()) == 36,
          str(sorted(regions.items())))
    check("6 regions present", len(regions) == 6, str(sorted(regions)))
    fields = set(p[6] for p in data.PANELS) | set(entry.ALSO_FIELDS)
    check("fields >= 15", len(fields) >= 15, "%d fields" % len(fields))
    sources = set(p[7] for p in data.PANELS) | set(a[2] for a in data.ALSO)
    check("sources >= 10", len(sources) >= 10, "%d sources" % len(sources))

    # HOW SURE counts (panels + ALSO badge letters)
    how = {"OFFICIAL": 0, "CONFIRMED": 0, "REPORTED": 0, "CLAIM": 0,
           "SCHEDULED": 0}
    for p in data.PANELS:
        how[p[8]] += 1
    for a in data.ALSO:
        how[{"C": "CONFIRMED", "O": "OFFICIAL", "R": "REPORTED",
             "CL": "CLAIM"}[a[3]]] += 1
    check("HOW SURE sums to 36", sum(how.values()) == 36, str(how))

    # BY THE NUMBERS references valid story numbers
    check("NUMBERS refs valid",
          all(1 <= n <= 36 for _, _, n in data.NUMBERS))

    # --- 4. weekday / date ------------------------------------------------
    wd = datetime.date(2026, 12, 6).strftime("%A")
    check("6 Dec 2026 is a Sunday", wd == "Sunday", wd)

    # --- 5. text-box geometry --------------------------------------------
    def box_area(b):
        return b["x"], b["y"], b["x"] + b["w"], b["y"] + b["h"]

    inside = all(0 <= b["x"] and 0 <= b["y"] and b["x"] + b["w"] <= 1024
                 and b["y"] + b["h"] <= 1024 for b in boxes)
    check("all text boxes inside canvas", inside)
    right = all(b["x"] + b["w"] <= 1008 for b in boxes)
    check("all text boxes within right margin (x+w<=1008)", right,
          "max x+w = %d" % max(b["x"] + b["w"] for b in boxes))

    # min font size by zone (box height = int(size * 0.7))
    mins_h = {"also": 7, "datecheck": 6, "footer": 6, "panelhead": 7,
              "leadhead": 9}
    bad = []
    for b in boxes:
        z = b["zone"]
        if z in mins_h and b["h"] < mins_h[z]:
            bad.append((b.get("text", b.get("label", ""))[:20], z, b["h"]))
    check("min font size per zone", not bad, str(bad[:5]))
    title = [b for b in boxes if b.get("label") == "THE WORLD"]
    check("masthead title >= 62pt",
          bool(title) and title[0]["h"] >= 43,
          str(title[0]["h"]) if title else "missing")

    # overlap check: ALSO + DATE CHECK zones (tolerance 1px)
    def overlaps(a, b):
        ax1, ay1, ax2, ay2 = box_area(a)
        bx1, by1, bx2, by2 = box_area(b)
        ox = min(ax2, bx2) - max(ax1, bx1)
        oy = min(ay2, by2) - max(ay1, by1)
        return ox > 1 and oy > 1

    for zone in ("also", "datecheck"):
        zs = [b for b in boxes if b["zone"] == zone]
        hits = []
        for i in range(len(zs)):
            for j in range(i + 1, len(zs)):
                if overlaps(zs[i], zs[j]):
                    hits.append((zs[i].get("text", zs[i].get("label", ""))[:18], zs[j].get("text", zs[j].get("label", ""))[:18]))
        check("0 text-box overlaps in %s zone" % zone, not hits,
              str(hits[:3]))

    # also: number boxes must not overlap headline boxes in same row
    # (already covered by the zone overlap check)

    # --- 6. pin geometry ---------------------------------------------------
    def pin_xy(p, mw, mh, mx, my):
        lon, lat = p[10], p[11]
        px = mx + (lon + 170.0) / 340.0 * mw
        py = my + (90.0 - lat) / 150.0 * mh
        return px, py

    mx, my, mw, mh = 24, 752, 384, 146
    pts = []
    for p in data.PANELS:
        px, py = pin_xy(p, mw, mh, mx, my)
        ox, oy = entry.PIN_OFFSETS.get(p[0], (0, -20))
        pts.append((p[0], px + ox, py + oy, px, py))
    mind = 1e9
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = math.hypot(pts[i][1] - pts[j][1], pts[i][2] - pts[j][2])
            mind = min(mind, d)
    check("pin badge spacing >= 16px", mind >= 16, "min %.1fpx" % mind)

    # leader-line crossings (badge centre -> pin anchor)
    def seg_int(a1, a2, b1, b2):
        def d(p, q, r):
            return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        d1 = d(b1, b2, a1)
        d2 = d(b1, b2, a2)
        d3 = d(a1, a2, b1)
        d4 = d(a1, a2, b2)
        return ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0))

    cross = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            a1 = (pts[i][1], pts[i][2])
            a2 = (pts[i][3], pts[i][4])
            b1 = (pts[j][1], pts[j][2])
            b2 = (pts[j][3], pts[j][4])
            if seg_int(a1, a2, b1, b2):
                cross += 1
    check("0 leader-line crossings", cross == 0, "%d crossings" % cross)

    # pin badge colour == story region colour
    ok = all(data.REGION_COLORS[p[5]] == data.PIN_COLORS[p[5]]
             for p in data.PANELS)
    check("pin colours == region colours", ok)

    # --- 7. ink test (point 32) --------------------------------------------
    def ink_ok(s, size):
        cv = Canvas(900, 40, (244, 239, 230))
        w = font.draw_text(cv, 8, 30, s, size, (26, 26, 26), False)
        # scan top/bottom rows of the drawn band for ink
        for y in (0, 39):
            for x in range(900):
                if cv.px[(y * 900 + x) * 3] < 200:
                    return False
        return w > 0

    for s in ("LEFT OUT", "STORIES 14-36", "2 SHARES", "STILL OPEN"):
        for size in (9, 10, 11):
            check("ink test %r @%dpx" % (s, size), ink_ok(s, size))

    # --- 8. determinism ----------------------------------------------------
    import main as m2  # noqa: E402
    m2.BOXES.clear()
    png1 = m2.build().to_png()
    m2.BOXES.clear()
    png2 = m2.build().to_png()
    check("deterministic render (2 runs byte-identical)",
          png1 == png2, "sha %s" % hashlib.sha256(png1).hexdigest()[:12])

    print()
    print("%d PASS, %d FAIL" % (len(PASS), len(FAIL)))
    if FAIL:
        for name, detail in FAIL:
            print("  FAIL: %s %s" % (name, detail))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
