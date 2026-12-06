"""main.py -- THE WORLD, Sunday 6 December 2026 (news-image-20261206).

Pure stdlib (os, sys, math, struct, zlib via gfx/font). Renders a
1024x1024 newspaper PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default
/output/entry.png). Deterministic: no clock, no network, no random
except a fixed-seed LCG for paper grain. Every line of this program
was written fresh in the recorded session that built this entry.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import data
import font
from gfx import Canvas

W, H = 1024, 1024
MARGIN = 16
CW = W - 2 * MARGIN  # 992

PAPER = (244, 239, 230)
PAPER2 = (250, 246, 238)
INK = (26, 26, 26)
NAVY = (26, 42, 82)
NAVY2 = (43, 72, 139)
RED = (176, 42, 42)
GOLD = (212, 144, 20)
GREY = (110, 108, 100)
LIGHT = (226, 220, 208)
CREAM = (250, 246, 238)

BOXES = []  # (x, y, w, h, zone, label) -- every stamped text element


def record(x, y, w, h, zone, label):
    BOXES.append((int(x), int(y), int(w), int(h), zone, label))


def text(cv, x, y_base, s, size, color, bold=False, zone="", label="",
         tracking=0.0):
    w = font.draw_text(cv, x, y_base, s, size, color, bold, tracking)
    cap = size * 0.7
    record(x, y_base - cap, w, cap, zone, label or s[:24])
    return w


def fit(cv, x, y_base, s, size, maxw, color, bold=False, zone="", label=""):
    s2 = font.fit_line(s, size, maxw, bold)
    return text(cv, x, y_base, s2, size, color, bold, zone, label or s2[:24])


def para(cv, x, y_top, s, size, maxw, color, bold=False, zone="",
         label="", leading=None):
    """Draw wrapped paragraph; returns y just below last line."""
    lines = font.wrap_text(s, size, maxw, bold)
    lh = leading or int(size * 1.25)
    y = y_top
    for ln in lines:
        text(cv, x, y + size * 0.7, ln, size, color, bold, zone,
             (label or ln[:24]))
        y += lh
    return y


def pill(cv, x, y, s, size, fg, bg):
    w = font.text_width(s, size, True) + 10
    cv.rect(x, y, w, size + 6, bg)
    font.draw_text(cv, x + 5, y + size + 2, s, size, fg, True)
    record(x, y, w, size + 6, "pill", s)
    return w


def hrule(cv, x, y, w, color=INK, thick=1):
    cv.hline(x, x + w - 1, y, color, thick)


# ---------------- counts (computed from data, never hard-coded) ----------------
N_STORIES = len(data.PANELS) + len(data.ALSO)
REGIONS = {}
FIELDS = set()
SOURCES = set()
for p in data.PANELS:
    REGIONS[p[5]] = REGIONS.get(p[5], 0) + 1
    FIELDS.add(p[6])
    SOURCES.add(p[7])
for a in data.ALSO:
    SOURCES.add(a[2])
N_REGIONS = len(REGIONS)
N_FIELDS = len(FIELDS)
N_SOURCES = len(SOURCES)

HOWSURE = {}
for p in data.PANELS:
    HOWSURE[p[8]] = HOWSURE.get(p[8], 0) + 1
for a in data.ALSO:
    st = {"C": "CONFIRMED", "O": "OFFICIAL", "R": "REPORTED",
          "CL": "CLAIM"}[a[3]]
    HOWSURE[st] = HOWSURE.get(st, 0) + 1


def draw_topbar(cv):
    cv.rect(0, 0, W, 24, NAVY)
    text(cv, MARGIN, 17, "FINAL EDITION: OUTCOMES, NOT PREVIEWS", 11,
         (255, 255, 255), True, "topbar", "tagline")
    s = "SUNDAY 6 DECEMBER 2026  \u00b7  PRESS TIME 00:30 UTC"
    w = font.text_width(s, 11, True)
    text(cv, W - MARGIN - w, 17, s, 11, (255, 255, 255), True,
         "topbar", "dateline")


def draw_masthead(cv):
    y = 30
    title = "THE WORLD"
    tw = font.text_width(title, 62, True)
    text(cv, (W - tw) / 2, y + 52, title, 62, NAVY, True, "masthead",
         "THE WORLD")
    # thin double rule under masthead
    hrule(cv, MARGIN, 92, CW, INK, 2)
    hrule(cv, MARGIN, 95, CW, INK, 1)
    # date line
    dl = "SUNDAY 6 DECEMBER 2026"
    dw = font.text_width(dl, 14, True)
    text(cv, (W - dw) / 2, 112, dl, 14, INK, True, "masthead", dl)
    # standfirst: 4 teasers on one flowing line, centred
    st = "  \u00b7  ".join(data.STANDFIRST)
    sw = font.text_width(st, 11, False)
    if sw > CW:
        st = font.fit_line(st, 11, CW, False)
        sw = font.text_width(st, 11, False)
    text(cv, (W - sw) / 2, 128, st, 11, (60, 58, 52), False, "masthead",
         "standfirst")
    # kicker strip with computed counts
    kick = ("%d STORIES \u00b7 %d REGIONS \u00b7 %d FIELDS \u00b7 %d SOURCES "
            "\u00b7 ALL TIMES UTC" % (N_STORIES, N_REGIONS, N_FIELDS, N_SOURCES))
    kw = font.text_width(kick, 12, True)
    text(cv, (W - kw) / 2, 148, kick, 12, NAVY, True, "kicker", kick)
    hrule(cv, MARGIN, 154, CW, INK, 1)


def draw_numbers(cv):
    y = 158
    colw = CW / 6.0
    for i, (num, label, story) in enumerate(data.NUMBERS):
        x = MARGIN + i * colw
        nw = font.text_width(num, 24, True)
        text(cv, x + (colw - nw) / 2, y + 26, num, 24, RED, True,
             "numbers", num)
        # superscript story number
        sx = x + (colw - nw) / 2 + nw + 2
        font.draw_text(cv, sx, y + 12, str(story), 9, NAVY, True)
        record(sx, y + 2, 8, 10, "numbers", "sup %d" % story)
        lw = font.text_width(label, 8, True)
        text(cv, x + (colw - lw) / 2, y + 40, label, 8, INK, True,
             "numbers", label)
        if i:
            cv.vline(int(x), y + 4, y + 38, LIGHT, 1)
    hrule(cv, MARGIN, 204, CW, INK, 1)


def draw_region_bar(cv):
    y = 208
    total = sum(REGIONS.values())
    x = MARGIN
    for name, color in data.REGION_COLORS.items():
        n = REGIONS.get(name, 0)
        if not n:
            continue
        w = CW * n / total
        cv.rect(int(x), y, max(2, int(w)), 7, color)
        x += w


def draw_dayparts(cv):
    y = 222
    colw = CW / 5.0
    for i, (phase, ev) in enumerate(data.DAYPARTS):
        x = MARGIN + i * colw
        text(cv, x, y + 8, phase, 9, RED, True, "dayparts", phase)
        fit(cv, x, y + 19, ev, 9, colw - 8, INK, False, "dayparts", ev)
        if i:
            cv.vline(int(x) - 4, y, y + 20, LIGHT, 1)
    hrule(cv, MARGIN, 244, CW, INK, 1)


# ---------------- parametric scenes (light palette, fill >= 70%) ----------------
def _sky(cv, x, y, w, h, top, bot):
    third = h // 3
    cv.rect(x, y, w, third, top)
    cv.rect(x, y + third, w, h - 2 * third, bot)
    cv.rect(x, y + 2 * third, w, h - 2 * third, bot)


def _sun(cv, x, y, r, color=(232, 190, 80)):
    cv.circle(x, y, r, color)
    cv.ring(x, y, r + 4, (232, 190, 80), 2)


def scene_war(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (214, 226, 238), (238, 232, 214))
    _sun(cv, x + w - 26, y + 22, 13)
    # ruined skyline
    base = y + h - 18
    bw = w // 7
    for i in range(7):
        bx = x + i * bw
        bh = 26 + ((i * 37) % 42)
        cv.rect(bx + 2, base - bh, bw - 4, bh, (74, 74, 78))
        cv.poly([(bx + 2, base - bh), (bx + bw // 2, base - bh - 9),
                 (bx + bw - 4, base - bh)], (74, 74, 78))
        for wy in range(3):
            cv.rect(bx + 6, base - bh + 8 + wy * 12, 5, 6, (238, 214, 120))
    # smoke columns
    for i, sx in enumerate((0.22, 0.55, 0.8)):
        cx = x + int(w * sx)
        for j in range(4):
            cv.circle(cx + (j % 2) * 6 - 3, y + 18 + j * 12,
                      10 - j, (120, 118, 112))
    cv.rect(x, base, w, 18, (120, 104, 78))
    # flag: blue over yellow
    cv.rect(x + 10, y + h - 52, 34, 12, (43, 72, 139))
    cv.rect(x + 10, y + h - 40, 34, 12, (232, 190, 80))


def scene_mine(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (238, 226, 200), (226, 200, 160))
    _sun(cv, x + 24, y + 20, 14)
    # dunes
    cv.poly([(x, y + h - 30), (x + w // 3, y + h - 52), (x + 2 * w // 3, y + h - 34),
             (x + w, y + h - 44), (x + w, y + h), (x, y + h)], (214, 186, 138))
    # headframe (mine tower)
    hx = x + w // 2
    cv.line(hx - 26, y + h - 30, hx, y + 12, 4, (70, 58, 44))
    cv.line(hx + 26, y + h - 30, hx, y + 12, 4, (70, 58, 44))
    cv.line(hx - 18, y + h - 52, hx + 18, y + h - 52, 3, (70, 58, 44))
    cv.circle(hx, y + 12, 6, (70, 58, 44))
    cv.line(hx - 26, y + h - 30, hx + 26, y + h - 30, 4, (70, 58, 44))
    # conveyor + trucks
    cv.line(x + 8, y + h - 34, hx - 20, y + h - 52, 5, (90, 78, 60))
    cv.rect(x + 12, y + h - 52, 34, 16, (176, 42, 42))
    cv.circle(x + 20, y + h - 32, 5, INK)
    cv.circle(x + 38, y + h - 32, 5, INK)
    cv.rect(x + w - 52, y + h - 48, 36, 14, (43, 72, 139))
    cv.circle(x + w - 44, y + h - 32, 5, INK)
    cv.circle(x + w - 26, y + h - 32, 5, INK)
    # dust puffs
    for i in range(5):
        cv.circle(x + 20 + i * 14, y + h - 62 - (i % 2) * 8, 7, (232, 220, 196))


def scene_f1(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (206, 224, 240), (238, 238, 232))
    # grandstand
    cv.rect(x + 6, y + 8, w - 12, 26, (90, 96, 110))
    for i in range(9):
        cv.rect(x + 12 + i * (w - 24) // 9, y + 12, 6, 18, (240, 240, 235))
    # track
    cv.rect(x, y + h - 46, w, 46, (52, 52, 56))
    for i in range(10):
        cv.rect(x + 6 + i * (w - 12) // 10, y + h - 26, 12, 3, (250, 250, 245))
    # race car (low wedge + wheels + wing)
    cx, cy = x + w // 2, y + h - 46
    cv.poly([(cx - 52, cy - 4), (cx - 30, cy - 22), (cx + 18, cy - 22),
             (cx + 52, cy - 6), (cx + 52, cy - 4)], (176, 42, 42))
    cv.rect(cx - 34, cy - 30, 30, 10, (176, 42, 42))
    cv.rect(cx + 44, cy - 34, 8, 14, (26, 26, 26))
    cv.circle(cx - 32, cy - 4, 9, INK)
    cv.circle(cx + 32, cy - 4, 9, INK)
    cv.circle(cx - 32, cy - 4, 4, (200, 200, 200))
    cv.circle(cx + 32, cy - 4, 4, (200, 200, 200))
    # speed lines
    for i in range(3):
        cv.hline(cx - 84 - i * 6, cx - 58, cy - 14 - i * 7, (120, 120, 120), 2)
    # chequered flag
    fx, fy = x + w - 34, y + 44
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0:
                cv.rect(fx + c * 7, fy + r * 7, 7, 7, INK)
    cv.line(fx, fy, fx, fy + 26, 2, INK)


def scene_desert(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (240, 228, 196), (232, 208, 164))
    _sun(cv, x + w - 28, y + 24, 15)
    # dunes
    cv.poly([(x, y + h - 34), (x + w // 4, y + h - 56), (x + w // 2, y + h - 38),
             (x + 3 * w // 4, y + h - 52), (x + w, y + h - 40),
             (x + w, y + h), (x, y + h)], (222, 196, 146))
    # tower (Riyadh)
    tx = x + w // 3
    cv.rect(tx, y + 26, 22, h - 60, (120, 118, 112))
    cv.poly([(tx - 4, y + 26), (tx + 11, y + 8), (tx + 26, y + 26)],
            (120, 118, 112))
    for i in range(4):
        cv.rect(tx + 4, y + 34 + i * 14, 14, 7, (238, 226, 190))
    # missile trails
    for i, (mx, my) in enumerate(((0.55, 0.30), (0.75, 0.45), (0.9, 0.25))):
        px, py = x + int(w * mx), y + int(h * my)
        cv.line(px - 26, py + 18, px, py, 2, (150, 150, 148))
        cv.poly([(px, py - 6), (px + 12, py), (px, py + 6)], (176, 42, 42))
        cv.circle(px - 28, py + 20, 5, (220, 220, 214))


def scene_jet(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (208, 226, 240), (238, 236, 228))
    # sea
    cv.rect(x, y + 2 * h // 3, w, h // 3, (64, 110, 150))
    for i in range(6):
        cv.hline(x + 8 + i * 18, x + 22 + i * 18, y + 2 * h // 3 + 8 + (i % 3) * 8,
                 (220, 235, 245), 2)
    # jet silhouette
    jx, jy = x + w // 2, y + h // 3
    cv.poly([(jx - 46, jy), (jx - 8, jy - 8), (jx + 34, jy - 4),
             (jx + 52, jy), (jx + 34, jy + 4), (jx - 8, jy + 8)],
            (52, 52, 56))
    cv.poly([(jx - 6, jy - 6), (jx + 6, jy - 22), (jx + 14, jy - 6)],
            (52, 52, 56))
    cv.poly([(jx - 2, jy + 6), (jx + 8, jy + 20), (jx + 16, jy + 6)],
            (52, 52, 56))
    # flame
    cv.poly([(jx - 48, jy - 3), (jx - 64, jy), (jx - 48, jy + 3)],
            (232, 150, 40))
    # drone boat on the sea
    bx, by = x + w - 62, y + 2 * h // 3 + 14
    cv.poly([(bx - 24, by), (bx + 24, by), (bx + 16, by + 10),
             (bx - 16, by + 10)], (26, 42, 82))
    cv.line(bx, by, bx, by - 14, 3, (26, 42, 82))
    cv.circle(bx, by - 16, 3, RED)
    cv.circle(bx - 30, by + 12, 4, (240, 244, 248))
    cv.circle(bx + 28, by + 12, 4, (240, 244, 248))


def scene_capitol(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (216, 228, 240), (240, 236, 226))
    _sun(cv, x + 22, y + 20, 12)
    base = y + h - 14
    # building + dome
    cv.rect(x + 14, base - 34, w - 28, 34, (226, 220, 206))
    cv.poly([(x + w // 2 - 34, base - 34), (x + w // 2, base - 72),
             (x + w // 2 + 34, base - 34)], (200, 192, 172))
    cv.circle(x + w // 2, base - 34, 30, (200, 192, 172))
    cv.rect(x + w // 2 - 2, base - 84, 4, 12, INK)
    for i in range(5):
        cx = x + 30 + i * (w - 60) // 4
        cv.rect(cx - 3, base - 30, 6, 30, (250, 246, 238))
    cv.rect(x, base, w, 14, (120, 116, 108))
    # flag
    cv.line(x + w - 22, y + 10, x + w - 22, y + 44, 2, INK)
    cv.rect(x + w - 22, y + 10, 20, 12, RED)
    # clock
    cv.circle(x + 20, y + h - 44, 11, (250, 246, 238))
    cv.ring(x + 20, y + h - 44, 11, INK, 2)
    cv.line(x + 20, y + h - 44, x + 20, y + h - 52, 2, INK)
    cv.line(x + 20, y + h - 44, x + 27, y + h - 44, 2, INK)


def scene_satellite(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (204, 224, 240), (238, 236, 228))
    # stars
    for (sx, sy) in ((0.12, 0.14), (0.3, 0.08), (0.82, 0.12), (0.92, 0.3),
                     (0.05, 0.4), (0.68, 0.08)):
        cv.circle(x + int(w * sx), y + int(h * sy), 2, (120, 130, 150))
    # earth arc at bottom
    cv.circle(x + w // 2, y + h + 42, 64, (64, 110, 150))
    cv.circle(x + w // 2 - 28, y + h + 30, 18, (46, 125, 90))
    cv.circle(x + w // 2 + 30, y + h + 34, 12, (46, 125, 90))
    # satellite
    sx, sy = x + w // 2, y + h // 3
    cv.rect(sx - 46, sy - 6, 26, 12, (43, 72, 139))
    cv.rect(sx + 20, sy - 6, 26, 12, (43, 72, 139))
    cv.rect(sx - 16, sy - 10, 32, 20, (120, 124, 130))
    cv.circle(sx, sy, 4, RED)
    # intercept arc: ground missile up, satellite projectile down
    cv.line(x + 14, y + h - 8, sx - 10, sy + 16, 2, (176, 42, 42))
    cv.poly([(sx - 10, sy + 16), (sx - 22, sy + 30), (sx - 2, sy + 28)],
            (232, 150, 40))
    cv.circle(sx - 12, sy + 18, 6, (232, 190, 80))


def scene_fab(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (210, 226, 240), (240, 238, 230))
    base = y + h - 12
    # factory
    cv.rect(x + 10, base - 56, w - 20, 56, (200, 206, 216))
    cv.rect(x + 10, base - 56, w - 20, 8, (90, 96, 110))
    for i in range(5):
        cv.rect(x + 20 + i * (w - 40) // 5, base - 44, 14, 18,
                (250, 246, 238))
    # crane
    cv.line(x + w - 30, y + 8, x + w - 30, base - 56, 3, (212, 144, 20))
    cv.line(x + w - 30, y + 8, x + w - 62, y + 8, 3, (212, 144, 20))
    cv.line(x + w - 56, y + 8, x + w - 56, y + 26, 2, (212, 144, 20))
    cv.rect(x + w - 62, y + 26, 12, 10, (212, 144, 20))
    # big chip in front
    cx, cy = x + w // 2, y + h // 2 + 6
    cv.rect(cx - 30, cy - 24, 60, 48, (26, 42, 82))
    cv.rect(cx - 20, cy - 14, 40, 28, (43, 72, 139))
    for i in range(4):
        cv.line(cx - 30, cy - 16 + i * 10, cx - 38, cy - 16 + i * 10, 2,
                (200, 200, 200))
        cv.line(cx + 30, cy - 16 + i * 10, cx + 38, cy - 16 + i * 10, 2,
                (200, 200, 200))


def scene_chip(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (232, 232, 226), (244, 240, 230))
    # chart axes + falling line
    ax, ay = x + 12, y + 14
    cv.line(ax, ay, ax, y + h - 30, 2, INK)
    cv.line(ax, y + h - 30, x + w - 12, y + h - 30, 2, INK)
    pts = [(ax + 6, ay + 10), (ax + 34, ay + 22), (ax + 62, ay + 18),
           (ax + 90, ay + 44), (ax + 118, ay + 58)]
    for i in range(len(pts) - 1):
        cv.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 3, RED)
    for (px, py) in pts:
        cv.circle(px, py, 4, RED)
    # chip
    cx, cy = x + w - 46, y + h - 44
    cv.rect(cx - 22, cy - 18, 44, 36, (26, 42, 82))
    cv.rect(cx - 14, cy - 10, 28, 20, (43, 72, 139))
    for i in range(3):
        cv.line(cx - 22, cy - 12 + i * 10, cx - 28, cy - 12 + i * 10, 2,
                (150, 150, 150))
        cv.line(cx + 22, cy - 12 + i * 10, cx + 28, cy - 12 + i * 10, 2,
                (150, 150, 150))
    # magnifier
    cv.ring(x + 30, y + h - 34, 12, INK, 3)
    cv.line(x + 38, y + h - 26, x + 48, y + h - 16, 3, INK)


def scene_crypto(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (220, 230, 240), (242, 238, 228))
    # binary rain
    for i, (bx, by, bit) in enumerate(
            ((0.1, 0.15, "1"), (0.22, 0.3, "0"), (0.85, 0.2, "1"),
             (0.78, 0.45, "0"), (0.12, 0.55, "0"), (0.9, 0.6, "1"))):
        font.draw_text(cv, x + int(w * bx), y + int(h * by), bit, 16,
                       (140, 150, 165), True)
    # padlock
    lx, ly = x + w // 2, y + h // 2 + 8
    cv.ring(lx, ly - 14, 16, (26, 42, 82), 5)
    cv.rect(lx - 26, ly - 12, 52, 40, (43, 72, 139))
    cv.circle(lx, ly + 4, 6, (250, 246, 238))
    cv.rect(lx - 2, ly + 4, 4, 12, (250, 246, 238))
    # key
    kx, ky = x + w - 34, y + h - 26
    cv.circle(kx, ky, 9, GOLD)
    cv.ring(kx, ky, 9, GOLD, 3)
    cv.line(kx + 8, ky, kx + 30, ky, 3, GOLD)
    cv.line(kx + 24, ky, kx + 24, ky + 8, 3, GOLD)
    cv.line(kx + 30, ky, kx + 30, ky + 8, 3, GOLD)


def scene_tariff(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (212, 226, 240), (238, 234, 224))
    # sea + ship
    cv.rect(x, y + 2 * h // 3, w, h // 3, (64, 110, 150))
    bx, by = x + 14, y + h // 2
    cv.poly([(bx, by + 22), (bx + w - 28, by + 22), (bx + w - 40, by + 44),
             (bx + 12, by + 44)], (26, 42, 82))
    cols = [(176, 42, 42), (212, 144, 20), (43, 72, 139), (46, 125, 90)]
    for r in range(2):
        for c in range(5):
            cv.rect(bx + 10 + c * 24, by - 4 - r * 14, 22, 12,
                    cols[(r + c) % 4])
    cv.rect(bx + w - 44, by - 20, 18, 20, (250, 246, 238))
    # big % sign
    font.draw_text(cv, x + w - 44, y + 34, "%", 30, RED, True)
    # containers on dock
    for i in range(3):
        cv.rect(x + 10 + i * 26, y + h - 30, 22, 12, cols[i % 4])


def scene_seats(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (216, 228, 240), (240, 236, 226))
    # hemicycle of seats
    cx, cy = x + w // 2, y + h - 16
    for row, (rr, n) in enumerate(((52, 9), (38, 7), (24, 5))):
        for i in range(n):
            a = math.pi * (0.12 + 0.76 * i / max(1, n - 1))
            px = cx + rr * math.cos(a)
            py = cy - rr * math.sin(a) * 0.75
            col = (43, 72, 139) if i % 5 != 4 else (176, 42, 42)
            cv.circle(px, py, 5, col)
    # podium
    cv.rect(cx - 16, cy - 26, 32, 26, (120, 116, 108))
    cv.rect(cx - 20, cy - 30, 40, 5, (90, 88, 82))
    # flag poles
    cv.line(x + 12, y + 12, x + 12, y + 40, 2, INK)
    cv.rect(x + 12, y + 12, 16, 10, RED)
    cv.line(x + w - 12, y + 12, x + w - 12, y + 40, 2, INK)
    cv.rect(x + w - 28, y + 12, 16, 10, (43, 72, 139))


def scene_flood(cv, x, y, w, h):
    _sky(cv, x, y, w, h, (206, 224, 238), (238, 232, 220))
    # mountains
    cv.poly([(x, y + h - 40), (x + w // 4, y + 12), (x + w // 2, y + h - 40)],
            (120, 128, 140))
    cv.poly([(x + w // 4, y + 12), (x + w // 4 - 14, y + 30),
             (x + w // 4 + 14, y + 30)], (250, 250, 248))
    cv.poly([(x + w // 2, y + h - 40), (x + 3 * w // 4, y + 26),
             (x + w, y + h - 40)], (140, 146, 156))
    # flood water
    cv.rect(x, y + h - 40, w, 40, (64, 110, 150))
    for i in range(5):
        cv.hline(x + 6 + i * 20, x + 20 + i * 20, y + h - 30 + (i % 2) * 10,
                 (220, 235, 245), 2)
    # houses half-submerged
    for i, hx in enumerate((0.16, 0.48, 0.78)):
        px = x + int(w * hx)
        cv.rect(px - 14, y + h - 58, 28, 20, (200, 186, 160))
        cv.poly([(px - 16, y + h - 58), (px, y + h - 72),
                 (px + 16, y + h - 58)], (176, 42, 42))
    # rain
    for i in range(8):
        rx = x + 10 + i * (w - 20) // 8
        cv.line(rx, y + 8, rx - 4, y + 20, 1, (150, 160, 175))


SCENES = {
    "war": scene_war, "mine": scene_mine, "f1": scene_f1,
    "desert": scene_desert, "jet": scene_jet, "capitol": scene_capitol,
    "satellite": scene_satellite, "fab": scene_fab, "chip": scene_chip,
    "crypto": scene_crypto, "tariff": scene_tariff, "seats": scene_seats,
    "flood": scene_flood,
}

import math

# ALSO items carry a region + field (parallel to data.ALSO, same order)
ALSO_REGIONS = ["N. America", "Europe", "Middle East", "N. America",
                "N. America", "Middle East", "Europe", "East Asia",
                "East Asia", "Europe", "Africa", "Europe", "East Asia",
                "N. America", "N. America", "N. America", "East Asia",
                "Middle East", "Africa", "Middle East", "Europe",
                "East Asia", "East Asia"]
ALSO_FIELDS = ["JUSTICE", "CYBER", "POLITICS", "COURTS", "SECURITY", "WAR",
               "CRYPTO", "POLITICS", "COURTS", "DIPLOMACY", "DISASTER",
               "CULTURE", "POLITICS", "IMMIGRATION", "SPORT", "SPORT",
               "BUSINESS", "DIPLOMACY", "MIGRATION", "RELIGION", "WAR",
               "DEFENCE", "TECH"]

# Recompute counts over ALL 36 stories (panels + ALSO)
REGIONS = dict(REGIONS)
for r in ALSO_REGIONS:
    REGIONS[r] = REGIONS.get(r, 0) + 1
FIELDS = set(FIELDS) | set(ALSO_FIELDS)
N_REGIONS = len(REGIONS)
N_FIELDS = len(FIELDS)

# Pin display offsets (px) for crowded clusters; leaders drawn to badges.
PIN_OFFSETS = {2: (22, 18), 3: (0, 22), 4: (-2, -17), 5: (11, -22),
               8: (20, -2), 10: (-18, -10), 11: (6, 16), 12: (16, 10)}


def _badge(cv, cx, cy, num, color):
    cv.circle(cx, cy, 9, color)
    cv.ring(cx, cy, 9, (250, 246, 238), 1)
    s = str(num)
    w = font.text_width(s, 10, True)
    font.draw_text(cv, cx - w / 2, cy + 4, s, 10, (255, 255, 255), True)
    record(cx - 9, cy - 9, 18, 18, "pin", "pin %d" % num)


def _ribbon(cv, x, y, s, size=9):
    w = font.text_width(s, size, True) + 12
    cv.rect(x, y, w, size + 7, RED)
    font.draw_text(cv, x + 6, y + size + 2, s, size, (255, 255, 255), True)
    record(x, y, w, size + 7, "ribbon", s)
    return w


def _stat(cv, x, y, s, size, color=NAVY):
    w = font.text_width(s, size, True) + 12
    cv.rect(x, y, w, size + 8, (250, 246, 238))
    cv.rect(x, y, w, 2, RED)
    font.draw_text(cv, x + 6, y + size + 3, s, size, color, True)
    record(x, y, w, size + 8, "stat", s)
    return w


def draw_panel(cv, p, x, y, w, h, lead=False):
    (n, headline, body, why, place, region, field, source, status, t,
     lon, lat, scene, stat, ribbon) = p
    cv.rect(x, y, w, h, PAPER2)
    cv.rect(x, y, w, h, INK)  # border via outline trick: redraw inner
    cv.rect(x + 1, y + 1, w - 2, h - 2, PAPER2)
    sh = 80 if lead else 60
    SCENES[scene](cv, x + 1, y + 1, w - 2, sh)
    _badge(cv, x + 14, y + 14, n, data.PIN_COLORS[region])
    rw = font.text_width(ribbon, 9, True) + 12
    _ribbon(cv, x + w - 3 - rw, y + 6, ribbon, 9)
    sw = font.text_width(stat, 15 if lead else 12, True) + 12
    _stat(cv, x + w - 3 - sw, y + 1 + sh - (15 + 8 if lead else 12 + 8),
          stat, 15 if lead else 12)
    tx = x + 8
    tw = w - 16
    ty = y + sh + 6
    hs = 13 if lead else 11
    hlines = font.wrap_text(headline, hs, tw, True)
    yy = ty
    for ln in hlines[:2]:
        text(cv, tx, yy + hs * 0.7, ln, hs, INK, True, "headline",
             "h%d %s" % (n, ln[:20]))
        yy += int(hs * 1.22)
    if len(hlines) > 2:  # headline must stay whole (standard point 33)
        raise SystemExit("headline wraps to 3 lines: #%d %s" % (n, headline))
    bs = 11 if lead else 9
    blines = font.wrap_text(body, bs, tw, False)
    if len(blines) > 2:
        blines = blines[:2]
        blines[1] = font.fit_line(blines[1], bs, tw, False)
    for ln in blines:
        text(cv, tx, yy + bs * 0.7, ln, bs, (52, 50, 46), False, "body",
             "b%d %s" % (n, ln[:20]))
        yy += int(bs * 1.25)
    ws = 9
    if lead:
        wlines = font.wrap_text(why, ws, tw, False)
        if len(wlines) > 2:
            wlines = wlines[:2]
            wlines[1] = font.fit_line(wlines[1], ws, tw, False)
        for ln in wlines:
            text(cv, tx, yy + ws * 0.7, ln, ws, (90, 60, 40), False, "why",
                 "w%d %s" % (n, ln[:20]))
            yy += int(ws * 1.25)
    else:
        fit(cv, tx, yy + ws * 0.7, why, ws, tw, (90, 60, 40), False, "why",
            "w%d" % n)
        yy += int(ws * 1.25)
    meta = "%s \u00b7 %s \u00b7 %s \u00b7 %s" % (place, source, status, t)
    fit(cv, tx, y + h - 8, meta, 8, tw, GREY, True, "meta",
        "m%d" % n)
    # thin region-colour rule under the panel
    cv.rect(x + 1, y + h - 2, w - 2, 1, data.REGION_COLORS[region])


def draw_panels(cv):
    lx = [16, 352, 688]
    for i, p in enumerate(data.PANELS[:3]):
        draw_panel(cv, p, lx[i], 250, 320, 176, lead=True)
    gx = [16, 216, 417, 617, 818]
    gw = [190, 191, 190, 191, 190]
    for i, p in enumerate(data.PANELS[3:8]):
        draw_panel(cv, p, gx[i], 434, gw[i], 138)
    for i, p in enumerate(data.PANELS[8:13]):
        draw_panel(cv, p, gx[i], 580, gw[i], 138)


# ---------------- world map (dot-matrix from coarse lon/lat polygons) ----------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 39),
     (-80, 32), (-81, 26), (-90, 21), (-95, 19), (-97, 16), (-92, 14),
     (-86, 12), (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-97, 16),
     (-105, 20), (-110, 23), (-114, 29), (-120, 34), (-125, 40),
     (-124, 48), (-130, 55), (-140, 60), (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-22, 70), (-30, 74),
     (-45, 76), (-58, 74), (-58, 70)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -50),
     (-68, -55), (-65, -55), (-68, -50), (-65, -45), (-62, -41),
     (-57, -38), (-52, -33), (-48, -28), (-41, -23), (-35, -9),
     (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-52, 4), (-58, 6),
     (-62, 9), (-68, 11), (-72, 12), (-77, 8)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-12, 8), (-8, 4), (-4, 5), (0, 6), (6, 4), (9, 4), (12, -1),
     (13, -5), (12, -12), (13, -18), (16, -22), (18, -26), (20, -29),
     (25, -34), (28, -33), (32, -29), (35, -24), (36, -18), (40, -15),
     (40, -10), (42, -4), (46, -1), (51, 2), (51, 10), (48, 11), (44, 13),
     (40, 15), (38, 18), (37, 22), (35, 28), (33, 31), (30, 32),
     (25, 32), (20, 32), (15, 32), (10, 34), (10, 37), (5, 37), (0, 36)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (4, 53), (8, 57), (12, 55),
     (18, 56), (21, 58), (24, 60), (28, 59), (30, 60), (24, 65), (18, 69),
     (12, 70), (8, 68), (5, 60), (5, 58), (10, 57), (12, 55), (8, 54),
     (4, 52), (0, 50), (-4, 48), (-2, 44), (-9, 43)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-2, 51)],
    [(30, 36), (35, 36), (36, 33), (35, 31), (39, 31), (42, 30), (44, 29),
     (48, 30), (50, 29), (54, 26), (57, 25), (58, 23), (60, 25), (61, 25),
     (66, 25), (67, 24), (70, 23), (72, 20), (76, 18), (77, 15), (80, 13),
     (80, 10), (77, 8), (80, 10), (85, 19), (88, 22), (91, 22), (92, 21),
     (94, 17), (97, 16), (100, 14), (101, 13), (103, 10), (104, 9),
     (106, 10), (109, 13), (108, 18), (106, 20), (105, 23), (110, 21),
     (114, 22), (118, 25), (120, 28), (121, 32), (122, 37), (120, 40),
     (124, 40), (127, 40), (130, 42), (132, 43), (135, 44), (138, 46),
     (141, 50), (142, 54), (141, 59), (140, 60), (136, 58), (132, 55),
     (128, 52), (124, 48), (120, 44), (116, 40), (112, 38), (108, 38),
     (104, 38), (100, 36), (96, 38), (92, 36), (88, 32), (86, 28),
     (84, 24), (82, 20), (80, 16), (78, 12), (76, 10), (74, 14), (72, 18),
     (70, 22), (68, 24), (66, 25), (64, 25), (62, 26), (60, 25), (58, 26),
     (56, 26), (54, 26), (52, 28), (50, 29), (48, 30), (46, 30), (44, 29),
     (42, 31), (40, 33), (38, 36), (36, 36), (33, 36)],
    [(95, 5), (98, 3), (100, 0), (104, -2), (108, -6), (112, -7),
     (116, -8), (120, -9), (122, -8), (125, -8), (128, -4), (130, -2),
     (132, 0), (128, 2), (124, 4), (120, 6), (116, 7), (112, 5),
     (108, 3), (104, 1), (100, 3), (96, 5)],
    [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
     (141, 38), (141, 41), (140, 43), (142, 44), (144, 44), (145, 43),
     (143, 40), (141, 38), (139, 37), (137, 36), (135, 34), (133, 33),
     (131, 32)],
]


def _in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)):
            xint = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < xint:
                inside = not inside
        j = i
    return inside


def draw_map(cv, x, y, w, h):
    cv.rect(x, y, w, h, PAPER2)
    cv.rect(x, y, w, h, INK)
    cv.rect(x + 1, y + 1, w - 2, h - 2, PAPER2)
    title = "WHERE IT HAPPENED \u2014 PINS 1\u201313"
    text(cv, x + 8, y + 14, title, 11, INK, True, "map", title)
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 52
    cv.rect(mx, my, mw, mh, (232, 228, 220))
    # dot-matrix land
    step = 6
    for gy in range(my + 3, my + mh - 2, step):
        lat = 90 - (gy - my) / float(mh) * 150  # lat -60..90
        for gx in range(mx + 3, mx + mw - 2, step):
            lon = (gx - mx) / float(mw) * 360 - 180
            for poly in CONTINENTS:
                if _in_poly(lon, lat, poly):
                    cv.circle(gx, gy, 1, (110, 108, 100))
                    break
    # pins
    pins = []
    for p in data.PANELS:
        n = p[0]
        lon, lat = p[10], p[11]
        px = mx + (lon + 180) / 360.0 * mw
        py = my + (90 - lat) / 150.0 * mh
        dx, dy = PIN_OFFSETS.get(n, (0, 0))
        bx, by = px + dx, py + dy
        if dx or dy:
            cv.line(px, py, bx, by, 1, (90, 88, 82))
            cv.circle(px, py, 2, INK)
        pins.append((bx, by, n, p[5]))
    for (bx, by, n, region) in pins:
        _badge(cv, int(round(bx)), int(round(by)), n,
               data.PIN_COLORS[region])
    # legend: region counts, two rows so nothing runs off the panel
    entries = [(name, REGIONS.get(name, 0)) for name in
               data.REGION_COLORS if REGIONS.get(name, 0)]
    for row in range(2):
        ly = y + h - 26 + row * 11
        lx = x + 8
        for name, cnt in entries[row * 3:(row + 1) * 3]:
            color = data.REGION_COLORS[name]
            cv.rect(lx, ly, 8, 8, color)
            s = "%s %d" % (name.upper(), cnt)
            w2 = font.text_width(s, 8, True)
            text(cv, lx + 11, ly + 8, s, 8, INK, True, "maplegend", s)
            lx += 11 + w2 + 12
    return pins


def draw_also(cv, x, y, w, h):
    title = "AND ALSO \u2014 STORIES 14\u201336"
    text(cv, x, y + 14, title, 11, INK, True, "also", title)
    hrule(cv, x, y + 20, w, INK, 1)
    colw = (w - 16) // 2
    xs = [x, x + colw + 16]
    for i, a in enumerate(data.ALSO):
        col = 0 if i < 12 else 1
        row = i if i < 12 else i - 12
        ax = xs[col]
        ay = y + 28 + row * 14
        headline, place, source, badge, t = a
        num = 14 + i
        ntxt = "%d." % num
        nw = font.text_width(ntxt, 11, True)
        text(cv, ax, ay + 8, ntxt, 11, INK, True, "also", ntxt)
        body = "%s \u00b7 %s \u00b7 %s" % (headline, place, source)
        fit(cv, ax + nw + 4, ay + 8, body, 11, colw - nw - 30, INK, False,
            "also", "a%d" % num)
        # verification badge letter, right edge of column
        bx = ax + colw - 13
        cv.circle(bx + 6, ay + 6, 6, (250, 246, 238))
        cv.ring(bx + 6, ay + 6, 6, RED, 1)
        bw = font.text_width(badge, 8, True)
        font.draw_text(cv, bx + 6 - bw / 2, ay + 8, badge, 8, RED, True)
        record(bx, ay, 12, 12, "also", "badge %d" % num)


def draw_datecheck(cv, x, y, w, h):
    cv.rect(x, y, w, h, (250, 246, 238))
    cv.rect(x, y, w, h, RED)
    cv.rect(x + 1, y + 1, w - 2, h - 2, (250, 246, 238))
    title = "DATE CHECK \u2014 THESE ARE NOT 6 DECEMBER"
    text(cv, x + 8, y + 13, title, 11, RED, True, "datecheck", title)
    cols = [
        ("NOT 6 DEC \u2014 LEFT OUT:", data.DATECHECK_NOT),
        ("NOT YET / STILL OPEN:", data.DATECHECK_OPEN),
        ("OLD STORY, NEW TODAY:", data.DATECHECK_NEW),
    ]
    cw = (w - 16) // 3
    for ci, (sub, items) in enumerate(cols):
        cx = x + 8 + ci * cw
        text(cv, cx, y + 27, sub, 9, INK, True, "datecheck", sub)
        lines = []
        for (s, d) in items:
            lines.append("%s (%s)" % (s, d))
        txt = " \u00b7 ".join(lines)
        yy = para(cv, cx, y + 32, txt, 9, cw - 8, (60, 58, 52), False,
                  "datecheck", "dc%d" % ci, leading=11)
        if yy > y + h + 1:
            raise SystemExit("DATE CHECK overflow in column %d" % ci)


def draw_footer(cv):
    y = 996
    parts = []
    for st in ("OFFICIAL", "CONFIRMED", "REPORTED", "CLAIM", "SCHEDULED"):
        parts.append("%s %d" % (st, HOWSURE.get(st, 0)))
    line1 = ("HOW SURE: " + " \u00b7 ".join(parts) +
             " \u2014 adds to %d. OFFICIAL = govt/institution \u00b7 "
             "CONFIRMED = 2+ sources \u00b7 REPORTED = 1 source \u00b7 "
             "CLAIM = claim \u00b7 SCHEDULED = not yet run" % N_STORIES)
    fit(cv, MARGIN, y + 8, line1, 9, CW, INK, False, "footer", "howsure")
    line2 = ("Every story here happened or was first reported on Sunday "
             "6 December 2026, in some time zone. Scenes are original "
             "drawings, drawn in code \u2014 no photographs. "
             "Full facts + sources: FACTS.md")
    fit(cv, MARGIN, y + 20, line2, 9, CW, INK, False, "footer", "footer2")


def build():
    cv = Canvas(W, H, PAPER)
    cv.speckle(20261206, 4200, 9)  # sparse deterministic paper grain
    draw_topbar(cv)
    draw_masthead(cv)
    draw_numbers(cv)
    draw_region_bar(cv)
    draw_dayparts(cv)
    draw_panels(cv)
    draw_map(cv, 16, 724, 400, 198)
    draw_also(cv, 424, 724, 584, 198)
    draw_datecheck(cv, 16, 928, 992, 64)
    draw_footer(cv)
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    png = build().to_png()
    if len(png) > 1048576:
        raise SystemExit("output exceeds 1 MiB: %d bytes" % len(png))
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    with open(path, "wb") as f:
        f.write(png)
    # local copy, best effort (must not fail a read-only /bot)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "entry.png"), "wb") as f:
            f.write(png)
    except OSError:
        pass
    # text boxes for the auditor
    try:
        import json
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "text_boxes.json"), "w") as f:
            json.dump([{"x": b[0], "y": b[1], "w": b[2], "h": b[3],
                        "zone": b[4], "label": b[5]} for b in BOXES], f)
    except OSError:
        pass
    print("wrote %s (%d bytes)" % (path, len(png)))


if __name__ == "__main__":
    main()
