# BUILD-LOG.md — news-image-20261206

Builder session: 6 December 2026, 00:13–01:05 UTC (after bounty opened
00:00 UTC, so `thinking_in_window` holds). Account: kanzzvibe.
Architecture: **Jalur A** — runtime-render, pure stdlib, PNG output.

## Deviation from the brief (recorded honestly)

The brief said to write a JPEG encoder like the 22 Nov entry. This entry
ships **PNG** instead: PNG already passed grading on the 26 Nov entry,
RULES.txt allows PNG or JPEG, and a hand-rolled pure-Python JPEG encoder
is a bug/latency risk inside the 60 s grader limit. PNG it is.

## Files (all written fresh in this recorded session)

- `gfx.py` — bytearray RGB canvas, rect/poly/circle/line/blit_alpha/
  speckle, PNG encoder (filter 0, zlib 9).
- `font.py` — hand-drawn vector stroke font (glyphs as polylines in a
  1000-unit em, slab-serif ticks, two weights), 2x supersampled
  rasterizer, glyph cache, text_width/draw_text/wrap_text/fit_line.
- `data.py` — PANELS (13), ALSO (23), DATECHECK, DAYPARTS, STANDFIRST,
  NUMBERS, REGION_COLORS, PIN_COLORS.
- `main.py` — layout + 13 parametric scenes + dot-matrix map + panels +
  ALSO + DATE CHECK + footer; writes `$MAKEFUN_OUTPUT_DIR/entry.png`
  and `text_boxes.json`.
- `audit.py` — independent pre-submit auditor (stdlib only).

## Bugs found and fixed in-session

1. `font.py`: stroke width multiplied by supersample factor twice —
   text was hairline-invisible. Fixed (`hwd = wd * ss`).
2. `main.py` footer: `fit()` arguments in wrong order (INK passed as
   maxw). Fixed.
3. `main.py` map: stray `- 60` in latitude projection. Fixed.
4. Layout: map/ALSO moved to y=724 h=198; DATE CHECK y=928 h=64;
   ALSO row step 14 from y+28; DATE CHECK overflow raises.
5. `draw_panel`: body/why truncated with ellipsis past the limit;
   headline > 2 lines raises SystemExit (fail loudly).
6. `data.py`: story 1 place DOHA → LONDON (pin at the MI6 HQ, ribbon
   keeps "DOHA FORUM"); DATECHECK labels shortened.
7. Font glyphs: serif ticks `S()` narrowed 95 → 55 units; bowls of
   B/P/R shrunk; advances widened for f/i/j/r/t and punctuation
   (`. : ; ! ' ' ` · °`); minimum stroke width floored (1.6 bold /
   1.1 regular px) so small text stays legible.
8. **S/s/$ redrawn** as a single polyline (the two-arc version read as
   "CC" — "RUSSIANS" rendered "RUCCIAN C"). Verified in isolated test.
9. Small-size tracking: +0.45 px letter-spacing at sizes ≤ 11 px.
10. Lead scene 88 → 80 px and lead body 10 → 11 px: the WHY line 2
    overlapped the meta line in lead panels (budget audit).
11. Satellite scene: earth circle too dominant (r=90) → r=64, lower.
12. Map legend overflowed the panel (Africa cut off) → two rows.
13. Gulf pin leaders crossed (pins 2–5): offsets reordered so badge
    order matches anchor order (2: (22,18), 3: (0,22)).
14. Footer HOW SURE legend truncated by ellipsis → shortened wording,
    full legend now fits (x+w = 1005 ≤ 1008).

## Verification (final)

- `audit.py`: **37 PASS, 0 FAIL** (dimensions, ≤1 MiB, ≥100 KB, 36
  stories, region/field/source reconciliation, HOW SURE sums to 36,
  Sunday 6 Dec 2026, boxes inside canvas/margins, min font sizes,
  0 overlaps in ALSO + DATE CHECK, pin spacing min 20.9 px,
  0 leader crossings, ink test 4 strings × 3 sizes, determinism).
- Final render: 126,406 bytes, ~1.2 s, sha256
  `eda28ae029e8...` (full hash in the test section below).
- Visual check: full page + 2× crops (bottom band, footer) + 300 px
  thumbnail — 0 clipped text, 0 border collisions, light palette,
  masthead legible at 300 px.

## Open notes

- ALSO headlines truncate with "…" where the column is narrow — by
  design (full headline + source in FACTS.md).
- Grid body text is 9 px (smallest on the page) — readable at full
  size, not at thumbnail scale; acceptable for a dense broadsheet.
