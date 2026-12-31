# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [ ] v0.2.0 — offline lexical index, provenance-carrying lookup, real-run proof gate
  (`docs/handoff/v0.2.0.md`, mission `OPR.0.2.0`). **All seven slices are audited PASS and the
  docs pass is committed; the mission close and the release date are still pending.**

## Session State
- Mission `OPR.0.2.0` lives at `missions/release-0.2.0/` with seven slices, every one audited
  PASS: `01-preconditions`, `02-index-build`, `03-supplements`, `04-download`,
  `05-fetch-lookup`, `06-proof-gate-real-run`, `07-supplement-readers-real`. `NOTES.md` carries
  `- replans: 3` and `- stories: STORY-0002, STORY-0003, STORY-0004`; the lead runs
  `hyper_spec.py lint --mission missions/release-0.2.0 --mission-close`.
- v0.2.0 product files now exist: `index_kaikki.py` (build mode, supplement readers, explicit
  `--download`), `fetch_word.py` (read-only lookup and fallback chain), `tests/test_fetch_word.py`
  (contract cases plus the fail-closed real-index gate), `pyproject.toml` (pytest scoped to
  `tests/`), `.gitignore` (`.cache/`, `*.sqlite*`) and `DATA_ATTRIBUTION.md` (the kaikki.org row
  and the never-committed derived-index row). `uv.lock` is unchanged.
- `spec/compiled/architecture.yml` holds nine nodes: `vocabcard` (Layer), `plugin_manifests`,
  `deck_schema`, `deck_validator`, `project_dependencies`, `reuse_licensing`, `lexical_index`,
  `word_lookup`, `lexical_contract_tests` (all Modules, `member_of: vocabcard`).
  `deck_validator` depends on `deck_schema`; both are `needs_review` because the edge was read by
  an LLM (`code_graph.backend: none`). `lexical_contract_tests` carries no file of its own:
  `tests/test_fetch_word.py` stays owned by `lexical_index`, and the audit named that owed.
- Lore holds 29 PROPOSED ADRs (`ADR-0001`–`ADR-0029`) and four PROPOSED STORYs
  (`STORY-0001` for v0.1.0's replan, `STORY-0002`/`0003`/`0004` for v0.2.0's three). No node is
  CANON and only the person approves lore.
- Commits are local only on `feature/v0.2.0`. `origin` exists
  (`https://github.com/Mustard-Works/vocabcard.git`); no seat pushes, and every push waits on TJ.
- The v0.2.0 real-run proof is in `missions/release-0.2.0/slices/06-proof-gate-real-run/proof/06-qa.md`:
  index sha256 `76fc1823…0b147`, 73,204 senses, peak RSS 46.7 MiB on the gate, and a rebuild that
  reproduces the index byte for byte. `.cache/index.sqlite` is built locally and gitignored.

## Recent Decisions
- `README.md` now follows the repository's own standard (pitch block, per-version Features,
  Built/Planned roadmap) after `origin/docs/readme-standard`, made true for v0.2.0. `docs/ROADMAP.md`
  is new and lists v0.2.0 in Built.
- `CHANGELOG.md` carries v0.1.0 as `## [0.1.0] - 2026-12-31` and v0.2.0 as an **undated**
  `## [0.2.0]` below `[Unreleased]`. Dating the release and tagging it are TJ's call, not a
  seat's; because the section is undated, `hyper_readme.py check` reports the v0.2.0 Built entry
  as not a released version.
- The real-run gate is **a floor, not proof of origin**: it stops a fixture, a stub, a checked-in
  index with no file behind it, and a doctored or stale `sources` row; a fabricated index that
  copies a real index's `sources` rows and pads past its floors passes it. Do not describe it
  more strongly.
- Slice `OPR.0.2.0.3`'s PASS is **fixture-level**. `OPR.0.2.0.7` is where conformance to the
  published Tatoeba and OEWN archives is proven; 03 alone does not prove the supplements.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- The lead closes `OPR.0.2.0` and reports to TJ; the release date, the tag and every push wait on
  him.
- TJ decides whether OEWN ingestion ships in v0.2.0. The reader ingests the published archive and
  reports its three document classes, but whether that capability is in this release is open and
  is not settled in prose.
- The person approves or rejects the 29 PROPOSED ADRs and the four STORYs with
  `/hyper-lore-approve`; no seat approves lore.
- v0.3.0 (grade-band ranking, linter, approval hash) follows.
- Owed and named, not done: `lexical_contract_tests` still owns no file; the `--oewn` help string
  does not mention the `.zip` container the code accepts.

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
