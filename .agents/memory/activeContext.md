# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [x] v0.4.0 — the duplex renderer, measured capacity, the schema grid wording and colophon clearance
  (mission `OPR.0.4.0`). **All six slices are audited PASS and the docs pass and mission STORYs are
  committed; the release date and tag wait on the owner's open text-budget decision.**

## Session State
- Mission `OPR.0.4.0` lives at `missions/release-0.4.0/` with six slices, every one audited PASS:
  `01-sheet-templates`, `02-render-engine`, `03-capacity-and-split-rule`, `04-schema-grid-prose`,
  `05-colophon-clearance`, `06-schema-grid-wording`. `NOTES.md` carries `- replans: 2` and
  `- stories: STORY-0011, STORY-0012`; the lead runs
  `hyper_spec.py lint --mission missions/release-0.4.0 --mission-close`.
- **One half of one slice is deliberately unbuilt.** Slice `03`'s rule half (items 3–5) is gated on the
  owner's open decision `qitem-20261231235447-9dd3070328573fd5` (shared budget with floors,
  recommended; fixed split; separate caps). No floor, budget or per-field cap exists in the product.
  The renderer enforces the **fit gate**; it does not enforce a text budget, and no record should say
  it does.
- v0.4.0 product files now exist: `scripts/render_duplex.py`, `templates/card_sheet.html`,
  `templates/styles.css`, `data/capacity.json`, `tests/test_render_duplex.py`, one pin in
  `tests/test_schema.py`, and two corrected grid description strings in `deck.schema.json`. The
  indexer, lookup, ranker, sealer, linter, validator, `REUSE.toml`, the fonts and the mockup are
  unchanged by this version.
- **The fit gate fails the run, after writing.** `fit_report.json` records `overflow_px` per card and
  `colophon_clearance_in` beside its floor; `pass` is true only when every card fits and the ink
  clears 0.20in. Proved by making it fail: the mockup's 513-character / 95-word card measures 201px,
  an eight-card deck with one over-long card exits 1 naming card 6 at 455px, a three-line colophon
  reads 0.1615in and fails on clearance alone. The worst-case colophon reads 0.2422in on Letter and
  0.2526in on A4.
- **The capacity table is a paired curve, not a budget.** `data/capacity.json` holds six band rows
  (`k-2` full, the other five sampled and monotone). On `k-2` the isolated maxima are 398 definition
  and 728 example characters — 1,126 summed — while the pair carries at most 643 example characters
  and 677 in total; summing the maxima overstates the paired maximum by 75%. The candidate rule
  shape refuses 962 of 73,204 senses at every band **by construction** (none of its tests reads the
  layout) against 34–41 that cannot fit — that gap is the owner's purpose question.
- **The grid is stated in numbers**: a `2xN` value means 2 columns by N rows, capacity `N x 2`, in
  both `deck.schema.json` strings, pinned by one test in each suite. The renderer was measured on all
  ten layouts to build 2 columns by N rows, row-major, before the wording was accepted. Slice `04`'s
  mission slice row still reads rows-first: it is generated from its audited frontmatter and left
  verbatim as the record of what was prescribed.
- `spec/compiled/architecture.yml` holds fourteen nodes. New this version: `render_templates` and
  `duplex_renderer` (both `clean`); `deck_schema` is now `clean`. `vocabcard` and
  `plugin_manifests` are still `dirty`, and `lexical_contract_tests` is `dirty` and still owns no file.
- Lore holds 50 PROPOSED decisions (`ADR-0001`–`ADR-0050`) and twelve PROPOSED STORYs. None is CANON
  and only the person approves lore. Six stale ADRs (`ADR-0034`, `0035`, `0036`, `0037`, `0039`,
  `0046`) are parked `lore_decision_needed` for a terminal window.
- Commits are local only on `feature/v0.4.0`; `v0.1.0`, `v0.2.0` and `v0.3.0` are tagged. `origin`
  exists (`https://github.com/Mustard-Works/vocabcard.git`); no seat pushes, and every push waits on TJ.
- `CHANGELOG.md` carries an **undated** `## [0.4.0]` below `[Unreleased]`; the release commit dates
  it and tags the version. Because it is undated, `hyper_readme.py check` reports the v0.4.0 Built
  entry as not a released version — the same state each earlier version was in until its release.

## Recent Decisions
- **The tag waits on a decision, not on paperwork.** v0.4.0 is not tagged until the owner answers the
  text-budget purpose question; the CHANGELOG section stays undated until then.
- **The renderer enforces the fit gate only.** A text budget's shape (shared with floors, fixed
  split, or separate caps) is unbuilt and the schema, linter and renderer carry no cap.
- **Capacity evidence does not choose constants.** The paired curve and the isolated maxima measure
  what a layout can physically carry. The definition length is **OPEN**; the example's 4–18-token
  window is **SETTLED** (v0.3.0 §5.3). Never endorse a definition/example ratio.
- **The candidate rule's flat 962 is by construction, not measurement** — report it as one number
  repeated six times, never as six findings and never as a capacity figure.
- The dark theme is **screen-only**: a dark print run exits 2 naming `color` and `mono`, and writes no
  PDF. `--preview` renders a dark card at page geometry.
- Every browser-measured number is one build: Chromium build 1223 · Chrome for Testing 148.0.7778.96,
  with the four face digests, on macOS arm64. A4's page box is quantised to 594.95996x841.91998pt, so
  it is asserted at a 0.5pt tolerance and the cell is the binding measure.
- The colophon's clearance floor is 0.20in, not the 0.25in driver default: 0.03in above the widest
  manufacturer-documented hardware margin and 0.0422in below the measured worst case.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- The lead closes `OPR.0.4.0`, dates the CHANGELOG section, tags and reports to TJ — after the owner
  answers `qitem-20261231235447-9dd3070328573fd5`.
- The person approves or rejects the 50 PROPOSED ADRs and the twelve STORYs with
  `/hyper-lore-approve`; six stale ADRs wait parked. No seat approves lore.
- v0.5.0 (the Claude Code plugin skills chain) is the next planned version.
- Held, not dropped: a fixed per-field definition cap, and the text-budget rule with per-field
  floors. Neither may be added to the schema, the linter or the renderer without the owner's word.
- Owed paperwork, recorded in `missions/release-0.3.0/SPEC.md` §5.13 and not done by a seat: the stale
  "Python 3.9" lines in `SPEC.md` and three `docs/handoff/` files; the `deck.schema.json`
  `approval_hash` description that predates the ten-field seal; `lexical_contract_tests` owning no
  file; the `--oewn` help string that omits the `.zip` container the code accepts.

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
