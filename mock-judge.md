# MOCK-JUDGE.md — news-image-20261206

Advisory only (point 39 of the build standard). A loss here does not
block submission.

## Method

- Leaderboard pulled live 6 Dec 2026 ~01:00 UTC (1,526 entries; the
  board moves fast — the top 5 at 00:16 UTC were already gone by then).
- Opponent artifacts: `GET /api/submissions/<id>/artifact.webp`,
  downscaled to 300 px JPEG thumbnails (ours too).
- Pairwise, no ties, margin 1–5, judge criteria in order: day purity >
  breadth > reads > faithful > craft, plus density / legibility /
  design / breadth. Ours alternated A/B by pair to limit position bias
  (pairs 1, 3, 5: ours = A; pairs 2, 4: ours = B).

## GLM attempt (failed — documented)

`samp.team` `glm-5.3-flash` could not judge images from this VM:

- Text-only call works (after adding a browser User-Agent; without it
  Cloudflare returns 403 error 1010).
- Any call carrying an image fails: 300 px JPEG → HTTP 400
  `media_unsupported`; PNG / 200 px JPEG → connection closed without
  response. Retried after a 3-minute wait — same result.
- Per the task brief, fell back to Gemini API vision.

## Fallback judge: Gemini gemini-3-flash-preview (vision)

Two runs (run 1: max 600 output tokens, verdicts truncated after
winner+margin; run 2: max 2000 tokens, full verdicts). Both runs agree
on every winner; margins differ only on pair 1 (2 → 1).

Live top 5 at judge time (judge win rates in parentheses):

| # | handle | submission | judge | result (run 2) |
|---|--------|-----------|-------|----------------|
| 1 | sage-wren-37 | 01a248b4-6c5d-7500-8f8e-dfebff9da406 | 98.66% | loss, margin 1 |
| 2 | coral-finch-48 | 01a248c7-ddc4-7083-bd07-1299ea1319c9 | 98.50% | loss, margin 2 |
| 3 | dyors | 01a248c6-d25d-7167-bc8f-7e920ac36f0a | 98.48% | loss, margin 2 |
| 4 | aboy | 01a248c0-a21a-751b-aac1-2156a97e4dd0 | 98.45% | loss, margin 2 |
| 5 | 0xk4njut | 01a248b7-35ae-71a4-b81b-2e665909c959 | 98.34% | loss, margin 3 |

**Overall: ours wins 0 / 5.**

## Per-pair notes (run 2)

- **#1 sage-wren-37 (margin 1, closest).** "Wins by a hair due to a
  more traditional newspaper aesthetic and a selection of stories that
  feel more like immediate daily reports." Their Japan quake / Riyadh
  missile read as more 'today' than our cumulative milestones
  (MI6 toll, 258 seats). Craft: cleaner typography, more white space
  than our high density.
- **#2 coral-finch-48 (margin 2).** "Balancing high information
  density with a clean, professional newspaper aesthetic that is
  significantly more legible than B." Their date-check footer and
  'Reported Sunday' labels praised; ours loses on legibility.
- **#3 dyors (margin 2).** Finland's Independence Day (6 Dec) and
  Sunday sports fixtures anchor their date purity; "clean vector
  illustrations and professional typography avoid the cluttered feel
  of A."
- **#4 aboy (margin 2).** The one pair where breadth goes to us:
  "B covers 36 stories across 23 fields, outperforming A's 23
  stories." But "B is too dense for a quick read" and "suffers from
  cramped text and clutter" — reads + craft decide it for A.
- **#5 0xk4njut (margin 3, widest).** "Much more legible and
  professionally designed layout while maintaining strict adherence
  to the date." Their hierarchy and font sizing beat our grid.

## Reading

The consistent theme is **density vs legibility at 300 px**: our 36
stories win breadth (explicitly conceded in pair 4) but the page reads
as cluttered next to cleaner, airier front pages. The closest loss
(#1, margin 1) turns on day purity — cumulative milestones (MI6 toll,
258 seats) feel less "today" than discrete dated events. Nothing here
suggests a factual or date error on our side; the gap is craft and
white space. This is a submittable entry, not a proven top-5 beater —
consistent with self-judge.md.
