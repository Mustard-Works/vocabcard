# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [ ] v0.3.0 — sense ranker, deck linter and the ten-field approval seal
  (`docs/handoff/v0.3.0.md`, mission `OPR.0.3.0`). **All four slices are audited PASS and the docs
  pass is committed; the mission close and the release date are still pending.**

## Session State
- Mission `OPR.0.3.0` lives at `missions/release-0.3.0/` with four slices, every one audited PASS:
  `01-approval-hash`, `02-deck-linter`, `03-sense-ranker`, `04-attribution-norm-table-scope`.
  `NOTES.md` carries `- replans: 6` and
  `- stories: STORY-0005, STORY-0006, STORY-0007, STORY-0008, STORY-0009, STORY-0010`; the lead
  runs `hyper_spec.py lint --mission missions/release-0.3.0 --mission-close`.
- v0.3.0 product files now exist: `disambiguate.py` (sense proposal, validity filter, band-scoped
  content floor, refusal path), `approval_hash.py` (ten-field seal), `lint.py` (provenance,
  licence, id, seal, ordering, per-week page fill), `data/content_flags.txt` (the 63-entry
  project-authored content list), `tests/test_disambiguate.py`, `tests/test_approval_hash.py`,
  `tests/test_lint.py`, and two new `DATA_ATTRIBUTION.md` sections (norm tables, fonts). The deck
  schema, `validate.py`, `index_kaikki.py`, `fetch_word.py`, `pyproject.toml` and `.gitignore`
  are unchanged by this version.
- `spec/compiled/architecture.yml` holds twelve nodes. New this version: `approval_hash` (clean,
  `depends_on: deck_schema`), `deck_linter` (clean, `depends_on: deck_schema, approval_hash,
  deck_validator`) and `sense_ranker` (clean, `depends_on: word_lookup`). `vocabcard` and
  `plugin_manifests` are still `dirty`; `deck_schema` and `deck_validator` are `needs_review`
  (`code_graph.backend: none`); `lexical_contract_tests` is `dirty` and still owns no file.
- Lore holds 50 PROPOSED decisions (`ADR-0001`–`ADR-0050`) and ten PROPOSED STORYs. None is CANON
  and only the person approves lore. `ADR-0030`–`ADR-0041` are this version's ranker, seal, linter
  and content-floor decisions.
- Commits are local only on `feature/v0.3.0`; `v0.1.0` and `v0.2.0` are tagged. `origin` exists
  (`https://github.com/Mustard-Works/vocabcard.git`); no seat pushes, and every push waits on TJ.
- v0.4.0 is compiled (`missions/release-0.4.0/`) with four slices, the two OFL fonts, a k-2 mockup
  and its Draft PRD and red-team reports. None of it is dispatched.

## Recent Decisions
- The ranker is a **proposal engine**: `scoring.grade_signal` is `"none"`. It measures
  card-readiness, not sense and not grade; on 6,982 of 8,868 rankable words the top score ties and
  the documented input order decides. Never describe it as grade-aware.
- The content list is **a floor, not a content clearance**, and it is not a third-party dataset:
  the project authored it. Its terms live only in the data file, the tests and the rank document's
  `content.matches` — never in README, CHANGELOG, ROADMAP or a handback.
- The validity filter refuses rather than falls back; the tag rule keeps its own fallback with a
  warning. The three eligibility rules have three deliberately different defaults.
- The real-run gate of v0.2.0 is still **a floor, not proof of origin**, and slice
  `OPR.0.2.0.3`'s PASS is still fixture-level (`OPR.0.2.0.7` proves the real archives).
- `CHANGELOG.md` carries an **undated** `## [0.3.0]` below `[Unreleased]`; the release commit dates
  it and tags the version. Because it is undated, `hyper_readme.py check` reports the v0.3.0 Built
  entry as not a released version — the same state v0.2.0 was in until its release commit.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- The lead closes `OPR.0.3.0`, dates the CHANGELOG section, tags and reports to TJ.
- The person approves or rejects the 50 PROPOSED ADRs and the ten STORYs with
  `/hyper-lore-approve`; no seat approves lore.
- v0.4.0 (duplex renderer, capacity and split rule) is compiled and waits on dispatch.
- Held, not dropped: a fixed per-field definition cap. The owner's direction is a shared text
  budget per band with per-field floors, and v0.4.0 withholds a fixed cap explicitly (`OR-1`,
  `US10`). Do not add a cap to the schema, the linter or the renderer without that decision.
- Owed paperwork, recorded in `missions/release-0.3.0/SPEC.md` §5.13 and not done by a seat: the
  stale "Python 3.9" lines in `SPEC.md` and five `docs/handoff/` files; the `deck.schema.json`
  `approval_hash` description that predates the ten-field seal; `lexical_contract_tests` owning no
  file; the `--oewn` help string that omits the `.zip` container the code accepts.

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
