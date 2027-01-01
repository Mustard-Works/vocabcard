# Active Context

## Purpose
The "Now" of this project: what was just done, what is in progress, and any blockers or open questions.

## Usage
Agents read this file first to see where to pick up, and update it after each task.

## Current Sprint Goal
- [x] v0.5.0 — the seven-skill chain from intake to duplex PDF, walked end to end (mission `OPR.0.5.0`).
  **All eight slices are audited PASS and the docs pass and mission STORYs are committed; the release
  date and tag are not decided.**

## Session State
- Mission `OPR.0.5.0` lives at `missions/release-0.5.0/` with eight slices, every one audited PASS:
  `01-core-reference`, `02-intake`, `03-word-to-card`, `04-weekly-draft`, `05-review-routing`,
  `06-render-and-fit`, `07-restyle`, `08-chain-walk`. `NOTES.md` carries `- replans: 2` and
  `- stories: STORY-0013, STORY-0014`; the lead runs
  `hyper_spec.py lint --mission missions/release-0.5.0 --mission-close`.
- **v0.5.0 is skills only.** It adds seven `SKILL.md` files under `plugins/vocabcard/skills/` and one
  ledger node, `skill_chain`; `git diff` over `scripts/`, `schemas/` and `templates/` is empty for the
  whole version (mission §5.10 check 10). The plugin manifest is unchanged — Claude Code discovers a
  skill from its directory, so no skills array was added.
- **The chain is `vocab-core` (a reference, never invoked) plus six steps in a fixed order**:
  `vocab-new` → `vocab-fetch` → `vocab-draft` → `vocab-review` → `vocab-render`, with `vocab-restyle`
  re-entering review and render after a print change. Five of the six step skills name exactly one
  *skill* successor; `vocab-render` names none because its success hands the PDF to the person who
  prints (mission §5.10 check 2 cannot be satisfied as worded — recorded as a finding, not edited).
- **The walk measured the chain.** Three `k-2` words — `apple`, `river`, `beaver`, the last with no
  fallback example — on the staged `.cache/index.sqlite`: `render_duplex.py` wrote the PDF with
  `pass: true`, `max_overflow_px=0` and `colophon_clearance_in=0.3255`; `lint.py --strict` exited 3 on
  `week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4`, accepted at G4 and re-run without
  `--strict`. Proofs: `slices/08-chain-walk/proof/{08-static-checks,08-walk,08-qa,08-licence}.md`.
- **A card may exist in a deck that is deliberately not printable.** Between `vocab-fetch` and the end
  of `vocab-draft`'s last round the deck holds `example_sentence: ""` with `example_source:
  agent_draft` and no seal. `validate.py` exits 1; `lint.py` exits 1 plainly and 0 under
  `--allow-draft`, never naming the field; `render_duplex.py` exits 1 at `require_cards` (`card 3 has
  an empty example_sentence`), one check before `require_approved`; `vocab-draft` may not seal it.
- **The seal gate is prose, not code.** `approval_hash.py` does not validate: measured, `--write` stamps
  an empty `example_sentence` and exits 0. Making the seal validate is **owed, not done**, carried by
  queue row `qitem-20270101014346-49c08c983d3a8c94`. No record may read as if the seal enforces the
  schema.
- **The text budget is still UNASSIGNED.** v0.5.0 carries no budget text, no floor and no per-field cap,
  and no code that would enforce one. The definition length is **OPEN**; the example's 4–18-token
  window is **SETTLED** (v0.3.0 §5.3, and the ranker's scoring rule reads it). v0.4.0's `capacity.json`
  curve and the 1,126-vs-643 non-additivity result are unchanged and still evidence, not a rule.
- `spec/compiled/architecture.yml` holds fifteen nodes; `skill_chain` is the one this version added,
  covering the seven `SKILL.md` files and depending on `deck_schema`, `deck_validator`, `sense_ranker`,
  `deck_linter`, `approval_hash` and `duplex_renderer`.
- Lore holds 57 PROPOSED decisions (`ADR-0001`–`ADR-0057`) and fourteen PROPOSED STORYs
  (`STORY-0001`–`STORY-0014`). None is CANON and only the person approves lore. Twelve nodes are
  stamped `stale` by the impact pass: the six parked ADRs (`ADR-0034`, `0035`, `0036`, `0037`, `0039`,
  `0046`) plus `ADR-0015`, `0017`, `0020`, `0029`, `0041` and `STORY-0001`.
- Commits are local only on `feature/v0.5.0`; `v0.1.0`, `v0.2.0` and `v0.3.0` are tagged. `origin`
  exists (`https://github.com/Mustard-Works/vocabcard.git`); no seat pushes, and every push waits on TJ.
- `CHANGELOG.md` carries two **undated** sections below `[Unreleased]`: `## [0.5.0]` and `## [0.4.0]`.
  Because neither is dated, `hyper_readme.py check` reports two lines — `v0.4.0` and `v0.5.0` are not
  released versions — which is the same state every earlier version was in until its release commit
  dated the section; the README's own header comment says so.

## Recent Decisions
- **The tag is a decision, not paperwork.** Neither v0.4.0 nor v0.5.0 is tagged, and neither CHANGELOG
  section is dated; the lead dates and tags when TJ decides.
- **The chain refuses rather than works around.** There is no flag, skill or prose path that shrinks
  type to rescue an over-long card, prints a `dark` deck, seals a deck `validate.py` refuses, or
  re-seals without a G3 sign-off on the new text.
- **`vocab-review` names the owner of a field, never the author of a string.** The deck carries no
  record of who wrote what — `provenance.modified` stays `false` — and the seal records what a person
  approved, not who wrote it.
- **Two replans, two STORYs**: R-14 (`0ba0f8d`, slice `02`) corrected three intake sentences a run of
  the script contradicted; R-15 (`c4187f6`, slice `03`) moved the placeholder's renderer refusal to
  `require_cards` after measuring it, scoped the two `lint.py` numbers to the decks they were measured
  on, and fixed four pointers.
- **Every browser-measured number is one build**: Chromium build 1223 · Chrome for Testing
  148.0.7778.96, with the four face digests, on macOS arm64. A4's page box is quantised to
  594.95996x841.91998pt, so it is asserted at a 0.5pt tolerance and the cell is the binding measure.
- Documentation-only commits are made locally and never pushed by a seat.

## Next Steps
- The lead closes `OPR.0.5.0` with `hyper_spec.py lint --mission missions/release-0.5.0
  --mission-close`, and dates and tags both versions when TJ decides.
- The person approves or rejects the 57 PROPOSED ADRs and fourteen STORYs with `/hyper-lore-approve`;
  twelve stale nodes wait parked. No seat approves lore.
- v0.6.0 (starter grade-band example decks) is the next planned version.
- Held, not dropped: a fixed per-field definition cap, and the text-budget rule with per-field floors.
  Neither may be added to the schema, the linter or the renderer without the owner's word.
- Owed paperwork, recorded in `missions/release-0.3.0/SPEC.md` §5.13 and not done by a seat: the stale
  "Python 3.9" lines in `SPEC.md` and three `docs/handoff/` files; the `deck.schema.json`
  `approval_hash` description that predates the ten-field seal; `lexical_contract_tests` owning no
  file; the `--oewn` help string that omits the `.zip` container the code accepts; and the seal calling
  the validator (queue row `qitem-20270101014346-49c08c983d3a8c94`).

## Field Notes (legacy)
`hyper_lore.py note --legacy` appends field notes below this line.
