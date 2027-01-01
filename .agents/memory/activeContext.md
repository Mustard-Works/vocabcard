# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [x] v0.6.0 — the text-budget rule and the six starter grade-band decks (mission `OPR.0.6.0`). **All
  nine slices are audited PASS, the docs pass and mission record are committed, and the CHANGELOG
  section is dated 2027-01-01. The tag is gated on v0.5.0's outstanding librarian report, which is with
  TJ.**

## Session State
- Mission `OPR.0.6.0` lives at `missions/release-0.6.0/` with nine slices, every one audited PASS:
  `01-text-budget-rule`, `02-starter-deck-inputs`, `03-deck-k-2` … `08-deck-gre`, and
  `09-batch-sign-off-order`. `NOTES.md` carries the compiled `- replans: 9` line with all nine
  `spec-resolve` commits beneath it; the `- stories:` line is still held for the scribe to propose one
  STORY per replan.
- **The rule lives in `lint.py` and nowhere else.** Four tests — `definition_sentences` (≤ 2),
  `definition_floor` (non-empty), `example_floor` (≥ 4 whitespace words), `shared_budget`
  (`len(definition) + len(example_sentence)` ≤ `B`) — plus the owner's `definition_min_words` (≥ 4,
  answer `definition-floor: "a"` on `qitem-20270101033638-0f5492a84088905`). `B` is keyed by
  `(print.grid, print.type_scale)` at **369 / 281 / 309 / 309 / 293 / 278** for k-2 / 3-5 / 6-8 / 9-12
  / college / gre. `render_duplex.py` imports the same function object
  (`render.split_rule is lint.split_rule`), so one implementation decides both and the pass gate can
  fail.
- **An unmeasured layout is an error.** Twenty of the twenty-five legal grid/type-scale pairs carry no
  number and fail `budget_unmeasured`, naming the five that are measured. A4 is a warning
  (`budget_page_unmeasured`); the guarantee is Letter-only and is soundness, not completeness.
- **The rule gates before the seal** (R-02): `vocab-draft` runs `lint.py --allow-draft` before each
  sign-off, `validate.py` then `approval_hash.py --write` seal it, and `vocab-review`'s `lint.py
  --strict` at G4 must be silent. A rule line at G4 on a sealed deck is a defect.
- **Six starter decks hold 196 cards**: 20 / 24 / 32 / 32 / 40 / 48 under
  `plugins/vocabcard/skills/vocab-core/examples/<band>/deck.yaml`. Verified at close: every word
  unique, `provenance.modified` false on all 196, no null `approval_hash`, each deck `validate.py` exit
  0, G4 silent, and each `fit_report.json` `pass: true` with `max_overflow_px: 0` and no empty cell.
- **The word list is the project's own.** `wordlists/vocabcard-example-decks.yaml` holds the 196 words,
  and `wordlists/README.md` records the reads behind every reference the handoff named: Dolch, NGSL,
  NAWL and the Octanove profile **all fail the safe-licence rule** (three share-alike, Dolch
  unidentified), so no third-party list text is committed. Owner swaps since: 3-5 `ladder`→`thunder`,
  6-8 `latitude`→`alloy`, college nine, gre seventeen.
- **A batch presentation is generated, never composed.** It is the stdout of
  `~/.hacf/vocabcard-hacf/bin/present_deck.py <deck.yaml>` under the project venv, with a `sha256` over
  `"\n".join(lines)`; the auditor re-runs it over the committed deck.
- `spec/compiled/architecture.yml` holds sixteen nodes. `starter_decks` is this version's node and is
  `clean`; `skill_chain` is `clean`; `vocabcard`, `plugin_manifests` and `lexical_contract_tests` are
  still `dirty` as earlier work.
- **The seal still does not validate, and this version measured it again**: `approval_hash.py --write`
  on a deck of two-word definitions seals all of them, exit 0. The rule order is a discipline of the
  chain, not a property of the seal. Debt: `qitem-20270101014346-49c08c983d3a8c94`.
- Lore holds 78 PROPOSED nodes — 64 decisions (`ADR-0001`–`ADR-0064`) and fourteen STORYs — and **none
  is CANON**. 24 are stamped `stale`, among them `ADR-0058` (the rule gates before the seal) and
  `ADR-0063` (a human edit carries the same licence), both parked `lore_decision_needed`.
- Branches: `feature/v0.6.0` is the working line. `v0.1.0`–`v0.5.0` are tagged, and `origin/main` is at
  the v0.5.0 release commit (`db47e51`); the v0.6.0 release is not pushed yet.
- `CHANGELOG.md` carries a dated `## [0.6.0] - 2027-01-01` below `[Unreleased]`. `hyper_readme.py check`
  passes on six dated versions; the tag is the only thing v0.6.0 is waiting for, and it is gated on
  v0.5.0's librarian report rather than on anything in this mission.

## Recent Decisions
- **The tag is the lead's.** v0.6.0 is dated and tagged by the lead, not a seat; the CHANGELOG section
  stays undated until then.
- **TJ's standing hold binds everything after v0.6.0** — verbatim in `NOTES.md`: no tag, release push,
  publish, version bump or CHANGELOG entry for a version that does not exist until TJ says so. v1.0.0
  is not assumed to be next, and the parked debts stay parked.
- **A rule failure shortens text, never type.** The routes are a shorter gloss of the same sense, a
  human edit, or a different word; no code path truncates a string or moves `type_scale`.
- **The maximum says "this fits the cell", not "this is k-2 language"** — a two-sentence 200-character
  k-2 gloss passes, and the deck READMEs say so.
- **Every browser-measured number is one build**: Chromium build 1223 · Chrome for Testing
  148.0.7778.96, macOS arm64; A4's page box is asserted at a 0.5pt tolerance.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- The lead closes `OPR.0.6.0` (`hyper_spec.py lint --mission missions/release-0.6.0 --mission-close`),
  and cuts the v0.6.0 tag once v0.5.0's librarian report clears; the scribe proposes one STORY per
  replan — nine — when the lead asks for them.
- After v0.6.0 ships, **nothing ships** until TJ defines the versions between v0.6.0 and v1.0.0.
- The person approves or rejects the 78 PROPOSED lore nodes with `/hyper-lore-approve`; 24 are stale and
  waiting. No seat approves lore.
- Open items recorded in `NOTES.md`'s close table: two answered owner rows still `in-progress`, the
  printed credit line's short form, R-10's missing human-authored `definition_license` value, the
  seal's non-enforcement, and `split.floors` not disclosing the four-word minimum.
- Owed paperwork carried from earlier versions: the stale "Python 3.9" lines in `SPEC.md` and three
  `docs/handoff/` files; the `deck.schema.json` `approval_hash` description that predates the ten-field
  seal; `lexical_contract_tests` owning no file; the `--oewn` help string that omits the `.zip`
  container the code accepts.

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
