# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [ ] v0.1.0 — repo scaffold, REUSE 3.2/3.3 licensing split, `deck.schema.json` and its validator
  (`docs/handoff/v0.1.0.md`). **Build complete and all five slices audited**; the mission close
  is still pending.

## Session State
- Mission `OPR.0.1.0` lives at `missions/release-0.1.0/` with five slices, every one audited
  PASS: `01-project-dependencies` (uv floor and lint gates), `02-reuse-licensing` (REUSE 3.2/3.3
  layer and `DATA_ATTRIBUTION.md`), `03-plugin-manifests`, `04-deck-schema`,
  `05-deck-validator-and-tests`.
- v0.1.0 product files now exist: `.claude-plugin/marketplace.json`,
  `plugins/vocabcard/.claude-plugin/plugin.json`,
  `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`,
  `plugins/vocabcard/skills/vocab-core/scripts/validate.py`, `tests/test_schema.py`,
  `pyproject.toml` (Python 3.10+, uv), the committed `uv.lock`, `LICENSE`, `LICENSES/` (five
  texts), `REUSE.toml` and `DATA_ATTRIBUTION.md`. There are no `requirements*.txt` files.
- The mission had one replan: `14f6a05` (`HACF-Replan-Of: OPR.0.1.0.2`) narrowed slice 02's
  proof contract 1 from "`reuse lint` exits 0" to an allow-list gate, because reuse 6.3.0 exits 1
  on the three reserved-but-unused licence texts.
- `spec/compiled/architecture.yml` is still absent (mission §5.9, greenfield): there is no ledger
  and no blast radius. `/hyper-discover` is owed after v0.1.0 lands.
- Lore holds fourteen PROPOSED ADRs in `lore/ADRs/` (`ADR-0001`–`ADR-0014`), all awaiting the
  person. Mission close proposes one PROPOSED STORY for the replan. No node is CANON yet.
- Commits are local only. `origin` exists
  (`https://github.com/Mustard-Works/vocabcard.git`), but pushes fail because the seat has no
  credential. Every push waits on TJ.

## Recent Decisions
- `README.md` belongs to the kernel as of `9f83d85`: its banner, icon, licence and status
  sections are the kernel's. The docs seat extends the README and never overwrites it.
- `CHANGELOG.md` is created at v0.1.0 with an `## [Unreleased]` entry only. The version bump is
  the person's call, and no seat bumps, tags or pushes.
- `media/` carries TJ's originals (`icon.jpg`, `banner.jpg`) beside the processed WebP assets:
  `icon-{1024,512,256,128,64,32}.webp` on a transparent rounded tile, `icon-mark-*` variants
  with the cards alone, and `banner-{1920,1280}.webp`.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- Close `OPR.0.1.0`: the lead runs
  `python3 .agents/scripts/hyper_spec.py lint --mission missions/release-0.1.0 --mission-close`
  after `NOTES.md` carries the STORY id on its `- stories:` line.
- Then `/hyper-discover` initialises `spec/compiled/architecture.yml` from the v0.1.0 tree.
- The person approves or rejects the fourteen PROPOSED ADRs and the STORY with
  `/hyper-lore-approve`; no seat approves lore.
- v0.2.0 (`index_kaikki.py`, `fetch_word.py`) follows.

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
