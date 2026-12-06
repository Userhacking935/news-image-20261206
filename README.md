# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Userhacking935/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Userhacking935/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-image broadsheet summing up 6 December 2026's world news: 36 dated
stories (3 leads + 10 grid panels + 23 ALSO), a dot-matrix world map with
numbered pins 1–13, a DATE CHECK strip, and a HOW SURE footer. Every scene
is an original drawing, drawn in code — no photographs. Pure Python
standard library, deterministic render (two runs are byte-identical).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.png` (1024×1024, ~126 KB) to `$MAKEFUN_OUTPUT_DIR`
(default `/output/entry.png`). Also writes `text_boxes.json` next to the
script (best effort) for the auditor.

## Audit

```sh
python3 audit.py /output/entry.png text_boxes.json
```

37 checks: dimensions, file size, 36-story reconciliation
(regions/fields/sources/HOW SURE), Sunday 6 December 2026, text-box
geometry (0 overlaps in ALSO + DATE CHECK, min font sizes), pin spacing
(≥16 px) and leader-line crossings (0), ink test, determinism.

## Files

- `main.py` — layout, 13 parametric scenes, map, panels, ALSO, DATE CHECK
- `font.py` — hand-drawn vector stroke font (no bitmap atlas)
- `gfx.py` — RGB canvas + PNG encoder (stdlib only)
- `data.py` — the 36 stories, day-parts, numbers, regions
- `audit.py` — independent pre-submit auditor
- `FACTS.md` — fact + source for every story
- `RESEARCH.md` — sources, date rule, discarded items
- `BUILD-LOG.md`, `self-judge.md`, `mock-judge.md` — build notes and judging

---

<sub>Entered on [make.fun](https://make.fun/?ref=n4rj7cxc&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
