# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [ ] v0.1.0 — repo scaffold, REUSE 3.2/3.3 licensing split, `deck.schema.json` and its validator
  (`docs/handoff/v0.1.0.md`). Not started: the repository holds the framework install and the
  planning documents only.

## Session State
- `spec/active/` holds `Draft_PRD.md` and `RedTeam_Report.md`. No mission has been compiled:
  `missions/` is empty, `spec/compiled/architecture.yml` has no nodes, and
  `hyper_spec.py status --json` reports no missions.
- No product code exists yet — no plugin manifests, no schema, no `requirements*.txt`, no
  `pyproject.toml`. The only non-framework commits are the baseline docs and the kernel's
  README and media.
- The kernel added the visual identity outside the pipeline in two commits: `8d4c4c0`
  (original `media/icon.jpg` and `media/banner.jpg`) and `9f83d85` (`README.md` and the
  processed WebP set in `media/`).
- Commits are local only. `origin` exists (`https://github.com/Mustard-Works/vocabcard.git`,
  fetch and push), but pushes fail because the seat has no credential: SSH cannot resolve the
  user and the login keychain is unreachable from a seat. Every push waits on TJ.

## Recent Decisions
- `README.md` belongs to the kernel as of `9f83d85`: its banner, icon, licence and status
  sections are the kernel's. The docs seat extends the README and never overwrites it.
- `media/` carries TJ's originals (`icon.jpg`, `banner.jpg`) beside the processed WebP assets:
  `icon-{1024,512,256,128,64,32}.webp` on a transparent rounded tile, `icon-mark-*` variants
  with the cards alone, and `banner-{1920,1280}.webp`.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- Build v0.1.0 from `docs/handoff/v0.1.0.md`, then run the docs seat over `Base..HEAD` as usual.
- The README's Status and licence sections were corrected in `a04da3d`: v0.1.0 now reads as in
  progress, and `THIRD_PARTY.md` / `DATA_ATTRIBUTION.md` are named as future files rather than
  linked. Extend this README; do not replace it.
- No `CHANGELOG.md` exists yet; the first one is created with its first `[Unreleased]` entry.

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
